"""Exact state enumeration and bounded Poisson uniformization of a periodic Z2 gauge heat bath."""
import json
import math
import numpy as np


def run(nx,nt):
    nv=nx*nt
    def site(x,t):
        return t*nx+x
    links=[(site(x,t),site((x+1)%nx,t) if i==0 else site(x,(t+1)%nt))
           for t in range(nt) for x in range(nx) for i in range(2)]
    def edge(x,t,i):
        return 2*site(x%nx,t%nt)+i
    # A spatial tree on each row, joined by a temporal tree on its left column.
    tree={edge(x,t,0) for t in range(nt) for x in range(nx-1)}
    tree.update(edge(0,t,1) for t in range(nt-1))
    chords=[e for e in range(len(links)) if e not in tree]
    assert len(chords)==nv+1
    def path_to_root(x,t):
        return {edge(j,t,0) for j in range(x)}|{edge(0,j,1) for j in range(t)}
    paths=[path_to_root(x,t) for t in range(nt) for x in range(nx)]
    masks=[0]*len(links)
    for j,e in enumerate(chords):
        src,dst=links[e]
        for f in paths[src]^paths[dst]^{e}:
            masks[f]|=1<<j
    states=np.arange(1<<len(chords),dtype=np.int64)
    def trace(edges):
        character=sum(1<<j for j,e in enumerate(chords) if e in edges)
        return 1-2*np.array([(int(i)&character).bit_count()%2 for i in states])
    faces=[trace([edge(x,t,0),edge(x+1,t,1),edge(x,t+1,0),edge(x,t,1)])
           for t in range(nt) for x in range(nx)]
    a=1/nx
    beta=math.atanh(math.exp(-a*a))
    action=beta*np.sum(faces,axis=0)
    weight=np.exp(action-action.max())
    weight/=weight.sum()
    hol=[trace([edge(x,t,0) for x in range(nx)]) for t in range(nt)]
    r=math.tanh(beta)**nx
    physical=[float(np.dot(weight,hol[0]*z)) for z in hol]
    expected=[(r**j+r**(nt-j))/(1+r**nt) for j in range(nt)]
    assert max(abs(x-y) for x,y in zip(physical,expected))<1e-12
    assert abs(np.dot(weight,hol[0]))<1e-12
    perm=[states^mask for mask in masks]
    rates=[1/(1+np.exp(action-action[p])) for p in perm]
    balance=max(float(np.max(abs(weight*k-weight[p]*k[p]))) for p,k in zip(perm,rates))
    assert balance<1e-14
    hold=1-np.sum(rates,axis=0)/len(links)
    assert hold.min()>=0
    t=(1/8)/a**2
    mu=t*len(links)
    term=math.exp(-mu)
    total=term
    f=hol[0].astype(float)
    corr=term
    j=0
    while True:
        j+=1
        f=hold*f+sum(k*f[p] for k,p in zip(rates,perm))/len(links)
        term*=mu/j
        corr+=term*np.dot(weight,hol[0]*f)
        total+=term
        if j+1>mu and term*mu/(j+1)/(1-mu/(j+2))<1e-13:
            break
        assert j<150
    # Centered invariant functions on the spatial circle span the one holonomy sign.
    return dict(nx=nx,nt=nt,beta=beta,gauge_orbits=len(states),sampler_time=t,
                uniformization_terms=j+1,poisson_tail_upper=term*mu/(j+1)/(1-mu/(j+2)),
                sampler_correlation=float(corr),physical_correlations=physical,
                physical_vacuum_gap=-math.log(r)/a,balance_error=balance)


if __name__=='__main__':
    print(json.dumps([run(2,4),run(3,4)]))
