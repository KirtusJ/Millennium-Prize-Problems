"""Rational uniform upper bounds for spherical polynomial Dirichlet energies."""

from fractions import Fraction as F
from functools import lru_cache
from math import factorial
from pathlib import Path
import argparse
import json

CAPS = (0, 42, 79, 113, 146)
WEAK = (0, F(407, 100), F(93, 10), F(167, 10), F(262, 10))
ORDER = 100
LOSS = F(1, 1000)


@lru_cache(None)
def beta_moment(a, b):
    # s=(1-t)/2 has probability density Beta(3/2,3/2) under Haar on S3.
    if a:
        return beta_moment(a - 1, b) * F(2 * a + 1, 2 * (a + b + 2))
    if b:
        return beta_moment(a, b - 1) * F(2 * b + 1, 2 * (b + 2))
    return F(1)


def positive(matrix):
    a = [row.copy() for row in matrix]
    for i in range(len(a)):
        if a[i][i] <= 0:
            return False
        for j in range(i + 1, len(a)):
            ratio = a[j][i] / a[i][i]
            for k in range(i + 1, len(a)):
                a[j][k] -= ratio * a[i][k]
    return True


def moment_function(k):
    coeff = [F(1)]
    for j in range(1, ORDER + 1):
        coeff.append(coeff[-1] * 2 * k / j)

    @lru_cache(None)
    def moment(a, b):
        return sum(f * beta_moment(a, b + j) for j, f in enumerate(coeff))

    return moment


def test(left, right, caps=CAPS, check_floor=True):
    moment = moment_function((left + right) / 2)
    scale = (1 - (right - left)) * (1 - LOSS)
    for m in range(5):
        data = []
        for i in range(5 - m):
            row = []
            for j in range(5 - m):
                n = m + i + j
                mass = 4**m * moment(n, m)
                if m:
                    ai, aj = -(2 * i + m), -(2 * j + m)
                    bi, bj = 2 * (i + m), 2 * (j + m)
                    energy = 4 ** (m - 1) * (
                        (ai * aj + m * (m + 1)) * moment(n - 1, m - 1)
                        + (ai * bj + aj * bi) * moment(n, m - 1)
                        + bi * bj * moment(n + 1, m - 1)
                    )
                else:
                    energy = i * j * moment(n - 1, 1) if i * j else F(0)
                row.append((mass, energy))
            data.append(row)
        for degree in range(max(1, m), 5):
            size = degree - m + 1
            block = [
                [scale * caps[degree] * mass - energy for mass, energy in row[:size]]
                for row in data[:size]
            ]
            if not positive(block):
                return False
        if check_floor and m <= 2:
            # Compare normalized tilted energy with Haar energy on degree two.
            # In the radial sector omit only the constant, whose gradient is zero.
            indices = range(1 if m == 0 else 0, 3 - m)
            lower = []
            for i in indices:
                row = []
                for j in indices:
                    n = m + i + j
                    if m:
                        ai, aj = -(2 * i + m), -(2 * j + m)
                        bi, bj = 2 * (i + m), 2 * (j + m)
                        haar = 4 ** (m - 1) * (
                            (ai * aj + m * (m + 1)) * beta_moment(n - 1, m - 1)
                            + (ai * bj + aj * bi) * beta_moment(n, m - 1)
                            + bi * bj * beta_moment(n + 1, m - 1)
                        )
                    else:
                        haar = i * j * beta_moment(n - 1, 1)
                    divisor = 3 if caps == WEAK else 1100
                    row.append(scale * data[i][j][1] - moment(0, 0) * haar / divisor)
                lower.append(row)
            if not positive(lower):
                return False
    return True


def verify_tail():
    exp_lower = sum(F(42**j, factorial(j)) for j in range(43))
    tail = F(42 ** (ORDER + 1), factorial(ORDER + 1)) / (1 - F(42, ORDER + 2)) / exp_lower
    assert tail < LOSS
    return tail


def cover(end, caps):
    intervals = []

    def split(a, b):
        if test(a, b, caps):
            intervals.append([str(a), str(b)])
        else:
            assert b - a > F(1, 512), "Increase resolution or relax the proposed cap"
            mid = (a + b) / 2
            split(a, mid)
            split(mid, b)

    for j in range(2 * end):
        split(F(j, 2), F(j + 1, 2))
    return intervals


def replay(report, end, caps):
    last = F(0)
    assert list(map(str, caps)) == report["caps"] and ORDER == report["order"]
    assert F(report["tail_bound"]) == verify_tail()
    assert F(report["degree_two_haar_floor"]) == F(1, 3 if caps == WEAK else 1100)
    for left, right in report["intervals"]:
        a, b = F(left), F(right)
        assert last == a and 0 < b - a < 1 and test(a, b, caps)
        last = b
    assert last == end


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("file", type=Path)
    p.add_argument("--replay", action="store_true")
    p.add_argument("--small", action="store_true")
    a = p.parse_args()
    tail = verify_tail()
    end, caps = (2, WEAK) if a.small else (21, CAPS)
    if a.replay:
        report = json.loads(a.file.read_bytes())
        replay(report, end, caps)
    else:
        if a.file.exists():
            p.error("Choose a fresh output")
        intervals = cover(end, caps)
        report = dict(
            caps=list(map(str, caps)),
            order=ORDER,
            tail_bound=str(tail),
            intervals=intervals,
            degree_two_haar_floor="1/3" if a.small else "1/1100",
        )
        with a.file.open("x", encoding="utf8") as f:
            json.dump(report, f, indent=2)
            f.write("\n")
    print("Covered [0,", end, "] with", len(report["intervals"]), "intervals; caps", caps)
