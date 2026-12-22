"""Certified lower bound on inf_P lambda_min(H(P)) for the step-1 fibre matrix
H(P) = diag(p^2(p_n)) + q q*/16 (PROOF.md, Theorem B, step 1).
Branch-and-bound over P in [0, pi]^4 (the symbol is even in each P_nu) with the
Lipschitz bound |d lambda| <= 1.25 sum_nu |dP_nu|: a cell of half-width h is accepted
when lambda_min(centre) - 4 * 1.25 * h >= target. Floating point, no interval arithmetic."""
import itertools, time
import numpy as np

NS = np.array(list(itertools.product((0, 1), repeat=4)))
L = 1.25

def Hfib(P, mu):
    p = (P[..., None, :] + 2 * np.pi * NS) / 2
    d = (2 - 2 * np.cos(p)).sum(-1)
    bb = 1 + np.exp(1j * p)
    q = bb[..., mu] ** 2 * np.prod(np.delete(bb, mu, axis=-1), axis=-1) / 16
    H = q[..., :, None] * q[..., None, :].conj() / 16
    idx = np.arange(16)
    H[..., idx, idx] += d
    return H

def lam1(P, mu, chunk=20000):
    P = np.asarray(P)
    return np.concatenate([np.linalg.eigvalsh(Hfib(P[i:i + chunk], mu))[..., 0]
                           for i in range(0, len(P), chunk)])

def certify(mu, target, h0=np.pi / 16):
    c1 = (np.arange(8) + 0.5) * (2 * h0)
    cells = np.array(list(itertools.product(c1, repeat=4))); h = h0
    total = 0; seen = np.inf
    while len(cells):
        lam = lam1(cells, mu)
        seen = min(seen, lam.min())
        if lam.min() < target:
            return False, seen, total
        bad = cells[lam - 4 * L * h < target]
        total += len(cells)
        h /= 2
        if h < 1e-6:
            return False, seen, total
        offs = np.array(list(itertools.product((-h, h), repeat=4)))
        cells = (bad[:, None, :] + offs[None, :, :]).reshape(-1, 4)
    return True, seen, total

rng = np.random.default_rng(0)
for mu in (0, 2):
    P = rng.uniform(0, np.pi, (200000, 4))
    lmin = lam1(P, mu).min()
    lmin = min(lmin, lam1(np.zeros((1, 4)), mu)[0])
    print(f"mu={mu}: sampled min {lmin:.6f} (value at P = 0: {lam1(np.zeros((1, 4)), mu)[0]:.6f})", flush=True)
    t0 = time.time()
    target = np.floor(0.9 * lmin * 1000) / 1000
    ok, seen, tot = certify(mu, target)
    print(f"  certified lambda_min >= {target}: {ok} ({tot} cells evaluated, min seen {seen:.6f}, {time.time()-t0:.0f}s)", flush=True)
