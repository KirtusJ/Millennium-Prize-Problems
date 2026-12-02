"""Bounded deterministic quadratures for the SU(2) transverse tube and perimeter."""
import json
from itertools import product

import numpy as np
from numpy.polynomial.legendre import leggauss


def interval(order, end):
    nodes, weights = leggauss(order)
    return (nodes + 1) * end / 2, weights * end / 2


def infinite_green(order):
    # Integrate p3 analytically. Split the remaining square at p1=p2.
    x, wx = interval(order, np.pi)
    u, wu = interval(order, 1)
    y = x[:, None] * u
    a = 4 * (np.sin(x[:, None] / 2) ** 2 + np.sin(y / 2) ** 2)
    return float(2 / np.pi**2 * ((wx * x) @ (1 / np.sqrt(a * (a + 4))) @ wu))


def dirichlet_green(radius):
    # Normalized squared amplitude of each odd 1D eigenfunction at the center.
    side = 2 * radius + 1
    momenta = np.pi * np.arange(1, side + 1, 2) / (side + 1)
    eig = 4 * np.sin(momenta / 2) ** 2
    spec = eig[:, None, None] + eig[None, :, None] + eig[None, None, :]
    return float(np.mean(1 / spec))


def dense_green(points):
    points = list(points)
    dist = np.abs(np.asarray(points)[:, None, :] - np.asarray(points)).sum(axis=2)
    lap = 6 * np.eye(len(points)) - (dist == 1)
    source = np.asarray([float(tuple(p) == (0, 0, 0)) for p in points])
    return float(source @ np.linalg.solve(lap, source))


def star_quadrature(beta, order):
    # In the conditioned Wilson star every leaf has five boundary bonds fixed to 1.
    # Integrate the six nonlinear leaves exactly via one-dimensional Haar quadratures.
    theta, wt = interval(order, np.pi)
    angle_loss = 2 * np.sin(theta / 2) ** 2
    measure = wt * np.sin(theta) ** 2
    radius = np.sqrt(36 - 10 * angle_loss)
    s = beta * radius
    # Scaled leaf integral. Subtract the same constant 6 beta from its logarithm.
    log_leaf = (-10 * beta * angle_loss / (radius + 6)
                + np.log(np.exp(-s[:, None] * angle_loss) @ measure))
    law = measure * np.exp(6 * (log_leaf - log_leaf.max()))
    return float(beta * (law @ angle_loss) / law.sum())


def bessel_loss(beta, deficit, degree=1, order=220):
    theta, wt = interval(order, np.pi)
    s = 6 * beta - deficit
    law = wt * np.sin(theta) ** 2 * np.exp(-2 * s * np.sin(theta / 2) ** 2)
    # 1 - chi/(l+1), using weights l,l-2,...,-l to avoid cancellation.
    weights = np.arange(-degree, degree + 1, 2)
    loss = 2 * np.mean(np.sin(theta[:, None] * weights / 2) ** 2, axis=1)
    return float(-np.log1p(-(law @ loss) / law.sum()))


def main():
    limit = infinite_green(60)
    assert abs(limit - infinite_green(90)) < 3e-14
    assert abs(limit - 0.252731009858663) < 2e-14
    rows = [[r, dirichlet_green(r)] for r in range(25)]
    assert all(0 < left[1] < right[1] < limit for left, right in zip(rows, rows[1:]))
    for r in (0, 1, 2):
        assert abs(rows[r][1] - dense_green(product(range(-r, r + 1), repeat=3))) < 1e-14
    star = [p for p in product(range(-1, 2), repeat=3) if sum(map(abs, p)) <= 1]
    star_coefficient = 1.5 * dense_green(star)
    assert abs(star_coefficient - 0.3) < 2e-15
    star_rows = []
    for beta in (2, 8, 32, 128, 512):
        value = star_quadrature(beta, 160)
        assert abs(value - star_quadrature(beta, 192)) < 2e-11
        star_rows.append([beta, value])
    assert abs(star_rows[-1][1] - star_coefficient) < 0.0003
    law_rows = []
    for l in (1, 2, 4):
        casimir = l * (l + 2)
        for beta in (32, 128, 512):
            value = (bessel_loss(beta, 3, l) - casimir / (12 * beta)) * beta**2 / casimir
            law_rows.append([l, beta, value])
            assert abs(value - 7 / 144) < 0.07 / beta
    print(json.dumps(dict(infinite_green=limit, fundamental_coefficient=1.5 * limit,
                          dirichlet=rows, nonlinear_star=star_rows,
                          bessel_second_order_at_D3=law_rows), indent=2))


if __name__ == '__main__':
    main()
