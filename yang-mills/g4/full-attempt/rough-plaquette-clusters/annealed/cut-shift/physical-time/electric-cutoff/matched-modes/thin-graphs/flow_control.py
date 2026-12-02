"""Continuum Maxwell square-current integral in infinite volume, with spatial heat flow."""
import json
from math import atan, erf, log1p, pi, sqrt

import numpy as np
from numpy.polynomial.legendre import leggauss


def covariance(s, distance, order):
    nodes, weights = leggauss(order)
    angles = pi / 4 * (nodes + 1)
    t = np.tan(angles)
    v = t**2 + 2 * s
    missing = -np.expm1(-1 / (4 * v))
    overlap = (2 * np.sqrt(pi * v) * np.array([erf(1 / (2 * sqrt(u))) for u in v])
               - 4 * v * missing)
    measure = (pi / 4) * (1 + t**2) * weights / sqrt(pi)
    terms = 4 * overlap * missing * np.exp(-distance**2 / (4 * t**2)) / (4 * pi * v)**1.5
    assert np.min(terms) >= 0
    return float(measure @ terms)


def unflowed(distance):
    def edge(h):
        return 2 / h * atan(1 / h) - log1p(h**-2)
    return (edge(distance) - edge(sqrt(distance**2 + 1))) / pi**2


def response(radius, order):
    equal, one, two = [covariance(radius**2, t, order) for t in (0, 1, 2)]
    return [(one / equal)**2, (two / equal)**2, (one**2 - two**2) / equal**2]


if __name__ == '__main__':
    for distance in (0.25, 1, 2, 4):
        assert abs(covariance(0, distance, 160) - unflowed(distance)) < 1e-13
    slope = 8 * pi * (unflowed(1)**2 - unflowed(2)**2)
    rows = []
    for radius in (0.01, 0.025, 0.05, 0.075, 0.1, 0.125, 0.15, 0.2, 0.25, 0.3, 0.375, 0.45, 0.5):
        values = response(radius, 128)
        assert values[0] > values[1] > 0
        assert np.max(np.abs(np.array(values) - response(radius, 176))) < 2e-12
        rows.append([radius, *values])
    small = 1e-3
    assert abs(response(small, 240)[-1] / small**2 / slope - 1) < 0.04
    print(json.dumps(dict(unit_separation=unflowed(1), double_separation=unflowed(2),
                          small_radius_squared_slope=slope, response=rows), indent=2))
