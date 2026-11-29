#!/usr/bin/env python3
"""True prescribed-action cycle Perron vacuum; deterministic floating diagnostics.

W(theta)=exp(beta*cos(theta)^2), n=4. The odd-character sector is exactly
reflection-even and contains the Perron vacuum. The full even-k derivative
at alpha=pi/2 is retained in the effective information. See the adjacent
numerics.md for the Bessel Gram matrix derivation.

No manufactured tail, Monte Carlo, Wilson data, or certified error bounds.

Author: Kirtus Justus, with ChatGPT assistance.
Manuscript date: 28 November 2026, America/Vancouver.
The recorded computations occurred on 29 November 2026 UTC.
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


def fmt(x, digits=42):
    return mp.nstr(x, digits, strip_zeros=False)


def coefficient_data(beta, n, dps, minimum_cutoff=0):
    eb = mp.exp(-beta)
    bessel = {}

    def bi(k):
        k = abs(k)
        if k not in bessel:
            bessel[k] = eb * mp.besseli(k, beta)
        return bessel[k]

    b1 = bi(1)

    def q(k):
        return (bi(k) / b1) ** n

    target = mp.power(10, -(dps + 12))
    m = max(2, beta // 2 + 1, minimum_cutoff + 1)
    while True:
        r = (mp.mpf(beta) / (2 * (m + 1))) ** n
        tail = q(m) * (m*m/(1-r) + 2*m*r/(1-r)**2 + r*(1+r)/(1-r)**3)
        if tail < target:
            break
        m += 1
        if m > 3000:
            raise ArithmeticError("Unexpected character cutoff")
    cutoff = m - 1
    return bi, q, cutoff, tail


def perron_matrix(beta, n, dps, minimum_cutoff=0):
    bi, q, cutoff, tail = coefficient_data(beta, n, dps, minimum_cutoff)
    odd = list(range(1, cutoff + 1, 2))
    roots = [mp.sqrt(q(k)) for k in odd]
    B = mp.matrix(len(odd))
    for i, k in enumerate(odd):
        for j in range(i, len(odd)):
            l = odd[j]
            val = roots[i] * roots[j] * (bi((k-l)//2) - bi((k+l)//2))
            if val <= 0:
                raise ArithmeticError("Nonpositive Bessel Gram entry")
            B[i, j] = B[j, i] = val

    v = mp.matrix([mp.mpf(1)/mp.sqrt(len(odd))] * len(odd))
    tolerance = mp.power(10, -(dps - 25))
    for iteration in range(1, 2001):
        w = B * v
        lam = mp.fdot(v, w)
        residual = mp.sqrt(mp.fsum((w[i] - lam*v[i])**2 for i in range(len(v))))
        ratios = [w[i]/v[i] for i in range(len(v))]
        spread = (max(ratios) - min(ratios)) / lam
        if residual / lam < tolerance and spread < tolerance:
            break
        norm = mp.sqrt(mp.fdot(w, w))
        v = w / norm
    else:
        raise ArithmeticError("Perron iteration did not meet its finite-matrix criterion")
    if min(v) <= 0:
        raise ArithmeticError("Perron coefficients must be positive")

    coefficients = {k: roots[i]*v[i] for i, k in enumerate(odd)}
    q_all = [q(k) for k in range(1, cutoff + 1)]
    first_omitted_odd = odd[-1] + 2
    qt = q(first_omitted_odd)
    compression_bound = 2*mp.sqrt(qt) + qt
    # Independently read a finite band of the omitted-character residual.
    outside = []
    for j in range(first_omitted_odd, first_omitted_odd + 20, 2):
        outside.append(mp.sqrt(q(j)) * mp.fsum(
            roots[i] * v[i] * (bi((j-k)//2)-bi((j+k)//2))
            for i, k in enumerate(odd)))
    outside_norm = mp.sqrt(mp.fsum(x*x for x in outside))
    beyond = first_omitted_odd + 20
    remaining_norm_bound = mp.sqrt(q(beyond)) * mp.sqrt(
        mp.fsum(q(k)*v[i]**2 for i, k in enumerate(odd)))
    diagnostics = {
        "character_cutoff": cutoff,
        "vacuum_basis_dimension": len(odd),
        "vacuum_character_sector": "odd k only, exactly reflection-even",
        "positive_Galerkin_entries": True,
        "positive_Perron_coefficients": True,
        "perron_iterations": iteration,
        "scaled_transfer_eigenvalue": fmt(lam),
        "finite_matrix_relative_residual": fmt(residual/lam),
        "finite_matrix_relative_Collatz_spread": fmt(spread),
        "floating_compression_norm_majorant": fmt(compression_bound),
        "omitted_band_residual_norm": fmt(outside_norm),
        "further_residual_norm_majorant": fmt(remaining_norm_bound),
        "floating_kernel_tail_sum_k2_qk_majorant": fmt(tail),
    }
    return q_all, coefficients, lam, diagnostics


def quadrature(beta, n, q_all, coefficients, lam, nodes):
    norm_terms, second_terms, vacuum_norm_terms = [], [], []
    min_s, min_u = mp.inf, mp.inf
    for j in range(nodes):
        th = mp.pi*(mp.mpf(j)+mp.mpf("0.5"))/(2*nodes)
        sn, cs = mp.sin(th), mp.cos(th)
        previous, current = mp.mpf(0), sn
        s_terms, d_terms, u_terms = [], [], []
        for k, qk in enumerate(q_all, start=1):
            if k % 2:
                s_terms.append((1 if k % 4 == 1 else -1)*qk*current)
                u_terms.append(coefficients[k]*current)
            else:
                d_terms.append((1 if k % 4 == 0 else -1)*k*qk*current)
            previous, current = current, 2*cs*current-previous
        s, d, u = mp.fsum(s_terms), mp.fsum(d_terms), mp.fsum(u_terms)
        if s <= 0 or u <= 0:
            raise ArithmeticError(f"Nonpositive kernel/tail at beta={beta}, node={j}")
        min_s, min_u = min(min_s, s), min(min_u, u)
        w2 = mp.exp(2*beta*(cs*cs-1))
        norm_terms.append(w2*u*s)
        second_terms.append(w2*u*d*d/s)
        vacuum_norm_terms.append(w2*u*u)
    z = mp.fsum(norm_terms)
    value = n * mp.fsum(second_terms)/(beta*beta*z)
    vacuum_norm = (mp.mpf(2)/nodes) * mp.fsum(vacuum_norm_terms)/lam
    return {
        "half_interval_nodes": nodes,
        "H_eff_over_beta_squared": fmt(value),
        "continuous_vacuum_norm_error": fmt(vacuum_norm-1),
        "min_a_times_sin_theta": fmt(min_s),
        "min_F_times_sin_theta": fmt(min_u),
        "full_score_mean": "exactly zero by enforced reflection; not a numerical test",
    }, value


def run_case(beta, n, resolutions, extra_dps=0, minimum_cutoff=0):
    started = time.perf_counter()
    with mp.workdps(60):
        dps = max(80, int(mp.ceil(beta*n*(1-mp.cos(mp.pi/(2*n)))/mp.log(10)))+50)+extra_dps
    with mp.workdps(dps):
        q_all, coefficients, lam, spectral = perron_matrix(beta, n, dps, minimum_cutoff)
        print(f"beta={beta} dps={dps} cutoff={spectral['character_cutoff']} basis={spectral['vacuum_basis_dimension']} iterations={spectral['perron_iterations']}", file=sys.stderr, flush=True)
        runs, values = [], []
        for nodes in resolutions:
            run, value = quadrature(beta, n, q_all, coefficients, lam, nodes)
            runs.append(run)
            values.append(value)
        output = {
            "beta": beta, "dps": dps, "spectral": spectral, "quadratures": runs,
            "elapsed_seconds": round(time.perf_counter()-started, 6),
        }
        if len(values) == 2:
            output["resolution_difference"] = fmt(values[1]-values[0])
        return output, +values[-1]


def main():
    started = time.perf_counter()
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--betas", default="64,128")
    ap.add_argument("--nodes", default="128,256")
    ap.add_argument("--audit-beta", type=int, default=128)
    ap.add_argument("--output", type=Path,
                    default=Path(__file__).resolve().with_name("spectral-results.json"),
                    help="New result file; defaults beside this script and never overwrites")
    args = ap.parse_args()
    if args.output.exists():
        ap.error("Refusing an existing output file")
    betas = [int(x) for x in args.betas.split(",")]
    nodes = [int(x) for x in args.nodes.split(",")]
    if len(nodes) != 2 or not 0 < nodes[0] < nodes[1] or any(x <= 0 for x in betas):
        ap.error("Use two increasing positive resolutions and positive integer beta")
    cases, values = [], {}
    for beta in betas:
        case, value = run_case(beta, 4, nodes)
        cases.append(case)
        values[beta] = value
    audit = None
    if args.audit_beta in values:
        original = next(x for x in cases if x["beta"] == args.audit_beta)
        audit, av = run_case(args.audit_beta, 4, [nodes[-1]], extra_dps=30,
                             minimum_cutoff=original["spectral"]["character_cutoff"]+24)
        with mp.workdps(audit["dps"]):
            audit["difference_from_base_finest"] = fmt(av-values[args.audit_beta])
    with mp.workdps(70):
        limit_lower = fmt(4*mp.sin(mp.pi/9)**2)
    result = {
        "scope": "Floating true-Perron Galerkin diagnostics for prescribed W=exp(beta*cos²theta); no manufactured tail, no Wilson data, no certified errors",
        "model": {"cycle_length": 4, "spatial_half_weight": "W_beta(theta)=exp(beta*cos(theta)^2)", "tail": "W_beta times the computed normalized Perron vacuum", "frozen_angle": "pi/2", "unit_horizontal_factor": 4},
        "provenance": {"author": "Kirtus Justus", "assistance": "ChatGPT",
                       "manuscript_date": "2026-11-28", "manuscript_timezone": "America/Vancouver",
                       "computed_utc": datetime.now(timezone.utc).isoformat()},
        "versions": {"python": platform.python_version(), "mpmath": mp.__version__},
        "checker_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "analytic_liminf_lower_bound": limit_lower,
        "bound_scope": "Internally reviewed analytic liminf theorem in README.md; not a finite-beta acceptance condition or independently proved by this script",
        "results": cases,
        "precision_and_cutoff_replay": audit,
        "elapsed_seconds": round(time.perf_counter()-started, 6),
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("x", encoding="utf-8") as out:
        json.dump(result, out, indent=2, sort_keys=True)
        out.write("\n")
    print(json.dumps({"output":str(args.output),"elapsed_seconds":result["elapsed_seconds"],"values":[{"beta":c["beta"],"value":c["quadratures"][-1]["H_eff_over_beta_squared"],"residual":c["spectral"]["finite_matrix_relative_residual"]} for c in cases]},indent=2))


if __name__ == "__main__":
    main()
