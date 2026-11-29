"""Product Haar integration with a separately enclosed interacting Wilson face."""

import argparse
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from math import comb, factorial
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
J = 34
GRID = 10**27


def add_interval(a, b):
    return (a[0] + b[0], a[1] + b[1])


def multiply_interval(a, b):
    v = [x * y for x in a for y in b]
    return min(v), max(v)


def coarse(a, n=GRID):
    return F((a[0] * n).__floor__(), n), F((a[1] * n).__ceil__(), n)


def separated(k, degree):
    # Unshifted tilt on an S3 coordinate; odd Haar moments vanish.
    maximum = 144
    even = [F(comb(2 * j, j), 4**j * (1 + j)) for j in range((maximum + degree) // 2 + 1)]
    raw = [F(0) for _ in range(degree + 1)]
    coeff = F(1)
    for j in range(maximum + 1):
        for n in range(j % 2, degree + 1, 2):
            raw[n] += coeff * even[(n + j) // 2]
        coeff *= k / (j + 1)
    tail = abs(coeff) / (1 - abs(k) / (maximum + 2))
    assert raw[0] > tail

    @lru_cache(None)
    def moment(a, h):
        mid = sum((-1) ** r * comb(h, r) * raw[a + 2 * r] for r in range(h + 1))
        error = 2**h * tail
        corners = [
            n / d for n in (mid - error, mid + error) for d in (raw[0] - tail, raw[0] + tail)
        ]
        return coarse((min(corners), max(corners)))

    return moment


def exact(row):
    a, b, c = map(F, row["tilts"])
    drift = {(i, j, k): F(q) for i, j, k, q in row["drift"]}
    obs = defaultdict(F, {(i, j, k): 256 * F(q) for i, j, k, q in row["energy"]})
    for key, u in drift.items():
        for other, v in drift.items():
            obs[tuple(i + j for i, j in zip(key, other))] -= u * v
    degree = J + max(max(i + k, j + k) for i, j, k in obs)
    ex, ey = separated(a, degree), separated(b, degree)
    joint_tail = abs(c) ** (J + 1) / factorial(J + 1) / (1 - abs(c) / (J + 2))

    @lru_cache(None)
    def monomial(i, j, k):
        ans = (F(0), F(0))
        for l in range(J + 1):
            for r in range(k % 2, l + 1, 2):
                h = (k + r) // 2
                one = multiply_interval(ex(i + l - r, h), ey(j + l - r, h))
                coeff = c**l * comb(l, r) / (factorial(l) * (k + r + 1))
                ans = add_interval(ans, multiply_interval(one, (coeff, coeff)))
        return ans[0] - joint_tail, ans[1] + joint_tail

    num = (F(0), F(0))
    for (i, j, k), v in obs.items():
        num = add_interval(num, multiply_interval(monomial(i, j, k), (v, v)))
    den = monomial(0, 0, 0)
    assert den[0] > 0
    return coarse(multiply_interval(num, (1 / den[1], 1 / den[0])), 10**12)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("output", type=Path)
    a = p.parse_args()
    if a.output.exists():
        p.error("Choose a fresh output")
    rows = json.loads((HERE / "pair-polynomials.json").read_bytes())
    results = {key: list(map(str, exact(v))) for key, v in rows.items()}
    for key, (lo, hi) in results.items():
        print(key, float(F(lo)), float(F(hi)))
    with a.output.open("x", encoding="utf8") as f:
        json.dump(results, f, indent=2)
        f.write("\n")
