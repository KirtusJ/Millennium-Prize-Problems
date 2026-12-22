"""Check S7: the 1-form averaging Q commutes with d (Q d = d Q0) for one real colour
component with sign-twisted boundary conditions in the small-torus directions.
Lattice (Z/B)^2 x (Z/N)^2, block factor L = 2. Directions 0,1 base (periodic),
2,3 fibre with signs s = (s2, s3) in {+1,-1}."""
import itertools
import numpy as np

def run(B, N, s, L=2, seed=0):
    rng = np.random.default_rng(seed)
    dims = (B, B, N, N)
    sign = (1, 1, s[0], s[1])
    lam = rng.normal(size=dims)

    def shift(f, mu, j):
        # value at x + j e_mu, with the sign picked up when crossing the boundary
        idx = np.arange(dims[mu])
        g = np.take(f, (idx + j) % dims[mu], axis=mu)
        wraps = ((idx + j) // dims[mu]) % 2
        if sign[mu] == -1:
            fac = np.where(wraps == 1, -1.0, 1.0)
            shape = [1, 1, 1, 1]; shape[mu] = dims[mu]
            g = g * fac.reshape(shape)
        return g

    def d0(f):
        return [shift(f, mu, 1) - f for mu in range(4)]

    def Q0(f):
        c = tuple(n // L for n in dims)
        return f.reshape(c[0], L, c[1], L, c[2], L, c[3], L).mean(axis=(1, 3, 5, 7))

    def Q1(A):
        out = []
        for mu in range(4):
            line = sum(shift(A[mu], mu, j) for j in range(L))
            out.append(Q0(line))
        return out

    def d0c(f):
        # coarse d with the same sign conditions on the coarse lattice
        c = f.shape
        res = []
        for mu in range(4):
            g = np.roll(f, -1, axis=mu)
            if sign[mu] == -1:
                fac = np.ones(c[mu]); fac[-1] = -1.0
                shape = [1, 1, 1, 1]; shape[mu] = c[mu]
                g = g * fac.reshape(shape)
            res.append(g - f)
        return res

    lhs = Q1(d0(lam))
    rhs = d0c(Q0(lam))
    return max(np.abs(l - r).max() for l, r in zip(lhs, rhs))

for N in [4, 8, 16]:
    for s in [(1, 1), (-1, 1), (1, -1), (-1, -1)]:
        print(f"N={N} signs={s}: max |Q d lam - d Q0 lam| = {run(4, N, s):.2e}")
