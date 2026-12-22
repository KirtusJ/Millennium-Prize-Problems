"""Gaussian step: block covariances of the free twisted SU(2) field.

Conventions (PLAN.md, stipulations S1-S8):
- Each adjoint colour of the linearised field is a real abelian field with sign
  conditions (s3, s4) in the small-torus directions: colour 1 (-,+), colour 2 (-,-),
  colour 3 (+,-). Base directions 0, 1 periodic.
- Feynman gauge: quadratic form Delta_1 = p^2 on each component mu (diagonal in mu).
- One RG step, block factor 2: (QA)_mu(y) = 2^-4 sum_{r in {0,1}^4} sum_{i<2} A_mu(2y + r + i e_mu),
  with Gaussian constraint exp(-1/2 |B - QA|^2).
- Gamma_k = covariance of the scale-k field B_k = Q B_{k-1} + xi_k, xi_k white, variance 1.
  Gamma_0 = 1/p^2.
- Fluctuation covariance of step k (on the scale-(k-1) lattice):
  C_k = (Gamma_{k-1}^{-1} + Q*Q)^{-1} = G - G Q* Gamma_k^{-1} Q G,   G = Gamma_{k-1}.

Gamma_j on a scale-j grid is computed from the exact alias sum over the fine lattice,
factorised with 1/p^2 = int_0^inf exp(-t p^2) dt, plus the averaged noise terms.
"""
import numpy as np

COLOURS = {1: (-1, 1), 2: (-1, -1), 3: (1, -1)}


def grid_momenta(n, s):
    th = 0.0 if s == 1 else np.pi
    return (2 * np.pi * np.arange(n) + th) / n


def fejer(m, p):
    """|b_m(p)|^2 = |sum_{r<m} e^{irp}|^2."""
    p = np.asarray(p, float)
    num = np.sin(m * p / 2) ** 2
    den = np.sin(p / 2) ** 2
    out = np.where(den < 1e-30, float(m * m), num / np.where(den < 1e-30, 1.0, den))
    return out


def alias_points(P, m):
    r = np.arange(m)
    return (P[:, None] + 2 * np.pi * r[None, :]) / m      # shape (len(P), m)


def gamma_grid(shape, signs, m_scale, mu, t_nodes=700):
    """Gamma_j^mu on the scale-j grid with block side m_scale = 2^j (fine units).
    shape = (Bb, Bb, nf, nf) sizes of the scale-j grid; signs = (1, 1, s3, s4)."""
    P = [grid_momenta(shape[d], signs[d]) for d in range(4)]
    m = m_scale
    # Gaussian part
    if m == 1:
        p2 = sum(np.meshgrid(*[4 * np.sin(P[d] / 2) ** 2 for d in range(4)], indexing="ij", sparse=True))
        return 1.0 / p2
    al = [alias_points(P[d], m) for d in range(4)]
    w = [fejer(m, al[d]) ** (2 if d == mu else 1) * m ** -3.0 for d in range(4)]   # (n_d, m)
    lam = [4 * np.sin(al[d] / 2) ** 2 for d in range(4)]
    lmin = sum(l.min() for l in lam)
    lmin = max(lmin, 1e-12)
    s = np.linspace(np.log(1e-10), np.log(60.0 / lmin), t_nodes)
    t = np.exp(s)
    ds = s[1] - s[0]
    wts = np.full(t_nodes, ds); wts[0] = wts[-1] = ds / 2
    out = np.zeros(shape)
    for ti, wi in zip(t, wts):
        f = [(w[d] * np.exp(-ti * lam[d])).sum(axis=1) for d in range(4)]
        out += wi * ti * (f[0][:, None, None, None] * f[1][None, :, None, None]
                          * f[2][None, None, :, None] * f[3][None, None, None, :])
    # noise terms: steps j' = 1..j, averaged by m' = m / 2^{j'}
    mm = m
    while mm >= 2:
        mm //= 2   # noise of step with remaining averaging side mm
        if mm == 1:
            out += 1.0
        else:
            al2 = [alias_points(P[d], mm) for d in range(4)]
            f = [(fejer(mm, al2[d]) ** (2 if d == mu else 1)).sum(axis=1) * mm ** -3.0 for d in range(4)]
            out += (f[0][:, None, None, None] * f[1][None, :, None, None]
                    * f[2][None, None, :, None] * f[3][None, None, None, :])
    return out


# ---------- real-space operators with sign conditions ----------

def tfft(f, signs):
    g = f.astype(complex)
    for d in range(4):
        if signs[d] == -1:
            n = f.shape[d]
            ph = np.exp(-1j * np.pi * np.arange(n) / n)
            sh = [1, 1, 1, 1]; sh[d] = n
            g = g * ph.reshape(sh)
    return np.fft.fftn(g)


def itfft(F, signs):
    g = np.fft.ifftn(F)
    for d in range(4):
        if signs[d] == -1:
            n = F.shape[d]
            ph = np.exp(1j * np.pi * np.arange(n) / n)
            sh = [1, 1, 1, 1]; sh[d] = n
            g = g * ph.reshape(sh)
    return g


def shift(f, d, j, signs):
    """g(x) = f(x + j e_d) with sign on wrapping (j = +1 or -1)."""
    n = f.shape[d]
    g = np.roll(f, -j, axis=d)
    if signs[d] == -1:
        idx = [slice(None)] * 4
        idx[d] = n - 1 if j == 1 else 0
        g[tuple(idx)] *= -1
    return g


def Qop(A, mu, signs):
    line = A + shift(A, mu, 1, signs)
    s = line.shape
    return line.reshape(s[0] // 2, 2, s[1] // 2, 2, s[2] // 2, 2, s[3] // 2, 2).sum(axis=(1, 3, 5, 7)) / 16.0


def Qadj(B, mu, signs):
    up = B
    for d in range(4):
        up = np.repeat(up, 2, axis=d)
    return (up + shift(up, mu, -1, signs)) / 16.0


def apply_G(f, G, signs):
    return itfft(tfft(f, signs) * G, signs)


def step_objects(N, Bg, k, colour, mu, t_nodes=700):
    """Return G = Gamma_{k-1} on the scale-(k-1) grid and Gamma_k on the scale-k grid."""
    s3, s4 = COLOURS[colour] if colour in COLOURS else colour
    signs = (1, 1, s3, s4)
    nf = N // 2 ** (k - 1)
    shape = (Bg, Bg, nf, nf)
    G = gamma_grid(shape, signs, 2 ** (k - 1), mu, t_nodes)
    d0 = np.zeros((Bg // 2, Bg // 2, nf // 2, nf // 2)); d0[0, 0, 0, 0] = 1.0
    col = Qop(apply_G(Qadj(d0, mu, signs), G, signs), mu, signs)
    Gk = tfft(col, signs)
    Gk = Gk.real + 1.0
    return G, Gk, signs


def fluct_column(G, Gk, signs, mu, x0):
    shape = G.shape
    dlt = np.zeros(shape); dlt[x0] = 1.0
    v1 = apply_G(dlt, G, signs)
    w = Qop(v1.real, mu, signs)
    z = itfft(tfft(w, signs) / Gk, signs).real
    v = v1 - apply_G(Qadj(z, mu, signs), G, signs)
    return v


def base_profile(v, x0):
    a = np.abs(v.real)
    Bg = a.shape[0]
    a = np.roll(a, (-x0[0], -x0[1]), axis=(0, 1))
    i = np.minimum(np.arange(Bg), Bg - np.arange(Bg))
    dist = np.maximum(i[:, None], i[None, :])
    fib = a.max(axis=(2, 3))
    prof = np.array([fib[dist == r].max() for r in range(Bg // 2 + 1)])
    return prof
