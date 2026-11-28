#!/usr/bin/env python3
"""Exact generator controls for the continuous diffusion countermodel.

The analytic semigroup argument, not this finite polynomial panel, proves
the all-time and all-L2 statements. Uses only the Python standard library.
"""
from fractions import Fraction as F
from itertools import combinations, product
import hashlib
import json
from pathlib import Path
import sys


CHECKS = 0
ZERO = (0, 0, 0)


def require(condition, label):
    global CHECKS
    CHECKS += 1
    if not condition:
        raise RuntimeError(label)


def add(*polys):
    result = {}
    for poly in polys:
        for exponent, coefficient in poly.items():
            result[exponent] = result.get(exponent, F(0)) + coefficient
    return {e: c for e, c in result.items() if c}


def scale(poly, factor):
    return {e: factor*c for e, c in poly.items() if factor*c}


def derivative(poly, axis):
    result = {}
    for exponent, coefficient in poly.items():
        if exponent[axis]:
            other = list(exponent)
            other[axis] -= 1
            result[tuple(other)] = exponent[axis]*coefficient
    return result


def multiply_coordinate(poly, axis):
    result = {}
    for exponent, coefficient in poly.items():
        other = list(exponent)
        other[axis] += 1
        result[tuple(other)] = coefficient
    return result


def ou(poly):
    return add(*(add(scale(derivative(derivative(poly, i), i), -1),
                     multiply_coordinate(derivative(poly, i), i))
                 for i in range(3)))


def rotation(poly, i, j):
    return add(multiply_coordinate(derivative(poly, j), i),
               scale(multiply_coordinate(derivative(poly, i), j), -1))


def casimir(poly):
    return scale(add(*(rotation(rotation(poly, i, j), i, j)
                       for i, j in combinations(range(3), 2))), F(-1, 2))


def nonnegative_generator(poly, alpha):
    return add(scale(ou(poly), alpha), scale(casimir(poly), 1-alpha))


def ito_generator(poly, alpha):
    # Diffusion matrix a(x)=alpha*I+(1-alpha)/2*(|x|^2*I-x*x^T).
    # The probabilistic generator is sum a_ij*d_i*d_j - x dot grad.
    terms = []
    for i in range(3):
        terms.append(scale(multiply_coordinate(derivative(poly, i), i), -1))
        terms.append(scale(derivative(derivative(poly, i), i), alpha))
        for k in range(3):
            second = derivative(derivative(poly, i), i)
            terms.append(scale(multiply_coordinate(multiply_coordinate(second, k), k),
                               (1-alpha)/2))
        for j in range(3):
            second = derivative(derivative(poly, i), j)
            terms.append(scale(multiply_coordinate(multiply_coordinate(second, i), j),
                               -(1-alpha)/2))
    return add(*terms)


def main():
    coordinates = [{tuple(int(k == i) for k in range(3)): F(1)} for i in range(3)]
    radius = add(*(multiply_coordinate(p, i) for i, p in enumerate(coordinates)))
    centered_radius = add(radius, {ZERO: F(-3)})
    traceless_quadratic = add(multiply_coordinate(coordinates[0], 0),
                             scale(multiply_coordinate(coordinates[1], 1), -1))
    for coordinate in coordinates:
        require(ou(coordinate) == coordinate, "OU linear rate is one")
        require(casimir(coordinate) == coordinate, "normalized angular linear rate is one")
        require(casimir(coordinate) != scale(coordinate, 2), "reject doubled Casimir factor")
    require(not casimir(centered_radius), "angular diffusion preserves radius")
    require(ou(centered_radius) == scale(centered_radius, 2), "OU radial rate is two")
    require(casimir(traceless_quadratic) == scale(traceless_quadratic, 3),
            "degree-two spherical harmonic has angular rate three")

    monomials = [{e: F(1)} for e in product(range(5), repeat=3) if sum(e) <= 4]
    for poly in monomials:
        require(ou(casimir(poly)) == casimir(ou(poly)), "finite OU/angular commutation control")
    parameters = [F(0), F(1, 7), F(1, 2), F(1)]
    for alpha in parameters:
        for coordinate in coordinates:
            require(nonnegative_generator(coordinate, alpha) == coordinate,
                    "every alpha retains the same linear decay")
        require(nonnegative_generator(centered_radius, alpha) == scale(centered_radius, 2*alpha),
                "radial rate changes with alpha")
        for poly in monomials:
            require(ito_generator(poly, alpha) == scale(nonnegative_generator(poly, alpha), -1),
                    "Ito drift and covariance agree with the negative generator")
    require(nonnegative_generator(centered_radius, F(1, 7)) != scale(centered_radius, 2),
            "reject covariance-only inference of OU radial rate")
    require(not nonnegative_generator(centered_radius, F(0)),
            "excluded alpha-zero endpoint conserves radius")
    require(all(nonnegative_generator(p, F(1)) == ou(p) for p in monomials),
            "alpha-one endpoint is exactly OU on the finite control panel")
    print(json.dumps({
        "result": "PASS",
        "scope": "finite exact polynomial generator controls; no diffusion simulation or universal proof",
        "source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "python_version": sys.version.split()[0],
        "predicate_checks": CHECKS,
        "monomials_through_total_degree_four": len(monomials),
        "alpha_controls": list(map(str, parameters)),
        "linear_rate": "1",
        "radial_rate": "2*alpha",
        "angular_traceless_quadratic_rate": "3",
        "rejected_alternatives": ["doubled angular generator", "alpha-independent radial rate"],
        "excluded_endpoint": "alpha=0 conserves radius and is not ergodic"
    }, indent=2))


if __name__ == "__main__":
    main()
