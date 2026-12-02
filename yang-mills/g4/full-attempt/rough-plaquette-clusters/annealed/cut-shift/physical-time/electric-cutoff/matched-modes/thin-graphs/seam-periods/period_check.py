"""Finite transfer, conditional-score and physical-time controls. No stochastic sampling."""
import os
os.environ["OPENBLAS_NUM_THREADS"] = "1"
import json
from fractions import Fraction as Q
from itertools import product
from math import exp, log, sinh, tanh
import numpy as np
from ring import bessel_scores

def swapped():
    affinity = harmonic = Q(0)
    for x,y,v,w in product(range(2), repeat=4):
        a = (1+int(x==y))*(1+int(v==w))
        b = (1+int(x==w))*(1+int(v==y))
        p = Q(a*a,100)
        affinity += p * Q(2*a*b,a*a+b*b)
        harmonic += p * Q(2*b*b,a*a+b*b)
    assert affinity == Q(41,50) and harmonic == Q(25,34)
    return dict(purity=str(affinity), harmonic=str(harmonic))

def slice_test(h, n=18):
    """Two circle-valued links, three positive transfer eigenvalues, nonconstant vacuum."""
    x,y = np.meshgrid(2*np.pi*np.arange(n)/n,2*np.pi*np.arange(n)/n,indexing="ij")
    x,y = x.ravel(),y.ravel()
    nu = 1+.4*np.cos(x)*np.cos(y)
    gnu = np.array([-.4*np.sin(x)*np.cos(y),-.4*np.cos(x)*np.sin(y)])/nu
    vals = np.array([np.ones_like(x),2**.5*np.sin(x+y),2**.5*np.sin(x)])
    grad = np.array([[0*x,2**.5*np.cos(x+y),2**.5*np.cos(x)],
                     [0*x,2**.5*np.cos(x+y),0*x]])
    assert np.max(abs((vals*nu) @ vals.T /n**2-np.eye(3)))<2e-14
    lam = np.array([1.,.27,.11])**h
    core = (vals.T*lam) @ vals
    p = nu[:,None]*nu[None,:]*core**2/np.dot(lam,lam)
    q = p.mean(axis=1)
    assert np.min(core)>0 and abs(p.mean()-1)<2e-14
    info = (p*np.log(p/(q[:,None]*q[None,:]))).mean()
    raw = np.array([(grad[d].T*lam) @ vals / core for d in range(2)])
    # With the vacuum trial, full endpoint score minus log vacuum for each half.
    vacuum_res = np.sum(np.mean(p*raw**2,axis=(1,2)))
    exact = sum(lam[j]**2*(nu*np.sum(grad[:,j]**2,axis=0)).mean()
                for j in range(3))/np.dot(lam,lam)
    assert abs(vacuum_res-exact)<1e-13
    score = gnu[:,:,None]+2*raw
    dp = p*score
    def increment(joint, joint_derivative):
        marginal = joint.mean(axis=-1,keepdims=True)
        dlog = joint_derivative/joint-joint_derivative.mean(axis=-1,keepdims=True)/marginal
        return float((joint*dlog**2).mean())
    first = p.reshape(n,n,-1).mean(axis=1)
    dfirst = dp[0].reshape(n,n,-1).mean(axis=1)
    reveal = increment(first,dfirst)+increment(p,dp[1])
    # Entropy chain rule from the independently marginalized density.
    def mutual(joint):
        independent = joint.mean(axis=0,keepdims=True)*joint.mean(axis=1,keepdims=True)
        return (joint*np.log(joint/independent)).mean()
    conditional = np.mean(p*np.log((p/q[:,None]) /
                                   np.repeat(first/first.mean(axis=1,keepdims=True),n,axis=0)))
    assert abs(mutual(first)+conditional-info)<2e-14
    assert log(float(np.dot(lam,lam)))-2e-14<=info
    return dict(h=h,I=float(info),I_over_first_weight=float(info/lam[1]**2),
                reveal=float(reveal), reveal_over_first_weight=float(reveal/lam[1]**2),
                vacuum_trial=float(vacuum_res))

def ring_force():
    rows=[]
    for L in [2,4,6,8]:
        beta = 4*L**2
        coef = bessel_scores([float(beta)],22)[:,0]
        r = (coef/coef[0])**L
        c = np.arange(len(r))*(np.arange(len(r))+2)
        for t in [2.,4.,8.]:
            h=round(t*L)
            w=r**(2*h)
            u=float(np.dot(c,w)/(3*w.sum()))
            gap=-L*log(r[1])
            bound=log((1-u)/u)/(2*t)
            assert 0<u<.5 and 0<bound<=gap+1e-13
            rows.append([L,t,u,bound,gap])
    return rows

def oscillator():
    x=.75
    r=exp(-x)
    gamma_half=(1+r)/(1-r)
    gamma_full=(1+r*r)/(1-r*r)
    assert abs(gamma_full-1/tanh(x))<1e-14 and gamma_half>gamma_full
    return dict(half_time=x, gamma_half=gamma_half, gamma_full=gamma_full,
                information=log(gamma_full), C_times_J=1/(4*sinh(x)**2))

if __name__ == "__main__":
    control=[slice_test(h) for h in [1,2,4,6]]
    assert abs(control[-1]["I_over_first_weight"]-2)<2e-4
    print(json.dumps(dict(swapped=swapped(), reveal=control, ring_force=ring_force(),
                          oscillator=oscillator()),indent=2,allow_nan=False))
