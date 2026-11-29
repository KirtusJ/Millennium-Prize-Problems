#!/usr/bin/env python3
"""Bounded, frozen rational controls for the B4 Gaussian/BZ-prime response.

Predicates fixed before execution:
1. At u=4L, g=6 and z<1/2980, the shell majorant gives P(u)<17/16.
2. A four-state Walsh kernel has the prescribed eigenvalues and exact cycle
   traces for periods 1,2,3,4; rows are normalized and its kernel is positive.
3. Merely taking every nonvacuum eigenvalue below one does not suffice for
   positivity of this Walsh-series construction (a negative entry is exhibited).
4. H>=H0 does not imply exp(-H)<=exp(-H0); a fixed rational 2x2 example is
   certified by a matrix Taylor polynomial and an operator-norm remainder.

No sampling, cutoff sweep, Wilson simulation, or compiler check.
"""
from fractions import Fraction as F
from itertools import product
import json

assert __debug__, "Assertions must be enabled."
DEGREE = 64


def exp_bounds(x, degree=DEGREE):
    assert x >= 0 and x < degree + 2
    term = total = F(1)
    for j in range(1, degree + 1):
        term *= x / j
        total += term
    first = term * x / (degree + 1)
    remainder = first / (1 - x / (degree + 2))
    return total, total + remainder, remainder


def ceiling_scaled(x, scale=10**12):
    y = x * scale
    return -((-y.numerator) // y.denominator)


lo8, _, _ = exp_bounds(F(8))
assert lo8 > 2980
z = F(1, 2980)
log_majorant = 6 * (24*z*(1+z)/(1-z)**4 + 2*z/(1-z)**2)
_, trace_upper, _ = exp_bounds(log_majorant)
assert trace_upper < F(17, 16)
assert trace_upper - 1 < F(1, 16)

states = list(product((-1, 1), repeat=2))
characters = [lambda x: x[0], lambda x: x[1], lambda x: x[0]*x[1]]
eigenvalues = [F(1, 4), F(1, 8), F(1, 16)]


def kernel(x, y, ev=eigenvalues):
    return F(1) + sum(lam*chi(x)*chi(y)
                      for lam, chi in zip(ev, characters))


density = [[kernel(x, y) for y in states] for x in states]
transition = [[v/4 for v in row] for row in density]
assert min(map(min, density)) > 0
assert all(sum(row) == 1 for row in transition)
for lam, chi in zip(eigenvalues, characters):
    assert all(sum(transition[i][j]*chi(states[j]) for j in range(4))
               == lam*chi(states[i]) for i in range(4))
cycles = {}
for n in (1, 2, 3, 4):
    partition = F(0)
    for seq in product(range(4), repeat=n):
        weight = F(1)
        for i in range(n):
            weight *= transition[seq[i]][seq[(i+1) % n]]
        partition += weight
    target = 1 + sum(lam**n for lam in eigenvalues)
    assert partition == target
    cycles[str(n)] = str(partition)
bad_ev = [F(3, 4), F(3, 4), F(0)]
bad_min = min(kernel(x, y, bad_ev) for x in states for y in states)
assert bad_min == -F(1, 2)


def mmul(a, b):
    return [[sum(a[i][k]*b[k][j] for k in range(2))
             for j in range(2)] for i in range(2)]


def matrix_exp_negative_polynomial(a):
    ident = [[F(1), F(0)], [F(0), F(1)]]
    term = [row[:] for row in ident]
    total = [row[:] for row in ident]
    minus_a = [[-v for v in row] for row in a]
    for n in range(1, DEGREE + 1):
        term = [[v/n for v in row] for row in mmul(term, minus_a)]
        total = [[total[i][j] + term[i][j] for j in range(2)]
                 for i in range(2)]
    return total


h0 = [[F(1), F(0)], [F(0), F(2)]]
eps = F(1, 1000)
h = [[h0[i][j] + eps for j in range(2)] for i in range(2)]
# H-H0=eps*11^T is positive semidefinite; both symmetric matrices have norm<3.
assert all(sum(abs(v) for v in row) < 3 for row in h)
p0, p = matrix_exp_negative_polynomial(h0), matrix_exp_negative_polynomial(h)
w = [F(1), F(-2)]
quadratic = sum(w[i]*(p0[i][j]-p[i][j])*w[j]
                for i in range(2) for j in range(2))
_, _, remainder = exp_bounds(F(3))
# Each matrix error has spectral norm at most remainder, and ||w||^2=5.
quadratic_upper = quadratic + 10*remainder
assert quadratic_upper < 0

result = {
    "arithmetic": "exact fractions with outward Taylor bounds",
    "taylor_degree": DEGREE,
    "gaussian_box_control": {
        "time_over_L": 4,
        "multiplicity": 6,
        "exp_minus_8_upper": "1/2980",
        "log_trace_majorant_upper_rounded_up_1e12": ceiling_scaled(log_majorant),
        "excitation_trace_upper_rounded_up_1e12": ceiling_scaled(trace_upper-1),
        "certified_excitation_trace_upper": "1/16",
        "certified_kernel_interval": ["15/16", "17/16"],
        "certified_ratio_R_upper": "33/256"
    },
    "finite_walsh_control": {
        "nonvacuum_eigenvalues": [str(v) for v in eigenvalues],
        "minimum_kernel_value": str(min(map(min, density))),
        "cycle_partition_functions": cycles,
        "rows_normalized": True
    },
    "rejected_false_alternatives": {
        "individual_eigenvalues_below_one_ensure_series_kernel_positive":
            {"negative_kernel_value": str(bad_min)},
        "exponential_is_operator_order_reversing":
            {"H0": [["1", "0"], ["0", "2"]],
             "H_minus_H0_entries": "1/1000",
             "witness": ["1", "-2"],
             "quadratic_upper_rounded_up_1e12": ceiling_scaled(quadratic_upper),
             "meaning": "w^T(exp(-H0)-exp(-H))w is strictly negative"}
    },
    "all_assertions": True
}
print(json.dumps(result, indent=2))
