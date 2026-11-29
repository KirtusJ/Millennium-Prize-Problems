"""Independent native graph, Haar trace, Wilson force, geometry and signed controls."""

import argparse
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
import json
from pathlib import Path
import numpy as np

from haar_words import expansion, label, summary
from haar_gram import laplacian, moment, normal
from colour_budget import colour, optimized
from tilted_cap import CAPS, WEAK
from jacobi import check as jacobi_lower
from pair_polynomial import HERE, PAIR, Shape, flat, interior, faces
from shape_trial import branches, ring
from ward import replay


def leaf_count(r):
    # Enumerate individual elementary plaquettes and both positive transport legs.
    sources = defaultdict(Counter)
    transport = set()
    for anchor in (0, r):
        for steps in product(range(r), repeat=6):
            site = [0, 0, anchor]
            for mu, count in zip((0, 1, 2, 0, 1, 2), steps):
                for _ in range(count):
                    transport.add((mu, *site))
                    site[mu] += 1
            x, y, z = site
            for edge in ((0, x, y, z), (1, x + 1, y, z), (0, x, y + 1, z), (1, x, y, z)):
                sources[edge][(anchor, x, y, z)] += 1
    d = 2 * (r - 1)
    hits = Counter()
    for layer in (0, 1, r + d - 1, r + d):
        for left in range(d + 1):
            for e in ((1, d + 1, left, layer), (0, left, d + 1, layer)):
                assert e not in transport and len(sources[e]) == 1
                hits[next(iter(sources[e].values()))] += 1
    return dict(hits)


def word_check(shape, words, rng, component=0):
    errors = []
    bysize = defaultdict(list)
    for w, v in words.items():
        bysize[len(w)].append((w, v))
    for _ in range(4):
        U = rng.normal(size=(3, 10, 10, 10, 4))
        U /= np.linalg.norm(U, axis=-1, keepdims=True)
        table = U.reshape(-1, 4)
        value = 0.0
        for length, rows in bysize.items():
            if length == 0:
                value += sum(v for _, v in rows)
                continue
            labels = np.array([w for w, _ in rows])
            q = table[np.abs(labels) - 1].copy()
            q[:, :, 1:] *= np.sign(labels)[:, :, None]
            acc = q[:, 0]
            for k in range(1, length):
                acc = ring.mul(acc, q[:, k])
            value += sum(v * t for (_, v), t in zip(rows, acc[:, 0]))
        s = shape.jets(U[tuple(shape.keys.T)][None])[component][0]
        errors.append(abs(value / (2 * 64**2) - s))
    assert max(errors) < 1e-12
    return max(errors)


def pair_check(shape, rows, rng):
    errors = []
    weights = []
    for bg in (flat, interior):
        r = rows[bg.__name__]
        a, b, c = map(float, map(F, r["tilts"]))
        U = np.zeros((4, 10, 10, 10, 3, 4))
        U[..., 0] = 1
        for e in np.ndindex(3, 10, 10, 10):
            U[(*e, 0, 0)] = bg(e)
        for _ in range(12):
            p = rng.normal(size=(2, 4))
            p /= np.linalg.norm(p, axis=1, keepdims=True)
            for key, q in zip(PAIR, p):
                U[(*key, 0)] = bg(key) * q
            x, y = p[:, 0]
            w = np.dot(p[0, 1:], p[1, 1:])

            def evaluate(name):
                return sum(float(F(v)) * x**i * y**j * w**k for i, j, k, v in r[name])

            _, dp, dm, energy = branches(U, np.zeros((1, 4), dtype=int), shape, 3.493705679)
            errors.extend(
                [
                    abs(dp[0] - evaluate("drift")),
                    abs(dm[0] - dp[0]),
                    abs(energy[0] - evaluate("energy")),
                ]
            )
            value = 2 * sum(U[(*key, 0, 0)] for key in PAIR)
            for word in faces():
                prodq = np.array([1.0, 0, 0, 0])
                for key, sign in word:
                    u = U[(*key, 0)]
                    prodq = ring.mul(prodq, u if sign == 1 else ring.dag(u))
                value += prodq[0]
            weights.append(abs(3.493705679 * value - (a * x + b * y + c * (x * y + w))))
    assert max(errors) < 1e-11 and max(weights) < 1e-11
    return max(errors), max(weights)


def geometry(shape):
    keys = set(tuple(map(int, v)) for v in shape.keys)
    from islands import incident

    face_set = {tuple(w) for key in keys for w in incident(key)}
    tests = 0
    for mask in range(0, 16, 2):
        for w in face_set:
            colours = []
            for key, _ in w:
                if key in keys:
                    mu, *pos = key
                    colours.append(colour(label(mu, pos)) ^ ((mask >> pos[mu]) & 1))
            assert len(colours) == len(set(colours))
            tests += 1
    return tests


def beta_symmetry(shape, rng):
    data = rng.normal(size=(4, 10, 10, 10, 3, 4))
    data /= np.linalg.norm(data, axis=-1, keepdims=True)
    coords = np.indices(data.shape[1:-1])
    sign = np.stack([1 - 2 * (np.sum(coords[:mu], axis=0, dtype=int) % 2) for mu in range(4)])
    for a in range(4):
        for b in range(a):
            assert np.all(
                sign[a] * np.roll(sign[b], -1, axis=a) * np.roll(sign[a], -1, axis=b) * sign[b]
                == -1
            )
    origins = np.array([[0, 0, 0, 0], [9, 8, 9, 2], [2, 1, 4, 1]])
    before = branches(data, origins, shape, 3.493705679)
    after = branches(sign[..., None] * data, origins, shape, -3.493705679)
    delta = max(float(np.max(np.abs(a - b))) for a, b in zip(before, after))
    assert delta < 1e-11
    return delta


def main(dll):
    rows = json.loads((HERE / "pair-polynomials.json").read_bytes())
    ward = json.loads((HERE / "ward-certificates.json").read_bytes())
    integrals = json.loads((HERE / "pair-integrals.json").read_bytes())
    for name in rows:
        lo, hi = replay(rows[name], ward[name])
        l, u = map(F, integrals[name])
        assert lo < l < u < hi
    shape = Shape(2, dll)
    rng = np.random.default_rng(261128)
    words = expansion()
    cases = {r: leaf_count(r) for r in (2, 3, 4)}
    assert len(shape.keys) == 156 and cases[2][1] == 8 and cases[2][2] == 12
    assert all(a[1] >= 8 and a[2] >= 12 for a in cases.values())
    assert set(abs(k) for w in words for k in w) == {label(mu, tuple(p)) for mu, *p in shape.keys}
    summary_word = summary(words)
    assert moment(normal([(1, 2, -1, -2)])) == F(1, 4)
    assert moment(normal([(1, 1)])) == -F(1, 2)
    assert moment(normal([(1, 1, 1, 1)])) == 0
    assert moment(normal([(1,)] * 8)) == F(14, 256)
    assert laplacian({(-1, -1): 1}) == {(-1, -1): -8, (): -4}
    small = max(optimized(WEAK).values())
    matched = max(optimized(CAPS).values())
    assert small == F(24531, 100) and matched == 1837 and summary_word["max_casimir"] == 128
    assert jacobi_lower(F(4))[0]
    err, force_err = pair_check(shape, rows, rng)
    return dict(
        trace=summary_word,
        word_error=word_check(shape, words, rng),
        laplacian_word_error=word_check(shape, laplacian(words), rng, 1),
        pair_jet_error=err,
        pair_log_weight_error=force_err,
        colour_face_checks=geometry(shape),
        leaves=cases,
        opposite_coupling_mark_error=beta_symmetry(shape, rng),
        weak_budget=str(small),
        matched_budget=matched,
        matched_absolute_gain=str(
            (2048 - matched - 18 * F("3.493705679")) * 68 / (1100 * 64**4 * 1024**2)
        ),
        weak_absolute_gain=str((256 - small - 6) * 68 / (3 * 64**4 * 128**2)),
    )


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("dll", type=Path)
    p.add_argument("output", type=Path)
    a = p.parse_args()
    if a.output.exists():
        p.error("Choose a fresh output")
    out = main(a.dll)
    print(json.dumps(out, indent=2))
    with a.output.open("x", encoding="utf8") as f:
        json.dump(out, f, indent=2)
        f.write("\n")
