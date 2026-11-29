"""Spatial Wilson square: vacuum fluctuation, source derivative, and complete response."""
import json
import numpy as np


def check(size):
    theta=np.pi*np.arange(1,size+1)/(size+1)
    haar=2*np.sin(theta)**2/(size+1)
    dim=np.arange(1,size+1)
    chars=np.sin(theta[:,None]*dim)/np.sin(theta[:,None])
    basis=np.sqrt(haar[:,None])*chars
    beta=3.
    eig=(haar*np.exp(beta*np.cos(theta)))@chars/dim
    kinetic=(basis*(eig/eig[0])**4)@basis.T
    x=1-np.cos(theta)
    def spectrum(s):
        w=np.exp(-s*x/2)
        return np.linalg.eigh(w[:,None]*kinetic*w)
    def mean(s):
        _,vectors=spectrum(s)
        return x@vectors[:,-1]**2
    s=beta
    vals,vectors=spectrum(s)
    ground=vectors[:,-1]
    ratios=vals[:-1]/vals[-1]
    multiplier=(1+ratios)/(1-ratios)
    def responses(f):
        weights=(vectors[:,:-1].T@(f*ground))**2
        return float(sum(weights)),float(multiplier@weights)
    var,derivative=responses(x)
    h=.0002
    fd=(mean(s-h)-mean(s+h))/(2*h)
    assert 0 < var < derivative and abs(fd-derivative)<3e-9
    maximum=(1+ratios[-1])/(1-ratios[-1])
    v,c=responses(vectors[:,-2]/ground)
    assert abs(c/v-maximum)<2e-12
    # Integrate slice variances and compare with the exact drop of the mean.
    nodes,weights=np.polynomial.legendre.leggauss(12)
    rhs=mean(s)-mean(s+1)
    total=0.
    for z,w in zip(nodes,weights):
        _,vectors=spectrum(s+(1+z)/2)
        law=vectors[:,-1]**2
        total+=w*(law@x**2-(law@x)**2)/2
    assert 0<total<rhs
    return dict(size=size,variance=var,response=derivative,finite_difference=fd,
                supreme_ratio=maximum,integrated_variance=total,mean_drop=rhs)


if __name__=='__main__':
    rows=[check(n) for n in (32,48,64)]
    assert abs(rows[-1]['response']-rows[-2]['response'])<1e-12
    print(json.dumps(rows,indent=2))
