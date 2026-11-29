"""Finite SU(2) trial, gauge covariance, centre penalty and open-slab comparison."""
from itertools import product
from math import ceil, floor, log, pi
import json
import numpy as np
from subdivision import haar, inv, mul


def trial(links, beta):
    n=links.shape[1]
    size=3*n**3
    eye=np.eye(3)
    operator=6*np.eye(size)
    curvature=[]
    penalty=0.
    def site(x):
        return 3*np.ravel_multi_index(tuple(x), (n,n,n))
    for x in product(range(n),repeat=3):
        i=site(x)
        for axis in range(3):
            y=list(x)
            y[axis]=(y[axis]+1)%n
            j=site(y)
            q=links[(axis,*x)]
            generators=np.column_stack((np.zeros(3),eye))
            rotation=mul(mul(q,generators),inv(q))[:,1:].T
            operator[i:i+3,j:j+3]-=rotation
            operator[j:j+3,i:i+3]-=rotation.T
    for i,j in ((0,1),(0,2),(1,2)):
        p=mul(mul(mul(links[i],np.roll(links[j],-1,axis=i)),
                  inv(np.roll(links[i],-1,axis=j))),inv(links[j]))
        curvature.append(p[...,1:].reshape(-1))
        penalty+=np.sum((1-p[...,0])**2)
    eigen,basis=np.linalg.eigh(operator)
    assert min(eigen)>-1e-12 and max(eigen)<12+1e-12
    mu=n**-6
    y=np.maximum(eigen,0)+mu
    x=y*(y+4)
    h=min(1.,pi*pi/(6*log(n+2)))
    margin=6*log(n+2)
    lo=floor((.5*log(mu*(mu+4))-margin)/h)
    hi=ceil((.5*log((12+mu)*(16+mu))+margin)/h)
    grid=h*np.arange(lo,hi+1)
    weights=(2*h/pi)*np.exp(grid)
    magnetic=(y+4)*np.sum(weights/(x[:,None]+np.exp(2*grid)),axis=1)
    projected=basis.T@np.column_stack(curvature)
    return float(beta*(.5*np.sum(magnetic[:,None]*projected**2)+penalty))


def run():
    rng=np.random.default_rng(291109)
    n=4
    beta=2.3
    links=haar(rng,(3,n,n,n))
    g=haar(rng,(n,n,n))
    rotated=np.stack([mul(mul(g,links[j]),inv(np.roll(g,-1,axis=j))) for j in range(3)])
    value=trial(links,beta)
    gauge_error=abs(trial(rotated,beta)-value)
    assert gauge_error < 2e-9
    ident=np.zeros_like(links)
    ident[...,0]=1.
    center=ident.copy()
    center[0,0,0,0]*=-1
    assert trial(ident,beta)==0 and abs(trial(center,beta)-16*beta)<1e-12
    phase=np.cos(2*pi*np.arange(n)/n)[:,None,None]*np.ones((n,n,n))
    p=2*pi/n
    lam=4*np.sin(p/2)**2
    expected=beta*.5*np.sum(phase**2)*np.sqrt(lam*(lam+4))
    errors=[]
    for eps in (.03,.003,.0003):
        field=ident.copy()
        field[1,...,0]=np.cos(eps*phase)
        field[1,...,1]=np.sin(eps*phase)
        errors.append(abs(trial(field,beta)/(eps*eps*expected)-1))
    assert errors[-1]<.0001
    # Reversible open-slab kernel with a positive, deliberately imperfect trial.
    a=rng.uniform(.1,1,(6,6))
    slab=a@a.T
    psi=rng.uniform(.3,1.3,6)
    d=slab@psi/psi
    kernel=slab/np.sqrt(d[:,None]*d[None,:])
    ratios=np.linalg.eigvalsh(slab)
    r=ratios[-2]/ratios[-1]
    spec=np.linalg.eigvalsh(kernel)
    rho=spec[-2]
    kappa=max(d)/min(d)
    assert abs(spec[-1]-1)<2e-15 and rho/kappa<=r<=rho*kappa
    return dict(gauge_error=gauge_error,center_action=16*beta,plane_relative_errors=errors,
                slab=dict(ratio=r,rho=rho,condition=kappa))


if __name__=='__main__':
    print(json.dumps(run(),indent=2))
