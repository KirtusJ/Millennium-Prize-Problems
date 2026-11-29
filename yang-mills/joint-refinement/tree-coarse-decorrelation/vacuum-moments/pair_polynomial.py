"""Exact invariant polynomial for two adjacent active SU(2) links of the full shape."""

import argparse
from fractions import Fraction as F
from functools import reduce
from itertools import product
import json
from math import lcm
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "multi-link"))
from islands import (
    BASIS,
    BETA,
    ZERO,
    Shape,
    add,
    face_sign,
    incident,
    interpolate,
    linear,
    mul,
    scale,
)
from outer_scan import interior, flat

# Parallel terminal y-links on opposite edges of one yz face.
PAIR = ((1, 3, 1, 1), (1, 3, 1, 2))
IDENT = (1, 0, 0, 0)


def jet(shape, local, bg):
    """Sparse ambient first derivatives and trace of second derivatives."""
    nodes = []
    for op, a, b, _, _ in shape.rows.tolist():
        if op == 0:
            key = tuple(shape.keys[a])
            q = local.get(key, (bg(key), 0, 0, 0))
            d = lcm(*(F(t).denominator for t in q))
            v = tuple(int(t * d) for t in q)
            nodes.append((d, v, scale(-3, v), {(a, i): mul(v, j) for i, j in enumerate(BASIS)}))
            continue
        da, u, lu, gu = nodes[a]
        db, v, lv, gv = nodes[b]
        if op == 1:
            d = da * db
            w = mul(u, v)
            lap = add(mul(lu, v), mul(u, lv))
            common = gu.keys() & gv.keys()
            for k in common:
                lap = add(lap, scale(2, mul(gu[k], gv[k])))
            grad = {k: mul(t, v) for k, t in gu.items()}
            for k, t in gv.items():
                grad[k] = add(grad.get(k, ZERO), mul(u, t))
        elif op in (2, 3):
            d = da
            w, lap = (linear(op, t, ZERO, 1, 0) for t in (u, lu))
            grad = {k: linear(op, t, ZERO, 1, 0) for k, t in gu.items()}
        else:
            common = lcm(da, db)
            aa, bb = common // da, (1 if op == 4 else -1) * common // db
            d = 2 * common if op == 4 else common
            w, lap = linear(op, u, v, aa, bb), linear(op, lu, lv, aa, bb)
            grad = {
                k: linear(op, gu.get(k, ZERO), gv.get(k, ZERO), aa, bb)
                for k in gu.keys() | gv.keys()
            }
        nodes.append((d, w, lap, {k: t for k, t in grad.items() if any(t)}))
    d, _, lap, grad = nodes[-1]
    return F(lap[0], d), {
        (tuple(shape.keys[e]), i): F(t[0], d) for (e, i), t in grad.items() if t[0]
    }


def adj(q):
    return (q[0], -q[1], -q[2], -q[3])


def faces():
    return {tuple(word) for key in PAIR for word in incident(key)}


def couplings(bg):
    # Relative coordinates U=sigma*u, V=sigma'*v; shared face trace is
    # sigma_p (xy + Im(u) dot Im(v)) for these parallel opposite edges.
    terms = [2 * bg(key) for key in PAIR]
    shared = []
    for word in faces():
        seen = [k for k, key in enumerate(PAIR) if key in dict(word)]
        if len(seen) == 2:
            signs = dict(word)
            assert signs[PAIR[0]] == -signs[PAIR[1]]
            shared.append(face_sign(word, bg))
        else:
            terms[seen[0]] += face_sign(word, bg)
    assert len(shared) == 1
    return [BETA * t for t in terms + shared]


def full_value(shape, bg, x, y, z):
    u = (x[0], x[1], F(0), F(0))
    v = (y[0], y[1] * z[0], y[1] * z[1], F(0))
    local = {key: scale(bg(key), q) for key, q in zip(PAIR, (u, v))}
    lap, grad = jet(shape, local, bg)
    drift = F(0)
    for key, q in local.items():
        for i, a in enumerate(BASIS):
            drift += 2 * grad.get((key, i), 0) * mul(q, a)[0]
    for word in faces():
        links = [local.get(key, (bg(key), 0, 0, 0)) for key, _ in word]
        factors = [q if sign == 1 else adj(q) for q, (_, sign) in zip(links, word)]
        for j, (key, sign) in enumerate(word):
            for i, a in enumerate(BASIS):
                gradient = grad.get((key, i), 0)
                if gradient:
                    terms = factors.copy()
                    dq = mul(links[j], a)
                    terms[j] = dq if sign == 1 else adj(dq)
                    drift += gradient * reduce(mul, terms, IDENT)[0]
    return lap + BETA * drift, sum(t * t for t in grad.values())


def cosines():
    # Positive sines and distinct rational cosines; all rotations stay on S3.
    for t in map(F, ("1", "1/2", "2", "1/3", "3", "2/3", "3/2", "1/4", "4", "3/4", "4/3")):
        yield (1 - t * t) / (1 + t * t), 2 * t / (1 + t * t)


def expand(shape, bg):
    nodes = list(cosines())
    # Terminal links occur only in a terminal plaquette, zero times in transport.
    # Check the ambient per-link bounds by the complete expression graph.
    degree = []
    for op, a, b, _, _ in shape.rows:
        if op == 0:
            row = tuple(int(tuple(shape.keys[a]) == e) for e in PAIR)
        elif op == 1:
            row = tuple(x + y for x, y in zip(degree[a], degree[b]))
        elif op in (2, 3):
            row = degree[a]
        else:
            row = tuple(map(max, zip(degree[a], degree[b])))
        degree.append(row)
    assert degree[-1] == (2, 2)
    vals = {
        (i, j, k): full_value(shape, bg, nodes[i], nodes[j], nodes[k])
        for i, j, k in product(range(5), repeat=3)
    }
    results = []
    for obs, d in enumerate((3, 4)):
        # First expand in the scalar product of imaginary vectors, then x,y.
        angular = {}
        for i, j in product(range(d + 1), repeat=2):
            angular[i, j] = interpolate(
                [
                    (nodes[k][0] * nodes[i][1] * nodes[j][1], vals[i, j, k][obs])
                    for k in range(d + 1)
                ]
            )
        poly = {}
        for c in range(d + 1):
            mid = []
            count = d + 1 - c
            for j in range(count):
                mid.append(
                    interpolate(
                        [
                            (nodes[i][0], angular[i, j][c] if len(angular[i, j]) > c else F(0))
                            for i in range(count)
                        ]
                    )
                )
            for a in range(count):
                coeff = interpolate(
                    [(nodes[j][0], mid[j][a] if len(mid[j]) > a else F(0)) for j in range(count)]
                )
                for b, q in enumerate(coeff):
                    if q:
                        poly[a, b, c] = q
        for (i, j, k), row in vals.items():
            assert evaluate(poly, nodes[i], nodes[j], nodes[k]) == row[obs]
        results.append(poly)
    for i, j, k in ((5, 6, 7), (8, 5, 6)):
        marks = full_value(shape, bg, nodes[i], nodes[j], nodes[k])
        assert tuple(evaluate(p, nodes[i], nodes[j], nodes[k]) for p in results) == marks
    return dict(
        tilts=list(map(str, couplings(bg))),
        **{
            label: [[a, b, c, str(q)] for (a, b, c), q in p.items()]
            for label, p in zip(("drift", "energy"), results)
        },
    )


def evaluate(p, x, y, z):
    w = x[1] * y[1] * z[0]
    return sum(v * x[0] ** a * y[0] ** b * w**c for (a, b, c), v in p.items())


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("dll", type=Path)
    p.add_argument("output", type=Path)
    a = p.parse_args()
    if a.output.exists():
        p.error("Choose a fresh output")
    shape = Shape(2, a.dll)
    out = {}
    for bg in (flat, interior):
        out[bg.__name__] = expand(shape, bg)
        print(
            bg.__name__,
            out[bg.__name__]["tilts"],
            len(out[bg.__name__]["drift"]),
            len(out[bg.__name__]["energy"]),
            flush=True,
        )
    with a.output.open("x", encoding="utf8") as f:
        json.dump(out, f, indent=2)
        f.write("\n")
