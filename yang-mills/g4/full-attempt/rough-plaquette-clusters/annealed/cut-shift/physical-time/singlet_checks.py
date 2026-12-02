"""Compact-group, positive-transfer midpoint and volume-dilution controls."""
import json
import math
import numpy as np
from singlet import orbit_kernel


def bessel(d,x):
    term=(x/2)**d/math.factorial(d)
    total=term
    for k in range(1,100):
        term*=x*x/(4*k*(k+d))
        total+=term
        if abs(term)<=1e-18*total:break
    return total


def one_cycle():
    # Direct Haar quadrature on the conjugacy classes of SU(2). Characters have norm one.
    count=64
    theta=np.pi*np.arange(1,count+1)/(count+1)
    weights=2*np.sin(theta)**2/(count+1)
    chars=np.sin(np.arange(1,25)[:,None]*theta)/np.sin(theta)
    arg=np.outer(np.sin(theta),np.sin(theta))
    kernel=np.exp(np.outer(np.cos(theta),np.cos(theta)))*np.sinh(arg)/arg
    coef=(chars*weights)@kernel@(chars*weights).T
    expected=np.array([2*bessel(d,1.) for d in range(1,25)])
    assert np.max(abs(coef-np.diag(expected)))<3e-14
    i,j=4,12
    q=np.array([[np.cos(theta[i]),np.sin(theta[i]),0,0]])
    p=np.array([[np.cos(theta[j]),0,np.sin(theta[j]),0]])
    val,tol=orbit_kernel(q,p,16)
    assert abs(val-kernel[i,j])<tol+1e-14
    beta=4.
    links=3
    r=np.array([(bessel(d,beta)/bessel(1,beta))**links for d in range(1,25)])
    out=[]
    for k in (1,2,4,8):
        rk=r**k
        spatial=(chars.T*rk)@chars
        norm=rk@rk
        # thermal pair density relative to product Haar; the reverse slab is the transpose
        joint=np.outer(weights,weights)*spatial**2/norm
        marginal=joint.sum(axis=1)
        direct=np.sum(joint*kernel)-marginal@kernel@marginal
        vac=float(expected[1:]@rk[1:])
        error=norm*direct-2*vac
        bound=4*math.e*rk[1:].sum()**2
        assert -2e-14<=error<=bound+2e-14
        out.append(dict(k=k,vacuum=vac,periodic=float(direct),
                        periodic_over_twice_vacuum=float(direct/(2*vac)),thermal_error=float(error)))
    return dict(single_link_beta=beta,spatial_links=links,transfer_radius=float(r[1]),coefficient_error=float(np.max(abs(coef-np.diag(expected)))),rows=out)


def rotation(rng):
    q=rng.normal(size=4);q/=np.linalg.norm(q)
    s=q[0];v=q[1:]
    C=np.array([[0,-v[2],v[1]],[v[2],0,-v[0]],[-v[1],v[0],0]])
    return (s*s-v@v)*np.eye(3)+2*np.outer(v,v)+2*s*C


def geometry():
    rng=np.random.default_rng(29411)
    q,p=rng.normal(size=(2,7,4));q/=np.linalg.norm(q,axis=1)[:,None];p/=np.linalg.norm(p,axis=1)[:,None]
    k,tol=orbit_kernel(q,p)
    q[:,1:]=q[:,1:]@rotation(rng);p[:,1:]=p[:,1:]@rotation(rng)
    rotated,_=orbit_kernel(q,p)
    assert abs(k-rotated)<2e-14
    axes=np.column_stack((np.zeros(3),np.eye(3)))
    mirror=axes.copy();mirror[0,1:]*=-1
    same,_=orbit_kernel(axes,axes)
    other,_=orbit_kernel(axes,mirror)
    assert same-other>.005
    return dict(gauge_error=abs(k-rotated),degree16_exact_arithmetic_error=tol,
                triple_vs_mirror=same-other)


def dilution():
    return [dict(cycles=b,rate=math.exp(-1/b),
                 vacuum_lag10_amplitude=math.exp(-10/b)*math.sinh(1/b)*math.cosh(1/b)**(b-1))
            for b in [4,16,64,256]]


if __name__=="__main__":
    print(json.dumps(dict(geometry=geometry(),circle=one_cycle(),dilution=dilution()),indent=2))
