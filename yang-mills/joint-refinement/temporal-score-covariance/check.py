#!/usr/bin/env python3
"""Deterministic algebra/geometry checks, not a proof of the asymptotic theorem."""

from fractions import Fraction
import hashlib
import json
import math
from pathlib import Path
import platform


CHECKS = []


def require(value, label):
    if not value:
        raise RuntimeError(label)
    CHECKS.append(label)


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def scale(s, a):
    return tuple(s * x for x in a)


def conj(a):
    return (a[0], -a[1], -a[2], -a[3])


def mul(a, b):
    w, x, y, z = a
    r, s, t, u = b
    return (w*r-x*s-y*t-z*u, w*s+x*r+y*u-z*t,
            w*t-x*u+y*r+z*s, w*u+x*t-y*s+z*r)


def dot(a, b):
    return math.fsum(x*y for x, y in zip(a, b))


def unit(a):
    return scale(1 / math.sqrt(dot(a, a)), a)


def circle(t):
    return (math.cos(t), 0.0, 0.0, math.sin(t))


def holonomy(y):
    h = (1.0, 0.0, 0.0, 0.0)
    for yi in y:
        h = mul(h, yi)
    return h


def ambient_dot(a, b):
    return math.fsum(dot(x, y) for x, y in zip(a, b))


def distance(a, b):
    return math.sqrt(math.fsum((x-y)**2 for qa, qb in zip(a, b)
                               for x, y in zip(qa, qb)))


def transform(y, gauge, signs):
    n = len(y)
    return [scale(signs[i], mul(mul(gauge[i], y[i]), conj(gauge[(i+1) % n])))
            for i in range(n)]


def limit_coefficient(n):
    return n * math.sin(math.pi / (4*n))**2


def geometry_checks(n):
    u = math.pi / (2*n)
    x = [circle(u) for _ in range(n)]
    e3 = (0.0, 0.0, 0.0, 1.0)
    v = [scale(1/math.sqrt(n), mul(q, e3)) for q in x]
    h = (0.0, 1.0, 0.0, 0.0)
    gauge = [mul(mul(circle(-i*u), h), circle(i*u)) for i in range(n)]
    signs = [1] * (n-1) + [-1]
    flip = lambda y: transform(y, gauge, signs)
    yp = [circle(3*math.pi/(4*n)) for _ in range(n)]
    ym = [circle(math.pi/(4*n)) for _ in range(n)]
    b = math.sqrt(n) * math.sin(math.pi/(4*n))
    tol = 2e-12

    require(distance(flip(x), x) < tol, f"n={n}: symmetry fixes frozen links")
    require(distance(flip(v), [scale(-1, q) for q in v]) < tol,
            f"n={n}: symmetry reverses unit tangent")
    require(distance(flip(ym), yp) < tol, f"n={n}: symmetry exchanges maxima")
    require(abs(ambient_dot(v, v)-1) < tol, f"n={n}: product metric unit norm")
    require(max(abs(dot(q, w)) for q, w in zip(x, v)) < tol,
            f"n={n}: linkwise tangency")
    require(abs(ambient_dot(v, yp)-b) < tol and abs(ambient_dot(v, ym)+b) < tol,
            f"n={n}: limiting score signal")
    require(abs(-math.sqrt(2)*holonomy(yp)[0]-1) < tol
            and abs(-math.sqrt(2)*holonomy(ym)[0]+1) < tol,
            f"n={n}: invariant loop distinguishes maxima")

    horizontal_residual = 0.0
    zero = (0.0, 0.0, 0.0, 0.0)
    for vertex in range(n):
        for axis in range(1, 4):
            basis = tuple(float(j == axis) for j in range(4))
            xi = [basis if j == vertex else zero for j in range(n)]
            displacement = [add(mul(xi[i], x[i]),
                                scale(-1, mul(x[i], xi[(i+1) % n])))
                            for i in range(n)]
            horizontal_residual = max(horizontal_residual,
                                      abs(ambient_dot(v, displacement)))
    require(horizontal_residual < tol, f"n={n}: all 3n gauge generators annihilated")

    # Fixed integer fixtures are not draws from the model's law.
    y = [unit((i+1.0, (-1.0)**i*(i+2), 2*i-3.0, i+4.0)) for i in range(n)]
    gy = [unit((i+2.0, i-1.0, 3*i+1.0, (-1.0)**i*(i+1))) for i in range(n)]
    fy = flip(y)
    require(distance(flip(fy), y) < tol, f"n={n}: involution on noncommuting fixture")
    require(abs(ambient_dot(x, fy)-ambient_dot(x, y)) < tol,
            f"n={n}: aligned temporal action preserved")
    require(abs(holonomy(fy)[0]+holonomy(y)[0]) < tol,
            f"n={n}: center flip reverses loop trace")
    transformed = transform(y, gy, [1]*n)
    require(abs(holonomy(transformed)[0]-holonomy(y)[0]) < tol,
            f"n={n}: full local gauge invariance of loop trace")

    # Score normalization in the critical window: theta_x changes by h/beta.
    step = 1e-5
    x_plus = [circle((math.pi/2+step)/n) for _ in range(n)]
    x_minus = [circle((math.pi/2-step)/n) for _ in range(n)]
    derivative = (ambient_dot(x_plus, yp)-ambient_dot(x_minus, yp))/(2*step)
    require(abs(derivative-math.sin(math.pi/(4*n))) < 1e-9,
            f"n={n}: critical-window exponent factor")

    c = math.sin(math.pi/(4*n))
    for field in (-3.0, 0.0, 2.0):
        plus = math.exp(field*c)/(2*math.cosh(field*c))
        minus = 1-plus
        two_atom_variance = b*b-(b*(plus-minus))**2
        target = limit_coefficient(n)/math.cosh(field*c)**2
        require(abs(two_atom_variance-target) < tol,
                f"n={n}, h={field}: critical-window centered variance")

    return {"n": n, "limit_coefficient": limit_coefficient(n),
            "horizontal_residual": horizontal_residual}


def exact_square_constant():
    # On [0,1/4], p'(t)=4t^3-24t^2+40t-16 < 0, since
    # p'(t) <= 1/16+10-16 < 0. The radical lies in that interval.
    lo = Fraction(152240934977426487, 10**18)
    hi = Fraction(152240934977426488, 10**18)
    p = lambda t: t**4-8*t**3+20*t**2-16*t+2
    require(0 < lo < hi < Fraction(1, 4), "square coefficient rational interval")
    require(p(lo) > 0 and p(hi) < 0, "square coefficient exact polynomial signs")
    value = 2-math.sqrt(2+math.sqrt(2))
    require(abs(limit_coefficient(4)-value) < 1e-15,
            "square coefficient trigonometric/radical agreement")
    require(abs(value-float((lo+hi)/2)) < 1e-15,
            "square coefficient floating normalization agrees with exact interval")
    return {"lower": str(lo), "upper": str(hi),
            "polynomial": "t^4 - 8t^3 + 20t^2 - 16t + 2",
            "radical": "2 - sqrt(2 + sqrt(2))"}


def main():
    exact = exact_square_constant()
    geometries = [geometry_checks(n) for n in (3, 4, 5, 8)]
    result = {"status": "pass", "checks": len(CHECKS), "check_labels": CHECKS,
              "python": platform.python_version(),
              "checker_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              "exact_square_constant": exact, "geometries": geometries,
              "scope": "Deterministic algebra/geometry fixtures and an exact rational coefficient enclosure. The written proof establishes global maximization and asymptotic covariance; this script is not a formal proof, Monte Carlo sample, or Wilson-vacuum computation."}
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
