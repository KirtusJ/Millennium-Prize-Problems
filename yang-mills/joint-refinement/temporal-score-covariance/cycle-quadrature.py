#!/usr/bin/env python3
"""Deterministic SU(2) cycle-orbit covariance calibration; no Wilson data.

Character convention: chi_k(theta)=sin(k theta)/sin(theta), k>=1, has
dimension k and is orthonormal for (2/pi) sin(theta)^2 dtheta on [0,pi].
The normalized single-link central density exp(beta cos(theta))/Z_beta has
character coefficients k I_k(beta)/I_1(beta), hence convolution eigenvalue
I_k/I_1. Schur orthogonality around an n-link cycle gives
  a(theta_x,theta)=sum_k (I_k/I_1)^n chi_k(theta_x) chi_k(theta).
In particular its class integral is chi_1(theta_x)=1; no extra k belongs in
this orbit partition. Gauge-independent scalar factors cancel below.

At theta_x=pi/2, chi_k is alternating +/-1 on odd k and zero on even k;
its theta_x derivative is k*(-1)^(k/2) on even k and zero on odd k.
Let S=a*sin(theta), R=(partial_theta_x a)*sin(theta). Integrating S*sin(theta)
and R^2/S*sin(theta) avoids division by sin(theta) near the endpoints.
All nodes are interior. The tilted density is a*exp(beta*c*cos(theta)^2)
times sin(theta)^2, c=sin(pi/(4n)). Its mean score vanishes by reflection.

The cutoff uses the analytic inequality I_(j+1)/I_j < beta/(2(j+1)), obtained
termwise from the positive Bessel power series. For first omitted m and
r=(beta/(2(m+1)))^n<1, q_(m+l)<=q_m*r^l. Thus
  sum_(k>=m) k^2*q_k <= q_m*(m^2/(1-r)+2*m*r/(1-r)^2
                             +r*(1+r)/(1-r)^3).
At theta_x=pi/2 this dominates both raw partition and derivative character
tails, since |chi_k(theta_x)|<=1 and |chi_k'(theta_x)|<=k there. A general
theta_x derivative requires a higher polynomial majorant. The bound is
evaluated with ordinary mpmath floating arithmetic, not intervals.

Two midpoint resolutions and a higher-precision/longer-cutoff replay are
diagnostics, NOT certified quadrature errors or a rigorous asymptotic proof.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import platform
import sys
import time

import mpmath as mp


def fmt(x: mp.mpf, digits: int = 45) -> str:
    return mp.nstr(x, digits, strip_zeros=False)


def working_dps(beta: int, n: int) -> int:
    with mp.workdps(60):
        return int(mp.ceil(beta * n * (1 - mp.cos(mp.pi / (2 * n))) / mp.log(10))) + 50


def coefficients(beta: int, n: int, dps: int, minimum_cutoff: int = 0):
    i1 = mp.besseli(1, beta)
    cache: dict[int, mp.mpf] = {}

    def q(k: int) -> mp.mpf:
        if k not in cache:
            cache[k] = (mp.besseli(k, beta) / i1) ** n
        return cache[k]

    target = mp.power(10, -(dps + 12))
    m = max(2, beta // 2 + 1, minimum_cutoff + 1)
    while True:
        r = (mp.mpf(beta) / (2 * (m + 1))) ** n
        if not r < 1:
            raise ArithmeticError("Tail majorant ratio must be below one")
        tail = q(m) * (
            m * m / (1 - r)
            + 2 * m * r / (1 - r) ** 2
            + r * (1 + r) / (1 - r) ** 3
        )
        if tail < target:
            break
        m += 1
        if m > 10000:
            raise ArithmeticError("Unexpectedly long character series")
    cutoff = m - 1
    weights = [q(k) for k in range(1, cutoff + 1)]
    return weights, cutoff, tail


def quadrature(beta: int, n: int, weights: list[mp.mpf], nodes: int):
    c = mp.sin(mp.pi / (4 * n))
    norm_terms = []
    score_terms = []
    square_terms = []
    untilted_terms = []
    min_partition_sine = mp.inf

    for j in range(nodes):
        theta = mp.pi * (mp.mpf(j) + mp.mpf("0.5")) / nodes
        sn, cs = mp.sin(theta), mp.cos(theta)
        sin_previous, sin_current = mp.mpf(0), sn
        partition_terms, derivative_terms = [], []
        for k, qk in enumerate(weights, start=1):
            if k % 2:
                sign = 1 if k % 4 == 1 else -1
                partition_terms.append(sign * qk * sin_current)
            else:
                sign = 1 if k % 4 == 0 else -1
                derivative_terms.append(sign * k * qk * sin_current)
            sin_previous, sin_current = sin_current, 2 * cs * sin_current - sin_previous
        s = mp.fsum(partition_terms)
        r = mp.fsum(derivative_terms)
        if s <= 0:
            raise ArithmeticError(f"Nonpositive orbit density at beta={beta}, j={j}")
        min_partition_sine = min(min_partition_sine, s)
        # The exp(-beta*c) global rescaling cancels in all moments.
        common = mp.exp(beta * c * (cs * cs - 1)) * sn
        norm_terms.append(s * common)
        score_terms.append(r * common)
        square_terms.append(r * r / s * common)
        untilted_terms.append(s * sn)

    z = mp.fsum(norm_terms)
    mean = mp.fsum(score_terms) / z
    variance = mp.fsum(square_terms) / z - mean * mean
    value = n * variance / (beta * beta)
    untilted_norm = (mp.mpf(2) / nodes) * mp.fsum(untilted_terms)
    # Restore both the class-density factor and the global tilt rescaling.
    log_tilted_class_normalizer = mp.log((mp.mpf(2) / nodes) * z) + beta * c
    return {
        "nodes": nodes,
        "H_eff_over_beta_squared": fmt(value),
        "mean_theta_score_over_beta": fmt(mean / beta),
        "untilted_character_normalization_error": fmt(untilted_norm - 1),
        "log_tilted_class_normalizer": fmt(log_tilted_class_normalizer),
        "min_a_times_sin_theta": fmt(min_partition_sine),
    }, value


def run_case(beta: int, n: int, resolutions: list[int], extra_dps: int = 0, minimum_cutoff: int = 0):
    dps = working_dps(beta, n) + extra_dps
    with mp.workdps(dps):
        weights, cutoff, tail = coefficients(beta, n, dps, minimum_cutoff)
        runs = []
        values = []
        for nodes in resolutions:
            print(f"beta={beta}, dps={dps}, cutoff={cutoff}, nodes={nodes}", file=sys.stderr, flush=True)
            run, value = quadrature(beta, n, weights, nodes)
            runs.append(run)
            values.append(value)
        limit = n * mp.sin(mp.pi / (4 * n)) ** 2
        result = {
            "beta": beta,
            "dps": dps,
            "character_cutoff": cutoff,
            "floating_tail_majorant_sum_k2_qk": fmt(tail),
            "runs": runs,
            "finest_minus_limit": fmt(values[-1] - limit),
        }
        if len(values) == 2:
            result["resolution_difference"] = fmt(values[1] - values[0])
        return result, +values[-1]


def main() -> None:
    started = time.perf_counter()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--betas", default="32,128,512")
    parser.add_argument("--nodes", default="256,512")
    parser.add_argument("--cycle-length", type=int, default=4)
    parser.add_argument("--audit-beta", type=int, default=512)
    parser.add_argument("--audit-extra-dps", type=int, default=30)
    parser.add_argument("--audit-extra-cutoff", type=int, default=32)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    betas = [int(x) for x in args.betas.split(",")]
    resolutions = [int(x) for x in args.nodes.split(",")]
    if len(resolutions) != 2 or not 0 < resolutions[0] < resolutions[1]:
        parser.error("Use two increasing positive quadrature resolutions")
    if args.cycle_length < 2 or any(b <= 0 for b in betas):
        parser.error("This calibration requires n>=2 and positive integer beta")
    if args.output is not None and args.output.exists():
        parser.error("Output exists; choose a fresh result file")

    n = args.cycle_length
    results = []
    raw_values = {}
    for beta in betas:
        case, value = run_case(beta, n, resolutions)
        results.append(case)
        raw_values[beta] = value

    audit = None
    if args.audit_beta in raw_values:
        original = next(r for r in results if r["beta"] == args.audit_beta)
        audit, replay_value = run_case(
            args.audit_beta,
            n,
            [resolutions[-1]],
            extra_dps=args.audit_extra_dps,
            minimum_cutoff=original["character_cutoff"] + args.audit_extra_cutoff,
        )
        with mp.workdps(audit["dps"]):
            audit["difference_from_original_finest"] = fmt(replay_value - raw_values[args.audit_beta])

    with mp.workdps(60):
        c_text = fmt(mp.sin(mp.pi / (4 * n)))
        limit_text = fmt(n * mp.sin(mp.pi / (4 * n)) ** 2)
        # Chosen after the initial exploratory calculations: regression
        # tolerances only, not rigorous error bounds or blind confirmations.
        regression = {
            "provenance": "Post-exploration practical regression tolerances; not certified numerical errors",
            "resolution_absolute_tolerance": "1e-15",
            "mean_score_over_beta_absolute_tolerance": "1e-25",
            "untilted_normalization_absolute_tolerance": "1e-25",
            "precision_replay_absolute_tolerance": "1e-25",
            "resolution_passed": all(abs(mp.mpf(r["resolution_difference"])) < mp.mpf("1e-15") for r in results),
            "mean_score_passed": all(abs(mp.mpf(run["mean_theta_score_over_beta"])) < mp.mpf("1e-25") for r in results + ([audit] if audit else []) for run in r["runs"]),
            "untilted_normalization_passed": all(abs(mp.mpf(run["untilted_character_normalization_error"])) < mp.mpf("1e-25") for r in results + ([audit] if audit else []) for run in r["runs"]),
            "precision_replay_passed": abs(mp.mpf(audit["difference_from_original_finest"])) < mp.mpf("1e-25") if audit else None,
        }
        regression["all_applicable_passed"] = all(
            regression[key] for key in (
                "resolution_passed", "mean_score_passed", "untilted_normalization_passed"
            )
        ) and regression["precision_replay_passed"] is not False
    output = {
        "scope": "Floating deterministic SU(2) cycle-orbit calibration; no Monte Carlo, no Wilson data, no certified numerical errors",
        "versions": {"python": platform.python_version(), "mpmath": mp.__version__},
        "checker_file": Path(__file__).name,
        "checker_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "elapsed_seconds": round(time.perf_counter() - started, 6),
        "cycle_length": n,
        "theta_x": "pi/2",
        "tilt_coefficient_c": c_text,
        "character_convention": "chi_k=sin(k*theta)/sin(theta), dimension k; orbit coefficient (I_k/I_1)^n, no extra k",
        "quadrature": "interior midpoint rule on [0,pi], normalized SU(2) class Haar measure (2/pi) sin(theta)^2 dtheta",
        "predicted_asymptotic_limit": limit_text,
        "results": results,
        "precision_and_cutoff_replay": audit,
        "regression_checks": regression,
    }
    text = json.dumps(output, indent=2, sort_keys=True) + "\n"
    if args.output is not None:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        with args.output.open("x", encoding="utf-8") as out:
            out.write(text)
    print(text, end="")
    if not regression["all_applicable_passed"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
