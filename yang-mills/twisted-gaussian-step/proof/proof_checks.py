"""Checks for PROOF.md.
A. Fejer sums (Lemma 3) and the floor bound of Theorem A against the computed Gamma.
B. Step-1 fibre matrix H(P) = D(P) + q(P)q(P)*/16: agreement with the real-space operator,
   and a certified lower bound on inf_P lambda_min(H(P)) by Lipschitz branch-and-bound.
C. Combes-Thomas constants from absolute row sums of H on Z^4.
"""
import itertools, sys, time
import numpy as np
sys.path.insert(0, '../step')
from gauss import gamma_grid, COLOURS, Qop, Qadj, shift

rng = np.random.default_rng(0)

def b(m, p):
    return sum(np.exp(1j * r * p) for r in range(m))

print("A1. Fejer sums: max |sum|b|^2 - m^2|, max (sum|b|^4 - m^4)")
for m in [1, 2, 4, 8, 16, 32, 64]:
    P = rng.uniform(0, 2 * np.pi, 200)
    al = (P[:, None] + 2 * np.pi * np.arange(m)[None, :]) / m
    B = np.abs(b(m, al)) ** 2
    print(f"  m={m:2d}: {np.abs(B.sum(1) - m**2).max():.1e}, {(B**2).sum(1).max() - m**4:.3e} (<= 0 required)")

print("\nA2. Theorem A: bound 1/(N^2 sin^2(pi/2N)) + sum_{i<n-1} 4^-i  vs computed max Gamma_{n-1}")
for N in [4, 8, 16, 32, 64, 128, 256]:
    n = int(np.log2(N)); m = 2 ** (n - 1)
    gmax = 0
    for colour in (1, 2, 3):
        s3, s4 = COLOURS[colour]
        for mu in range(4):
            G = gamma_grid((16, 16, 2, 2), (1, 1, s3, s4), m, mu, t_nodes=1200)
            gmax = max(gmax, G.max())
    bound = 1 / (N**2 * np.sin(np.pi / (2 * N))**2) + sum(4.0**-i for i in range(n - 1))
    print(f"  N={N:3d}: max Gamma = {gmax:.6f} <= bound {bound:.6f}: {gmax <= bound};  floor >= {1/bound:.6f}")
print(f"  uniform: bound <= 1/(16 sin^2(pi/8)) + 4/3 = {1/(16*np.sin(np.pi/8)**2) + 4/3:.6f}, floor >= {1/(1/(16*np.sin(np.pi/8)**2) + 4/3):.6f}")


# ---------- B. step-1 fibre matrix ----------
NS = np.array(list(itertools.product((0, 1), repeat=4)))   # 16 alias labels

def Hfib(P, mu):
    """P: (..., 4) coarse momenta. Returns (..., 16, 16) Hermitian matrices."""
    p = (P[..., None, :] + 2 * np.pi * NS) / 2             # (..., 16, 4)
    d = (2 - 2 * np.cos(p)).sum(-1)                         # (..., 16)
    bb = 1 + np.exp(1j * p)
    q = bb[..., mu] ** 2 * np.prod(np.delete(bb, mu, axis=-1), axis=-1) / 16
    H = q[..., :, None] * q[..., None, :].conj() / 16
    idx = np.arange(16)
    H[..., idx, idx] += d
    return H

def lam1(P, mu, chunk=20000):
    P = np.asarray(P)
    if P.ndim == 1 or len(P) <= chunk:
        return np.linalg.eigvalsh(Hfib(P, mu))[..., 0]
    return np.concatenate([np.linalg.eigvalsh(Hfib(P[i:i+chunk], mu))[..., 0] for i in range(0, len(P), chunk)])

print("\nB1. Step-1 operator: lambda_min on a twisted 4^4 lattice, real space vs fibre matrices")
for colour in (1, 2, 3):
    s3, s4 = COLOURS[colour]; sg = (1, 1, s3, s4)
    for mu in range(4):
        shape = (4, 4, 4, 4); n = 256
        M = np.zeros((n, n))
        for i in range(n):
            e = np.zeros(n); e[i] = 1; e = e.reshape(shape)
            lap = sum(2 * e - shift(e, d, 1, sg) - shift(e, d, -1, sg) for d in range(4))
            M[:, i] = (lap + Qadj(Qop(e, mu, sg), mu, sg)).ravel()
        lr = np.linalg.eigvalsh((M + M.T) / 2)[0]
        # allowed coarse momenta: coarse lattice 2^4, fine momenta (2 pi j + theta)/4, P = 2p mod 2 pi
        th = [0, 0, 0 if s3 == 1 else np.pi, 0 if s4 == 1 else np.pi]
        # coarse momenta P = (2 pi j + theta)/2 on a coarse ring of 2 sites with the same sign
        grids = [(2 * np.pi * np.arange(2) + th[d]) / 2 for d in range(4)]
        Ps = np.array(list(itertools.product(*grids)))
        lf = lam1(Ps, mu).min()
        print(f"  colour {colour} mu {mu}: real space {lr:.12f}, fibre {lf:.12f}, diff {abs(lr-lf):.1e}")

print("\nB2. Lipschitz check: max over random pairs of |dlam| / sum|dP| (bound used: 1.25)")
for mu in (0, 2):
    P = rng.uniform(0, 2 * np.pi, (20000, 4)); dP = rng.normal(size=(20000, 4)) * 1e-4
    r = np.abs(lam1(P + dP, mu) - lam1(P, mu)) / np.abs(dP).sum(1)
    print(f"  mu={mu}: max ratio {r.max():.4f}")

# B3 (certified lower bound by branch-and-bound) is in certify.py.
