"""Geometry, finite positive transfers, SU(2) flow, and dyadic-scale controls."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import json
import sys
import numpy as np

import matched
from matched import original, ym


def graph_geometry(n, r):
    assert n % r == 0 and n // r >= 2
    selected = {}
    graph = {}
    for xyz in product(range(0,n,r), repeat=3):
        for axis in range(3):
            name = (xyz,axis)
            for j in range(r):
                z = list(xyz)
                z[axis] += j
                link = (tuple(z),axis)
                assert link not in graph
                graph[link] = name
                if 1 <= j < r-1:
                    selected[link] = name
    hits = cross_word_faces = 0
    for xyz in product(range(n), repeat=3):
        for axis in range(3):
            for other in range(axis+1,3):
                x, y = list(xyz), list(xyz)
                x[axis] = (x[axis]+1)%n
                y[other] = (y[other]+1)%n
                plaquette = ((xyz,axis),(tuple(x),other),(tuple(y),axis),(xyz,other))
                hits = max(hits,sum(link in selected for link in plaquette))
                names=[graph[link] for link in plaquette if link in graph]
                assert len(names)==len(set(names))  # At most one link from each untrimmed word.
                cross_word_faces += len(names)>1
    # Each temporal plaquette contains only one spatial link in the entrance slice.
    edges = 3*(n//r)**3
    assert hits==1 and len(selected)==edges*(r-2) and cross_word_faces>0
    assert ((0,0,1),0) not in graph
    return dict(n=n,r=r,edges=edges,integrated_links=len(selected),max_per_spatial_plaquette=hits,
                untrimmed_faces_meeting_distinct_words=cross_word_faces)


def density_check():
    # The same hidden sign shifts each binary marginal in opposite directions.
    # Conditional on the sign the seven edge observations are independent.
    eta = Q(1,8)
    obs = list(product((-1,1),repeat=7))
    def law(x,sign):
        weight=Q(1)
        for b in x:
            weight *= (1+sign*eta*b)/2
        return weight
    p=[law(x,1) for x in obs]
    q=[law(x,-1) for x in obs]
    m=[(a+2*b)/3 for a,b in zip(p,q)]
    def chi(a,b):
        return sum((u-v)**2/v for u,v in zip(a,b))
    # Product identity, including the non-Haar marginal.
    exact_edge_chi = 4*eta**2/(1-eta**2)
    bound=(1+4*eta**2/(1-eta))**7-1
    assert chi(p,q)==(1+exact_edge_chi)**7-1<=bound
    assert chi(p,m)<=Q(2,3)*chi(p,q) and chi(q,m)<=Q(1,3)*chi(q,p)
    return dict(product_chi=str(chi(p,q)),mixed_marginal_chi=str(chi(p,m)),bound=str(bound))


def site_flow():
    n, m = 8, 2
    theta=m*m/16
    p = 2*np.pi*np.arange(n)/n
    kernel = np.fft.ifft(np.exp(-4*theta*np.sin(p/2)**2)).real
    alpha=sum(kernel[-j] for j in range(m))*(kernel[0]-kernel[m])*kernel[1]
    initial=np.zeros((4,1,n,n,n,4))
    initial[...,0]=1
    strength=2e-4
    initial[1,0,0,0,1,:]=[np.cos(strength),0,0,np.sin(strength)]
    values=[]
    for step in (1/16,1/32,1/64,1/128):
        U=ym.flow(initial,[theta],step)[2]
        lines=matched.lines_of(U,m)
        bottom,left=lines[1],lines[2]
        loop=ym.qmul(ym.qmul(bottom,ym.sh(left,1,m)),ym.qdag(ym.qmul(left,ym.sh(bottom,2,m))))
        angle=np.arctan2(loop[0,0,0,0,3],loop[0,0,0,0,0])
        values.append(float(angle/strength))
    errors=[abs(v-alpha) for v in values]
    assert alpha>0 and all(b<a for a,b in zip(errors,errors[1:])) and errors[-1]<2e-6

    # A local gauge transformation of a hot field preserves the blocked flowed trace.
    rng=np.random.default_rng(52012)
    hot=ym.hot_start(4,rng)
    g=rng.normal(size=hot.shape[1:])
    g/=np.linalg.norm(g,axis=-1,keepdims=True)
    rotate=np.stack([ym.qmul(ym.qmul(g,u),ym.qdag(ym.sh(g,mu,1))) for mu,u in enumerate(hot)])
    first=matched.blocked_flow(hot,2,2)
    second=matched.blocked_flow(rotate,2,2)
    gauge=max(float(np.max(np.abs(first[k]-second[k]))) for k in first)
    assert gauge<2e-12
    return dict(alpha=float(alpha),RK_step_values=values,blocked_flow_gauge_error=gauge)


def sequential_density():
    # Later bits use the previous bit. Conditional graph words are genuinely dependent.
    eta=Q(1,5)
    outcomes=list(product((-1,1),repeat=6))
    def weights(sign):
        values=[]
        for word in outcomes:
            prob=Q(1)
            last=1
            for bit in word:
                amplitude=eta if last==1 else -eta/2
                prob *= (1+sign*amplitude*bit)/2
                last=bit
            values.append(prob)
        return values
    pos,neg=weights(1),weights(-1)
    assert sum(pos)==sum(neg)==1
    marginal=[(3*a+b)/4 for a,b in zip(pos,neg)]
    def chi(a,b):
        return sum((u-v)**2/v for u,v in zip(a,b))
    budget=(1+4*eta**2/(1-eta))**6-1
    assert 0<max(chi(pos,neg),chi(neg,pos))<budget
    assert chi(pos,marginal)<=chi(pos,neg)/4 and chi(neg,marginal)<=3*chi(neg,pos)/4
    # The second conditional mean changes with the first bit at fixed exterior.
    rows={v: [(x,w) for x,w in zip(outcomes,pos) if x[0]==v] for v in (-1,1)}
    means=[sum(x[1]*w for x,w in rows[v])/sum(w for x,w in rows[v]) for v in (-1,1)]
    assert means==[-eta/2,eta]
    return dict(words=len(outcomes),conditional_second_means=[str(v) for v in means],
                forward_chi=str(chi(pos,neg)),reverse_chi=str(chi(neg,pos)),ceiling=str(budget))


def cancellation():
    # Conditional masses in A are 3/8 and 5/8, so the mean is 1/4.
    pi=np.array([Q(3,16),Q(1,2),Q(5,16)],dtype=object)
    Qop=np.diag([-1,0,1]).astype(object)
    m,y,z=Q(1,4),Q(1,2),Q(1,128)
    loss=lambda x:x*(1-x)
    u=m+2*(1-m*m)*loss(z)/(m*loss(y))
    assert 0<u<1
    Fop=np.diag([-1,u,1]).astype(object)
    I=np.eye(3,dtype=int).astype(object)
    P=np.stack([pi]*3)
    E=np.array([[Q(3,8),0,Q(5,8)],[0,1,0],[Q(3,8),0,Q(5,8)]],dtype=object)
    G,L=E-P,I-E
    for X in (P,G,L): assert np.array_equal(X@X,X)
    assert not np.any(G@L) and not np.any(P@G)
    def transfer(t):
        return P+y**t*G+z**t*L
    def thermal(A,B,j,T):
        return np.trace(A@transfer(j)@B@transfer(T-j))/np.trace(transfer(T))
    def vacuum(A,B):
        return np.trace(A@(transfer(1)-transfer(2))@B@P)
    assert np.all(transfer(1)>0) and np.array_equal(transfer(2),transfer(1)@transfer(1))
    assert vacuum(Fop,Qop)==0 and vacuum(Qop,Qop)>0 and vacuum(Fop,Fop)>0
    group=np.trace(Fop@G@Qop@P)
    within=np.trace(Fop@L@Qop@P)
    assert group==m*(m-u)/4 and within==(1-m*m)/2
    ratios=[]
    for T in (8,16,32):
        mix=thermal(Fop,Qop,1,T)-thermal(Fop,Qop,2,T)
        ratios.append(mix)
    assert abs(ratios[2])<abs(ratios[1])<abs(ratios[0])
    Z=lambda t:np.trace(transfer(t))
    ratio=Z(2)**2/Z(4)
    assert 1<ratio<2 and np.trace(Qop@P)==Q(1,8)
    return dict(flow_parameter=str(u),bare_one_point="1/8",kappa=1,
                group_mixed=str(group),within_mixed=str(within),
                vacuum_drop=str(vacuum(Fop,Qop)),thin_self=str(vacuum(Qop,Qop)),
                flow_self=str(vacuum(Fop,Fop)),ratio_at_2R=str(ratio),
                thermal_drops=[str(x) for x in ratios])


def dyadic():
    largest=Q(0)
    for d in range(1,130):
        for length in (1,2,3,5,8):
            menu=[2**j for j in range(length)]
            costs=[Q(r,d) if r<=d else Q(0) for r in menu]
            assert sum(costs)<=2 and min(costs)<=Q(2,length)
            largest=max(largest,sum(costs))
    # Strictly local independent spins, unit time eigenvalue ratio 1/2.
    # The number of spatial spins changes while the per-spin gap stays fixed.
    x=Q(1,2)**4
    ratio=(1+x)**2/(1+x*x)
    assert ratio**5<2<ratio**6
    return dict(moving_range_cases=129*5,largest_dyadic_sum=str(largest),
                local_spin_ratio_at_four=str(ratio),first_product_size_over_two=6)


def flux_torus():
    # Integer weights 3 + sign encode a reduced plaquette weight 1 + sign/3.
    sites = list(product(range(2), repeat=2))
    edges = {(site, axis): i for i, (site, axis) in enumerate(product(sites, range(2)))}
    faces = [[edges[(x, y), 0], edges[((x+1)%2, y), 1],
              edges[(x, (y+1)%2), 0], edges[(x, y), 1]] for x, y in sites]
    total = 0
    for config in product((-1, 1), repeat=len(edges)):
        weight = 1
        for face in faces:
            u, v, w, z = (config[i] for i in face)
            weight *= 3 + u*v*w*z
        total += weight
    reduced = Q(total, 2**len(edges)*3**len(faces))
    assert reduced == 1 + Q(1, 3)**4
    x = Q(1, 8)
    ratio = (1+x)**2/(1+x*x)
    assert ratio == Q(81, 65) and (1+x)**4 == Q(6561, 4096) < 2
    return dict(configurations=2**len(edges), reduced_trace=str(reduced),
                ratio_at_threshold=str(ratio), two_sided_envelope=str((1+x)**4))


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    print(json.dumps(dict(graph=[graph_geometry(n,r) for n,r in ((8,4),(12,4),(15,5),(18,6))],
                          density=density_check(),flow=site_flow(),transfer=cancellation(),
                          dyadic=dyadic(),flux_torus=flux_torus(),sequential=sequential_density()),indent=2))
