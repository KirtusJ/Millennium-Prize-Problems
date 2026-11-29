#!/usr/bin/env python3
"""A bounded rational control for the accompanying analytic Gaussian note.

This checks five stipulated Hermite blocks and selected normalization facts.
It does not certify the all-source, domain, or strict-integral arguments.
"""

from fractions import Fraction as Q
from hashlib import sha256
import json
from pathlib import Path
import sys


records = []


def encode(value):
    if isinstance(value, Q):
        return str(value)
    if isinstance(value, (list, tuple)):
        return [encode(item) for item in value]
    if isinstance(value, dict):
        return {str(key): encode(item) for key, item in value.items()}
    return value


def check(name, observed, expected):
    records.append({
        "name": name,
        "observed": encode(observed),
        "expected": encode(expected),
        "passed": observed == expected,
    })


def product(values):
    result = Q(1)
    for value in values:
        result *= value
    return result


def block(qs, alpha):
    s = product(q ** power for q, power in zip(qs, alpha))
    metric = [(q * q + s) / (1 - q * q) for q in qs]
    d = 1 / sum((Q(power) / m for power, m in zip(alpha, metric)), Q(0))
    # Unnormalized probabilists' Hermites: B_i H_(alpha-e_i) = H_alpha.
    # Dividing the field norm by ||H_alpha||^2 introduces 1/alpha_i.
    coeff = [Q(power) * d / m for power, m in zip(alpha, metric)]
    objective = sum((c * c * m / power
                     for c, m, power in zip(coeff, metric, alpha)
                     if power), Q(0))
    stationarity = [c * m / power
                    for c, m, power in zip(coeff, metric, alpha)
                    if power]
    return s, d, coeff, objective, stationarity


fixtures = [
    ("linear", (Q(1, 3),), (1,), Q(1, 2)),
    ("heterogeneous_quadratic", (Q(1, 3), Q(2, 3)), (1, 1), Q(2, 7)),
    ("equal_q_degree_three", (Q(1, 3),) * 3, (1, 1, 1), Q(1, 18)),
    ("one_coordinate_quartic", (Q(1, 3),), (4,), Q(5, 144)),
    ("maximal_q_quadratic", (Q(2, 3),), (2,), Q(4, 5)),
]

values = {}
for name, qs, alpha, expected in fixtures:
    s, d, coeff, objective, stationarity = block(qs, alpha)
    values[name] = (s, d)
    check(name + ":multiplier", d, expected)
    check(name + ":divergence_constraint", sum(coeff, Q(0)), Q(1))
    check(name + ":weighted_stationarity", stationarity, [d] * len(stationarity))
    check(name + ":source_normalized_objective", objective, d)

s, d = values["heterogeneous_quadratic"]
check("heterogeneous_quadratic:physical_floor_equality", d, s / (1 - s))
s, d = values["equal_q_degree_three"]
check("determinant:physical_floor", s / (1 - s), Q(1, 26))
check("determinant:raw_restriction_gap", d - s / (1 - s), Q(2, 117))
s, d = values["one_coordinate_quartic"]
check("quartic:physical_floor", s / (1 - s), Q(1, 80))
check("quartic:raw_restriction_gap", d - s / (1 - s), Q(1, 45))

# Exact moments of t = |X|^2 for three independent standard normal coordinates.
moments = [Q(1)]
for degree in range(1, 5):
    moments.append(moments[-1] * (3 + 2 * (degree - 1)))

check("quartic:centering", moments[2] - 10 * moments[1] + 15, Q(0))
check("quartic:squared_normalization",
      moments[4] - 20 * moments[3] + 130 * moments[2] - 300 * moments[1] + 225,
      Q(120))

# For V = (t-5)x, B V = (t-3)(t-5) - 2t.
check("quartic:divergence_coefficients",
      (Q(15), Q(-3 - 5 - 2), Q(1)),
      (Q(15), Q(-10), Q(1)))

def quartic(t):
    return t * t - 10 * t + 15


q = Q(1, 3)
t0, t1 = Q(0), Q(5)  # x=0, y=(1,2,0) are rational-coordinate fixtures.
check("quartic:critical_endpoint_data",
      (quartic(t0), quartic(t1), t0 * (t0 - 5) ** 2, t1 * (t1 - 5) ** 2),
      (Q(15), Q(-10), Q(0), Q(0)))
current = quartic(t0) - quartic(t1)
optimal_pair_current = current / (1 - q ** 4)
residual = current - optimal_pair_current
check("quartic:unnormalized_conditioned_residual_at_fixture", residual, Q(-5, 16))
check("quartic:normalized_residual_square_at_fixture", residual * residual / 120, Q(5, 6144))

passed = sum(item["passed"] for item in records)
result = {
    "scope": "Five rational Hermite blocks and selected analytic-control normalizations; not a universal proof or simulation.",
    "arithmetic": "fractions.Fraction only; no floating-point or stochastic calculations",
    "source_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
    "checks": records,
    "summary": {"total": len(records), "passed": passed, "failed": len(records) - passed},
}
print(json.dumps(result, indent=2, sort_keys=True))
sys.exit(0 if passed == len(records) else 1)
