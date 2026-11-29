"""Exact replay of signed Wilson moment certificates, using the Python standard library."""

import argparse
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
import json
from math import comb
from pathlib import Path

HERE = Path(__file__).resolve().parent
ZERO = (0, 0, 0)


def accumulate(out, other, factor):
    for k, v in other.items():
        out[k] += v * factor


@lru_cache(None)
def coordinate_power(n):
    # The Chebyshev coefficients of ((exp(it)+exp(-it))/2)^n.
    out = defaultdict(F)
    for j in range(n + 1):
        out[abs(n - 2 * j)] += F(comb(n, j), 2**n)
    return out


def observable(row):
    # Convert w = z - xy, where z is the four-dimensional scalar product.
    def power_table(key):
        out = defaultdict(F)
        for i, j, k, s in row[key]:
            for l in range(k + 1):
                out[i + l, j + l, k - l] += F(s) * comb(k, l) * (-1) ** l
        return out

    d = power_table("drift")
    p = defaultdict(F)
    accumulate(p, power_table("energy"), 256)
    for a, v in d.items():
        for b, w in d.items():
            p[tuple(i + j for i, j in zip(a, b))] -= v * w
    cheb = defaultdict(F)
    for key, v in p.items():
        for (a, A), (b, B), (c, C) in product(*(coordinate_power(i).items() for i in key)):
            cheb[a, b, c] += v * A * B * C
    return {k: v for k, v in cheb.items() if v}


def multiply_coordinate(poly, index):
    result = defaultdict(F)
    for key, value in poly.items():
        n = key[index]
        for j in (n + 1, abs(n - 1)):
            k = list(key)
            k[index] = j
            result[tuple(k)] += value / 2
    return result


def derivative(key, index):
    result = {}
    n = key[index]
    for j in range(n - 1, -1, -2):
        k = list(key)
        k[index] = j
        result[tuple(k)] = F(n if j == 0 else 2 * n)
    return result


def gamma(poly, i, j, other):
    # The slope pair on one link is (x,z), or (y,z) for the other link.
    out = defaultdict(F, poly if i == j else multiply_coordinate(poly, other))
    accumulate(out, multiply_coordinate(multiply_coordinate(poly, i), j), -1)
    return out


def ward(key, branch, tilts):
    i = branch // 2
    j = (i, 2)[branch % 2]
    other = 1 - i
    poly = {key: F(1)}
    out = defaultdict(F)
    accumulate(out, multiply_coordinate(poly, j), -3)
    for k in (i, 2):
        accumulate(out, gamma(derivative(key, k), j, k, other), 1)
        accumulate(out, gamma(poly, j, k, other), tilts[k])
    return {k: v for k, v in out.items() if v}


def labels(n):
    return [(a, b, s - a - b) for s in range(n + 1) for a in range(s + 1) for b in range(s - a + 1)]


def replay(row, cert):
    tilts = tuple(map(F, row["tilts"]))
    poly = defaultdict(F, observable(row))
    for a, b, c, d, num in cert["currents"]:
        accumulate(poly, ward((a, b, c), d, tilts), -F(num, cert["denominator"]))
    center = poly.pop(ZERO, F(0))
    error = sum(map(abs, poly.values()), F(0))
    return center - error, center + error


def outward(lo, hi, digits=9):
    k = 10**digits
    return [float((lo * k).__floor__() / k), float((hi * k).__ceil__() / k)]


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("certificates", type=Path)
    a = p.parse_args()
    rows = json.loads((HERE / "pair-polynomials.json").read_bytes())
    for name, cert in json.loads(a.certificates.read_bytes()).items():
        lo, hi = replay(rows[name], cert)
        assert [str(lo), str(hi)] == cert["exact_interval"]
        assert lo > 0 or hi < 0
        print(name, len(cert["currents"]), "currents; rigorous scaled gain", outward(lo, hi))
