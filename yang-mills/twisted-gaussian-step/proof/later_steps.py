"""Evidence (sampled, not certified) for the later steps on the untwisted Z^4 symbols:
lambda_min of H_k(P) = diag(1/Gamma_{k-1}(p_n)) + q q*/16, k = 1..7."""
import itertools, numpy as np
NS = np.array(list(itertools.product((0, 1), repeat=4)))

def fej(m, p):
    den = np.sin(p / 2) ** 2
    return np.where(den < 1e-30, float(m * m), np.sin(m * p / 2) ** 2 / np.where(den < 1e-30, 1, den))

def gamma_pts(p, m, mu, t_nodes=500):
    """Z^4 symbol Gamma_j at points p (M,4), block side m = 2^j (fine units)."""
    M = len(p)
    if m == 1:
        p2 = (2 - 2 * np.cos(p)).sum(1)
        return np.where(p2 > 0, 1 / np.where(p2 > 0, p2, 1), np.inf)
    al = (p[:, :, None] + 2 * np.pi * np.arange(m)) / m             # (M,4,m)
    w = np.stack([fej(m, al[:, d]) ** (2 if d == mu else 1) * m ** -3.0 for d in range(4)], 1)
    lam = 4 * np.sin(al / 2) ** 2
    s = np.linspace(np.log(1e-10), np.log(1e7), t_nodes); t = np.exp(s); ds = s[1] - s[0]
    out = np.zeros(M)
    for ti in t:
        out += ds * ti * np.prod((w * np.exp(-ti * lam)).sum(2), axis=1)
    mm = m
    while mm >= 2:
        mm //= 2
        if mm == 1: out += 1.0
        else:
            al2 = (p[:, :, None] + 2 * np.pi * np.arange(mm)) / mm
            out += np.prod(np.stack([(fej(mm, al2[:, d]) ** (2 if d == mu else 1)).sum(1) * mm ** -3.0 for d in range(4)], 1), axis=1)
    return out

def lam_k(P, k, mu):
    M = len(P)
    p = (P[:, None, :] + 2 * np.pi * NS) / 2                       # (M,16,4)
    G = gamma_pts(p.reshape(-1, 4), 2 ** (k - 1), mu).reshape(M, 16)
    with np.errstate(divide='ignore'):
        dinv = np.where(np.isinf(G), 0.0, 1 / G)
    bb = 1 + np.exp(1j * p)
    q = bb[..., mu] ** 2 * np.prod(np.delete(bb, mu, axis=-1), axis=-1) / 16
    H = q[..., :, None] * q[..., None, :].conj() / 16
    H[:, np.arange(16), np.arange(16)] += dinv
    return np.linalg.eigvalsh(H)[:, 0]

rng = np.random.default_rng(3)
P = np.vstack([rng.uniform(0, np.pi, (3000, 4)), rng.uniform(0, 0.2, (1000, 4)), np.zeros((1, 4))])
for k in range(1, 8):
    out = []
    for mu in (0, 2):
        l = lam_k(P, k, mu)
        out.append((l.min(), P[np.argmin(l)]))
    print(f"k={k}: sampled min lambda(H_k): mu=0 {out[0][0]:.5f}, mu=2 {out[1][0]:.5f} (at P={np.round(out[0][1],3)})", flush=True)
