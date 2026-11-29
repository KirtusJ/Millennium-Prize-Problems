#!/usr/bin/env python3
"""Free nonzero-mode replica-seam calibration; no interacting YM calculation.

Run: python free_seam_check.py --output free_seam_results.json
Dependencies: Python standard library and NumPy (only the finite lattice sums).
The continuum R=24 enclosure uses Decimal outward rounding plus an analytic
infinite-tail bound. All lattice/table values are identified as float64 values.
"""
from __future__ import annotations

import argparse
from collections import Counter
from decimal import Decimal, Context, ROUND_FLOOR, ROUND_CEILING
from fractions import Fraction
from functools import lru_cache
import hashlib
import json
import math
from pathlib import Path
import platform
import time


def log_coth_half(x: float) -> float:
    q = math.exp(-x)
    return math.log1p(q) - math.log1p(-q)


def log_probability(psi: float) -> float:
    return -psi - math.log1p(math.exp(-psi))


@lru_cache(maxsize=None)
def cube_counts(M: int) -> tuple[tuple[int, int], ...]:
    """Exact signed-Z^3 multiplicities in |n_i|<=M, with n=0 omitted."""
    counts = Counter()
    for i in range(M + 1):
        for j in range(i, M + 1):
            for k in range(j, M + 1):
                if k == 0:
                    continue
                perm = 1 if i == k else (3 if i == j or j == k else 6)
                signs = (1 if i == 0 else 2) * (1 if j == 0 else 2) * 2
                counts[i*i+j*j+k*k] += perm * signs
    assert sum(counts.values()) == (2*M+1)**3 - 1
    return tuple(sorted(counts.items()))


def tail_bound(alpha: float, K: int, d: int = 2) -> float:
    """Bounds d*sum f(alpha|n|) for ||n||_infty>=K, f=log coth(x/2)."""
    q = math.exp(-alpha)
    r = -math.expm1(-alpha)
    return (2*d*q**K / (1-q**(2*K))) * (
        (24*K*K+2)/r + 48*K*q/r**2 + 24*q*(1+q)/r**3)


def continuum(R: float, mu: float = 0, d: int = 2,
              M: int | None = None, include_zero: bool = False) -> dict:
    """mu=mT; omit n=0 unless explicitly enabled at positive mass."""
    if R <= 0 or mu < 0 or d < 1:
        raise ValueError('R>0, mu>=0, d>=1 required')
    if include_zero and mu == 0:
        raise ValueError('A zero-frequency oscillator trace is divergent')
    M = max(16, math.ceil(7*R)) if M is None else M
    alpha = 2*math.pi/R
    psi = d*math.fsum(count * log_coth_half(math.hypot(mu,alpha*math.sqrt(n2)))
                     for n2,count in cube_counts(M))
    if include_zero:
        psi += d*log_coth_half(mu)
    logp = log_probability(psi)
    return {'R':R,'mu':mu,'polarizations_or_species':d,'zero_mode_included':include_zero,
            'cube_M':M,'psi_float64':psi,'analytic_tail_bound_float64':tail_bound(alpha,M+1,d),
            'log10_p_float64':logp/math.log(10),
            'p_float64':math.exp(logp) if logp > -744 else None}


def lattice(R: int, Nt: int, d: int = 2) -> dict:
    """Exact spectrum of declared isotropic Gaussian lattice; float64 sum.

    Spatial Ns=R*Nt is held FIXED within Z(T)^2/Z(2T). Nt is doubled only
    in the second thermal trace, not in the spatial box of that trace.
    """
    import numpy as np
    Ns = R*Nt
    h = Ns//2
    indices = np.arange(h+1,dtype=float)
    s2 = np.sin(math.pi*indices/Ns)**2
    weights = np.full(h+1,2.0); weights[0] = 1
    if Ns % 2 == 0:
        weights[-1] = 1  # Nyquist index has only one signed representative.
    pieces = []
    z1 = []; z2 = []
    counted = 0
    for i in range(h+1):
        for j in range(i,h+1):
            start = max(j,1) if i == j == 0 else j
            if start > h:
                continue
            k = np.arange(start,h+1)
            perm = np.full(k.size,3.0 if i == j else 6.0)
            if start == j:
                perm[0] = 1.0 if i == j else 3.0
            mult = weights[i]*weights[j]*weights[k]*perm
            counted += int(mult.sum())
            t = 2*Nt*np.arcsinh(np.sqrt(s2[i]+s2[j]+s2[k]))
            q = np.exp(-t)
            f = np.log1p(q)-np.log1p(-q)
            pieces.append(float(np.dot(mult,f)))
            z1.append(float(np.dot(mult,-np.log1p(-q))))
            z2.append(float(np.dot(mult,-np.log1p(-q*q))))
    assert counted == Ns**3-1, (counted,Ns**3-1)
    psi = d*math.fsum(pieces)
    X1 = d*math.fsum(z1); X2=d*math.fsum(z2)
    identity_error = abs(psi-(2*X1-X2))
    assert identity_error < 1e-9*max(1,psi)
    return {'R':R,'Nt':Nt,'Ns':Ns,'retained_spatial_modes':counted,
            'psi_float64':psi,'log10_p_float64':log_probability(psi)/math.log(10),
            'X_T_float64':X1,'X_2T_same_spatial_box_float64':X2,
            'trace_identity_absolute_error_float64':identity_error}


def atan_reciprocal_interval(q: int, terms: int) -> tuple[Fraction,Fraction]:
    partial = sum((Fraction((-1)**k,(2*k+1)*q**(2*k+1))
                   for k in range(terms)),Fraction())
    other = partial + Fraction((-1)**terms,(2*terms+1)*q**(2*terms+1))
    return min(partial,other),max(partial,other)


def certified_continuum(R: int = 24, M: int = 160,
                        d: int = 2, precision: int = 50) -> dict:
    """Outward-rounded continuum sum plus rigorous analytic tail.

    Decimal exp/ln/sqrt are correctly rounded; one adjacent representable
    value on each side encloses their exact values. Algebra uses directed
    contexts. Pi is enclosed by Machin's formula and alternating rational
    arctangent series; no binary floating-point pi enters this enclosure.
    """
    lo = Context(prec=precision,rounding=ROUND_FLOOR)
    hi = Context(prec=precision,rounding=ROUND_CEILING)
    near = Context(prec=precision)
    one=Decimal(1); two=Decimal(2); rD=Decimal(R)
    a5,b5=atan_reciprocal_interval(5,40)
    a239,b239=atan_reciprocal_interval(239,40)
    piL=16*a5-4*b239; piU=16*b5-4*a239
    pL=lo.divide(Decimal(piL.numerator),Decimal(piL.denominator))
    pU=hi.divide(Decimal(piU.numerator),Decimal(piU.denominator))
    alphaL=lo.divide(lo.multiply(two,pL),rD)
    alphaU=hi.divide(hi.multiply(two,pU),rD)
    totalL=Decimal(0); totalU=Decimal(0)

    def f_interval(xL: Decimal,xU: Decimal) -> tuple[Decimal,Decimal]:
        qL=near.exp(xU.copy_negate()).next_minus(lo)
        qU=near.exp(xL.copy_negate()).next_plus(hi)
        ratioL=lo.divide(lo.add(one,qL),hi.subtract(one,qL))
        ratioU=hi.divide(hi.add(one,qU),lo.subtract(one,qU))
        return (near.ln(ratioL).next_minus(lo),near.ln(ratioU).next_plus(hi))

    for n2,count in cube_counts(M):
        rt=near.sqrt(Decimal(n2))
        xL=lo.multiply(alphaL,rt.next_minus(lo))
        xU=hi.multiply(alphaU,rt.next_plus(hi))
        fL,fU=f_interval(xL,xU)
        mult=Decimal(d*count)
        totalL=lo.add(totalL,lo.multiply(mult,fL))
        totalU=hi.add(totalU,hi.multiply(mult,fU))

    # All terms below are positive; upper q and lower denominators suffice.
    K=M+1
    q=near.exp(alphaL.copy_negate()).next_plus(hi)
    def power_upper(x: Decimal,n: int) -> Decimal:
        # Directed integer multiplication avoids noninteger power algorithms.
        result=one
        for _ in range(n):
            result=hi.multiply(result,x)
        return result
    r=lo.subtract(one,q)
    r2=lo.multiply(r,r); r3=lo.multiply(r2,r)
    term1=hi.divide(Decimal(24*K*K+2),r)
    term2=hi.divide(hi.multiply(Decimal(48*K),q),r2)
    term3=hi.divide(hi.multiply(Decimal(24),hi.multiply(q,hi.add(one,q))),r3)
    bracket=hi.add(hi.add(term1,term2),term3)
    den=lo.subtract(one,power_upper(q,2*K))
    pref=hi.divide(hi.multiply(Decimal(2*d),power_upper(q,K)),den)
    tail=hi.multiply(pref,bracket)
    psiL=totalL; psiU=hi.add(totalU,tail)
    qL=near.exp(psiU.copy_negate()).next_minus(lo)
    qU=near.exp(psiL.copy_negate()).next_plus(hi)
    pLo=lo.divide(qL,hi.add(one,qL))
    pHi=hi.divide(qU,lo.add(one,qU))
    return {'R':R,'cube_M':M,'polarizations':d,'precision':precision,
            'pi_lower':str(pL),'pi_upper':str(pU),
            'finite_sum_lower':str(totalL),'finite_sum_upper':str(totalU),
            'infinite_tail_upper':str(tail),
            'psi_lower':str(psiL),'psi_upper':str(psiU),
            'interval_width':str(hi.subtract(psiU,psiL)),
            'p_lower':str(pLo),'p_upper':str(pHi),
            'method':'Directed Decimal arithmetic; adjacent bounds for correctly rounded exp/ln/sqrt; rational alternating-series Machin pi; max-norm-shell tail.'}


def gapped_crossing(R: float,target: float,M: int=160) -> dict:
    cap=math.log((1-target)/target)
    low=0.0; high=32.0
    for _ in range(45):
        mid=(low+high)/2
        if continuum(R,mid,M=M)['psi_float64'] > cap:
            low=mid
        else:
            high=mid
    return {'target_p':target,'psi_cap':cap,'mu_crossing_float64':(low+high)/2,
            'meaning':'Two massive oscillator species, nonzero spatial modes only; not a Proca or interacting gauge calculation.'}


def main() -> None:
    p=argparse.ArgumentParser()
    p.add_argument('--output',type=Path,required=True)
    p.add_argument('--skip-interval',action='store_true')
    args=p.parse_args()
    started=time.time()
    c=2*math.asinh(math.sqrt(3))/(math.pi*math.sqrt(3))
    six=12*log_coth_half(2*math.pi/24)
    result={'model':'Canonical nonzero-mode free Maxwell oscillator trace, d=2; spatial harmonic/flux/holonomy sectors excluded.',
            'source_prior_control':'anaxia-research/4Y-M@5e50d670bbd52b17a8496489ed9d4cf594a6293e/YangMills/FreePressure.lean',
            'python':platform.python_version(),'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            'six_mode_psi_lower_float64':six,'six_mode_p_upper_float64':math.exp(log_probability(six)),
            'uniform_lattice_energy_ratio_lower':c,
            'continuum_aspect_table':[continuum(R) for R in [1,2,4,8,12,24]],
            'lattice_cutoff_table':[lattice(24,Nt) for Nt in [1,2,4,8,16,32]],
            'gapped_comparison':[continuum(24,mu,M=160) for mu in [0,1,4,8,12,13,14,16]],
            'gapped_crossings':[gapped_crossing(24,target) for target in [2/5,97/266]]}
    if not args.skip_interval:
        result['continuum_R24_enclosure']=certified_continuum()
    result['elapsed_seconds']=time.time()-started
    args.output.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({'output':str(args.output),'elapsed_seconds':result['elapsed_seconds'],
                      'R24':result.get('continuum_R24_enclosure'),
                      'lattice':result['lattice_cutoff_table'],
                      'gapped_crossings':result['gapped_crossings']},indent=2))


if __name__=='__main__':
    main()
