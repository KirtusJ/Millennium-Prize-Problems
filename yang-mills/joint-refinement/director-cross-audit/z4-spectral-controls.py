"""Small decisive controls for the pinned Z4 spectral audit.

Standard-library only. Exact fractions test support and slab reversibility;
80-digit Decimal arithmetic diagnoses printed lower-bound rounding. This is
not a rerun of S16 and not an interval-arithmetic certificate.
"""
from fractions import Fraction as F
from decimal import Decimal as D, localcontext
import json


def mm(a, b):
    return [[sum((x * y for x, y in zip(row, col)), F(0))
             for col in zip(*b)] for row in a]


def mpow(a, n):
    out = [[F(i == j) for j in range(len(a))] for i in range(len(a))]
    for _ in range(n):
        out = mm(out, a)
    return out


P = [[F(3, 4), F(1, 4)], [F(1, 4), F(3, 4)]]
states = [(0, 0), (0, 1), (1, 0), (1, 1)]
mu = [F(1, 2) * P[a][b] for a, b in states]
K = [[P[b][c] * P[c][d] for c, d in states] for a, b in states]
assert all(sum(row) == 1 for row in K)
assert [sum(mu[i] * K[i][j] for i in range(4)) for j in range(4)] == mu
forward, reverse = mu[0] * K[0][1], mu[1] * K[1][0]
assert (forward, reverse, forward - reverse) == (F(9, 128), F(3, 128), F(3, 64))
Jlast = [[F(b == x) for x in range(2)] for a, b in states]
Jfirst_star = [[F(a == x) * P[a][b] for a, b in states] for x in range(2)]
for n in range(1, 5):
    assert mpow(K, n) == mm(mm(Jlast, mpow(P, 2 * n - 1)), Jfirst_star)

# Positive definite, irreducible, nonnegative kernel with one missing pair.
L = [[F(1), F(1), F(0)], [F(1), F(4), F(1)], [F(0), F(1), F(1)]]
z1 = sum(L[i][i] for i in range(3))
z2 = sum(x * x for row in L for x in row)
weighted_zero = sum(L[i][i] * L[j][j] for i in range(3) for j in range(3) if L[i][j] == 0)
inverse_mean = sum(L[i][i] * L[j][j] for i in range(3) for j in range(3) if L[i][j] != 0) / z2
ratio = z1 * z1 / z2
assert (z1, z2, ratio, inverse_mean, weighted_zero / z2) == (6, 22, F(18, 11), F(17, 11), F(1, 11))
assert ratio - 1 < 1
# Leading principal minors 1, 3, 2 prove positive definiteness.
assert L[0][0] == 1
assert L[0][0] * L[1][1] - L[0][1] ** 2 == 3
det = L[0][0] * (L[1][1] * L[2][2] - L[1][2] * L[2][1]) - L[0][1] * (L[1][0] * L[2][2] - L[1][2] * L[2][0])
assert det == 2

# The old largest-positive-eigenvalue wording fails for diag(1,-2), n=2.
old_R = F(25, 17) - 1
assert old_R == F(8, 17)
assert 2 * F(1, 4) == old_R * (1 + F(1, 4) ** 2)

with localcontext() as ctx:
    ctx.prec = 80
    def gap_from_B(b):
        r = 2 * b + b * b
        return (((1 + (1 - r * r).sqrt()) / r).ln() / 4)
    e1 = D(48) / 35
    e2 = e1 + D(80) / 37
    e3 = e2 + D(112) / 39
    tail_bound = (-e1).exp() + (-e2).exp() + (-e3).exp() / (1 - (-D('3.5')).exp())
    declared_gap = gap_from_B(D('0.2847'))
    tighter_gap = gap_from_B(tail_bound)
    assert D('0.2487') < declared_gap < D('0.2489')
    assert D('0.2488') < tighter_gap < D('0.2489')
    assert tail_bound < D('0.2847')
    result = {
        'slab': {
            'states': states, 'P': P, 'stationary_mu': mu, 'K': K,
            'forward_flux_00_01': forward, 'reverse_flux_01_00': reverse,
            'balance_defect': forward - reverse,
            'factorization_verified_n': [1, 2, 3, 4],
            'factorization_exponent_m2': '2*n-1',
        },
        'support': {'kernel': L, 'leading_principal_minors': [1, 3, 2],
                    'Z1': z1, 'Z2': z2, 'ratio': ratio, 'R': ratio - 1,
                    'inverse_crossratio_mean': inverse_mean,
                    'missing_mass_term': weighted_zero / z2},
        'old_spectral_radius_countercontrol': {'spectrum': [1, -2], 'n': 2,
                                              'R': old_R, 'claimed_bound': F(1, 4),
                                              'actual_other_modulus_to_n': 4},
        'twod_rounding': {'declared_B': D('0.2847'),
                          'resulting_certified_gap_coefficient': declared_gap,
                          'three_term_geometric_tail_B': tail_bound,
                          'gap_from_three_term_bound': tighter_gap,
                          'increment_at_k3': D(112) / 39,
                          'increment_at_k4': D(144) / 41,
                          'outward_lower_bounds': {'declared_B': '0.2487',
                                                  'tighter_B': '0.2488'}},
        'status': 'All exact assertions and high-precision diagnostic comparisons passed',
    }
    print(json.dumps(result, indent=2, default=str))
