"""Haar Gram matrix for the real trace expansion and its round-product Laplacian."""

from collections import Counter, defaultdict
from functools import lru_cache
from fractions import Fraction as F
from itertools import combinations
from math import factorial
import argparse
import json
from pathlib import Path
from haar_words import canonical, expansion, inverse


def laplacian(words):
    out = Counter()
    for w, c in words.items():
        out[w] -= 3 * len(w) * c
        ends = defaultdict(list)
        for j, e in enumerate(w):
            ends[abs(e)].append((j + int(e > 0), 1 if e > 0 else -1))
        for slots in ends.values():
            for (i, s), (j, t) in combinations(slots, 2):
                a, b = w[i:j], w[j:] + w[:i]
                out[w] -= 2 * c * s * t
                out[canonical(a + inverse(b))] -= 4 * c * s * t
    return {w: v for w, v in out.items() if v}


def sectors(g, lap):
    by = defaultdict(list)
    for w in sorted(g.keys() | lap.keys()):
        parity = tuple(sorted(e for e, n in Counter(map(abs, w)).items() if n % 2))
        by[parity].append((w, g.get(w, 0), lap.get(w, 0)))
    return by


def normal(traces):
    words = sorted((w for t in traces if (w := canonical(t))), key=lambda w: (len(w), w))
    names = {}
    out = []
    for w in words:
        row = []
        for e in w:
            s = 1 if e > 0 else -1
            if abs(e) not in names:
                names[abs(e)] = s * (1 + len(names))
            row.append(s * names[abs(e)])
        out.append(tuple(row))
    return tuple(out)


def pairings(slots):
    if not slots:
        yield ()
        return
    for j in range(1, len(slots)):
        for tail in pairings(slots[1:j] + slots[j + 1 :]):
            yield ((slots[0], slots[j]),) + tail


@lru_cache(maxsize=20000)
def moment(words):
    if not words:
        return F(1)
    slots = defaultdict(list)
    for i, w in enumerate(words):
        for j, e in enumerate(w):
            slots[abs(e)].append((i, j))
    e = min(slots, key=lambda k: len(slots[k]))
    if any(len(row) % 2 for row in slots.values()):
        return F(0)
    where = slots[e]
    if len(where) == 2:
        (i, j), (k, l) = where
        w, v = words[i], words[k]
        same = w[j] == v[l]
        others = [p for t, p in enumerate(words) if t not in (i, k)]
        if i != k:
            a = w[j + 1 :] + w[:j]
            b = v[l + 1 :] + v[:l]
            return moment(normal(others + [a + (inverse(b) if same else b)])) / 4
        a = w[j + 1 : l]
        b = w[l + 1 :] + w[:j]
        if same:
            return -moment(normal(others + [inverse(a) + b])) / 2
        return moment(normal(others + [a, b]))
    # Sphere Wick formula. Replace the occurrences in each pair by an
    # independent Haar variable and compensate its normalized second moment.
    total = F(0)
    for partition in pairings(tuple(where)):
        modified = [list(w) for w in words]
        for num, pair in enumerate(partition, max(slots) + 1):
            for i, j in pair:
                modified[i][j] = num if words[i][j] > 0 else -num
        total += moment(normal(modified))
    k = len(where) // 2
    return total * F(2**k, factorial(k + 1))


@lru_cache(None)
def endpoints(e):
    axis, base = divmod(e - 1, 1000)
    return base, base + (100, 10, 1)[axis]


def tree_moment(w, v):
    # Eliminate a tree on each connected component, preferring repeated links.
    # The physical words are closed; the remaining chords retain product Haar.
    degrees = Counter(map(abs, w + v))
    parent = {}

    def root(i):
        while parent.setdefault(i, i) != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    chords = set()
    for e, n in degrees.most_common():
        a, b = map(root, endpoints(e))
        if a == b:
            chords.add(e)
        else:
            parent[a] = b
    return moment(normal(tuple(tuple(e for e in p if abs(e) in chords) for p in (w, v))))


def closed(w):
    walk = [endpoints(abs(e)) if e > 0 else endpoints(-e)[::-1] for e in w]
    return all(a[1] == b[0] for a, b in zip(walk, walk[1:] + walk[:1]))


def compute():
    g = expansion()
    lap = laplacian(g)
    assert all(closed(w) for w in g.keys() | lap.keys())
    groups = sectors(g, lap)
    g2 = cross = lap2 = F(0)
    count = 0
    for rows in groups.values():
        for i, (w, c, d) in enumerate(rows):
            for j in range(i + 1):
                v, x, y = rows[j]
                count += 1
                gram = tree_moment(w, v)
                if not gram:
                    continue
                weight = 1 if i == j else 2
                g2 += weight * c * x * gram
                lap2 += weight * d * y * gram
                cross += F(weight, 2) * (c * y + x * d) * gram
    norm = (2 * 64**2) ** 2
    g2, B, A = g2 / norm, -cross / norm, lap2 / norm
    assert 0 < B and 0 < A <= 128 * B and B**2 <= g2 * A
    return dict(
        trace_words=len(g),
        laplacian_words=len(lap),
        sectors=len(groups),
        pairs=count,
        source_square=str(g2),
        gradient_energy=str(B),
        generator_square=str(A),
        ratio=str(A / B),
        gain=str(2 * B / 128 - A / 128**2),
        relative_gain=str((2 * B / 128 - A / 128**2) / g2),
    )


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("output", type=Path)
    args = p.parse_args()
    if args.output.exists():
        p.error("Choose a fresh output")
    ans = compute()
    print(ans)
    with args.output.open("x", encoding="utf8") as f:
        json.dump(ans, f, indent=2)
        f.write("\n")
