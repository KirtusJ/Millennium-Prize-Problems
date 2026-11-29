"""Exact lower Dirichlet comparison for degree two under all spherical exponential tilts."""

import argparse
import json
from pathlib import Path
from fractions import Fraction as F
from math import prod


def rising(x, n):
    return prod((x + i for i in range(n)), start=F(1))


def beta_moment(j, a, b):
    return rising(F(3, 2), a) * rising(j + F(3, 2), b) / rising(j + 3, a + b)


def energy(j, m, i, h):
    n = m + i + h
    if not m:
        return i * h * beta_moment(j, n - 1, 1)
    a, b = -(2 * i + m), 2 * (i + m)
    c, d = -(2 * h + m), 2 * (h + m)
    return 4 ** (m - 1) * (
        (a * c + m * (m + 1)) * beta_moment(j, n - 1, m - 1)
        + (a * d + b * c) * beta_moment(j, n, m - 1)
        + b * d * beta_moment(j, n + 1, m - 1)
    )


def minors(j, m, t):
    indices = range(1 if m == 0 else 0, 3 - m)
    den = rising(j + 3, 4)
    a = [
        [den * ((1 + j / t) ** 3 * energy(j, m, i, h) - energy(0, m, i, h)) for h in indices]
        for i in indices
    ]
    if len(a) == 1:
        return [a[0][0]]
    return [a[0][0], a[1][1], a[0][0] * a[1][1] - a[0][1] ** 2]


def differences(values):
    out = []
    while values:
        out.append(values[0])
        values = [b - a for a, b in zip(values, values[1:])]
    return out


def check(t):
    records = []
    for m in range(3):
        for i, column in enumerate(zip(*(minors(j, m, t) for j in range(17)))):
            co = differences(column)
            assert all(v == 0 for v in co[15:])  # bound 14 from the cleared determinant
            records.append((m, i, co[:15]))
    return all(all(v >= 0 for v in co) for _, _, co in records), records


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--output", type=Path)
    args = p.parse_args()
    valid, records = check(F(4))
    assert valid
    print("All seven cleared principal minors have nonnegative Newton coefficients.")
    if args.output:
        with args.output.open("x", encoding="utf8") as f:
            json.dump(
                [dict(sector=m, minor=i, newton=list(map(str, c))) for m, i, c in records],
                f,
                indent=2,
            )
            f.write("\n")
