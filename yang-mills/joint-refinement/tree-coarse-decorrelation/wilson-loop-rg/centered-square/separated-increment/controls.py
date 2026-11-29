"""Exact periodic transfer, Maxwell sums and spatial-flow implementation controls."""
from fractions import Fraction as Fr
from itertools import product
from math import cosh, exp, pi, sqrt
from pathlib import Path
import json
import sys
import numpy as np

import wilson_pilot as pilot
from wilson_pilot import ym
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from photon import currents


def finite_ring():
    T = np.array([[3,1],[1,2]], dtype=object)
    Q = np.diag([-1,1]).astype(object)
    period, R = 20, 2
    powers = [np.linalg.matrix_power(T, k) for k in range(period+1)]
    Z = int(np.trace(powers[period]))

    def pair(lag):
        return Fr(int(np.trace(Q @ powers[lag] @ Q @ powers[period-lag])), Z)

    def mean_at(d, a, b):
        return Fr(int((powers[d] @ Q @ powers[period//2-d])[a,b]), int(powers[period//2][a,b]))

    drop = pair(R)-pair(2*R)
    rows = []
    for d,h in ((1,2),(2,2),(2,4)):
        j = pair(2*d)-2*pair(2*d+h)+pair(2*d+2*h)
        proj = wrong = mixed = Fr(0)
        for a,b in product(range(2),repeat=2):
            weight = Fr(int(powers[period//2][a,b])**2,Z)
            dm = mean_at(d,a,b)-mean_at(d+h,a,b)
            proj += weight * dm**2
            mixed += weight * (2*a-1) * dm
        wrong = 2*(pair(0)-pair(h))
        v = 1 - Fr(int(np.trace(Q @ powers[period])),Z)**2
        assert j == proj and 0 < j <= (h//R)*drop
        assert mixed**2 <= v*j and wrong > (h//R)*drop
        rows.append(dict(d=d,h=h,J=str(j),square_before_conditioning=str(wrong),
                         mixed=str(mixed),drop=str(drop)))
    return rows


def photons(n, nt, m):
    w1,j = currents(n,m)
    w = np.asarray(w1)
    spatial = w[:,None,None]+w[None,:,None]+w[None,None,:]
    nonzero = spatial>0
    omega2 = spatial[nonzero]
    eta = 2*np.arcsinh(np.sqrt(omega2)/2)
    current = np.broadcast_to(np.asarray(j)[:,:,None], spatial.shape)[nonzero]
    s = m*m/16

    def cov(lag, smoothing):
        time = (np.exp(-lag*eta)+np.exp(-(nt-lag)*eta)) / (2*np.sinh(eta)*(-np.expm1(-nt*eta)))
        return float(np.sum(current*np.exp(-smoothing*omega2)*time)/n**3)

    a,b = cov(m,0),cov(2*m,0)
    va = cov(0,2*s)
    da,db = cov(m,s),cov(2*m,s)
    assert da > db > 0 and va > 0
    assert abs(cov(m,s)-cov(nt-m,s)) < 1e-13
    # The spatial current is identical at the two lags. Check its factored
    # near-minus-far kernel separately at every nonzero spatial momentum.
    time_loss = np.exp(-m*eta)*(-np.expm1(-m*eta))*(-np.expm1(-(nt-3*m)*eta))
    weighted = current*np.exp(-s*omega2)*time_loss/(2*np.sinh(eta)*(-np.expm1(-nt*eta)))
    assert np.all(weighted>=0) and abs(np.sum(weighted)/n**3-(da-db)) < 2e-13
    gaussian_floor = 1.5 * (da*da-db*db)**2/va**2
    gaussian_drop = 1.5 * (a*a-b*b)
    # Numerically stable cosh(x)-cosh(y) and cosh(x)-1.
    def cosh_difference(x,y):
        return 2*np.sinh((x+y)/2)*np.sinh((x-y)/2)
    coupling=0.9
    g2=coupling**2
    abelian_floor=float(cosh_difference(g2*da,g2*db)**2 / cosh_difference(g2*va,0))
    abelian_drop=float(cosh_difference(g2*a,g2*b))
    assert 0 < gaussian_floor <= gaussian_drop and 0 < abelian_floor <= abelian_drop
    if n==8:
        pp=2*pi*np.arange(nt)/nt
        direct=np.sum(np.cos(pp*m)/(omega2[:,None]+4*np.sin(pp/2)**2),axis=1)/nt
        assert abs(np.sum(current*np.exp(-s*omega2)*direct)/n**3-da) < 2e-13
    return dict(n=n,nt=nt,m=m,quadratic_drop=gaussian_drop,quadratic_floor=gaussian_floor,
                quadratic_fraction=gaussian_floor/gaussian_drop,cosine_drop=abelian_drop,
                cosine_floor=abelian_floor,flowed_variance_one_color=va)


def flow_checks():
    rng = np.random.default_rng(49036)
    U=ym.hot_start(4,rng)
    m=2
    s=m*m/16
    F=ym.flow(U,[s],1/32)[2]
    finer=ym.flow(U,[s],1/64)[2]
    g=rng.normal(size=U.shape[1:])
    g /= np.linalg.norm(g,axis=-1,keepdims=True)
    rotated=U.copy()
    for mu in range(4):
        rotated[mu]=ym.qmul(ym.qmul(g, U[mu]), ym.qdag(ym.sh(g,mu,1)))
    rotated=ym.flow(rotated,[s],1/32)[2]
    changed=U.copy()
    changed[:,1:3]=ym.cold_start(4)[:,1:3]
    changed=ym.flow(changed,[s],1/32)[2]
    assert np.array_equal(pilot.square(F,m)[0],pilot.square(changed,m)[0])
    gauge_error=float(np.max(np.abs(pilot.square(rotated,m)-pilot.square(F,m))))
    assert gauge_error < 1e-11
    return dict(gauge_sup_error=gauge_error,other_slices_influence=0,
                halved_step_sup_change=float(np.max(np.abs(pilot.square(F,m)-pilot.square(finer,m)))))


def multihit_checks():
    # Haar radial density on SU(2) is proportional to sin(theta)^2.
    beta = pilot.COUPLINGS[10]
    angles = np.linspace(0, pi, 4097)
    x = np.cos(angles)
    errors = []
    for k in (0, 3, 6*beta):
        measure = np.exp(k*(x-1))*np.sin(angles)**2
        expected = np.trapezoid(x*measure,angles)/np.trapezoid(measure,angles)
        staple = np.array([k/beta,0.,0.,0.])
        errors.append(abs(float(pilot.mean_link(staple,beta)[0]-expected)))
    cold = ym.cold_start(4)
    radius = float(pilot.mean_link(np.array([6.,0.,0.,0.]),beta)[0])
    assert np.max(np.abs(pilot.multihit_square(cold,beta,2)-radius**2)) < 2e-14
    rng = np.random.default_rng(49037)
    U = ym.hot_start(4,rng)
    g = rng.normal(size=U.shape[1:])
    g /= np.linalg.norm(g,axis=-1,keepdims=True)
    rotated = np.stack([ym.qmul(ym.qmul(g,u),ym.qdag(ym.sh(g,mu,1))) for mu,u in enumerate(U)])
    errors.append(float(np.max(np.abs(pilot.multihit_square(U,beta,2)-pilot.multihit_square(rotated,beta,2)))))
    assert max(errors) < 2e-12
    return dict(radial_and_gauge_errors=errors,cold_square=radius**2)


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    rows=[photons(n,t,m) for n,t,m in ((5,10,1),(10,20,2),(8,8,1),(16,16,2),(32,32,4),
                                        (64,64,8),(32,32,2),(64,64,4))]
    print(json.dumps(dict(periodic=finite_ring(),maxwell=rows,flow=flow_checks(),
                          multihit=multihit_checks()),indent=2))
