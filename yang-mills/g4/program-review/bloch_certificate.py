"""Exact Laurent-polynomial left inverse on the straight-average, axial-tree fibre.

Run python bloch_certificate.py. Requires only the standard library.
Integer link coordinates record translations exactly. Tree paths run in descending
coordinate order as in constrbloch.py. A plaquette key (x,i,j) has i < j.
"""
from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import combinations, product


def shift(x, axis, n=1):
    return tuple(v + (n if j == axis else 0) for j, v in enumerate(x))


def add(dst, src, scale=1):
    for key, val in src.items():
        dst[key] += scale * val


def tree_path(s):
    return [i + 1 for i in reversed(range(len(s))) if s[i]]


def reversed_path(path):
    return [-k for k in reversed(path)]


def bond_boundary(plaquettes):
    out = Counter()
    for (x, i, j), c in plaquettes.items():
        out[x, i] += c
        out[shift(x, i), j] += c
        out[shift(x, j), i] -= c
        out[x, j] -= c
    return out


@cache
def filling(x, mu):
    root = tuple(2 * (v // 2) for v in x)
    s = tuple(v % 2 for v in x)
    y = shift(x, mu)
    t = tuple(v % 2 for v in y)
    crosses = s[mu]
    word = tree_path(s) + [mu + 1] + reversed_path(tree_path(t))
    if crosses:
        word.extend([-(mu + 1)] * 2)
    cells = Counter()
    # Commute different coordinate steps until each axis occurs in one run.
    # Each adjacent swap contributes exactly one oriented unit square.
    for _ in range(len(word)):
        point = root
        for k in range(len(word) - 1):
            a, b = word[k:k + 2]
            i, j = abs(a) - 1, abs(b) - 1
            if i > j:
                lower = shift(point, i, -int(a < 0))
                lower = shift(lower, j, -int(b < 0))
                cells[lower, j, i] += -1 if (a > 0) == (b > 0) else 1
                word[k], word[k + 1] = b, a
            step = word[k]
            point = shift(point, abs(step) - 1, 1 if step > 0 else -1)
    return cells


def tree_edge(x, mu):
    # Before stepping in mu, lower-numbered coordinates are still zero.
    return x[mu] % 2 == 0 and all(x[i] % 2 == 0 for i in range(mu))


def certificate(d):
    sites = list(product(range(2), repeat=d))
    averages, corrections = [], []
    for mu in range(d):
        q, f = Counter(), Counter()
        for x in sites:
            for y in (x, shift(x, mu)):
                q[y, mu] += Fraction(1, len(sites))
                add(f, filling(y, mu), Fraction(1, len(sites)))
        averages.append(q)
        corrections.append(f)
    columns = Counter()
    rows = []
    for x in sites:
        for mu in range(d):
            row = Counter(filling(x, mu))
            cross = x[mu]
            add(row, corrections[mu], -cross)
            # Check I - R*d - crossings*Q on free LINK VARIABLES exactly.
            rem = Counter({(x, mu): 1})
            add(rem, bond_boundary(row), -1)
            add(rem, averages[mu], -cross)
            assert all(not c or tree_edge(y, j) for (y, j), c in rem.items())
            rows.append(sum(abs(c) for c in row.values()))
            for (y, i, j), c in row.items():
                # Absolute values before identifying Bloch translates.
                columns[tuple(v % 2 for v in y), i, j] += abs(c)
    a, b = max(rows), max(columns.values())
    assert len(rows) == d * 2**d and len(columns) <= len(list(combinations(range(d), 2))) * 2**d
    assert a > 0 and b > 0
    print(f'd={d}  links={len(rows)}  max_row={a}  max_column={b}  lower_bound={1/(a*b)}')
    return a, b


if __name__ == '__main__':
    assert certificate(3) == (5, Fraction(21, 2))
    assert certificate(4) == (Fraction(91, 8), Fraction(57, 2))
