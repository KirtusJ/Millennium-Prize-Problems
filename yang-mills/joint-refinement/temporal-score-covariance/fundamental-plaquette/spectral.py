#!/usr/bin/env python3
"""Fundamental four-link cycle: true Perron vacuum at the central holonomy -1.

W_beta(theta)=exp[(beta/2) cos(theta)]. All positive character indices are
retained. This is a deterministic floating diagnostic, not a numerical
certificate or a proof of the Yang--Mills mass gap.
Author: Kirtus Justus, with ChatGPT assistance.
Manuscript date: 28 November 2026 America/Vancouver; computations 29 November UTC.
"""
from __future__ import annotations
import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import platform
import sys
import time
import mpmath as mp


def fmt(x, digits=48):
    return mp.nstr(x, digits, strip_zeros=False)


def spectral_data(beta, dps, minimum_cutoff=0):
    bessel = {}
    eb = mp.exp(-beta)
    def bi(k):
        k = abs(k)
        if k not in bessel:
            bessel[k] = eb*mp.besseli(k, beta)
        return bessel[k]
    b1 = bi(1)
    def q(k):
        return (bi(k)/b1)**4
    # Cauchy--Schwarz converts sum k^6 q_k into an absolute endpoint
    # tail bound for F, F'' and the temporal-beta derivative. The positive
    # Bessel recurrence gives a geometric majorant for k^6 q_k.
    target = mp.power(10, -(2*dps+12))
    m = max(2, beta//2+1, minimum_cutoff+1)
    while True:
        ratio = (mp.mpf(beta)/(2*(m+1)))**4 * (mp.mpf(m+1)/m)**6
        if ratio < 1:
            tail = m**6*q(m)/(1-ratio)
            if tail < target:
                break
        m += 1
        if m > 2000:
            raise ArithmeticError('Unexpected cutoff')
    cutoff = m-1
    roots = [mp.sqrt(q(k)) for k in range(1,cutoff+1)]
    B = mp.matrix(cutoff)
    for i in range(cutoff):
        for j in range(i,cutoff):
            value = roots[i]*roots[j]*(bi(i-j)-bi(i+j+2))
            if value <= 0:
                raise ArithmeticError('Nonpositive Gram entry')
            B[i,j] = B[j,i] = value
    v = mp.matrix([1/mp.sqrt(cutoff)]*cutoff)
    tolerance = mp.power(10,-(dps-25))
    for iteration in range(1,2001):
        w = B*v
        lam = mp.fdot(v,w)
        residual = mp.sqrt(mp.fsum((w[i]-lam*v[i])**2 for i in range(cutoff)))/lam
        ratios = [w[i]/v[i] for i in range(cutoff)]
        spread = (max(ratios)-min(ratios))/lam
        if residual < tolerance and spread < tolerance:
            break
        v = w/mp.sqrt(mp.fdot(w,w))
    else:
        raise ArithmeticError('Power iteration failed its finite-matrix criterion')
    coeff = [roots[i]*v[i] for i in range(cutoff)]
    terms = [((-1)**(k+1))*k*coeff[k-1] for k in range(1,cutoff+1)]
    Fpi = mp.fsum(terms)
    F0 = mp.fsum(abs(x) for x in terms)
    Fpp = mp.fsum(terms[k-1]*(1-k*k)/3 for k in range(1,cutoff+1))
    # Holding the fitted tail fixed, differentiation of the raw temporal
    # factor (2 I_k(beta)/beta)^4 yields the per-link dot expectation m.
    temporal = mp.fsum(terms[k-1]*(bi(k-1)+bi(k+1))/(2*bi(k))
                      for k in range(1,cutoff+1))
    if Fpi <= 0:
        raise ArithmeticError('Nonpositive endpoint F; cancellation unresolved')
    mean_dot = temporal/Fpi-1/mp.mpf(beta)
    vacuum_hessian = 4*(mp.mpf(beta)/2+Fpp/Fpi)
    raw_score = 4*Fpp/Fpi+beta*mean_dot
    loss = mp.log10(F0/Fpi)
    stability_margin = dps-25-loss
    if stability_margin < 30:
        raise ArithmeticError('Endpoint cancellation leaves insufficient working margin')
    if not (-1 < mean_dot < 1):
        raise ArithmeticError('Mean temporal dot violated its exact range')
    if raw_score <= 0 or vacuum_hessian <= 0:
        raise ArithmeticError('Nonpositive diagnostic; inspect signs and normalization')
    qt = q(cutoff+1)
    diagnostics = {
        'character_cutoff':cutoff,'basis_dimension':cutoff,
        'character_sector':'all positive indices; no reflection-sector restriction',
        'perron_iterations':iteration,'positive_Gram_entries':True,
        'positive_Perron_coefficients':bool(min(v)>0),
        'scaled_transfer_eigenvalue':fmt(lam),
        'finite_matrix_relative_residual':fmt(residual),
        'finite_matrix_relative_Collatz_spread':fmt(spread),
        'F_at_pi':fmt(Fpi),'F_at_zero':fmt(F0),
        'F_second_over_F_at_pi':fmt(Fpp/Fpi),
        'endpoint_cancellation_decimal_digits':fmt(loss),
        'working_digits_after_tolerance_and_cancellation':fmt(stability_margin),
        'floating_sum_k6_q_tail_majorant':fmt(tail),
        'floating_compression_norm_majorant':fmt(2*mp.sqrt(qt)+qt),
        'mean_temporal_dot_per_link':fmt(mean_dot),
        'raw_score_over_beta_squared':fmt(raw_score/(beta*beta)),
        'unit_cycle_vacuum_Hessian_over_beta_squared':fmt(vacuum_hessian/(beta*beta)),
        'difference_identity_residual':fmt((vacuum_hessian-raw_score-beta*(2-mean_dot))/(beta*beta)),
        'effective_orbit_score':'exactly zero at the central holonomy by conjugation symmetry; not a numerical test',
        'conditional_raw_score_mean':'exactly zero by conjugation symmetry; not a numerical test',
        'regression_conditions':'Residual and Collatz spread <10^(-dps+25); endpoint working margin >30 digits; |m|<1; positive raw score and vacuum Hessian. These are diagnostics, not certified continuum errors.'
    }
    return diagnostics, raw_score/(beta*beta), vacuum_hessian/(beta*beta)


def run(beta,dps=160,minimum_cutoff=0):
    started=time.perf_counter()
    with mp.workdps(dps):
        result,raw,hessian=spectral_data(beta,dps,minimum_cutoff)
        result.update({'beta':beta,'dps':dps,'elapsed_seconds':round(time.perf_counter()-started,6)})
        print(f'beta={beta} dps={dps} K={result["character_cutoff"]} cancellation_digits={result["endpoint_cancellation_decimal_digits"]} Hessian/beta^2={result["unit_cycle_vacuum_Hessian_over_beta_squared"]}',file=sys.stderr,flush=True)
        return result,+raw,+hessian


def lower_coefficient():
    with mp.workdps(100):
        y=mp.findroot(lambda x:9*x**3-24*x**2+20*x-4,(mp.mpf('0.25'),mp.mpf('0.4')))
        c=1/(2-3*y)
        denominator=10**60
        lo=int(mp.floor(y*denominator)); hi=lo+1
        def p_num(a):
            return 9*a**3-24*a*a*denominator+20*a*denominator**2-4*denominator**3
        pl,ph=p_num(lo),p_num(hi)
        if not pl<0<ph:
            raise ArithmeticError('Algebraic enclosure endpoints failed exact sign checks')
        if not (0<lo<hi and 3*hi<2*denominator):
            raise ArithmeticError('Algebraic enclosure failed its exact interval check')
        return {'y':fmt(y,80),'c_star':fmt(c,80),
                'polynomial':'9 y^3 - 24 y^2 + 20 y - 4',
                'exact_rational_enclosure':{'lower_numerator':str(lo),'upper_numerator':str(hi),
                  'denominator':str(denominator),'lower_polynomial_numerator':str(pl),
                  'upper_polynomial_numerator':str(ph)},
                'uniqueness_reason':"p'(y)=27(y-2/3)(y-10/9)>0 for 0<y<2/3",
                'scope':'Exact integer signs certify this algebraic coefficient enclosure only; the model asymptotic theorem is derived in the internally reviewed README.md, and the spectral diagnostics remain floating.'}


def main():
    started=time.perf_counter()
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--output',type=Path,
                    default=Path(__file__).resolve().with_name('spectral-results.json'),
                    help='New result file; defaults beside this script and never overwrites')
    args=ap.parse_args()
    if args.output.exists(): ap.error('Refusing existing output')
    results=[]; base_values={}
    for beta in [32,64]:
        item,raw,hess=run(beta)
        results.append(item);base_values[beta]=(raw,hess)
    replay,raw,hess=run(64,190,results[-1]['character_cutoff']+24)
    with mp.workdps(190):
        replay['raw_difference_from_base']=fmt(raw-base_values[64][0])
        replay['Hessian_difference_from_base']=fmt(hess-base_values[64][1])
    record={
      'model':{'cycle_length':4,'spatial_half_weight':'exp[(beta/2)cos(theta)]',
               'frozen_holonomy':'-1, alpha=pi','tail':'prescribed W times its computed Perron vacuum'},
      'scope':'Deterministic finite-Galerkin endpoint diagnostics; no Monte Carlo, no rigorous spectral or quadrature certification, no exact-limit claim',
      'provenance':{'author':'Kirtus Justus','assistance':'ChatGPT','manuscript_date':'2026-11-28',
                    'manuscript_timezone':'America/Vancouver','computed_utc':datetime.now(timezone.utc).isoformat()},
      'versions':{'python':platform.python_version(),'mpmath':mp.__version__},
      'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
      'results':results,'precision_cutoff_replay':replay,
      'analytic_lower_coefficient':lower_coefficient(),
      'analytical_reference':'README.md; internally reviewed model proof',
      'elapsed_seconds':round(time.perf_counter()-started,6)}
    args.output.parent.mkdir(parents=True,exist_ok=True)
    with args.output.open('x',encoding='utf-8') as f:
        json.dump(record,f,indent=2,sort_keys=True);f.write('\n')
    print(json.dumps({'output':str(args.output),'elapsed_seconds':record['elapsed_seconds'],
                      'results':[{'beta':x['beta'],'raw':x['raw_score_over_beta_squared'],
                                  'Hessian':x['unit_cycle_vacuum_Hessian_over_beta_squared']} for x in results]},indent=2))

if __name__=='__main__':
    main()
