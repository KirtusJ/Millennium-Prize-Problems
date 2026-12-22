"""Evaluate GammaLast exactly as defined in GaussFloor.lean (direct alias sums) and compare
with the independent code in step/gauss.py at allowed last-scale momenta."""
import itertools, sys
import numpy as np
sys.path.insert(0, '../step')
from gauss import gamma_grid, grid_momenta

def F(m, phi):
    return abs(sum(np.exp(1j * j * phi) for j in range(m))) ** 2

def wt_sum(m, mu, P, with_denominator):
    tot = 0.0
    for r in itertools.product(range(m), repeat=4):
        p = [(P[d] + 2 * np.pi * r[d]) / m for d in range(4)]
        w = np.prod([F(m, p[d]) ** (2 if d == mu else 1) for d in range(4)])
        if with_denominator:
            w /= sum(4 * np.sin(x / 2) ** 2 for x in p)
        tot += w
    return tot

def gamma_last_lean(n, mu, P):
    m = 2 ** (n - 1)
    g = wt_sum(m, mu, P, True) / m ** 12
    g += sum(wt_sum(2 ** i, mu, P, False) / (2 ** i) ** 12 for i in range(n - 1))
    return g

rng = np.random.default_rng(5)
worst = 0
for n in (2, 3):
    N = 2 ** n
    for colour, (s3, s4) in {1: (-1, 1), 2: (-1, -1), 3: (1, -1)}.items():
        for mu in range(4):
            Bg = 8
            G = gamma_grid((Bg, Bg, 2, 2), (1, 1, s3, s4), 2 ** (n - 1), mu, t_nodes=1500)
            for _ in range(3):
                i0, i1, i2, i3 = rng.integers(0, Bg), rng.integers(0, Bg), rng.integers(0, 2), rng.integers(0, 2)
                P = [grid_momenta(Bg, 1)[i0], grid_momenta(Bg, 1)[i1], grid_momenta(2, s3)[i2], grid_momenta(2, s4)[i3]]
                a = gamma_last_lean(n, mu, P); b = G[i0, i1, i2, i3]
                worst = max(worst, abs(a / b - 1))
print(f"max relative difference, Lean definition vs step/gauss.py (n = 2, 3; all colours, components): {worst:.1e}")
