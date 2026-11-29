"""Trace expansion of the twice-averaged Wilson shape on the side-ten spatial torus."""

from collections import Counter
from itertools import product
import json


def inverse(word):
    return tuple(-e for e in reversed(word))


def reduce_word(word):
    out = []
    for key in word:
        if out and key == -out[-1]:
            out.pop()
        else:
            out.append(key)
    while len(out) >= 2 and out[0] == -out[-1]:
        out = out[1:-1]
    return tuple(out)


def canonical(word):
    w = reduce_word(word)
    if not w:
        return ()
    return min(b[i:] + b[:i] for b in (w, inverse(w)) for i in range(len(w)))


def label(axis, x):
    return 1 + axis * 1000 + x[0] * 100 + x[1] * 10 + x[2]


def plaquette(x):
    x1 = (x[0] + 1, x[1], x[2])
    x2 = (x[0], x[1] + 1, x[2])
    return (label(0, x), label(1, x1), -label(0, x2), -label(1, x))


def paths(z):
    out = []
    for choices in product((0, 1), repeat=6):
        x = [0, 0, z]
        path = []
        for axis, take in zip((0, 1, 2, 0, 1, 2), choices):
            if take:
                path.append(label(axis, x))
                x[axis] += 1
        out.append(tuple(path) + plaquette(x) + inverse(path))
    return out


def expansion():
    # 2*64^2*g is an integer combination of normalized traces.
    words = Counter()
    for z, sign in ((0, 1), (2, -1)):
        loops = paths(z)
        for a, b in product(loops, repeat=2):
            words[canonical(a + inverse(b))] += sign
            words[canonical(a + b)] -= sign
    return {w: c for w, c in words.items() if c}


def profile(w):
    return Counter(map(abs, w))


def summary(words):
    strata = Counter()
    ceilings = Counter()
    for w in words:
        counts = profile(w)
        strata[tuple(sorted(e for e, n in counts.items() if n % 2))] += 1
        ceilings[sum(n * (n + 2) for n in counts.values())] += 1
    return dict(
        words=len(words),
        maximum_length=max(map(len, words)),
        max_casimir=max(ceilings),
        casimir_histogram=sorted(ceilings.items()),
        parity_classes=len(strata),
        max_class=max(strata.values()),
        ordered_gram_candidates=sum(v * v for v in strata.values()),
        zero_parity=strata[()],
    )


if __name__ == "__main__":
    print(json.dumps(summary(expansion())))
