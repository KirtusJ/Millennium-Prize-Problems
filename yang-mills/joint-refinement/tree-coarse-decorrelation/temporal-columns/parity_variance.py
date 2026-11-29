"""Haar variance comparison for odd linear and even quadratic polynomials."""

import argparse
from fractions import Fraction as F
from math import comb
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "vacuum-moments"))
from jacobi import beta_moment, rising, differences


def variances(j):
    def power(l):
        return sum(comb(l, i) * (-2) ** i * beta_moment(j, i, 0) for i in range(l + 1))

    t, t2, t4 = map(power, (1, 2, 4))
    return t2 - t * t, 1 - t2, t4 - t2 * t2, t2 - t4, 1 - 2 * t2 + t4


def compute():
    haar = variances(0)
    data = []
    for j in range(13):
        den = rising(j + 3, 4) ** 2
        data.append(
            [
                den * ((1 + F(j, 4 if i < 2 else 9)) ** 2 * v - haar[i])
                for i, v in enumerate(variances(j))
            ]
        )
    result = {}
    for sector, values in zip(
        [
            "linear axial",
            "linear transverse",
            "quadratic radial",
            "quadratic mixed",
            "quadratic transverse",
        ],
        zip(*data),
    ):
        coeff = differences(values)
        assert all(v >= 0 for v in coeff) and all(v == 0 for v in coeff[11:])
        result[sector] = list(map(str, coeff[:11]))
    return result


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--check", type=Path)
    a = p.parse_args()
    result = compute()
    if a.check and result != json.loads(a.check.read_bytes()):
        raise ValueError("Certificate mismatch")
    print(json.dumps(result, indent=2))
