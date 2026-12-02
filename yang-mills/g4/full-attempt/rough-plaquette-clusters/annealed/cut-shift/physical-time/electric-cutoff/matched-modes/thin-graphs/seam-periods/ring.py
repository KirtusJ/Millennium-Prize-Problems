"""Deterministic SU(2) Wilson ring seam contraction in coupled angular momenta.

Uses NumPy only. The tested range has beta <= 256; heavy jobs are not run on import.
"""
from functools import lru_cache
from math import factorial
import numpy as np
from numpy.polynomial.legendre import leggauss


@lru_cache(None)
def weight_spaces(i, j):
    """Diagonalize the doubled-spin Casimir at fixed total magnetic weight M."""
    blocks = []
    for total in range(-i - j, i + j + 1, 2):
        m = np.array([p for p in range(-i, i + 1, 2) if abs(total - p) <= j], dtype=float)
        n = total - m
        diagonal = i*(i+2) + j*(j+2) + 2*m*n
        off = np.sqrt((i-m[:-1])*(i+m[:-1]+2)*(j+n[:-1])*(j-n[:-1]+2))
        vals, vec = np.linalg.eigh(np.diag(diagonal) + np.diag(off, 1) + np.diag(off, -1))
        ks = np.arange(max(abs(i-j), abs(total)), i+j+1, 2)
        assert np.max(abs(vals - ks*(ks+2))) < 4e-11
        # Entry (magnetic pair, k, k') for a diagonal operator in the uncoupled basis.
        gram = (vec[:, :, None]*vec[:, None, :]).reshape(len(m), -1)
        blocks.append((total, m, n, ks, gram))
    return blocks


def bessel_scores(s, cutoff):
    """Return exp(-s) 2 I_(i+1)(s)/s with its continuous zero limit."""
    s = np.asarray(s, dtype=float)
    if np.max(s) > 256 or np.min(s) < 0:
        raise ValueError("This positive series implementation supports 0 <= s <= 256.")
    out = []
    for i in range(cutoff+1):
        term = (s/2)**i / float(factorial(i+1))
        total = term.copy()
        for k in range(1, 401):
            term = term * ((s/2)**2/(k*(k+i+1)))
            total += term
            if np.all(term <= 1e-17 * total):
                break
        else:
            raise ArithmeticError("Bessel tail failed to converge")
        out.append(total * np.exp(-s))
    return np.asarray(out)


def radial(beta, alpha, cutoff, order):
    nodes, weights = leggauss(order)
    theta = (nodes+1)*np.pi/2
    z = 2*alpha-1
    u = theta/2
    cu, su = np.cos(u), np.sin(u)
    radius2 = cu**2 + (z*su)**2
    radius = np.sqrt(radius2)
    s = beta*radius
    phi = u - np.arctan2(z*su, cu)
    dphi = -cu*su/radius2
    ds = beta*z*su**2/radius
    scores = bessel_scores(s, cutoff+1)
    radial_mass = weights*np.sin(theta)**2 * np.exp(2*(s-beta)) * scores[0]**2
    mass = np.sum(radial_mass)
    prob = radial_mass/mass
    rel = scores/scores[0]
    dlog = scores[1:]/scores[:-1]+np.arange(cutoff+1)[:, None]/s
    return theta, phi, dphi, ds, prob, rel, dlog, mass


def channel(i, j, pars, midpoint):
    theta, phi, dphi, ds, prob, rel, dlog, _ = pars
    ks_all = np.arange(abs(i-j),i+j+1,2)
    size = len(ks_all)
    block = np.zeros((size,size))
    derivative = np.zeros_like(block)
    quadrature = prob*rel[i]*rel[j]
    scale_score = ds*(dlog[i]+dlog[j])
    for total, m, n, ks, gram in weight_spaces(i,j):
        offset = (ks[0]-ks_all[0])//2
        norm = np.sqrt((ks[:,None]+1)*(ks[None,:]+1))
        outgoing = np.exp(1j*theta[:,None]*n) @ gram
        if midpoint:
            # D_Y depends only on M here. Only diagonal B' contributes to (tr B^L)'.
            diagonal = np.arange(len(ks))*(len(ks)+1)
            phases = outgoing[:,diagonal] * np.exp(-.5j*theta*total)[:,None]
            angular = ((m-n) @ gram[:,diagonal])[None,:] * (-1j*dphi[:,None])
            idx = np.arange(offset,size)
            block[idx,idx] += quadrature @ phases.real / (ks+1)
            derivative[idx,idx] += quadrature @ (phases*angular).real / (ks+1)
        else:
            y_phase = np.exp(-1j*(theta[:,None]*n + phi[:,None]*(m-n)))
            incoming = y_phase @ gram
            piece = outgoing*incoming
            slope = piece*scale_score[:,None]
            slope += outgoing*((y_phase*(-1j*dphi[:,None]*(m-n))) @ gram)
            block[offset:,offset:] += (quadrature @ piece.real).reshape(norm.shape)/norm
            derivative[offset:,offset:] += (quadrature @ slope.real).reshape(norm.shape)/norm
    assert np.max(abs(block-block.T)) < 2e-13
    return block, derivative


def evaluate(beta, alpha, cases, cutoff, order=72):
    """cases are (L,n); returns log Z up to one fixed alpha-independent constant and b."""
    if any(L < 2 or L%2 or n < 2 for L,n in cases):
        raise ValueError("Even spatial side >=2 and strip length >=2 required")
    pars = radial(beta,alpha,cutoff,order)
    transfer = bessel_scores([beta],cutoff)[:,0]
    transfer /= transfer[0].copy()
    sums = np.zeros((len(cases),2))
    for i in range(cutoff+1):
        for j in range(i,cutoff+1):
            b, bp = channel(i,j,pars,alpha == .5)
            if alpha == .5:
                eig,diag = b.diagonal(), bp.diagonal()
            else:
                eig,vec = np.linalg.eigh(b)
                diag = np.diag(vec.T @ bp @ vec)
            assert np.max(abs(eig)) < 1+2e-12
            for k,(L,n) in enumerate(cases):
                w = (1 if i==j else 2)*(transfer[i]*transfer[j])**(L*(n-1))
                sums[k,0] += w * np.sum(eig**L)
                sums[k,1] += w * L * np.dot(eig**(L-1), diag)
    # pars[-1] excludes the same exp(2*beta) at every alpha; derivative B' used true mass.
    return np.array([[L*np.log(pars[-1])+np.log(d),num/d]
                     for (L,_),(d,num) in zip(cases,sums)])


def continuum(tau, cutoff=32):
    # tau=g^2 ell t/8. Controls have t>0.
    num = den = 0.
    for i in range(cutoff+1):
        ci = i*(i+2)
        for j in range(cutoff+1):
            cj = j*(j+2)
            wt = np.exp(-tau*(ci+cj))
            ks = np.arange(abs(i-j), i+j+1, 2)
            den += wt*len(ks)
            positive = ks[ks>0]
            num += wt*(ci-cj)**2 * np.sum(1/(2*positive*(positive+2)))
    return float(num/den)
