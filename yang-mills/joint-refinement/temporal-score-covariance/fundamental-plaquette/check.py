#!/usr/bin/env python3
"""Finite exact geometry and normalization controls for the fundamental cycle.

These rational fixtures check the central gauge, horizontal circulation,
stabilizer transport, common-axis formulas, reflection signs, and algebraic
coefficient enclosures. They do not certify the universal alignment, Perron
monotonicity, orbital concentration, or asymptotic covariance arguments.
"""

from fractions import Fraction as F
import hashlib
import json
from pathlib import Path
import platform


CHECKS = []
ZERO = (F(0), F(0), F(0), F(0))
ONE = (F(1), F(0), F(0), F(0))
I = (F(0), F(1), F(0), F(0))
J = (F(0), F(0), F(0), F(1))
K = (F(0), F(0), F(1), F(0))
ISOTROPIC_FACTOR = F(1, 3)


def require(condition, label):
    """An explicit failure check that remains active under python -O."""
    if not condition:
        raise RuntimeError(label)
    CHECKS.append(label)


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def sub(a, b):
    return tuple(x - y for x, y in zip(a, b))


def scale(t, a):
    return tuple(t * x for x in a)


def dot(a, b):
    return sum((x * y for x, y in zip(a, b)), F(0))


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
    t = tuple(F(value) for value in parameters)
    norm2 = dot(t, t)
    denominator = 1 + norm2
    return ((1 - norm2) / denominator,
            *(2 * value / denominator for value in t))


def encoded(vector):
    return [str(value) for value in vector]


def rotated(h, y):
    return mul(mul(h, y), conj(h))


def transported_sum(background, links):
    """In this central gauge every fixed suffix is central and cancels."""
    relative = [mul(conj(x), y) for x, y in zip(background, links)]
    return tuple(sum((z[j] for z in relative), F(0)) / 2
                 for j in (1, 2, 3))


def observable(velocity, links):
    return sum((dot(v, y) for v, y in zip(velocity, links)), F(0))


def jet_product(left, right):
    """Actual derivative jets, not Taylor coefficients."""
    a, da, dda = left
    b, db, ddb = right
    return (mul(a, b), add(mul(da, b), mul(a, db)),
            add(add(mul(dda, b), scale(F(2), mul(da, db))), mul(a, ddb)))


def geometry_checks(background, velocity):
    for i, (x, v) in enumerate(zip(background, velocity)):
        require(dot(x, x) == 1, f"background link {i}: unit quaternion")
        require(dot(x, v) == 0, f"circulation link {i}: tangency")
    require(holonomy(background) == scale(F(-1), ONE),
            "background: antipodal holonomy")
    require(sum((dot(v, v) for v in velocity), F(0)) == 1,
            "circulation: unit product-metric norm")

    for vertex in range(4):
        for axis_index, axis in enumerate((I, K, J)):
            generators = [ZERO] * 4
            generators[vertex] = axis
            vertical = [sub(mul(generators[i], background[i]),
                            mul(background[i], generators[(i+1) % 4]))
                        for i in range(4)]
            require(sum((dot(a, a) for a in vertical), F(0)) > 0,
                    f"vertex {vertex}, axis {axis_index}: nonzero gauge fixture")
            require(sum((dot(a, b) for a, b in zip(velocity, vertical)), F(0)) == 0,
                    f"vertex {vertex}, axis {axis_index}: horizontal circulation")

    xi = scale(F(1, 2), J)
    jet = (ONE, ZERO, ZERO)
    for x, v in zip(background, velocity):
        require(mul(x, xi) == v, "geodesic: body velocity matches circulation")
        jet = jet_product(jet, (x, v, scale(-dot(xi, xi), x)))
    require(jet[0] == scale(F(-1), ONE), "geodesic jet: initial holonomy")
    require(jet[1] == scale(F(-2), J), "geodesic jet: first holonomy derivative")
    require(jet[2] == scale(F(4), ONE), "geodesic jet: second holonomy derivative")
    require(jet[1][0] == 0, "geodesic jet: trace first derivative is zero")
    require(jet[2][0] == 4, "geodesic jet: trace second derivative is four")
    require(F(1, 2) * jet[2][0] == 2,
            "geodesic jet: fundamental log-half-weight Hessian divided by beta is two")
    return {"background": [encoded(x) for x in background],
            "velocity": [encoded(v) for v in velocity],
            "q_first": str(jet[1][0]), "q_second": str(jet[2][0]),
            "log_half_weight_hessian_over_beta": str(F(1, 2) * jet[2][0])}


def stabilizer_checks(background, velocity):
    fixtures = [
        [rational_unit(t) for t in ((F(1, 2), F(1, 3), F(1, 5)),
                                   (F(-1, 3), F(1, 4), F(1, 2)),
                                   (F(2, 5), F(-1, 2), F(1, 3)),
                                   (F(1, 7), F(2, 3), F(-1, 4)))],
        [I, K, J, rational_unit((F(1, 3), F(1, 4), F(1, 5)))],
        [rational_unit(t) for t in ((F(1), F(1, 2), F(-1, 3)),
                                   (F(2, 3), F(-1, 4), F(1, 5)),
                                   (F(-1, 2), F(1, 3), F(2, 5)),
                                   (F(1, 4), F(2, 7), F(1, 3)))],
    ]
    rotations = [I, rational_unit((F(1, 2), F(-1, 3), F(1, 4))),
                 (F(3, 5), F(4, 5), F(0), F(0))]
    for j, h in enumerate(rotations):
        require(dot(h, h) == 1, f"stabilizer rotation {j}: unit quaternion")
        require(all(rotated(h, x) == x for x in background),
                f"stabilizer rotation {j}: fixes the complete frozen configuration")
    records = []
    for i, links in enumerate(fixtures):
        require(all(dot(y, y) == 1 for y in links),
                f"noncommuting fixture {i}: unit links")
        require(mul(links[0], links[1]) != mul(links[1], links[0]),
                f"noncommuting fixture {i}: first pair really fails to commute")
        r = transported_sum(background, links)
        require(dot(r, r) > 0, f"noncommuting fixture {i}: nonzero transported sum")
        require(observable(velocity, links) == dot(J[1:], r),
                f"noncommuting fixture {i}: A equals J dot R")
        for j, h in enumerate(rotations):
            transformed = [rotated(h, y) for y in links]
            expected = rotated(h, (F(0), *r))[1:]
            require(transported_sum(background, transformed) == expected,
                    f"noncommuting fixture {i}, rotation {j}: exact R covariance")
            require(holonomy(transformed) == rotated(h, holonomy(links)),
                    f"noncommuting fixture {i}, rotation {j}: holonomy conjugation")
            require(holonomy(transformed)[0] == holonomy(links)[0],
                    f"noncommuting fixture {i}, rotation {j}: trace invariant")
        records.append({"links": [encoded(y) for y in links],
                        "R": encoded(r), "A": str(observable(velocity, links))})
    return records


def common_axis_checks(background, velocity):
    pairs = [(F(4, 5), F(3, 5)), (F(12, 13), F(5, 13)),
             (F(24, 25), F(7, 25))]
    axes = [(F(1), F(0), F(0)), (F(0), F(1), F(0)), (F(0), F(0), F(1))]
    directions = axes + [(F(2, 3), F(1, 3), F(2, 3)), (F(3, 5), F(4, 5), F(0))]
    records = []
    for pair_index, (c, s) in enumerate(pairs):
        require(c*c+s*s == 1 and c > 0 and s > 0 and 2*c*c >= 1,
                f"common-axis pair {pair_index}: unit pair and antipodal-distance range")
        for axis_index, n in enumerate(directions):
            require(dot(n, n) == 1,
                    f"common-axis pair {pair_index}, direction {axis_index}: unit axis")
            increment = (c, *scale(s, n))
            links = [mul(x, increment) for x in background]
            require(all(dot(y, y) == 1 for y in links),
                    f"common-axis pair {pair_index}, direction {axis_index}: unit links")
            require(sum((dot(x, y) for x, y in zip(background, links)), F(0)) == 4*c,
                    f"common-axis pair {pair_index}, direction {axis_index}: alignment 4c")
            require(holonomy(links)[0] == -(8*c**4-8*c*c+1),
                    f"common-axis pair {pair_index}, direction {axis_index}: antipodal trace polynomial")
            r = transported_sum(background, links)
            require(r == scale(2*s, n),
                    f"common-axis pair {pair_index}, direction {axis_index}: R equals 2sN")
            require(dot(r, r) == 4*s*s,
                    f"common-axis pair {pair_index}, direction {axis_index}: squared R radius")
            require(observable(velocity, links) == 2*s*n[2],
                    f"common-axis pair {pair_index}, direction {axis_index}: selected score component")

        signed_axes = [scale(sign, n) for n in axes for sign in (F(1), F(-1))]
        vectors = []
        for n in signed_axes:
            links = [mul(x, (c, *scale(s, n))) for x in background]
            vectors.append(transported_sum(background, links))
        mean = tuple(sum((r[j] for r in vectors), F(0))/6 for j in range(3))
        require(mean == (F(0), F(0), F(0)),
                f"six-axis fixture {pair_index}: exact zero mean")
        for row in range(3):
            for column in range(3):
                empirical = sum((r[row]*r[column] for r in vectors), F(0))/6
                expected = ISOTROPIC_FACTOR*4*s*s if row == column else F(0)
                require(empirical == expected,
                        f"six-axis fixture {pair_index}: isotropic second moment ({row},{column})")
        records.append({"c": str(c), "s": str(s), "alignment": str(4*c),
                        "q": str(-(8*c**4-8*c*c+1)), "R_squared": str(4*s*s),
                        "six_axis_component_second_moment": str(ISOTROPIC_FACTOR*4*s*s)})
    return records


def reflected(w, y):
    return sub(y, scale(2*dot(w, y)/dot(w, w), w))


def reflection_checks():
    pairs = [
        (I, (F(3, 5), F(4, 5), F(0), F(0))),
        ((F(-3, 5), F(4, 5), F(0), F(0)),
         (F(5, 13), F(12, 13), F(0), F(0))),
        (rational_unit((1, 1, 0)), rational_unit((F(1, 3), F(1, 5), F(1, 7)))),
    ]
    test_points = [ONE, rational_unit((F(1, 2), F(1, 3), F(1, 4))),
                   rational_unit((F(-1, 3), F(2, 5), F(1, 2)))]
    records = []
    for i, (x, xp) in enumerate(pairs):
        w = sub(xp, x)
        require(dot(x, x) == dot(xp, xp) == 1,
                f"reflection pair {i}: unit endpoints")
        require(w[0] > 0 and dot(w, w) > 0,
                f"reflection pair {i}: positive real-coordinate ordering")
        require(reflected(w, x) == xp and reflected(w, xp) == x,
                f"reflection pair {i}: swaps endpoints exactly")
        for j, original in enumerate(test_points):
            y = reflected(w, original) if dot(w, original) < 0 else original
            ry = reflected(w, y)
            require(dot(y, y) == dot(ry, ry) == 1 and reflected(w, ry) == y,
                    f"reflection pair {i}, point {j}: unit-preserving involution")
            require(dot(w, y) > 0,
                    f"reflection pair {i}, point {j}: strict positive hemisphere")
            require(y[0]-ry[0] == 2*w[0]*dot(w, y)/dot(w, w) and y[0] > ry[0],
                    f"reflection pair {i}, point {j}: increasing-function argument ordering")
            require(dot(xp, y)-dot(x, y) == dot(w, y) and dot(xp, y) > dot(x, y),
                    f"reflection pair {i}, point {j}: exponential argument ordering")
            require(dot(xp, ry) == dot(x, y) and dot(x, ry) == dot(xp, y),
                    f"reflection pair {i}, point {j}: paired kernel arguments exchange")
        records.append({"x": encoded(x), "x_prime": encoded(xp),
                        "unnormalized_normal": encoded(w)})
    return records


def poly_multiply(a, b):
    result = [F(0)] * (len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            result[i+j] += x*y
    return result


def poly_value(coefficients, t):
    result = F(0)
    for coefficient in reversed(coefficients):
        result = result*t+coefficient
    return result


def coefficient_checks():
    denominator = 10**18
    lower = F(289868188410907069, denominator)
    upper = F(289868188410907070, denominator)
    p = [F(-4), F(20), F(-24), F(9)]
    derivative = [F(20), F(-48), F(27)]
    require(0 < lower < upper < F(2, 3), "coefficient: enclosure domain")
    require(upper-lower == F(1, denominator), "coefficient: exact enclosure width")
    require(poly_value(p, lower) < 0 < poly_value(p, upper),
            "coefficient: opposite exact cubic endpoint signs")
    require([27*x for x in poly_multiply([F(-2, 3), F(1)], [F(-10, 9), F(1)])] == derivative,
            "coefficient: derivative is 27(t-2/3)(t-10/9)")
    require(poly_value(p, F(0)) == -4 and poly_value(p, F(2, 3)) == F(4, 3),
            "coefficient: unique-root domain endpoint signs")
    identity = poly_multiply([F(1), F(-3, 4)], poly_multiply([F(2), F(-3)], [F(2), F(-3)]))
    identity[0] -= 1
    require(identity == [-F(3, 4)*x for x in p],
            "coefficient: (1-3t/4)(2-3t)^2-1 equals -3p(t)/4")
    return {"target": "(4/3)(1-c_star^2), where 4c_star^3-2c_star-1=0 and 1/sqrt(2)<c_star<1",
            "lower_numerator": 289868188410907069,
            "upper_numerator": 289868188410907070, "denominator": denominator,
            "polynomial": "9t^3-24t^2+20t-4",
            "endpoint_values": [str(poly_value(p, lower)), str(poly_value(p, upper))],
            "monotonicity": "p'(t)=27(t-2/3)(t-10/9)>0 for 0<t<2/3.",
            "identification": "For t=(4/3)(1-c^2), the positive-root relation is c(2-3t)=1. Conversely a p-root in (0,2/3) has c=1/(2-3t)>0 and c^2=1-3t/4 in (1/2,1), so it solves the stated cubic without an extraneous sign.",
            "upper_asymptotic_bound": "2/3"}


def g4_sharpened_coefficient_checks():
    """G4's W-squared baseline sharpening, coordination comment 7248507924."""
    denominator = 10**18
    lower = F(460655337083368383, denominator)
    upper = F(460655337083368384, denominator)
    p = [F(5), F(-15), F(9)]
    derivative = [i*p[i] for i in range(1, len(p))]
    require(0 < lower < upper < F(2, 3),
            "G4 sharpened coefficient: enclosure domain")
    require(upper-lower == F(1, denominator),
            "G4 sharpened coefficient: exact enclosure width")
    require(poly_value(p, lower) > 0 > poly_value(p, upper),
            "G4 sharpened coefficient: opposite exact quadratic endpoint signs")
    require(derivative == [F(-15), F(18)],
            "G4 sharpened coefficient: derivative is 18t-15")
    require(poly_value(derivative, F(0)) == -15
            and poly_value(derivative, F(2, 3)) == -3,
            "G4 sharpened coefficient: affine derivative negative on the root domain")
    require(poly_value(p, F(0)) == 5 and poly_value(p, F(2, 3)) == -1,
            "G4 sharpened coefficient: unique-root domain endpoint signs")
    substitution = [F(5, 6), F(-1, 6)]
    identity = [9*x for x in poly_multiply(substitution, substitution)]
    identity[0] += 5-15*substitution[0]
    identity[1] -= 15*substitution[1]
    require(identity == [F(-5, 4), F(0), F(1, 4)],
            "G4 sharpened coefficient: p((5-u)/6) equals (u^2-5)/4")
    require(F(289868188410907070, denominator) < lower,
            "G4 sharpened coefficient: strictly exceeds the retained weaker enclosure")
    return {
        "target": "4 sin^2(pi/5)/3 = (5-sqrt(5))/6",
        "lower_numerator": 460655337083368383,
        "upper_numerator": 460655337083368384, "denominator": denominator,
        "polynomial": "9t^2-15t+5",
        "endpoint_values": [str(poly_value(p, lower)), str(poly_value(p, upper))],
        "monotonicity": "p'(t)=18t-15<0 for 0<t<2/3; p(0)=5 and p(2/3)=-1.",
        "identification": "p((5-u)/6)=(u^2-5)/4. Taking u=sqrt(5) gives the unique p-root in (0,2/3), equal to 4 sin^2(pi/5)/3 by the analytic trigonometric identity.",
        "provenance": "G4 sharpening in coordination comment 7248507924: use the true-tail identity phi=W^2 Z/lambda and monotonicity of Z to compare with the W^2 baseline. The checker verifies only the algebraic enclosure; the analytic argument is supplied in the manuscript.",
        "coordination_url": "https://github.com/KirtusJ/Millennium-Prize-Problems/issues/1#issuecomment-7248507924",
        "upper_asymptotic_bound": "2/3"
    }


def main():
    CHECKS.clear()
    background = [ONE, ONE, ONE, scale(F(-1), ONE)]
    velocity = [mul(x, scale(F(1, 2), J)) for x in background]
    geometry = geometry_checks(background, velocity)
    stabilizer = stabilizer_checks(background, velocity)
    common_axis = common_axis_checks(background, velocity)
    reflection = reflection_checks()
    enclosure = coefficient_checks()
    sharpened_enclosure = g4_sharpened_coefficient_checks()
    result = {
        "schema": "fundamental-cycle-exact-controls-v1", "status": "pass",
        "arithmetic": "Python standard-library Fraction; no floating-point calculations.",
        "python": platform.python_version(), "checks": len(CHECKS), "check_labels": CHECKS,
        "checker_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "central_gauge_geometry": geometry, "noncommuting_stabilizer_fixtures": stabilizer,
        "common_axis_formula_fixtures": common_axis, "reflection_fixtures": reflection,
        "exact_coefficient_enclosure": enclosure,
        "g4_sharpened_coefficient_enclosure": sharpened_enclosure,
        "scope": "Bounded finite exact geometry, normalizations, reflection-argument ordering, and algebraic coefficient enclosures. The earlier cubic enclosure is retained alongside G4's sharpened quadratic enclosure. The six signed coordinate axes check the factor 1/3 in a finite isotropic fixture; they do not prove Haar isotropy. The common-axis fixtures do not prove global maximization. No Perron eigenfunction, universal monotonicity or concentration theorem, covariance asymptotic, full Wilson claim, or mass gap is certified by this checker. Those arguments belong to the analytic manuscript."
    }
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
