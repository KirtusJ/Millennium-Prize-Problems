"""Exact rational check of the proposed 1+1 numerical corrections.

This is a new bounded audit calculation, not a replay of the upstream
representation scan. Positive Taylor sums and geometric tails enclose exp;
all comparisons below use fractions. No floating-point arithmetic is used.
"""
from fractions import Fraction as Q
import json


def exp_bounds(x, degree=64):
    assert 0 <= x < degree + 2
    term = total = Q(1)
    for k in range(1, degree + 1):
        term *= x / k
        total += term
    omitted = term * x / (degree + 1)
    return total, total + omitted / (1 - x / (degree + 2))


def negative_exp_bounds(x):
    low, high = exp_bounds(x)
    return 1 / high, 1 / low


def cosh_bounds(x):
    low, high = exp_bounds(x)
    return (low + 1 / high) / 2, (high + 1 / low) / 2


def gap_bound_is_above(b, coefficient):
    r = 2 * b + b * b
    return cosh_bounds(4 * coefficient)[1] < 1 / r


def certify():
    e1 = Q(48, 35)
    e2 = e1 + Q(80, 37)
    e3 = e2 + Q(112, 39)
    assert Q(112, 39) < Q(7, 2) < Q(144, 41)
    # From the fourth increment onward, every increment is at least 7/2.
    tail_upper = (negative_exp_bounds(e1)[1]
                  + negative_exp_bounds(e2)[1]
                  + negative_exp_bounds(e3)[1]
                  / (1 - negative_exp_bounds(Q(7, 2))[1]))
    assert tail_upper < Q(28465, 100000) < Q(2847, 10000)
    declared_b = Q(2847, 10000)
    assert gap_bound_is_above(declared_b, Q(2487, 10000))
    declared_r = 2 * declared_b + declared_b * declared_b
    assert cosh_bounds(4 * Q(2489, 10000))[0] > 1 / declared_r
    assert gap_bound_is_above(Q(28465, 100000), Q(2488, 10000))
    scale = 10**12
    tail_ceiling = (tail_upper.numerator * scale + tail_upper.denominator - 1) // tail_upper.denominator
    return {
        "arithmetic": "fractions; outward exponential Taylor bounds",
        "taylor_degree": 64,
        "tail_upper_rounded_up_at_1e12": tail_ceiling,
        "tail_upper_scale": scale,
        "certified_B_upper": "0.28465",
        "declared_B": "0.2847",
        "declared_B_certified_coefficient_lower": "0.2487",
        "declared_B_analytic_coefficient_strictly_below": "0.2489",
        "sharper_B_certified_coefficient_lower": "0.2488",
        "scope": "bounds on the displayed analytic certificate; not an upper bound on the true spectral gap",
        "all_assertions": True,
    }


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    print(json.dumps(certify(), indent=2))
