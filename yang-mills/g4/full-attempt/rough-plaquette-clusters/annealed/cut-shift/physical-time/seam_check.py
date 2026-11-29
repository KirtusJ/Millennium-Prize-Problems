"""Compare the original hard sum with the exact seam from its two exchanged columns."""
import json
from fractions import Fraction

import numpy as np


def summand(n, x, y):
    q = 2 * np.pi / n
    w2 = 4 * (np.sin(q*x/2)**2 + np.sin(q*y/2)**2)
    return q**2 * np.sin(q*x)**2 / (8*w2**2)


def full(n, shift):
    ticks = np.arange(-n//2+1, n//2+1)
    x, y = np.meshgrid(ticks, ticks, indexing="ij")
    hard = np.maximum(np.abs(x), np.abs(y)) >= 2
    return 4 * np.sum(summand(n, x[hard]+shift, y[hard]))


def check():
    limit = sum((Fraction(1, (1+y*y)**2)-Fraction(4, (4+y*y)**2))/2 for y in (-1, 0, 1))
    assert limit == Fraction(93, 200)
    y = np.arange(-1, 2)
    rows = []
    for n in (8, 16, 32, 64, 128, 256):
        delta = full(n, 1) - full(n, 0)
        columns = 4 * np.sum(summand(n, -1, y)-summand(n, 2, y))
        assert abs(delta-columns) < 1e-12 and abs(delta-(full(n, -1)-full(n, 0))) < 1e-12
        rows.append([n, float(delta), float(columns)])
    assert abs(rows[-1][1]-float(limit)) < 1e-4
    return dict(limit=str(limit), cutoff_rows=rows)


if __name__ == "__main__":
    print(json.dumps(check(), indent=2))
