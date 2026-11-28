#!/usr/bin/env python3
"""Exact finite controls for the Gaussian orbit-observation note.

These controls do not prove an interacting Wilson estimate or an all-chaos theorem.
They use Fraction arithmetic and explicit Gaussian Wick moments. No sampling.
"""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations_with_replacement, permutations, product
import json
import hashlib
from pathlib import Path
import sys


PREDICATE_CHECKS = 0


def require(condition, label):
    global PREDICATE_CHECKS
    PREDICATE_CHECKS += 1
    if not condition:
        raise RuntimeError(label)


def transpose(a):
    return [list(x) for x in zip(*a)]


def mm(a, b):
    return [[sum((a[i][k] * b[k][j] for k in range(len(b))), F(0))
             for j in range(len(b[0]))] for i in range(len(a))]


def trace(a):
    return sum((a[i][i] for i in range(len(a))), F(0))


def scalar(a, s):
    return [[x * s for x in row] for row in a]


def det3(a):
    return sum((F((-1) ** sum(p[i] > p[j] for i in range(3) for j in range(i+1, 3)))
                * a[0][p[0]] * a[1][p[1]] * a[2][p[2]]
                for p in permutations(range(3))), F(0))


def main():
    output = {"scope": "exact finite controls; manuscript proves the infinite L2 bounds", "checks": {}}
    q = [[F(3, 5), F(-4, 5), F(0)], [F(4, 5), F(3, 5), F(0)], [F(0), F(0), F(1)]]
    eigen = [F(4, 5), F(1, 3), F(1, 5)]
    diagonal = [[eigen[i] if i == j else F(0) for j in range(3)] for i in range(3)]
    r = mm(mm(q, diagonal), transpose(q))
    u = [F(3, 5), F(4, 5), F(0)]
    witness = [[x*y for y in u] for x in u]
    require(mm(mm(r, witness), r) == scalar(witness, eigen[0] ** 2), 'control at source line 44')

    # Wick recurrence on 18 coordinates: three X vectors, three Y vectors.
    def covariance(i, j):
        end_i, flat_i = divmod(i, 9)
        end_j, flat_j = divmod(j, 9)
        row_i, color_i = divmod(flat_i, 3)
        row_j, color_j = divmod(flat_j, 3)
        if color_i != color_j:
            return F(0)
        if end_i == end_j:
            return F(row_i == row_j)
        return r[row_i][row_j]

    @lru_cache(None)
    def wick(indices):
        if not indices:
            return F(1)
        if len(indices) % 2:
            return F(0)
        return sum((covariance(indices[0], indices[j])
                    * wick(indices[1:j] + indices[j+1:])
                    for j in range(1, len(indices))), F(0))

    pairs = list(combinations_with_replacement(range(3), 2))
    # q_ij = X_i dot X_j minus its mean.
    k = []
    for i, j in pairs:
        row = []
        for ell, m in pairs:
            value = sum((wick(tuple(sorted((3*i+c, 3*j+c, 9+3*ell+d, 9+3*m+d))))
                         for c, d in product(range(3), repeat=2)), F(0))
            value -= F(9 * (i == j) * (ell == m))
            expected = 3 * (r[i][ell]*r[j][m] + r[i][m]*r[j][ell])
            require(value == expected, 'control at source line 78')
            row.append(value)
        k.append(row)
    coefficients = [u[i]*u[j]*(1 if i == j else 2) for i, j in pairs]
    gram_diagonal = [F(6 if i == j else 3) for i, j in pairs]
    for i in range(len(pairs)):
        require(sum((k[i][j]*coefficients[j] for j in range(len(pairs))), F(0)) == (
            eigen[0] ** 2 * gram_diagonal[i] * coefficients[i]), 'control at source line 84')
    variance = sum((gram_diagonal[i] * coefficients[i] ** 2 for i in range(len(pairs))), F(0))
    require(variance == 6, 'control at source line 87')
    output["checks"]["global_radial_witness"] = {"rho": str(eigen[0]), "orbit_norm": str(eigen[0]**2), "unnormalized_variance": str(variance), "quadratic_cross_entries_checked": len(pairs)**2}

    # Independent six-point Wick expansion of the oriented determinant.
    determinant_cross = F(0)
    for p, s in product(permutations(range(3)), repeat=2):
        sign_p = (-1) ** sum(p[i] > p[j] for i in range(3) for j in range(i+1, 3))
        sign_s = (-1) ** sum(s[i] > s[j] for i in range(3) for j in range(i+1, 3))
        coordinates = tuple(sorted(tuple(3*i+p[i] for i in range(3)) + tuple(9+3*i+s[i] for i in range(3))))
        determinant_cross += sign_p * sign_s * wick(coordinates)
    require(determinant_cross == 6 * det3(r), 'control at source line 97')
    output["checks"]["oriented_triple"] = {"cross_moment": str(determinant_cross), "normalized_eigenvalue": str(det3(r)), "degree": 3}

    # Proper rotations preserve Gram and oriented triples; reflection does not preserve the latter.
    field = [[F(1), F(2), F(0)], [F(0), F(1), F(3)], [F(2), F(0), F(1)]]
    gram = mm(field, transpose(field))
    oriented = det3(field)
    count = 0
    for p in permutations(range(3)):
        for signs in product((-1, 1), repeat=3):
            rotation = [[F(signs[i] if j == p[i] else 0) for j in range(3)] for i in range(3)]
            if det3(rotation) != 1:
                continue
            moved = mm(field, transpose(rotation))
            require(mm(moved, transpose(moved)) == gram and det3(moved) == oriented, 'control at source line 111')
            count += 1
    reflection = [[F(-1), F(0), F(0)], [F(0), F(1), F(0)], [F(0), F(0), F(1)]]
    reflected = mm(field, reflection)
    require(mm(reflected, transpose(reflected)) == gram, 'control at source line 115')
    require(det3(reflected) == -oriented != oriented, 'control at source line 116')
    output["checks"]["orbit_distinction"] = {"proper_rotations_checked": count, "gram_preserved_by_reflection": True, "oriented_triple_changes_sign": True}

    # Root's separate-anchor counterexample, exact quadratic and higher-chaos comparison.
    local_r = [[F(3, 8), F(1, 8)], [F(1, 8), F(3, 8)]]
    rho = F(1, 2)
    radial_eigenvalue = local_r[0][0] ** 2 + local_r[0][1] ** 2
    require(radial_eigenvalue == F(5, 32), 'control at source line 123')
    require(rho ** 4 == F(1, 16) < radial_eigenvalue < rho ** 2, 'control at source line 124')
    output["checks"]["separate_anchor_orbits"] = {"global_norm": str(rho**2), "local_norm": str(radial_eigenvalue), "remaining_radial_chaos_bound": str(rho**4)}

    # Physical lag doubling differs from squaring a compressed one-lag operator.
    fine_rates = [F(9, 10), F(3, 10)]
    rho_1 = sum(fine_rates) / 2
    rho_2 = sum((x*x for x in fine_rates), F(0)) / 2
    require(rho_1 == F(3, 5) and rho_2 == F(9, 20), 'control at source line 131')
    require(rho_2 ** 2 == F(81, 400) != rho_1 ** 4 == F(81, 625), 'control at source line 132')
    output["checks"]["physical_clock"] = {"orbit_norm_at_one_lag": str(rho_1**2), "orbit_norm_at_two_lags": str(rho_2**2), "incorrect_squared_compression": str(rho_1**4)}

    # Degree-one admission invalidates rho^2; no automatic factor two for the fine-detail bound.
    require(F(4, 5) > F(16, 25), 'control at source line 136')
    low, high = F(1, 10), F(1)
    fine_detail_required = 1 / (low + high)
    require(fine_detail_required == F(10, 11) > 1 / (2 * high), 'control at source line 139')
    output["checks"]["rejected_inferences"] = {"linear_mode_exceeds_orbit_norm": True, "fine_detail_cross_mode_lower_bound": str(fine_detail_required), "incorrect_half_constant": str(1/(2*high))}
    # An ergodic non-Gaussian endpoint law with exactly Gaussian marginals.
    # S = r I + (q-r) P_radius + (1-q) P_mean; these are Markov projections.
    linear, radial = F(1, 2), F(3, 4)
    weights = [linear, radial-linear, 1-radial]
    require(all(x >= 0 for x in weights) and sum(weights) == 1,
            "refresh law is a convex mixture of Markov kernels")
    radial_variance = F(6)
    refresh_cross = radial_variance * radial
    gaussian_cross = radial_variance * linear**2
    require(refresh_cross == F(9, 2) and gaussian_cross == F(3, 2),
            "fourth moments distinguish the laws at identical linear covariance")
    require(radial > linear**2 and radial < 1,
            "ergodic refresh defeats covariance-only orbit norm inference")
    output["checks"]["gaussian_marginals_are_insufficient"] = {
        "mixture_weights": list(map(str, weights)),
        "linear_canonical_correlation": str(linear),
        "refresh_orbit_norm": str(radial),
        "jointly_gaussian_orbit_norm": str(linear**2),
        "refresh_radial_cross_moment": str(refresh_cross),
        "gaussian_radial_cross_moment": str(gaussian_cross),
        "scope": "finite mixture identities; the note proves the all-lag semigroup"
    }
    # Centering is essential: constants retain norm one in every Markov example.
    require(F(1) > eigen[0]**2, "uncentered constants defeat rho-squared bound")
    output["checks"]["centering_required"] = {"constant_eigenvalue": "1"}
    output["predicate_checks"] = PREDICATE_CHECKS
    output["python_version"] = sys.version.split()[0]
    output["checker_sha256"] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    output["result"] = "PASS"
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
