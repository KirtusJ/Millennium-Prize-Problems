"""Finite controls for the Wilson rough-cell and positive-transfer arguments."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import atan2, cos, pi, sqrt
import json
import numpy as np
from wilson_readings import AXES, PLANES, cells_from_faces, ym

ONE = np.array([1.,0.,0.,0.])


def shift(x, axis, n):
    y = list(x)
    y[axis] = (y[axis]+1) % n[axis]
    return tuple(y)


def face(x, i, j, n):
    return (((x,i),1), ((shift(x,i,n),j),1), ((shift(x,j,n),i),-1), ((x,j),-1))


def geometry(n):
    sites = tuple(product(*(range(s) for s in n)))
    squares = {(x,i,j):face(x,i,j,n) for x in sites for i,j in PLANES}
    patches = [face(x,1,2,n) for x in product(*(range(0,4*(s//4),4) for s in n))]
    owner = {link:q for q,patch in enumerate(patches) for link,_ in patch}
    assert len(owner)==4*len(patches)
    outside = Counter()
    for square in squares.values():
        selected = [owner[edge] for edge,sgn in square if edge in owner]
        assert len(set(selected)) <= 1
        if len(selected)==1:
            outside[selected[0]]+=1
        else:
            assert len(selected) in (0,4)
    assert list(sorted(outside.values())) == [20]*len(patches)
    # Every square is a face of precisely four closed four-cubes.
    flags = {p:np.zeros(n,dtype=bool) for p in PLANES}
    for p in PLANES:
        x = tuple(s-1 for s in n)
        flags[p][x] = True
        assert int(cells_from_faces(flags).sum()) == 4
        flags[p][x] = False
    # Non-cubic, non-dyadic periods and seam-adjacent marks are included.
    pattern = {sites[0],sites[-1],(0,1,2,1)}
    for order in (AXES,AXES[::-1],(1,3,0,2)):
        weights = {x:F(int(x in pattern)) for x in sites}
        for axis in order:
            groups={}
            for x,v in weights.items():
                key=x[:axis]+(0,)+x[axis+1:]
                groups[key]=groups.get(key,0)+v/n[axis]
            weights=groups
        assert sum(weights.values())==F(len(pattern),len(sites))
    return dict(periods=n,patches=len(patches),exterior_faces_per_patch=20,
                cell_incidence=4,dissemination_mark_exponent=str(F(len(pattern),len(sites))))


def qproduct(word):
    v=ONE.copy()
    for u in word:
        v=ym.qmul(v,u)
    return v


def oriented(u,sgn):
    return u if sgn==1 else ym.qdag(u)


def patch_test():
    rng=np.random.default_rng(571105)
    n=(4,)*4
    patch=face((0,)*4,1,2,n)
    lookup={edge:(i,sgn) for i,(edge,sgn) in enumerate(patch)}
    external=[[] for _ in patch]
    for x in product(range(4),repeat=4):
        for ij in PLANES:
            square=face(x,*ij,n)
            hits=[p for p,(edge,sgn) in enumerate(square) if edge in lookup]
            if len(hits)==1:
                index=lookup[square[hits[0]][0]][0]
                external[index].append(square)
    assert all(len(row)==5 for row in external)
    worst_gap, worst_identity, worst_distance=0.,0.,0.
    for case in range(25):
        U=ym.cold_start(4) if case==0 else ym.hot_start(4,rng)
        def exterior_sum(i,g):
            total=0.
            for square in external[i]:
                word=[]
                for edge,sign in square:
                    x,axis=edge
                    u=oriented(g,lookup[edge][1]) if edge in lookup else U[(axis,*x)]
                    word.append(oriented(u,sign))
                total+=qproduct(word)[0]
            return total
        fields=np.array([[exterior_sum(i,basis) for basis in np.eye(4)] for i in range(4)])
        t=np.linalg.norm(fields,axis=1)
        assert max(t)<=5+2e-13
        preferred=np.array([a/k if k else ONE for a,k in zip(fields,t)])
        target=-ym.qdag(qproduct(preferred))
        length=np.linalg.norm(target[1:])
        axis=target[1:]/length if length>1e-14 else np.array([1.,0.,0.])
        v=ym.qexp(axis*atan2(length,target[0])/4)
        prefix=ONE.copy()
        centers=[]
        for g in preferred:
            centers.append(qproduct((ym.qdag(prefix),v,prefix,g)))
            prefix=ym.qmul(prefix,g)
        assert np.linalg.norm(qproduct(centers)+ONE)<3e-12
        for delta in (0.,.02,.08):
            directions=rng.normal(size=(4,3))
            directions/=np.linalg.norm(directions,axis=1)[:,None]
            g=ym.qmul(ym.qexp(directions*delta*rng.uniform(size=(4,1))),np.array(centers))
            w=qproduct(g)
            # The chord norm is bounded above by angular distance.
            dist=atan2(np.linalg.norm(w[1:]),-w[0])
            worst_distance=max(worst_distance,dist-4*delta)
            actual=w[0]+sum(exterior_sum(i,u) for i,u in enumerate(g))
            linear=w[0]+sum(np.dot(a,u) for a,u in zip(fields,g))
            worst_identity=max(worst_identity,abs(actual-linear))
            loss=1+t.sum()-actual
            ceiling=2+20*(1-cos(pi/4+delta))
            worst_gap=max(worst_gap,loss-ceiling)
            if case==0 and delta==0:
                assert abs(loss-(22-10*sqrt(2)))<2e-12
    assert max(worst_distance,worst_gap,worst_identity)<4e-12
    upper = 11*(22-10*F(239,169))/(3*F(333,106)**2)
    assert F(239,169)**2<2 and upper<3
    return dict(exteriors=25,ball_tests=75,max_action_equivalence_error=worst_identity,
                max_excess_cost=worst_gap,max_excess_angle=worst_distance,
                upper_slope_times_cost=str(upper),lower_count_exponent=str(3-upper))


def chart():
    rng=np.random.default_rng(571112)
    ell=3
    U=ym.qexp(rng.normal(size=(4,ell+1,ell+1,ell+1,ell+1,3))*.015)
    vertices=list(product(range(ell+1),repeat=4))
    def link(axis,x): return U[(axis,*x)]
    def step(x,axis):
        v=list(x);v[axis]+=1
        return tuple(v)
    def angle(q): return atan2(np.linalg.norm(q[1:]),q[0])
    def paths(x):
        v=(0,0,0,0);word=[]
        for i in AXES:
            for _ in range(x[i]):
                word.append(link(i,v));v=step(v,i)
        return qproduct(word)
    transport={x:paths(x) for x in vertices}
    largest_face=max(angle(qproduct((link(i,x),link(j,step(x,i)),ym.qdag(link(i,step(x,j))),ym.qdag(link(j,x)))))
                     for x in vertices for i,j in PLANES if x[i]<ell and x[j]<ell)
    maximum=0.; checked=0
    for x in vertices:
        for i in AXES:
            if x[i]==ell: continue
            h=angle(qproduct((transport[x],link(i,x),ym.qdag(transport[step(x,i)]))))
            assert h <= sum(x[i+1:])*largest_face+2e-13
            maximum=max(maximum,h);checked+=1
    # Flat toron: curvature vanishes while the winding holonomy can be nonidentity.
    u=ym.qexp(np.array([.4/ell,0.,0.]))
    assert angle(qproduct([u]*ell))>.39
    return dict(open_link_checks=checked,max_face_angle=largest_face,max_chart_link_angle=maximum)


def rational_transfer():
    # Actual 1+1 Z2 Wilson theory. Group row configurations by their spatial holonomy.
    # Normalized one-plaquette weight is proportional to 4+3 u_p.
    results=[]
    for width in (4,6):
        for k in (1,2,3):
            full=[]; restricted=[]
            for parity in (1,-1):
                a=l=0
                for z in product((-1,1),repeat=width):
                    p=[z[i]*z[(i+1)%width]*(parity if i==0 else 1) for i in range(width)]
                    weight=1
                    for p_i in p: weight*=4+3*p_i
                    a+=weight
                    if not any(all(p[(i+j)%width]==-1 for j in range(k)) for i in range(width)):
                        l+=weight
                full.append(F(a,2**(width+1)))
                restricted.append(F(l,2**(width+1)))
            def eig(c): return c[0]+c[1],c[0]-c[1]
            av=eig(full); lv=eig(restricted)
            dv=tuple(u-v for u,v in zip(av,lv))
            assert av[0]==4**width and av[1]==3**width
            # For an even time length n>=2 the disseminated bad plaquette has
            # probability-root <= (1+1/width)/8, uniformly in n.
            q=(1+F(1,width))/8
            assert (1+F(1,width))**(2*width)>2
            budget=width*q**k
            assert max(map(abs,dv))/av[0]<=budget
            d0,d1=(full[i]-restricted[i] for i in range(2))
            for j in (1,2,3):
                direct=0
                for path in product((0,1),repeat=2*j):
                    w=1
                    for i,x in enumerate(path):
                        w*=d0 if x==path[(i+1)%(2*j)] else d1
                    direct+=w
                assert direct==sum(x**(2*j) for x in dv)
                assert direct <= sum(x**(2*j) for x in av)*budget**(2*j)
            results.append(dict(width=width,k=k,relative_operator_error=str(max(map(abs,dv))/av[0]),upper=str(budget)))
    # On a 4x6 torus, test every number of specified negative plaquettes exactly.
    V=24
    t=F(3,4); neg=(1-t)/2
    qv=2*neg**V/(1+t**V)
    for k in range(V+1):
        joint=neg**k*(1+(-1)**k*t**(V-k))/(1+t**V)
        assert joint**V<=qv**k
    return dict(strip=results,replicated_path_traces=18,finite_chessboard_sizes=V+1)


def noncommuting():
    rng=np.random.default_rng(571177)
    worst=0.; indefinite=False
    for d in (3,5,8):
        for _ in range(20):
            h=rng.uniform(.1,1.,size=(d,d))
            A=h.T@h+np.eye(d)
            L=A*rng.uniform(.7,1.,size=(d,d))
            D=A-L
            op=lambda x: np.linalg.norm(x,2)
            e=op(D)/op(A)
            assert 0<e<1 and op(L)<=op(A)+1e-12
            B=L.T@L; P=A.T@A
            P/=op(P); B/=op(B)
            assert op(P-B)<=4*e
            m=3
            assert op(np.linalg.matrix_power(P,m)-np.linalg.matrix_power(B,m))<=4*m*e
            worst=max(worst,op(P-B)/(4*e))
            indefinite|=np.linalg.eigvalsh((D+D.T)/2)[0]<0
    assert indefinite
    return dict(comparisons=60,normalized_fraction_of_ceiling=worst,indefinite_symmetric_part=bool(indefinite))


def asymmetric_face_orbits():
    observations = []
    for size in ((4, 6, 4), (6, 4, 8)):
        for axis in range(3):
            anchor = (3, 1, 2)
            incidence = Counter()
            for cell in product(*(range(n) for n in size)):
                face_base = list(cell)
                # Reflection sends the lower face to the upper face in odd translated cells.
                flip = (cell[axis]-anchor[axis]) % 2
                face_base[axis] = (cell[axis]+flip) % size[axis]
                incidence[tuple(face_base)] += 1
            assert set(incidence.values()) == {2}
            assert len(incidence)*2 == int(np.prod(size))
            assert all((face[axis]-anchor[axis]) % 2 == 0 for face in incidence)
            observations.append(dict(size=size, normal_axis=axis, disseminated_faces=len(incidence)))
    return observations


def flags():
    # The transfer has two nontrivial eigenvalues u with u**n = 1/2.
    rows=[]
    for n in (4,6,8,12,16):
        u=2**(-1/n)
        K=np.full((3,3),(1-u)/3)+u*np.eye(3)
        # Divide out D_0 exactly in log units before diagonalization.
        rel=np.exp(n**3*(np.log1p(-2/n)-np.log1p(-1/n)))
        H=np.diag([1.,np.sqrt(rel),np.sqrt(rel)])
        vals=np.maximum(0.,np.linalg.eigvalsh(H@K@H))
        vals/=max(vals)
        form=lambda v: sum(v**n)**2/sum(v**(2*n))
        full=form(np.array([1.,u,u])); clear=form(vals)
        assert abs(full-8/3)<1e-13 and 1-1e-14<=clear<2
        rows.append(dict(n=n,full=full,clear=clear))
    return rows


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Use assertions for all controls.")
    print(json.dumps(dict(geometry=[geometry(n) for n in ((4,6,4,6),(8,8,4,8))],
        asymmetric_faces=asymmetric_face_orbits(),patch=patch_test(),charts=chart(),
        rational=rational_transfer(),matrices=noncommuting(),flags=flags()),indent=2))
