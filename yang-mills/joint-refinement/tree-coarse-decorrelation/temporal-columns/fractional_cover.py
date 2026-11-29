"""Exact fractional covers for mixed-parity shape derivatives.

Use --build with SciPy to select nonnegative weights. Replay verifies the
cover inequalities and their costs from scratch using only the standard library.
"""

import argparse
from fractions import Fraction as F
from itertools import combinations, product
from math import ceil
from pathlib import Path
import json
from four_colours import CAPS, colour, geometry, expansion, profile

SMALL = {
    (0, 2): F("10.4"),
    (0, 4): F("27.7"),
    (1, 0): F("5.4"),
    (1, 2): F(11),
    (1, 4): F("27.7"),
    (3, 0): F("18.1"),
    (3, 2): F(19),
    (3, 4): F("29.1"),
}
MEDIUM = {
    (0, 2): F("11.4"),
    (0, 4): F("29.2"),
    (1, 0): F("6.6"),
    (1, 2): F("12.6"),
    (1, 4): F("29.2"),
    (3, 0): F("19.4"),
    (3, 2): F("20.8"),
    (3, 4): F("31.3"),
}
CASES = {"matched": CAPS, "half": SMALL, "five-eighths": MEDIUM}


def mask_caps(table):
    out = {}
    for mask in range(2, 32, 2):
        odd = max((n for n in (1, 3) if mask & 1 << n), default=0)
        even = max((n for n in (2, 4) if mask & 1 << n), default=0)
        out[mask] = table[odd, even]
    return out


def sets_and_words():
    by = {}
    for w in expansion():
        p = tuple(sorted(profile(w).items()))
        for e, _ in p:
            by.setdefault(e, set()).add(p)
    labels = set()
    for y, z in product(range(4), repeat=2):
        off = (0, y, z)
        if geometry(off, 2):
            for c in range(4):
                labels.add(tuple(sorted(e for e in by if colour(e, off) == c)))
    for mu, c, mask in product(range(3), range(2), range(0, 16, 2)):
        group = []
        for e in by:
            direction, pos = divmod(e - 1, 1000)
            x = (pos // 100, pos // 10 % 10, pos % 10)
            if direction == mu and (sum(x) + (mask >> x[mu])) % 2 == c:
                group.append(e)
        labels.add(tuple(sorted(group)))
    return sorted(labels - {()}), by


def signatures(terms, released):
    restricted = {tuple((e, 1 << n) for e, n in p if e in released) for p in terms}
    subsets = {}
    for w in restricted:
        for k in range(1, len(w) + 1):
            for part in combinations(w, k):
                support = tuple(e for e, _ in part)
                masks = tuple(m for _, m in part)
                if support in subsets:
                    masks = tuple(a | b for a, b in zip(masks, subsets[support]))
                subsets[support] = masks
    return {tuple(sorted(row)) for row in subsets.values()} or {()}


def solve(rows, cost):
    from scipy.optimize import linprog
    import numpy as np

    lp = linprog(
        np.array(cost, dtype=float),
        A_ub=-np.array(rows, dtype=float),
        b_ub=-np.ones(len(rows)),
        bounds=(0, None),
        method="highs",
    )
    if not lp.success:
        raise RuntimeError(lp.message)
    # Upward rationalization followed by an exact coverage check below.
    return [[i, str(F(ceil(v * 10**6), 10**6))] for i, v in enumerate(lp.x) if v > 0]


def run(build, prior=None):
    sets, by = sets_and_words()
    sets = list(map(set, sets))
    masks = {name: mask_caps(table) for name, table in CASES.items()}
    results = {name: {} for name in CASES}
    peak = {name: F(0) for name in CASES}
    for edge, terms in sorted(by.items()):
        support = sorted({e for row in terms for e, _ in row})
        rows = [[int(e in s) for s in sets] for e in support]
        sig = [signatures(terms, s) for s in sets]
        for name, table in masks.items():
            cost = [max(sum(table[m] for m in row) for row in layer) for layer in sig]
            weights = solve(rows, cost) if build else prior["weights"][name][str(edge)]
            rational = [(i, F(q)) for i, q in weights]
            assert all(q >= 0 and 0 <= i < len(sets) for i, q in rational)
            assert all(sum(q for i, q in rational if row[i]) >= 1 for row in rows)
            upper = sum(q * cost[i] for i, q in rational)
            peak[name] = max(peak[name], upper)
            results[name][str(edge)] = weights
    out = dict(
        directions=len(by),
        sets=len(sets),
        ceilings={k: str(v) for k, v in peak.items()},
        weights=results,
    )
    if not build and out != prior:
        raise ValueError("Fractional-cover replay changed")
    return out


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("file", type=Path)
    p.add_argument("--build", action="store_true")
    a = p.parse_args()
    cert = run(a.build, None if a.build else json.loads(a.file.read_bytes()))
    if a.build:
        with a.file.open("x", encoding="utf8", newline="\n") as f:
            f.write(json.dumps(cert, separators=(",", ":")) + "\n")
    print(cert["directions"], cert["sets"], cert["ceilings"])
