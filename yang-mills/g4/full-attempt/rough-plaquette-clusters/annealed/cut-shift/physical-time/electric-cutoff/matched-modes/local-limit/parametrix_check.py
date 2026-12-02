"""Four-dimensional lattice Hodge, smoothing and mirror checks; no Markov-chain sampling."""
from itertools import combinations
import json
import numpy as np


def exterior(w, degree):
    axes = list(range(len(w)))
    domain = list(combinations(axes, degree))
    target = list(combinations(axes, degree+1))
    d = np.zeros((len(target), len(domain)), complex)
    for row, face in enumerate(target):
        for j, axis in enumerate(face):
            remaining = face[:j]+face[j+1:]
            d[row, domain.index(remaining)] = (-1)**j*w[axis]
    return d


def hodge():
    rng = np.random.default_rng(1701)
    error = 0.
    for p in rng.uniform(-np.pi,np.pi,(48,4)):
        w = np.expm1(1j*p)
        d, d2 = exterior(w,1), exterior(w,2)
        lam = np.vdot(w,w).real
        exact = d @ d.conj().T
        coexact = d2.conj().T @ d2
        proj = exact/lam
        assert np.linalg.matrix_rank(d,1e-12) == 3
        error = max(error,np.linalg.norm(exact+coexact-lam*np.eye(6)),
                    np.linalg.norm(proj@proj-proj),np.linalg.norm(d2@d))
        for m in (1, 3, 11):
            lazy = 1-lam/16
            g = sum(lazy**j for j in range(m))/16
            error = max(error,np.linalg.norm(g*exact-proj*(1-lazy**m)))
    assert error < 2e-13
    return float(error)


def mirror(n=32):
    p = 2*np.pi*np.fft.fftfreq(n)
    v = 4*np.sin(p/2)**2
    lam = v[:,None,None,None]+v[None,:,None,None]+v[None,None,:,None]+v
    num = v[:,None,None,None]+v[None,:,None,None]
    proj = np.divide(num,lam,out=np.zeros_like(lam),where=lam>0)
    lazy = 1-lam/16
    rows = []
    for m in (1, 2, 4):
        weights = lazy**(2*m)*proj
        norm = weights.mean()
        # center m+2 steps from the mirror, and one more step for the positive face base
        cross = (weights*np.cos((2*m+5)*p)[:,None,None,None]).mean()
        remainder = np.fft.ifftn((lazy**m)*np.expm1(1j*p)[:,None,None,None]).real
        scaled = np.abs(remainder).sum()*np.sqrt(m)
        assert cross < 0 and norm < 2*(norm-cross) and scaled < 4
        rows.append(dict(walk=m, variance=float(norm), reflected_covariance=float(cross),
                         scaled_l1_difference=float(scaled)))
    return rows


if __name__ == '__main__':
    print(json.dumps(dict(hodge_error=hodge(), reflected_averages=mirror()), indent=2))
