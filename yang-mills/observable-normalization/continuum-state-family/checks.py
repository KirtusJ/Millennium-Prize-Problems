#!/usr/bin/env python3
"""Exact arithmetic and negative controls; not a Yang--Mills or Lean check."""
from fractions import Fraction as F
import json
import math


def report():
    # Gamma(8) Laplace values at the integer multiples used in the note.
    q = {k: F(1, (1 + k) ** 8) for k in range(5)}
    j = q[1] - q[2]
    d = q[2] - 2 * q[3] + q[4]
    assert j > 0 and j * j <= d <= j / 4 and d <= F(1, 16)
    assert d == F(10452100223, 83980800000000)

    # Expansion of (t+a)^-8: a constant and linear term cancel;
    # coefficient at t^-10 is binomial(9,2)*(3^2-2*4^2+5^2)=72.
    assert 1 - 2 + 1 == 0
    assert 3 - 2 * 4 + 5 == 0
    tail = math.comb(9, 2) * (3 * 3 - 2 * 4 * 4 + 5 * 5)
    assert tail == 72

    # Exact finite-prefix gapless example. T_n=n/(n+1), H_n=-log(T_n).
    prefixes = []
    for m in [1, 2, 10, 100, 1000]:
        transfer = [F(n, n + 1) for n in range(1, m + 1)]
        weights = [(x - x * x) ** 2 for x in transfer]
        assert all(x > 0 for x in weights)
        rho = max(transfer)
        assert rho == F(m, m + 1) and rho < 1
        prefixes.append({
            "dimension": m,
            "largest_transfer_eigenvalue_exact": str(rho),
            "finite_subspace_gap": math.log1p(1 / m),
            "smallest_filtered_gram_diagonal_exact": str(min(weights)),
        })

    # A negative control for the claim "positive averaged quadratic form
    # implies positive in every phase." Both phases have positive mass.
    phase_values = [F(-1), F(3)]
    assert sum(phase_values) / 2 == 1 and min(phase_values) < 0
    return {
        "status": "passed",
        "scope": "Exact spectral algebra and counterexamples only; no Yang--Mills cutoff data.",
        "gamma8_positive_contrast_exact": str(j),
        "gamma8_filtered_norm_fraction_exact": str(d),
        "gamma8_filtered_norm_fraction_decimal": float(d),
        "gamma8_long_time_coefficient_without_r10_over_c8": tail,
        "gapless_finite_prefixes": prefixes,
        "indefinite_phase_average_counterexample": {
            "values": [str(x) for x in phase_values], "equal_weight_average": "1"
        },
        "not_checked": [
            "A fresh Lean build or imported proof audit",
            "Yang--Mills numerical coefficients or Wilson simulations",
            "A cutoff error rate or uniform infrared spectral bound",
        ],
    }


if __name__ == "__main__":
    print(json.dumps(report(), indent=2) + "\n", end="")
