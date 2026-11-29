"""Exact two-site Q8 transfer control for winding density and Gauss projection."""
from fractions import Fraction
from itertools import product
import numpy as np


def main():
    group = (1, -1, 2, -2, 3, -3, 4, -4)
    table = ((1, 2, 3, 4), (2, -1, 4, -3), (3, -4, -1, 2), (4, 3, -2, -1))
    def mul(x, y):
        return (1 if x*y > 0 else -1)*table[abs(x)-1][abs(y)-1]
    inv = {x: next(y for y in group if mul(x, y) == 1) for x in group}
    weights = {x: 4 if x == 1 else 1 if x == -1 else 2 for x in group}
    chi = {x: 2 if x == 1 else -2 if x == -1 else 0 for x in group}
    configs = list(product(group, repeat=2))
    idx = {pair: i for i, pair in enumerate(configs)}
    def act(g, h, u, v):
        return (mul(mul(g, u), inv[h]), mul(mul(h, v), inv[g]))
    perms = [[idx[act(g, h, u, v)] for u, v in configs] for g, h in configs]
    rows = np.arange(len(configs))
    # Nonsymmetric placement of the spatial circle's class weight is similar
    # to the positive symmetric transfer. Common Haar factors cancel in ratios.
    transfer = np.array([
        [weights[mul(u, inv[x])]*weights[mul(v, inv[y])]*weights[mul(x, y)]
         for x, y in configs] for u, v in configs], dtype=object)
    projector_sum = np.zeros((64, 64), dtype=object)
    charge_sum = np.zeros_like(projector_sum)
    for (g, h), perm in zip(configs, perms):
        projector_sum[rows, perm] += 1
        charge_sum[rows, perm] += 4*chi[g]*chi[h]
    assert np.array_equal(projector_sum @ projector_sum, 64*projector_sum)
    assert np.array_equal(charge_sum @ charge_sum, 64*charge_sum)
    assert not np.any(projector_sum @ charge_sum)
    assert np.array_equal(transfer @ projector_sum, projector_sum @ transfer)
    previous = None
    for steps in (1, 4, 12):
        power = np.linalg.matrix_power(transfer, steps)
        twisted = [sum(power[rows, perm]) for perm in perms]
        physical = Fraction(sum(twisted), 64)
        assert physical == Fraction(np.trace(power @ projector_sum), 64)
        raw_ratio = Fraction(twisted[idx[(1, 1)]], physical)
        charge_trace = sum(t*chi[g]*chi[h] for (g, h), t in zip(configs, twisted))
        assert 4*charge_trace == np.trace(power @ charge_sum)
        assert 0 <= Fraction(charge_trace, sum(twisted)) <= 4*Fraction(15, 16)**steps
        error = max(abs(Fraction(t, physical)-1) for t in twisted)
        assert raw_ratio >= 1 and (previous is None or error < previous)
        previous = error
        print(f"Q8 T={steps:2d}: raw/physical={float(raw_ratio):.8f}, largest winding density error={float(error):.8f}.")


if __name__ == "__main__":
    main()
