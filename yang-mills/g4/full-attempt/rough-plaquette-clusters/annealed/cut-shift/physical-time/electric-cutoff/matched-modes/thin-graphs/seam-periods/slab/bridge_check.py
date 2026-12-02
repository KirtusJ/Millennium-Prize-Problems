"""Pinned physical SU(2) ring using character quadrature, and exact Ising calibration."""
import os
os.environ["OPENBLAS_NUM_THREADS"]="1"
import json
import sys
from math import acosh, cosh, exp, pi
from pathlib import Path
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from ring import bessel_scores

def chars(theta,k):
    theta=np.asarray(theta)
    n=np.arange(1,k+2)
    return n[None,:]*np.sinc(theta[:,None]*n[None,:]/pi)/np.sinc(theta[:,None]/pi)

def coefficient(t,L,k):
    i=np.arange(k+1)
    if L is None:
        return np.exp(-t*i*(i+2)/8)
    a=bessel_scores([4.*L**2],k)[:,0]
    return (a/a[0])**(L*round(L*t))

def ring(t,L,order,grid):
    k=min(20,order-2)
    q=coefficient(t,L,k)
    angles=pi*np.arange(1,order+1)/(order+1)
    weights=2*np.sin(angles)**2/(order+1)
    ch=chars(angles,k)
    ext=chars(np.linspace(0,pi,grid)[:-1],k)
    ext=np.vstack((ext,(-1.)**np.arange(k+1)*(1+np.arange(k+1))))
    K=(ch*q)@ch.T
    left=(ext*q)@ch.T
    twice=(ext*q*q)@ch.T
    assert left.min()>0 and twice.min()>0
    c=0.
    for a in range(grid):
        for b in range(a,grid):
            A=np.sqrt(weights*left[a]/twice[b])[:,None]*K*np.sqrt(weights*left[b]/twice[a])[None,:]
            sv=np.linalg.svd(A,compute_uv=False)
            assert abs(sv[0]-1)<2e-11
            c=max(c,float(sv[1]))
    i=np.arange(k+1)
    eta2=np.sum(((1+i[1:])*q[1:])**2)
    upper=np.dot(1+i[::2],q[::2])*q[1:].sum()/(1-eta2) if eta2<1 else None
    return dict(t=t,L=L,sampled_endpoint_max=c,character_upper_truncated=upper)

def ising():
    r=.7
    x=np.array([-1.,1.])
    K=1+r*np.outer(x,x)
    for u in range(2):
        for v in range(2):
            p=K[u,:,None]*K*K[None,:,v]
            op=p/np.sqrt(p.sum(axis=1)[:,None]*p.sum(axis=0)[None,:])
            assert abs(np.linalg.svd(op,compute_uv=False)[1]-r/(1+r*r))<2e-15
    return r/(1+r*r)

if __name__=="__main__":
    rows=[ring(t,L,40,9) for L in [2,4,8,None] for t in [1.5,2.,3.,4.,6.]]
    assert max(v['sampled_endpoint_max'] for v in rows if v['L'] is None)<.5
    assert next(v['character_upper_truncated'] for v in rows if v['L'] is None and v['t']==4.)<.323
    alt=ring(2.,None,54,9)
    assert abs(alt['sampled_endpoint_max']-rows[-4]['sampled_endpoint_max'])<1e-12
    print(json.dumps(dict(ising=ising(),ring=rows,endpoint_grid=9,haar_order=40,
        oscillator=[(x,1/(2*cosh(x)),acosh(cosh(x))) for x in [.25,1.,3.]]),indent=2))
