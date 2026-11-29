"""Bounded SU(2) rest-character pilot using the repository Wilson sampler."""
import json
import os
from pathlib import Path
import sys

os.environ["OPENBLAS_NUM_THREADS"]="1"
os.environ["OMP_NUM_THREADS"]="1"
import numpy as np
root=next(p for p in Path(__file__).resolve().parents if p.name=="yang-mills")
sys.path.insert(0,str(root/"z4/reviews/r11-match"))
import ym

BETA={6:3.276133577,8:3.399810242}


def signed_link(u,i,s):
    return u[i] if s==1 else ym.qdag(ym.sh(u[i],i,-1))


def clover(u,i,j,beta):
    out=np.zeros_like(u[0])
    for s in (-1,1):
        for t in (-1,1):
            a,b=signed_link(u,i,s),signed_link(u,j,t)
            forward=ym.qmul(a,ym.sh(b,i,s))
            backward=ym.qmul(b,ym.sh(a,j,t))
            out+=s*t*ym.qmul(forward,ym.qdag(backward))
    out[...,0]=0
    return out*(np.sqrt(beta)/4)


def dots(a,b):
    return np.sum(a[...,1:]*b[...,1:],axis=-1)


def adj(u,b):
    return ym.qmul(ym.qmul(u,b),ym.qdag(u))


def readings(u,beta):
    b=[clover(u,i,j,beta) for i,j in [(2,3),(3,1),(1,2)]]
    e=[clover(u,0,j,beta) for j in [1,2,3]]
    q=sum(dots(f,g) for f,g in zip(e,b))
    h=[]
    for j in range(3):
        link=u[j+1]
        def diff(g):
            plus=adj(link,ym.sh(g,j+1,1))
            minus=ym.sh(adj(ym.qdag(link),g),j+1,-1)
            return (plus-minus)/2
        i,k=(j+2)%3,(j+1)%3
        h.append(dots(b[i],diff(b[k]))-dots(b[k],diff(b[i])))
    norm=u.shape[2]**1.5
    return np.stack([field.sum(axis=(1,2,3))/norm for field in [*h,q]])


def reflect(u,axis):
    # Site reflection x -> -x in every component and reversal of the normal link.
    result=np.roll(np.flip(u,axis=axis+1),1,axis=axis+1)
    result[axis]=ym.qdag(ym.sh(result[axis],axis,1))
    return result


def validate():
    rng=np.random.default_rng(8121)
    u=ym.hot_start(4,rng)
    base=readings(u,2.6)
    g=ym.hot_start(4,rng)[0]
    gauged=np.stack([ym.qmul(ym.qmul(g,u[i]),ym.qdag(ym.sh(g,i,1))) for i in range(4)])
    error=float(np.max(np.abs(base-readings(gauged,2.6))))
    for axis in range(1,4):
        error=max(error,float(np.max(np.abs(base+readings(reflect(u,axis),2.6)))))
    rt=readings(reflect(u,0),2.6)
    expected=np.roll(np.flip(base,axis=1),1,axis=1)
    expected[-1]*=-1
    error=max(error,float(np.max(np.abs(rt-expected))))
    assert error<1e-11
    return error


def simulate(n,hot):
    seed=291100+11*n+int(hot)
    rng=np.random.default_rng(seed)
    u=ym.hot_start(n,rng) if hot else ym.cold_start(n)
    rows=[]
    for sweep in range(1,65):
        ym.sweep(u,BETA[n],rng,ym.parity_masks(n),0)
        if sweep>32 and sweep%4==0:
            rows.append(dict(sweep=sweep,slice_sums=readings(u,BETA[n]).tolist(),
                             average_plaquette=float(ym.mean_plaq(u))))
    return dict(side=n,beta=BETA[n],seed=seed,start='hot' if hot else 'cold',records=rows)


if __name__=='__main__':
    if len(sys.argv)==1:
        print(json.dumps(dict(max_geometry_error=validate())))
    else:
        n=int(sys.argv[1])
        assert n in BETA and sys.argv[2] in ['cold','hot']
        print(json.dumps(simulate(n,sys.argv[2]=='hot'),separators=(',',':')))
