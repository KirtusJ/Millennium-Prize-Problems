#!/usr/bin/env python3
"""Bounded exact arithmetic controls for the prescribed cycle-weight note.

The finite fixtures check normalizations, transport conventions, cross-term
signs, and polynomial identities. They do not prove the universal curvature,
Perron, stochastic-comparison, or asymptotic covariance theorems.
"""

from fractions import Fraction as F
import hashlib
import json
from math import factorial
from pathlib import Path
import platform


CHECKS = []
ZERO = (F(0), F(0), F(0), F(0))
ONE = (F(1), F(0), F(0), F(0))
AXIS = (F(0), F(0), F(0), F(1))


def require(condition, label):
    """Failure remains active under python -O."""
    if not condition:
        raise RuntimeError(label)
    CHECKS.append(label)


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def scale(t, a):
    return tuple(t * x for x in a)


def dot(a, b):
    return sum((x * y for x, y in zip(a, b)), F(0))


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1],
            a[2] * b[0] - a[0] * b[2],
            a[0] * b[1] - a[1] * b[0])


def conj(a):
    return (a[0], -a[1], -a[2], -a[3])


def mul(a, b):
    w, x, y, z = a
    r, s, t, u = b
    return (w*r-x*s-y*t-z*u, w*s+x*r+y*u-z*t,
            w*t-x*u+y*r+z*s, w*u+x*t-y*s+z*r)


def holonomy(links):
    out = ONE
    for link in links:
        out = mul(out, link)
    return out


def rational_unit(parameters):
    """Stereographic rational unit quaternion; no square roots or rounding."""
    t = tuple(F(value) for value in parameters)
    norm2 = dot(t, t)
    denominator = 1 + norm2
    return ((1 - norm2) / denominator,
            *(2 * value / denominator for value in t))


def jet_product(left, right):
    """Product of actual derivative jets (value, first, second), not Taylor coefficients."""
    a, da, dda = left
    b, db, ddb = right
    return (mul(a, b),
            add(mul(da, b), mul(a, db)),
            add(add(mul(dda, b), scale(F(2), mul(da, db))), mul(a, ddb)))


def direct_geodesic_jet(links, velocities):
    """Direct product-rule differentiation of Y_i exp(t xi_i)."""
    jet = (ONE, ZERO, ZERO)
    for link, xi in zip(links, velocities):
        link_jet = (link, mul(link, xi), scale(-dot(xi, xi), link))
        jet = jet_product(jet, link_jet)
    return jet


def suffix_velocities(links, velocities):
    """Transport xi_i by the inverse of the fixed suffix Y_(i+1)...Y_(n-1)."""
    suffix = [ONE for _ in range(len(links) + 1)]
    for i in range(len(links) - 1, -1, -1):
        suffix[i] = mul(links[i], suffix[i + 1])
    transported = [mul(mul(conj(suffix[i + 1]), xi), suffix[i + 1])
                   for i, xi in enumerate(velocities)]
    return transported


def transported_formula(h0, transported):
    """Coordinate-free formula, using independently accumulated vector cross products."""
    c, h = h0[0], h0[1:]
    vectors = [a[1:] for a in transported]
    b = tuple(sum((a[j] for a in vectors), F(0)) for j in range(3))
    commutators = (F(0), F(0), F(0))
    for i, a in enumerate(vectors):
        for other in vectors[i + 1:]:
            commutators = add(commutators, cross(a, other))
    q_first = -dot(h, b)
    q_second = -c * dot(b, b) - 2 * dot(h, commutators)
    commutator_term = -4 * c * dot(h, commutators)
    square_second = (2 * dot(h, b)**2 - 2 * c*c * dot(b, b)
                     + commutator_term)
    return q_first, q_second, square_second, commutator_term


def encoded_quaternion(q):
    return [str(value) for value in q]


def fixture(n, variant):
    links = [rational_unit((F(i + 1, variant + 3),
                            F((-1)**i * (variant + 2), variant + 3),
                            F(2*i + variant + 1, variant + 3)))
             for i in range(n)]
    velocities = [(F(0), F((i + 1) * (variant + 1), 5),
                   F((-1)**i * (i + 2), 7), F(2*variant - i + 1, 3))
                  for i in range(n)]
    return links, velocities


def check_geodesic_fixture(n, variant):
    links, velocities = fixture(n, variant)
    label = f"n={n}, fixture={variant}"
    require(all(dot(y, y) == 1 for y in links), label + ": rational links have unit norm")
    require(all(xi[0] == 0 for xi in velocities), label + ": velocities are purely imaginary")
    require(any(mul(a, b) != mul(b, a) for i, a in enumerate(links)
                for b in links[i + 1:]), label + ": fixture links do not all commute")

    jet = direct_geodesic_jet(links, velocities)
    h0 = holonomy(links)
    transported = suffix_velocities(links, velocities)
    require(all(a[0] == 0 for a in transported), label + ": transported velocities are imaginary")
    require(all(dot(a, a) == dot(xi, xi)
                for a, xi in zip(transported, velocities)),
            label + ": each suffix transport preserves speed")
    q_first, q_second, square_second, cross_term = transported_formula(h0, transported)
    direct_square_second = 2 * jet[1][0]**2 + 2 * jet[0][0] * jet[2][0]
    require(cross_term != 0, label + ": cross-term sign is observable")
    require(jet[1][0] == q_first, label + ": direct and transported first derivatives agree")
    require(jet[2][0] == q_second, label + ": direct and transported second derivatives agree")
    require(direct_square_second == square_second,
            label + ": jet and transported q^2 second derivatives agree")
    energy = sum((dot(xi, xi) for xi in velocities), F(0))
    bound = 2 * n * energy
    require(abs(direct_square_second) <= bound, label + ": exact curvature bound holds")
    return {"n": n, "variant": variant,
            "links": [encoded_quaternion(y) for y in links],
            "right_trivialized_velocities": [encoded_quaternion(xi) for xi in velocities],
            "holonomy": encoded_quaternion(h0),
            "q_first": str(q_first), "q_second": str(q_second),
            "q_squared_second": str(direct_square_second),
            "cross_term": str(cross_term), "speed_squared": str(energy),
            "absolute_bound": str(bound)}


def sharp_fixture(n, positive, speed=F(1)):
    # These rational fixtures attain the quotient 2n without sqrt(n).
    links = ([AXIS] + [ONE] * (n - 1)) if positive else [ONE] * n
    velocities = [scale(speed, AXIS)] * n
    jet = direct_geodesic_jet(links, velocities)
    value = 2 * jet[1][0]**2 + 2 * jet[0][0] * jet[2][0]
    energy = n * speed**2
    target = (1 if positive else -1) * 2 * n * energy
    label = f"n={n}, {'positive' if positive else 'negative'}, speed={speed}"
    require(value == target, label + ": exact sharp geodesic curvature")
    other = transported_formula(holonomy(links), suffix_velocities(links, velocities))[2]
    require(other == target, label + ": transported formula agrees at sharp fixture")
    if n == 4 and speed == F(1, 2):
        require(energy == 1 and abs(value) == 8,
                label + ": unit tangent gives absolute spatial Hessian eight")
    return {"n": n, "sign": 1 if positive else -1, "link_speed": str(speed),
            "speed_squared": str(energy), "q_squared_second": str(value),
            "curvature_quotient": str(value / energy)}


def matrix_product(a, b):
    return [[sum((a[i][k] * b[k][j] for k in range(len(b))), F(0))
             for j in range(len(b[0]))] for i in range(len(a))]


def transpose(a):
    return [list(row) for row in zip(*a)]


def bilinear(a, matrix, b):
    return sum((a[i] * matrix[i][j] * b[j]
                for i in range(len(a)) for j in range(len(b))), F(0))


def matrix_checks():
    pairs = [(F(1), F(0)), (F(0), F(1)), (F(3, 5), F(4, 5)),
             (F(-3, 5), F(4, 5)), (F(5, 13), F(-12, 13)),
             (F(-8, 17), F(15, 17)), (F(20, 29), F(21, 29))]
    vectors = [(F(1, 2), F(2, 3), F(-1, 4)),
               (F(-2, 5), F(3, 7), F(4, 9)),
               (F(3, 8), F(-5, 11), F(2, 7))]
    rows = []
    for c, s in pairs:
        label = f"M at c={c}, s={s}"
        require(c*c + s*s == 1, label + ": rational circle normalization")
        matrix = [[-c*c, -c*s, F(0)],
                  [c*s, -c*c, F(0)],
                  [F(0), F(0), s*s-c*c]]
        target = [[c*c, F(0), F(0)], [F(0), c*c, F(0)],
                  [F(0), F(0), (s*s-c*c)**2]]
        require(matrix_product(transpose(matrix), matrix) == target,
                label + ": exact M^T M identity")
        require(all(0 <= target[i][i] <= 1 for i in range(3)),
                label + ": singular-value squares at most one")
        expansion = 2 * sum((bilinear(a, matrix, a) for a in vectors), F(0))
        expansion += 4 * sum((bilinear(a, matrix, b)
                              for i, a in enumerate(vectors) for b in vectors[i + 1:]), F(0))
        formula = transported_formula((c, F(0), F(0), s),
                                      [(F(0), *a) for a in vectors])[2]
        require(expansion == formula, label + ": block expansion has correct commutator sign")
        rows.append({"c": str(c), "s": str(s),
                     "MtM_diagonal": [str(target[i][i]) for i in range(3)]})
    return rows


def compositions(total, length):
    if length == 1:
        yield (total,)
    else:
        for first in range(total + 1):
            for rest in compositions(total - first, length - 1):
                yield (first, *rest)


def rising(value, count):
    out = F(1)
    for j in range(count):
        out *= value + j
    return out


def dirichlet_sphere_monomial(exponents):
    """Independent S^3 coordinate moment via Dirichlet(1/2,1/2,1/2,1/2)."""
    if any(power % 2 for power in exponents):
        return F(0)
    halves = [power // 2 for power in exponents]
    out = F(1)
    for half in halves:
        out *= rising(F(1, 2), half)
    return out / rising(F(2), sum(halves))


def coordinate_binomial_integral(x, k, m):
    """Expand all four coordinates before integrating; no Wick pair-count formula."""
    out = F(0)
    for powers in compositions(2*k, 4):
        coefficient = F(factorial(2*k))
        for coordinate, power in zip(x, powers):
            coefficient *= coordinate**power / factorial(power)
        shifted = (powers[0] + 2*m, *powers[1:])
        out += coefficient * dirichlet_sphere_monomial(shifted)
    return out


def wick_formula(x0, k, m):
    prefactor = F(factorial(2*k) * factorial(2*m),
                  4**(k+m) * factorial(k+m+1))
    terms = sum((F(4**j, factorial(2*j) * factorial(k-j) * factorial(m-j))
                 * x0**(2*j) for j in range(min(k, m) + 1)), F(0))
    return prefactor * terms


def wick_checks():
    fixtures = [ONE, (F(0), F(1), F(0), F(0)),
                (F(3, 5), F(4, 5), F(0), F(0)),
                rational_unit((F(1, 2), F(1, 3), F(1, 4))),
                rational_unit((F(3, 2), F(-2, 3), F(4, 5)))]
    comparisons = []
    for index, x in enumerate(fixtures):
        require(dot(x, x) == 1, f"Wick x={index}: rational unit argument")
        for k in range(4):
            for m in range(4):
                direct = coordinate_binomial_integral(x, k, m)
                wick = wick_formula(x[0], k, m)
                require(direct == wick, f"Wick x={index}, k={k}, m={m}: independent moments agree")
                comparisons.append({"fixture": index, "k": k, "m": m, "moment": str(direct)})
    return {"fixtures": [encoded_quaternion(x) for x in fixtures],
            "k_range": [0, 3], "m_range": [0, 3],
            "comparisons": comparisons,
            "scope": "Eighty exact finite moment comparisons; not a proof for all k,m."}


def poly_add(a, b):
    out = [F(0)] * max(len(a), len(b))
    for i, coefficient in enumerate(a):
        out[i] += coefficient
    for i, coefficient in enumerate(b):
        out[i] += coefficient
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def poly_multiply(a, b):
    out = [F(0)] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        for j, bj in enumerate(b):
            out[i+j] += ai * bj
    return out


def poly_compose(a, b):
    out = [F(0)]
    for coefficient in reversed(a):
        out = poly_add(poly_multiply(out, b), [coefficient])
    return out


def poly_value(coefficients, value):
    out = F(0)
    for coefficient in reversed(coefficients):
        out = out * value + coefficient
    return out


def enclosure_checks():
    denominator = 10**18
    lower_lo, lower_hi = F(467911113762043929, denominator), F(467911113762043930, denominator)
    upper_lo, upper_hi = F(585786437626904951, denominator), F(585786437626904952, denominator)
    lower_poly = [F(-3), F(9), F(-6), F(1)]
    upper_poly = [F(2), F(-4), F(1)]
    require(0 < lower_lo < lower_hi < 1 and lower_hi-lower_lo == F(1, denominator),
            "lower coefficient: exact rational enclosure width and domain")
    require(poly_value(lower_poly, lower_lo) < 0 < poly_value(lower_poly, lower_hi),
            "lower coefficient: exact increasing-cubic endpoint signs")
    require(poly_multiply([F(-3), F(3)], [F(-3), F(1)]) == [F(9), F(-12), F(3)],
            "lower coefficient: derivative factors as 3(t-1)(t-3)")
    require(poly_compose(lower_poly, [F(2), F(-2)]) == [F(-1), F(6), F(0), F(-8)],
            "lower coefficient: exact triple-angle polynomial substitution")
    require(0 < upper_lo < upper_hi < 1 and upper_hi-upper_lo == F(1, denominator),
            "upper coefficient: exact rational enclosure width and domain")
    require(poly_value(upper_poly, upper_lo) > 0 > poly_value(upper_poly, upper_hi),
            "upper coefficient: exact decreasing-quadratic endpoint signs")
    require([F(-4), F(2)] == [F(2) * value for value in [F(-2), F(1)]],
            "upper coefficient: derivative factors as 2(t-2)")
    require(poly_compose(upper_poly, [F(2), F(-1)]) == [F(-2), F(0), F(1)],
            "upper coefficient: exact radical polynomial substitution")
    require(lower_hi < upper_lo, "coefficient enclosures are strictly ordered")

    pi_upper = F(22, 7)
    gap = (2 - pi_upper*pi_upper/32 - pi_upper/2 - F(1, 64)
           - F(1, 2048) - F(1, 128) - F(1, 16))
    require(gap == F(3359, 100352), "fallback exponent gap: exact rational expression")
    require(gap-F(1, 32) == F(223, 100352) and gap > F(1, 32),
            "fallback exponent gap: exact positive margin above 1/32")
    return {"lower_coefficient": {
                "target": "4 sin^2(pi/9)", "polynomial": "t^3 - 6t^2 + 9t - 3",
                "lower_numerator": 467911113762043929,
                "upper_numerator": 467911113762043930, "denominator": denominator,
                "endpoint_values": [str(poly_value(lower_poly, lower_lo)),
                                    str(poly_value(lower_poly, lower_hi))],
                "monotonicity": "p'(t)=3(t-1)(t-3)>0 for 0<t<1.",
                "identification": "For t=2-2cos(2pi/9), p(t)=-(2cos(2pi/3)+1)=0; 0<t<1."},
            "upper_coefficient": {
                "target": "2 - sqrt(2)", "polynomial": "t^2 - 4t + 2",
                "lower_numerator": 585786437626904951,
                "upper_numerator": 585786437626904952, "denominator": denominator,
                "endpoint_values": [str(poly_value(upper_poly, upper_lo)),
                                    str(poly_value(upper_poly, upper_hi))],
                "monotonicity": "p'(t)=2(t-2)<0 for 0<t<1.",
                "identification": "Substitution t=2-u gives u^2-2; the stated radical lies in (0,1)."},
            "fallback_gap": {"rational_lower_bound": str(gap),
                             "comparison": "1/32", "exact_margin": str(gap-F(1, 32)),
                             "scope": "Checks the rational expression; the pi and cosine bounds are supplied by the analytic proof."}}


def main():
    CHECKS.clear()
    geodesics = [check_geodesic_fixture(n, variant)
                 for n in (3, 4, 5) for variant in (0, 1)]
    sharp = [sharp_fixture(n, positive)
             for n in (3, 4, 5) for positive in (False, True)]
    sharp.extend(sharp_fixture(4, positive, F(1, 2)) for positive in (False, True))
    matrices = matrix_checks()
    moments = wick_checks()
    enclosures = enclosure_checks()
    result = {
        "schema": "prescribed-cycle-exact-controls-v1", "status": "pass",
        "arithmetic": "Python standard-library Fraction; no floating-point calculations.",
        "checks": len(CHECKS), "check_labels": CHECKS,
        "python": platform.python_version(),
        "checker_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "noncommuting_geodesic_fixtures": geodesics,
        "sharp_geodesic_fixtures": sharp,
        "matrix_fixtures": matrices,
        "wick_vs_coordinate_dirichlet": moments,
        "exact_enclosures": enclosures,
        "scope": "Finite deterministic exact fixtures, algebraic root enclosures, and sign/normalization controls. The two quaternion routes share basic quaternion multiplication but separately use direct derivative jets versus suffix transport and vector cross products. These checks are not universal theorem certification, formal proof, a vacuum computation, sampling, or evidence of a Wilson mass gap. The analytic manuscript supplies the universal curvature, Perron-cone, conditioning, asymptotic, and trigonometric-identification arguments."
    }
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
