import numpy as np
from gauss import *

rng = np.random.default_rng(1)
signs = (1, 1, -1, 1)
mu = 2
# adjointness of Q
A = rng.normal(size=(8, 8, 8, 8)); B = rng.normal(size=(4, 4, 4, 4))
print("adjoint check", np.dot(Qop(A, mu, signs).ravel(), B.ravel()) - np.dot(A.ravel(), Qadj(B, mu, signs).ravel()))

for colour in (1, 2, 3):
    s3, s4 = COLOURS[colour]; sg = (1, 1, s3, s4)
    for mu in range(4):
        # V1: Gamma_1 real-space from Gamma_0 vs alias formula
        N = 8; Bf = 16
        G0 = gamma_grid((Bf, Bf, N, N), sg, 1, mu)
        d0 = np.zeros((Bf // 2, Bf // 2, N // 2, N // 2)); d0[0, 0, 0, 0] = 1
        G1rs = tfft(Qop(apply_G(Qadj(d0, mu, sg), G0, sg).real, mu, sg), sg).real + 1
        G1t = gamma_grid((Bf // 2, Bf // 2, N // 2, N // 2), sg, 2, mu)
        e1 = np.abs(G1rs / G1t - 1).max()
        # V2: Gamma_2 from Gamma_1 grid vs alias formula m = 4
        d1 = np.zeros((Bf // 4, Bf // 4, N // 4, N // 4)); d1[0, 0, 0, 0] = 1
        G2rs = tfft(Qop(apply_G(Qadj(d1, mu, sg), G1t, sg).real, mu, sg), sg).real + 1
        G2t = gamma_grid((Bf // 4, Bf // 4, N // 4, N // 4), sg, 4, mu)
        e2 = np.abs(G2rs / G2t - 1).max()
        print(f"colour {colour} mu {mu}: Gamma1 rel err {e1:.1e}, Gamma2 rel err {e2:.1e}")

# V3: Woodbury fluctuation covariance vs dense inverse, tiny lattice, step k = 2 (G = Gamma_1)
for colour in (1, 2):
    s3, s4 = COLOURS[colour]; sg = (1, 1, s3, s4)
    mu = 0
    shape = (4, 4, 4, 4)
    G = gamma_grid(shape, sg, 2, mu)
    n = int(np.prod(shape))
    MG = np.zeros((n, n)); MQ = np.zeros((n // 16, n))
    for i in range(n):
        e = np.zeros(n); e[i] = 1; e = e.reshape(shape)
        MG[:, i] = apply_G(e, G, sg).real.ravel()
        MQ[:, i] = Qop(e, mu, sg).ravel()
    Cd = np.linalg.inv(np.linalg.inv(MG) + MQ.T @ MQ)
    _, Gk, _ = None, None, None
    d0 = np.zeros((2, 2, 2, 2)); d0[0, 0, 0, 0] = 1
    Gk = tfft(Qop(apply_G(Qadj(d0, mu, sg), G, sg).real, mu, sg), sg).real + 1
    err = 0
    for x0 in [(0, 0, 0, 0), (1, 0, 1, 1), (3, 2, 1, 0)]:
        v = fluct_column(G, Gk, sg, mu, x0)
        idx = np.ravel_multi_index(x0, shape)
        err = max(err, np.abs(v.real.ravel() - Cd[:, idx]).max(), np.abs(v.imag).max())
    print(f"colour {colour}: Woodbury vs dense max err {err:.1e}, symmetric {np.abs(Cd - Cd.T).max():.1e}, min eig {np.linalg.eigvalsh((Cd + Cd.T) / 2).min():.3e}")
