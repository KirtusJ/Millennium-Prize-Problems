"""Independent exact control on the aligned return-seam formula in A4 PR 43."""

from fractions import Fraction as F
from itertools import product
from geometry import basis, mul, neg, dag
import json


def adj(h, x):
    return mul(mul(h, x), dag(h))


def normalized(values):
    z = sum(values)
    return [v / z for v in values]


def run():
    group = basis + list(map(neg, basis))
    idx = {a: i for i, a in enumerate(group)}
    signs = [a[0] for a in group]
    # Scale every bond by a common power of two for integer accumulation.
    electric = [[2 ** (1 + mul(dag(x), y)[0]) for y in group] for x in group]
    weight = [2 ** (1 + q) for q in signs]
    kernel = [[weight[i] * electric[i][j] * weight[j] for j in range(8)] for i in range(8)]
    orbit = [[idx[adj(h, x)] for x in group] for h in group]
    transfer = [[sum(kernel[i][g[j]] for g in orbit) for j in range(8)] for i in range(8)]
    x = 1
    direct = [0] * 8
    for y, z in product(range(8), repeat=2):
        for a, b, c in product(orbit, repeat=3):
            direct[a[y]] += kernel[x][a[y]] * kernel[y][b[z]] * kernel[z][c[x]]
    returned = [
        kernel[x][y] * sum(transfer[y][z] * transfer[z][x] for z in range(8)) for y in range(8)
    ]
    dropped = [kernel[x][y] * sum(kernel[y][z] * kernel[z][x] for z in range(8)) for y in range(8)]
    p, q, r = map(lambda row: normalized(list(map(F, row))), (direct, returned, dropped))
    assert p == q
    variation = sum(map(abs, (a - b for a, b in zip(p, r)))) / 2
    assert variation > 0
    rows = {}
    for beta, den in [(F(1, 48), 5185), (F(1, 24), 577), (F(1, 16), 65)]:
        k = 2 - 24 * beta
        assert beta**2 / (k**2 + beta**2) == F(1, den)
        rows[str(beta)] = str(F(1, den))
    return dict(
        pinned="f11c753e1633412e690e2a14008e6aac535278df",
        matrix_cases=rows,
        aligned_probabilities=list(map(str, p)),
        return_seam_omitted_TV=str(variation),
    )


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
