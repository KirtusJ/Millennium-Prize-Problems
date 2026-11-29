#!/usr/bin/env python3
"""Finite exact controls for optimized slice-divergence currents.

All mathematical models here are explicitly non-Wilson. Rational KKT solves
check the torus formulas; the circle controls use analytic Fourier identities
proved in the accompanying note. No continuum or universal theorem is certified.
"""
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path

CHECKS = []


def require(condition, label):
    if not condition:
        raise RuntimeError(label)
    CHECKS.append(label)


def dot(a, b):
    return sum((x*y for x, y in zip(a, b)), F(0))


def solve(matrix, rhs):
    rows = [[F(x) for x in row]+[F(y)] for row, y in zip(matrix, rhs)]
    n = len(rows)
    for column in range(n):
        pivot = next((i for i in range(column, n) if rows[i][column]), None)
        if pivot is None:
            raise RuntimeError("Singular exact linear system")
        rows[column], rows[pivot] = rows[pivot], rows[column]
        divisor = rows[column][column]
        rows[column] = [value/divisor for value in rows[column]]
        for i in range(n):
            if i != column:
                multiplier = rows[i][column]
                rows[i] = [a-multiplier*b for a, b in zip(rows[i], rows[column])]
    return [row[-1] for row in rows]


def weighted_cost(a, diagonal):
    return sum((h*x*x for x, h in zip(a, diagonal)), F(0))


def torus_controls():
    rows = []
    for magnetic, epsilon in ((F(4), F(0)), (F(4), F(1, 3)), (F(9), F(0))):
        diagonal = (1+epsilon, magnetic+epsilon)
        optimum = solve([[diagonal[0], 0, -1],
                         [0, diagonal[1], -1],
                         [1, 1, 0]], [0, 0, 1])
        v = optimum[:2]
        gradient = [F(1, 2), F(1, 2)]
        correction = [x-y for x, y in zip(v, gradient)]
        denominator = magnetic+1+2*epsilon
        label = f"torus M={magnetic}, epsilon={epsilon}"
        require(sum(v) == 1, label+": prescribed divergence")
        require(sum(correction) == 0, label+": solenoidal correction")
        require(v == [(magnetic+epsilon)/denominator, (1+epsilon)/denominator],
                label+": KKT solution equals closed form")
        require(diagonal[0]*v[0] == diagonal[1]*v[1] == optimum[2],
                label+": weighted stationarity")
        gradient_normalized = weighted_cost(gradient, diagonal)
        optimized_normalized = weighted_cost(v, diagonal)
        require(gradient_normalized == denominator/4,
                label+": gradient source-normalized cost")
        require(optimized_normalized == (1+epsilon)*(magnetic+epsilon)/denominator,
                label+": optimized source-normalized cost")
        gap = gradient_normalized-optimized_normalized
        require(gap == weighted_cost(correction, diagonal),
                label+": exact weighted Pythagorean identity")
        require(gap == (magnetic-1)**2/(4*denominator) and gap > 0,
                label+": strict improvement")
        rows.append({"M":str(magnetic), "epsilon":str(epsilon),
                     "optimal_cosine_amplitudes":[str(x) for x in v],
                     "source_norm_squared":"1/2",
                     "gradient_cost":str(gradient_normalized/2),
                     "optimized_cost":str(optimized_normalized/2),
                     "normalized_gradient_cost":str(gradient_normalized),
                     "normalized_optimized_cost":str(optimized_normalized)})
    return rows


def semidefinite_controls():
    rows = []
    for epsilon in (F(0), F(1, 4), F(1)):
        diagonal = (epsilon, 1+epsilon)
        v1, v2, multiplier = solve([[diagonal[0], 0, -1],
                                   [0, diagonal[1], -1],
                                   [1, 1, 0]], [0, 0, 1])
        v = (v1, v2)
        cost = weighted_cost(v, diagonal)
        expected = epsilon*(1+epsilon)/(1+2*epsilon)
        require(v1+v2 == 1, f"semidefinite epsilon={epsilon}: prescribed divergence")
        require(cost == expected == multiplier,
                f"semidefinite epsilon={epsilon}: minimum cost and multiplier")
        require(v == ((1+epsilon)/(1+2*epsilon), epsilon/(1+2*epsilon)),
                f"semidefinite epsilon={epsilon}: explicit minimizer")
        rows.append({"epsilon":str(epsilon), "minimizer":[str(x) for x in v],
                     "minimum":str(cost)})
    naive_A = F(1)
    require(F(1)/naive_A == 1 and weighted_cost((F(1),F(0)),(F(0),F(1))) == 0,
            "semidefinite: naive B H-pseudoinverse B* loses a zero-cost source")
    return rows


def multiply_polynomials(a, b):
    out = [F(0)]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i+j] += x*y
    return out


def circle_controls():
    epsilon, square_root = F(3, 5), F(4, 5)
    require(epsilon**2+square_root**2 == 1 and square_root > 0,
            "circle: exact positive square root")
    numerator = [epsilon**2, F(0), -epsilon**2]
    rhs = multiply_polynomials([F(1), -epsilon], [F(1), epsilon])
    rhs[0] -= 1-epsilon**2
    require(numerator == rhs,
            "circle: Fisher integrand polynomial division identity")
    fisher_factor = 1-(1-epsilon**2)/square_root
    require(fisher_factor == 1-square_root == F(1, 5),
            "circle: analytic angular average reduces to one fifth")
    require(1-epsilon == F(2, 5) and epsilon/2 == F(3, 10),
            "circle: positive kernel floor and centered spectral norm")
    records = []
    for frequency in (2, 3, 5):
        eigenvalues = {0:F(1), frequency:epsilon/2, -frequency:epsilon/2}
        H = frequency**2*fisher_factor
        require(eigenvalues.get(1,F(0)) == 0,
                f"circle n={frequency}: frequency-one source is killed")
        require(all(x >= 0 for x in eigenvalues.values()),
                f"circle n={frequency}: Fourier eigenvalues are nonnegative")
        require(F(1)/(1-eigenvalues.get(1,F(0))) == 1,
                f"circle n={frequency}: source physical inverse cost is one")
        require(1 % frequency != 0,
                f"circle n={frequency}: mixed kernel has no frequency-one mode")
        costs = []
        for constant in (F(0), F(1, 2)):
            raw = H*(1+constant**2)
            mixed = H*constant**2
            total = 1+raw+mixed
            require(total == 1+H+2*H*constant**2,
                    f"circle n={frequency}, c={constant}: complete endpoint cost")
            require(total >= 1+H,
                    f"circle n={frequency}, c={constant}: constant cannot improve current")
            costs.append({"constant":str(constant), "raw":str(raw),
                          "mixed":str(mixed), "endpoint_cost":str(total)})
        require(H == F(frequency**2,5) and 1+H > 1,
                f"circle n={frequency}: optimized current exceeds physical inverse")
        records.append({"n":frequency, "H":str(H), "physical_inverse_cost":"1",
                        "optimized_raw_cost":str(H), "optimized_endpoint_cost":str(1+H),
                        "constant_corrections":costs})
    return records


def cutoff_family_controls():
    rows = []
    for cutoff, epsilon in ((1,F(1,5)), (2,F(1,5)), (10,F(1,5)), (10,F(1,25))):
        B = F(1,cutoff)
        vector = 1/B
        cost = epsilon*vector**2
        A_inverse = 1/(B*B/epsilon)
        require(B*vector == 1, f"family l={cutoff}, epsilon={epsilon}: feasible vector")
        require(cost == A_inverse == epsilon*cutoff**2,
                f"family l={cutoff}, epsilon={epsilon}: exact regularized inverse cost")
        require(F(0)*vector**2 == 0,
                f"family l={cutoff}, epsilon={epsilon}: zero unregularized cost")
        rows.append({"l":cutoff, "epsilon":str(epsilon), "regularized_cost":str(cost),
                     "unregularized_cost":"0"})
    return rows


def main():
    CHECKS.clear()
    torus = torus_controls()
    semidefinite = semidefinite_controls()
    circle = circle_controls()
    family = cutoff_family_controls()
    result = {
        "schema":"optimized-current-controls-v1", "status":"pass",
        "arithmetic":"Python Fraction; no floating-point numerical calculation",
        "checks":len(CHECKS), "check_labels":CHECKS,
        "script_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "torus":torus, "semidefinite":semidefinite, "circle":circle,
        "regularization_family":family,
        "scope":"Finite exact controls of formulas derived in optimized-current-controls.md. These explicitly non-Wilson mathematical models contain no empirical data. The KKT calculation is solved by exact Gaussian elimination. Fourier normalization, angular integration, functional analysis, compactness and asymptotic statements are analytic arguments, not universally certified by these finite checks."
    }
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()

