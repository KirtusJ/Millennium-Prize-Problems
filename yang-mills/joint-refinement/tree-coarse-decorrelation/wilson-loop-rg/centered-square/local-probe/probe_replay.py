"""Finite-grid free comparison and a separate angular-quadrature cycle replay."""
import json
import math
import os
from fractions import Fraction

os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"
import numpy as np


def chi_gate_fraction():
    p = math.erfc(math.sqrt(1.5)) + math.sqrt(6/math.pi)*math.exp(-1.5)
    covariance = 6*math.sqrt(3/(2*math.pi))*math.exp(-1.5)
    return covariance**2/(6*p*(1-p))


def free_grid(m, period_in_sides):
    n = m*period_in_sides
    mesh = 1/m
    pos = np.fft.fftfreq(n)*n*mesh
    x,y,z = np.ix_(pos,pos,pos)
    r2 = x*x+y*y+z*z
    t = np.sqrt(r2)-4
    cutoff = np.where(t <= 0, 1., 0.)
    inside = (t>0) & (t<1)
    with np.errstate(under="ignore"):
        left = np.exp(-1/t[inside])
        right = np.exp(-1/(1-t[inside]))
    cutoff[inside] = right/(left+right)
    kernel = 0.5*cutoff/(np.pi**2*(0.25+r2)**2)
    coeff = mesh**3*np.fft.fftn(kernel)
    assert np.max(np.abs(coeff.imag)) < 2e-12
    w = coeff.real
    p = 2*np.pi*np.fft.fftfreq(n)
    edge = 4*np.sin(p/2)**2
    end = 4*np.sin(m*p/2)**2
    line = np.full(n, float(m*m))
    line[1:] = end[1:]/edge[1:]
    current = (line[:,None]*end[None,:]+end[:,None]*line[None,:])[:,:,None]
    eta = 2*np.arcsinh(np.sqrt(edge[:,None,None]+edge[None,:,None]+edge[None,None,:])/2)
    eta[0,0,0] = 1  # closed current vanishes there
    density = current/(n**3*2*np.sinh(eta)*(-np.expm1(-n*eta)))
    def lag(j):
        return density*(np.exp(-j*eta)+np.exp(-(n-j)*eta))
    j = m//2
    contact, mixed, mirror = lag(0), lag(j), lag(2*j).sum()
    variance = (contact*w*w).sum()
    cross = (mixed*w).sum()
    captured = cross**2/(variance*mirror)
    best_one_seam = np.divide(mixed**2,contact,out=np.zeros_like(mixed),where=contact>0).sum()/mirror
    fraction = chi_gate_fraction()*captured**2
    assert 0.5 < fraction < 1
    assert 0 < captured <= best_one_seam+1e-12 and best_one_seam < 1
    return dict(fine_links_per_side=m, period_in_sides=period_in_sides, grid=n,
                wick_fraction=round(float(captured**2),10), binary_fraction=round(float(fraction),10),
                one_seam_optimal_wick_fraction=round(float(best_one_seam**2),10))


def angular_cycle(b, s):
    # Nystrom matrix in the angle basis. Integrate separately on each cell so
    # the sign and gate discontinuities never lie inside a quadrature panel.
    nodes, weights = np.polynomial.legendre.leggauss(28)
    def rule(borders):
        theta = np.concatenate([(v-u)*nodes/2+(v+u)/2 for u,v in zip(borders,borders[1:])])
        mass = np.concatenate([(v-u)*weights/2 for u,v in zip(borders,borders[1:])])
        mass *= (2/np.pi)*np.sin(theta)**2
        return theta, mass
    def chars(theta):
        return np.sin(np.arange(1,19)[:,None]*theta[None,:])/np.sin(theta)
    theta, mass = rule([0, np.pi/2, np.pi])
    z = mass*np.exp(b*np.cos(theta))
    d = ((chars(theta)@z)/(np.arange(1,19)*z.sum()))**4
    def state(borders):
        theta, mass = rule(borders)
        q = np.cos(theta)
        basis = chars(theta)*np.sqrt(mass*np.exp(s*q))[None,:]
        matrix = (basis.T*d)@basis
        eigenvalues, vectors = np.linalg.eigh(matrix)
        return q, vectors[:,-1], matrix/eigenvalues[-1]
    q, vac, _ = state([0,np.pi/2,np.pi])
    cut = np.sqrt((vac*vac)@(q*q))
    angle = np.arccos(cut)
    q, vac, transition = state([0,angle,np.pi/2,np.pi-angle,np.pi])
    fluctuation = (q-(vac*vac)@q)*vac
    tilt = np.exp(-(1-q*q)/(2*(1-(vac*vac)@(q*q))))
    tilt /= (vac*vac)@tilt
    bins = np.repeat(np.arange(4),len(nodes))
    rows = []
    for _ in (1,2):
        fluctuation = transition@fluctuation
        mirror = fluctuation@fluctuation
        projected = 0.
        for k in range(4):
            marked = (bins==k)*vac
            projected += (marked@fluctuation)**2/(marked@marked)
        rows.append(dict(four_cell_fraction=float(projected/mirror),
                         normalized_tilt_shift=float((tilt*vac)@fluctuation)))
    return rows


def check_electric_signs():
    total = 0
    for m in (1,2,3,4,5,6):
        n = 4*m
        def edge(x,y):
            return -1 if (x%n)%m==0 and ((y%n)//m)%2 else 1
        for x in range(n):
            for y in range(n):
                sign = math.prod(edge(x+i,y)*edge(x+i,y+m) for i in range(m))
                assert sign==-1
                total += 1
    return total


def run(certificate):
    comparisons = []
    for row in certificate:
        values = angular_cycle(float(Fraction(row["electric"])), float(Fraction(row["magnetic"])))
        for result, entry in zip(values,row["rows"]):
            for label, value in result.items():
                lo,hi = (float(Fraction(v)) for v in entry[label])
                assert lo-2e-10 <= value <= hi+2e-10
        comparisons.append(values)
    return dict(chi_gate_fraction=chi_gate_fraction(), angular_cycle=comparisons,
                center_flipped_squares=check_electric_signs(),
                grids=[free_grid(m,t) for m,t in ((2,12),(4,12),(6,12),(2,16),(4,16))])


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    from cycle_certificate import certify
    coarse, fine = Fraction("3.196581051"), Fraction("3.493705679")
    certificate = [certify(coarse,Fraction(0)),certify(coarse),certify(fine)]
    print(json.dumps(run(certificate),indent=2))
