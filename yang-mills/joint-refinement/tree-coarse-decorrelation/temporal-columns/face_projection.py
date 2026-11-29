"""Exact Haar projection of the full side-ten source onto squared elementary traces."""

import argparse
from fractions import Fraction as F
from itertools import combinations, product
from pathlib import Path
import json
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "vacuum-moments"))
from haar_words import expansion, label, profile
from haar_gram import tree_moment


def compute():
    words = expansion()
    active = {abs(e) for w in words for e in w}
    even = [(w, n) for w, n in words.items() if all(j % 2 == 0 for j in profile(w).values())]
    coeff = {}
    counts = {}
    for mu, nu in combinations(range(3), 2):
        total = 0
        for x in product(range(10), repeat=3):
            a = list(x)
            a[mu] = (a[mu] + 1) % 10
            b = list(x)
            b[nu] = (b[nu] + 1) % 10
            p = (label(mu, x), label(nu, a), -label(mu, b), -label(nu, x))
            if any(abs(e) not in active for e in p):
                continue
            total += 1
            # E g = 0. The Haar norm squared of each centered face is 1/16.
            j = sum(n * tree_moment(w, p + p) for w, n in even)
            c = -8 * j / (2 * 64**2)
            if c:
                coeff[(mu, nu, *x)] = c
        counts[str((mu, nu))] = total
    data = json.loads((HERE.parent / "vacuum-moments/haar-gram.json").read_bytes())
    norm = sum(v * v for v in coeff.values()) / 16
    assert sum(coeff.values()) == 0
    return dict(
        faces_in_support=counts,
        parity_words=len(even),
        coefficients=[[list(k), str(v)] for k, v in coeff.items()],
        captured_source_fraction=str(norm / F(data["source_square"])),
        captured_energy_fraction=str(32 * norm / F(data["gradient_energy"])),
        captured_generator_fraction=str(1024 * norm / F(data["generator_square"])),
    )


if __name__ == "__main__":
    a = argparse.ArgumentParser(description=__doc__)
    a.add_argument("--output", type=Path)
    path = a.parse_args().output
    record = compute()
    print({k: v for k, v in record.items() if k != "coefficients"})
    print(len(record["coefficients"]), "nonzero face coefficients")
    if path:
        with path.open("x", encoding="utf8", newline="\n") as f:
            f.write(json.dumps(record, indent=2) + "\n")
