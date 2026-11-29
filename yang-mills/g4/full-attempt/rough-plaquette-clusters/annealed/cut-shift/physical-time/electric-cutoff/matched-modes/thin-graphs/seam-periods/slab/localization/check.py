"""Bounded checks for the fixed-box comparison. Run with Python and NumPy."""
import os

for name in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[name] = "1"

from fractions import Fraction as F
from itertools import product
from math import factorial, pi, sin
import json
import numpy as np


def overlaps(side, bent):
    """Evaluate all cyclic displacements, including head/tail conventions."""
    period = 2 * side + 4
    coords = np.indices((period,) * 4)
    depth = np.minimum(coords, side + 1 - coords).clip(min=0)
    m, s = np.sort(depth, axis=0)[:2]
    weights = 2 * m
    scale = side + 1
    if bent:
        # k=3/5 with both depths expressed as 2*d/(R+1).
        weights = 10 * (side + 1) * m + 12 * m * (s - m)
        scale = 5 * (side + 1) ** 2
    fourier = np.fft.fftn(weights)
    corr_raw = np.fft.ifftn(abs(fourier) ** 2).real
    corr = corr_raw.round().astype(np.int64)
    assert np.max(abs(corr_raw - corr)) < 1e-4
    for offset in [(0, 0, 0, 0), (1, 0, 0, 0), (1, 1, 0, 0), (2, -1, 1, 0)]:
        assert corr[offset] == np.sum(weights * np.roll(weights, offset, axis=(0, 1, 2, 3)))
    missing = corr.flat[0] - corr
    one = int(missing[1, 0, 0, 0])
    two = int(missing[1, 1, 0, 0])
    perpendicular = 2 * one + two  # Four times the averaged loss.
    assert 0 < two <= 2 * one
    assert missing.flat[1:].min() == one
    for i in range(4):
        for j in range(i):
            avg4 = sum(np.roll(np.roll(missing, a, axis=i), b, axis=j)
                       for a in (0, 1) for b in (0, -1))
            assert avg4.min() == perpendicular
            for a in (0, 1):
                for b in (0, -1):
                    pos = [0] * 4
                    pos[i], pos[j] = a, b
                    assert avg4[tuple(pos)] == perpendicular
    return {"side": side, "profile": "bent" if bent else "linear",
            "displacements": period**4,
            "finite_threshold": str(F(side**2 * one, int(weights.sum()) * scale))}


def moment(a, b):
    return F(24 * factorial(a) * factorial(b), factorial(4 + a + b))


def integral_checks():
    k = F(3, 5)
    first = moment(1, 0) + k * moment(1, 1)
    second = moment(2, 0) + 2*k*moment(2, 1) + k*k*moment(2, 2)
    loss = (1 + k*k*(moment(0, 2)-2*moment(1, 1)+2*moment(2, 0)))/2
    assert loss / first == F(131, 55)
    assert second == F(1, 15)+2*k/105+k*k/420
    def integrand(t):
        return (1-t) * (1-t+sin(pi*t)/pi)**3
    cells = 8192
    lo = sum(integrand(j/cells) for j in range(1, cells+1)) * pi*pi/(2*cells)
    hi = lo + pi*pi/(2*cells)
    exact = pi*pi/10 + 7/4 - 217/(24*pi*pi)
    p = F(22, 7)**2
    assert lo < exact < hi < 1.83 and p/10 + F(7, 4) - 217/(24*p) < F(183, 100)
    # psi(u)=sin(pi*(u-1)) on (1,2), an H1_0 control for the log window.
    x = (np.arange(cells)+0.5)/cells
    psi, derivative = np.sin(pi*x), pi*np.cos(pi*x)
    for length in (4, 16, 64):
        quotient = np.sum((psi/2 + derivative/length)**2) / np.sum(psi**2)
        assert abs(quotient - 0.25 - pi*pi/length**2) < 1e-12
    return {"threshold": str(loss/first), "transfer_ratio": str(first/second),
            "linear_UV_coefficient": exact, "quadratic_radial_upper_limit": "1/3"}


def gaussian_vector():
    """Principal restriction of d*d + mu^2; exact exterior-face incidences."""
    side = 4
    sites = list(product(range(1, side+1), repeat=4))
    edges = [(x, axis) for x in sites for axis in range(4)]
    index = {edge: i for i, edge in enumerate(edges)}
    def shift(x, axis, amount):
        y = list(x)
        y[axis] += amount
        return tuple(y)
    faces = {}
    for col, (x, i) in enumerate(edges):
        for j in range(4):
            if i == j:
                continue
            sign = 1 if i < j else -1
            for base, value in ((x, sign), (shift(x, j, -1), -sign)):
                faces.setdefault((base, min(i, j), max(i, j)), []).append((col, value))
    n = len(edges)
    mass = 0.19
    precision = np.eye(n) * mass**2
    for signs in faces.values():
        for i, vi in signs:
            for j, vj in signs:
                precision[i, j] += vi*vj
    diagonal = 6+mass**2
    assert np.max(abs(precision.diagonal()-diagonal)) < 1e-13
    normal = np.linalg.cholesky(precision / diagonal).T
    weights = np.array([2*min(min(y, side+1-y) for y in x)/(side+1)
                        for x, i in edges])
    v = np.zeros(n)
    site = (2,)*4
    for i in range(4):
        v[index[(site, i)]] = -1
        v[index[(shift(site, i, -1), i)]] = 1
    assert np.max(abs(precision@v - mass**2*v)) < 1e-12
    rng = np.random.default_rng(81137)
    theta = 0.6
    inside = weights >= theta
    for f in rng.normal(size=(7, n)):
        components = normal.T @ f
        bf = normal @ (weights**2 * components)
        lower = mass**2 / diagonal * theta**2 * np.sum((weights[inside] * components[inside])**2)
        assert bf @ bf >= lower
    return {"links": n, "curl_rows": len(faces), "contact_star": int(v @ v),
            "core_form_draws": 7}


if __name__ == "__main__":
    print(json.dumps({"overlaps": [overlaps(r, b) for r in (4, 5) for b in (False, True)],
                      "limits": integral_checks(), "vector": gaussian_vector()}, indent=2))
