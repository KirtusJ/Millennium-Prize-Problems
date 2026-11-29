"""Check transverse spectra, independent end data, and a periodic-time axial forest."""
from slab_check import np, bands, wave, Cube
from itertools import product,combinations
import math,json


def far_faces(ell,depth):
    box=Cube(ell,2*depth)
    q=np.zeros(len(box.faces)); qs=bands(ell,14*ell); k=1
    spatial=[(p,i) for p in product(range(ell+1),repeat=3) for i in range(3)
             if p[i]<ell and all(0<p[a]<ell for a in range(3) if a!=i)]
    labels={e:k for k,e in enumerate(spatial)}
    faces=[(p,i,j) for p in product(range(ell+1),repeat=3) for i,j in combinations(range(3),2)
           if p[i]<ell and p[j]<ell]
    ds=np.zeros((len(faces),len(spatial)))
    plus=lambda p,i:tuple(z+(a==i) for a,z in enumerate(p))
    test=np.zeros(len(faces))
    for r,(p,i,j) in enumerate(faces):
        for e,sign in [((p,i),1),((plus(p,i),j),1),((plus(p,j),i),-1),((p,j),-1)]:
            if e in labels:ds[r,labels[e]]=sign
        if i==0:test[r]=qs[j-1][p]
    vals,V=np.linalg.eigh(ds.T@ds);pos=vals>1e-9
    expected=[]
    for mode in product(range(ell),repeat=3):
        zeros=mode.count(0)
        if zeros<=1:expected.extend([sum(4*math.sin(math.pi*b/(2*ell))**2 for b in mode)]*(2-zeros))
    np.testing.assert_allclose(vals[pos],sorted(expected),rtol=0,atol=2e-14)
    assert sum(~pos)==(ell-1)**3
    V=V[:,pos];w=2*np.arcsinh(np.sqrt(vals[pos])/2)
    rng=np.random.default_rng(19357)
    lo,hi=rng.normal(size=(2,len(spatial)))
    mean=V@((np.sinh((depth-k)*w)*(V.T@lo)+np.sinh((depth+k)*w)*(V.T@hi))/np.sinh(2*depth*w))
    wall=np.zeros((len(box.edges),1))
    for i,(x,mu) in enumerate(box.edges):
        key=(x[1:],mu-1)
        if x[0] in (0,2*depth) and key in labels:wall[i,0]=(lo if x[0]==0 else hi)[labels[key]]
    for i,(x,mu,nu) in enumerate(box.faces):
        if x[0]==depth+k and mu==1 and nu in (2,3):q[i]=qs[nu-2][x[1:]]
    Q,_=np.linalg.qr(box.D,mode='reduced');c=box.curl(wall)[:,0]
    actual=float(q@(c-Q@(Q.T@c)));formula=float(test@(ds@mean))
    assert abs(actual-formula)<3e-15 and abs(actual)>1e-12
    scalar=np.zeros((ell+1,ell+1,ell+1))
    scalar[1:-1,1:-1,1:-1]=rng.normal(size=(ell-1,)*3)
    gradient=np.zeros_like(wall)
    for i,(x,mu) in enumerate(box.edges):
        if mu and x[0]==0:
            gradient[i,0]=scalar[plus(x[1:],mu-1)]-scalar[x[1:]]
    cg=box.curl(gradient)[:,0]
    pure=float(q@(cg-Q@(Q.T@cg)))
    assert abs(pure)<2e-15
    return dict(ell=ell,depth=depth,min_lambda=float(vals[pos].min()),transverse=len(expected),
                gradients=int(sum(~pos)),arbitrary_wall_mean=actual,mode_solution=formula,
                pure_gradient_far_face=pure)


def tube(ell,P,forest=1):
    n=7*ell; coords=list(product(range(P),*([range(ell+1)]*3)))
    def step(x,a):return tuple((v+1)%P if i==a==0 else v+(i==a) for i,v in enumerate(x))
    def allowed(x,i):return i==0 or x[i]<ell
    edges=[(x,i) for x in coords for i in range(4) if allowed(x,i)]
    free=[]
    for x,i in edges:
        fixed=any(x[j] in (0,ell) for j in (1,2,3) if j!=i)
        if not fixed and not(i==forest and x[forest]+1<ell):free.append((x,i))
    col={e:i for i,e in enumerate(free)}
    faces=[(x,i,j) for x in coords for i,j in combinations(range(4),2) if allowed(x,i) and allowed(x,j)]
    D=np.zeros((len(faces),len(free)));raw=np.zeros(len(faces));q=np.zeros_like(raw);b0=0.
    qs=bands(ell,n);fac=wave(ell,n);k=1
    def S(x,i):return math.prod(a[v] for a,v in zip(fac,x[1:])) if i==1 else 0.
    for r,(x,i,j) in enumerate(faces):
        entries=[((x,i),1),((step(x,i),j),1),((step(x,j),i),-1),((x,j),-1)]
        for (v,mu),sgn in entries:
            if (v,mu) in col:D[r,col[v,mu]]=sgn
            if v[0]==0 and (i!=0 or x[0]!=P-1):raw[r]+=sgn*S(v,mu)
        if x[0]==k and i==1:
            q[r]=qs[j-2][x[1:]]
            b0+=q[r]*sum(sgn*S(v,mu) for (v,mu),sgn in entries)
    Q,R=np.linalg.qr(D,mode='reduced')
    assert np.min(abs(np.diag(R)))>.001
    lam=8*math.sin(math.pi/(2*ell))**2;w=math.acosh(1+lam/2)
    green=lambda t:(math.exp(-w*t)+math.exp(-w*(P-t)))/(2*math.sinh(w)*(-math.expm1(-w*P)))
    expected=b0*(green(k)-green(k+1));paired=-float((Q.T@q)@(Q.T@raw))
    assert expected>0 and abs(paired/expected-1)<2e-12
    return dict(ell=ell,temporal=P,axial_forest=forest,free=len(free),response=paired,mode_response=expected)


if __name__=='__main__':
    print(json.dumps(dict(open_faces=[far_faces(2,3),far_faces(3,3),far_faces(3,5)],
                          periodic=[tube(e,p,f) for e,p in [(2,6),(2,10),(3,6)] for f in (1,2)]),indent=2))
