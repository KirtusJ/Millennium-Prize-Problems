"""Four-colour plaquette geometry and certified Dirichlet ceilings for S^3 tilts."""

import argparse
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product
from math import comb
from pathlib import Path
import sys
import json

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "vacuum-moments"))
from tilted_cap import moment_function, LOSS, verify_tail, positive
from haar_words import expansion, profile

# Degrees are split by parity. A constant is always allowed after centering.
CAPS = {
    (0, 2): 45,
    (0, 4): 91,
    (1, 0): 42,
    (1, 2): 79,
    (1, 4): 115,
    (3, 0): 80,
    (3, 2): 113,
    (3, 4): 146,
}
HALF = {
    (0, 2): F("10.08"),
    (0, 4): F("26.97"),
    (1, 0): F("5.21"),
    (1, 2): F("10.72"),
    (1, 4): F("26.97"),
    (3, 0): F("17.60"),
    (3, 2): F("18.47"),
    (3, 4): F("28.32"),
}


def colour(edge, offsets=(0, 2, 3)):
    mu, coord = divmod(edge - 1, 1000)
    x = (coord // 100, coord // 10 % 10, coord % 10)
    return site_colour(mu, x, offsets)


def site_colour(mu, x, offsets):
    matrix = ((0, 1, 2), (1, 0, 3), (2, 3, 0))
    c = offsets[mu]
    for i in range(3):
        if x[i] % 2:
            c ^= matrix[mu][i]
    return c


def geometry(offsets, n):
    for x in product(range(n), repeat=3):
        for mu, nu in combinations(range(3), 2):
            a = list(x)
            a[mu] = (a[mu] + 1) % n
            b = list(x)
            b[nu] = (b[nu] + 1) % n
            faces = (
                site_colour(mu, x, offsets),
                site_colour(nu, a, offsets),
                site_colour(mu, b, offsets),
                site_colour(nu, x, offsets),
            )
            if len(set(faces)) != 4:
                return False
    return True


def even_cap(left, right, ceiling):
    moment = moment_function((left + right) / 2)

    def tpower(n):
        return sum(comb(n, j) * (-2) ** j * moment(j, 0) for j in range(n + 1))

    h0, h1, h2, h4 = map(tpower, (0, 1, 2, 4))
    scale = (1 - (right - left)) * (1 - LOSS)
    c = ceiling * scale
    # Radial basis (1,t²); remaining sectors have dimension one per harmonic.
    return (
        positive([[c * h0, c * h2], [c * h2, c * h4 - 4 * (h2 - h4)]])
        and c * (h2 - h4) > h0 - 2 * h2 + 4 * h4
        and c * (h0 - 2 * h2 + h4) > 6 * h0 - 2 * h2 - 4 * h4
        and positive([[scale * h0, scale * h2], [scale * h2, scale * h4 - h0 / (16 * 24)]])
        and scale * (h2 - h4) > h0 / (8 * 24)
        and scale * (h0 - 2 * h2 + h4) > 5 * h0 / (8 * 24)
        and positive([[scale * h0, scale * h1], [scale * h1, scale * h2 - h0 / (4 * 100)]])
        and scale * (h0 - h2) > 3 * h0 / (4 * 100)
    )


def parity_caps(lo, hi, table):
    moment = moment_function((lo + hi) / 2)

    @lru_cache(None)
    def radial(j, m):
        if j < 0:
            return F(0)
        return 4**m * sum(comb(j, i) * (-2) ** i * moment(m + i, m) for i in range(j + 1))

    @lru_cache(None)
    def entry(i, j, m):
        n = i + j
        if m == 0:
            energy = i * j * radial(n - 2, 1)
        else:
            energy = (
                i * j * radial(n - 2, m - 1)
                + (m * (m + 1) - i * (j + m) - j * (i + m)) * radial(n, m - 1)
                + (i + m) * (j + m) * radial(n + 2, m - 1)
            )
        return radial(n, m), energy

    scale = (1 - (hi - lo)) * (1 - LOSS)
    for (odd, even), ceiling in table.items():
        for m in range(max(odd, even) + 1):
            indices = [i for i in range(5 - m) if m + i <= (odd if (m + i) % 2 else even)]
            pencil = []
            for i in indices:
                row = []
                for j in indices:
                    mass, energy = entry(i, j, m)
                    row.append(scale * ceiling * mass - energy)
                pencil.append(row)
            if not positive(pencil):
                return False
    return True


def intervals(lo, hi, table, output):
    if even_cap(lo, hi, 45) and parity_caps(lo, hi, table):
        output.append([str(lo), str(hi)])
        return
    if hi - lo < F(1, 1024):
        raise ValueError((lo, hi, table))
    mid = (lo + hi) / 2
    intervals(lo, mid, table, output)
    intervals(mid, hi, table, output)


def generate():
    verify_tail()
    # At the actual matched staple maximum, a mixed-parity quadratic
    # violates even the enlarged ceiling 75. Set z=1-t and p=z²-z/4.
    mm = moment_function(6 * F(3493705679, 10**9))
    z = [2**j * mm(j, 0) for j in range(5)]
    mean = z[2] - z[1] / 4
    variance = z[4] - z[3] / 2 + z[2] / 16 - mean**2 / z[0]
    energy = -4 * z[4] + 9 * z[3] - F(33, 16) * z[2] + z[1] / 8
    assert (1 - LOSS) * energy > 75 * variance > 0
    parts, half = [], []
    for j in range(42):
        intervals(F(j, 2), F(j + 1, 2), CAPS, parts)
    for j in range(6):
        intervals(F(j, 2), F(j + 1, 2), HALF, half)
    assert all(geometry((0, 2, 3), n) for n in (6, 8, 10, 12))
    assert not geometry((0, 2, 3), 5)
    return dict(
        ceiling=45,
        max_tilt=21,
        intervals=parts,
        half_intervals=half,
        mixed_quadratic_counterexample_floor=75,
    )


def source_budget(labels, count, terms, caps):
    maxima = {}
    for e, profiles in terms.items():
        local = []
        for c in range(count):
            words = {tuple((k, n) for k, n in p if labels[k] == c) for p in profiles}
            subsets = {}
            for w in words:
                for length in range(1, len(w) + 1):
                    for s in combinations(w, length):
                        key = tuple(k for k, _ in s)
                        degrees = tuple(1 << n for _, n in s)
                        if key in subsets:
                            degrees = tuple(a | b for a, b in zip(degrees, subsets[key]))
                        subsets[key] = degrees
            local.append(max((sum(caps[n] for n in s) for s in subsets.values()), default=0))
        maxima[e] = local
    return maxima


def budgets(table):
    by = {}
    for word in expansion():
        p = tuple(sorted(profile(word).items()))
        for e, _ in p:
            by.setdefault(e, set()).add(p)
    offsets = [(0, y, z) for y, z in product(range(4), repeat=2) if geometry((0, y, z), 2)]
    caps = {}
    for mask in range(2, 32, 2):
        odd = max((n for n in (1, 3) if mask & (1 << n)), default=0)
        even = max((n for n in (2, 4) if mask & (1 << n)), default=0)
        caps[mask] = table[odd, even]
    best = {e: 10**6 for e in by}
    for offset in offsets:
        row = source_budget({e: colour(e, offset) for e in by}, 4, by, caps)
        best = {e: min(best[e], sum(row[e])) for e in by}
    four = max(best.values())
    six = {e: [10**6] * 3 for e in by}
    for mask in range(0, 16, 2):
        labels = {}
        for e in by:
            mu, pos = divmod(e - 1, 1000)
            xyz = (pos // 100, pos // 10 % 10, pos % 10)
            labels[e] = 2 * mu + ((sum(xyz) + (mask >> xyz[mu])) % 2)
        for e, row in source_budget(labels, 6, by, caps).items():
            six[e] = [min(old, row[2 * mu] + row[2 * mu + 1]) for mu, old in enumerate(six[e])]
    return dict(
        offsets=offsets,
        four_colour=four,
        six_colour=max(map(sum, six.values())),
        worst=max(min(best[e], sum(six[e])) for e in by),
        active_links=len(by),
    )


def diagonal():
    # Accumulate c_p for the identical ordered-path terms of the squared sums.
    from collections import Counter

    weights = Counter()
    for base, sign in [(0, 1), (2, -1)]:
        for steps in product((0, 1), repeat=6):
            x = [0, 0, base]
            for mu, k in zip((0, 1, 2, 0, 1, 2), steps):
                x[mu] += k
            weights[tuple(x)] += F(sign, 64**2)
    return dict(
        faces=sum(n != 0 for n in weights.values()),
        coefficient_square=str(sum(v * v for v in weights.values())),
    )


if __name__ == "__main__":
    a = argparse.ArgumentParser(description=__doc__)
    a.add_argument("--output", type=Path)
    args = a.parse_args()
    cert = generate()
    cert["source_budget"] = budgets(CAPS)
    cert["half_budget"] = budgets(HALF)
    for key in ("source_budget", "half_budget"):
        cert[key]["worst"] = str(cert[key]["worst"])
        cert[key]["four_colour"] = str(cert[key]["four_colour"])
        cert[key]["six_colour"] = str(cert[key]["six_colour"])
    cert["diagonal"] = diagonal()
    print(len(cert["intervals"]), cert["source_budget"], cert["diagonal"])
    if args.output:
        with args.output.open("x", encoding="utf8", newline="\n") as f:
            f.write(json.dumps(cert, indent=2) + "\n")
