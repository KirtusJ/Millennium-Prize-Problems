"""Small checks for the plan of the Gaussian step (free SU(2) theory with one unit
of 't Hooft flux on the small torus). Everything here is the quadratic part of the
Wilson action at a flat twisted configuration; no interacting statement is tested.

Fibre: N x N periodic lattice (directions 3,4). Twist n_34 = 1 implemented with
twist-eater links: U_3 = P on the column x3 = N-1, U_4 = Q on the row x4 = N-1,
P = i sigma_3, Q = i sigma_1, and the twisted Wilson action
    S = beta * sum_p (1 - 1/2 * z_p * Re tr U_p),  z_p = -1 on the corner plaquette.
Base directions (1,2) enter only through the base momentum q; at q = 0 the base
components of the field are scalars on the fibre.
"""
import itertools, sys
import numpy as np

s1 = np.array([[0, 1], [1, 0]], complex)
s2 = np.array([[0, -1j], [1j, 0]], complex)
s3 = np.array([[1, 0], [0, -1]], complex)
SIG = [s1, s2, s3]
I2 = np.eye(2, dtype=complex)
P = 1j * s3
Q = 1j * s1


def expm_su2(a):
    """exp(i a.sigma / 2) for real 3-vector a."""
    th = np.linalg.norm(a)
    if th < 1e-300:
        return I2.copy()
    n = a / th
    return np.cos(th / 2) * I2 + 1j * np.sin(th / 2) * sum(n[i] * SIG[i] for i in range(3))


def background(N):
    U = {}
    for x3, x4 in itertools.product(range(N), repeat=2):
        U[(x3, x4, 0)] = P if x3 == N - 1 else I2
        U[(x3, x4, 1)] = Q if x4 == N - 1 else I2
    return U


def action(N, U, twisted=True):
    S = 0.0
    for x3, x4 in itertools.product(range(N), repeat=2):
        xp3 = ((x3 + 1) % N, x4)
        xp4 = (x3, (x4 + 1) % N)
        Up = U[(x3, x4, 0)] @ U[xp3 + (1,)] @ U[xp4 + (0,)].conj().T @ U[(x3, x4, 1)].conj().T
        z = -1.0 if (twisted and x3 == N - 1 and x4 == N - 1) else 1.0
        S += 1.0 - 0.5 * z * np.trace(Up).real
    return S


def links(N):
    return [(x3, x4, mu) for x3 in range(N) for x4 in range(N) for mu in (0, 1)]


def hessian(N, twisted=True, h=1e-4):
    """Numerical Hessian of S (beta = 1) in the coordinates U -> exp(i a.sigma/2) U."""
    U0 = background(N) if twisted else {l: I2 for l in links(N)}
    L = links(N)
    coords = [(l, c) for l in L for c in range(3)]
    n = len(coords)
    S0 = action(N, U0, twisted)

    def S_shift(shifts):
        U = dict(U0)
        for (l, c), v in shifts:
            a = np.zeros(3); a[c] = v
            U[l] = expm_su2(a) @ U[l]
        return action(N, U, twisted)

    H = np.zeros((n, n))
    for i in range(n):
        H[i, i] = (S_shift([(coords[i], h)]) - 2 * S0 + S_shift([(coords[i], -h)])) / h**2
        for j in range(i):
            v = (S_shift([(coords[i], h), (coords[j], h)]) - S_shift([(coords[i], h), (coords[j], -h)])
                 - S_shift([(coords[i], -h), (coords[j], h)]) + S_shift([(coords[i], -h), (coords[j], -h)])) / (4 * h * h)
            H[i, j] = H[j, i] = v
    return H, coords, S0


def adjoint(Um):
    """3x3 real adjoint matrix R with U (b.sigma) U^dag = (R b).sigma."""
    R = np.zeros((3, 3))
    for b in range(3):
        M = Um @ SIG[b] @ Um.conj().T
        for a in range(3):
            R[a, b] = 0.5 * np.trace(SIG[a] @ M).real
    return R


def gauge_generators(N, twisted=True):
    """Columns: infinitesimal gauge transformations at each site and colour,
    expressed in the left-multiplication coordinates used by hessian()."""
    U0 = background(N) if twisted else {l: I2 for l in links(N)}
    L = links(N)
    idx = {(l, c): k for k, (l, c) in enumerate((l, c) for l in L for c in range(3))}
    cols = []
    for x3, x4 in itertools.product(range(N), repeat=2):
        for c in range(3):
            v = np.zeros(len(idx))
            # U_mu(x) -> g(x) U_mu(x) g(x+mu)^dag, g = exp(i eps sigma_c/2) at site y.
            for mu in (0, 1):
                l = (x3, x4, mu)            # link leaving the site: left factor
                v[idx[(l, c)]] += 1.0
                y = ((x3 - 1) % N, x4) if mu == 0 else (x3, (x4 - 1) % N)
                l2 = y + (mu,)              # link entering the site: right factor g^dag
                R = adjoint(U0[l2])         # U g^dag = (U g^dag U^dag) U
                for a in range(3):
                    v[idx[(l2, a)]] -= R[a, c]
            cols.append(v)
    return np.array(cols).T


def scalar_laplacian(N, twisted=True):
    """Adjoint covariant Laplacian on site fields (fibre only)."""
    U0 = background(N) if twisted else {l: I2 for l in links(N)}
    sites = list(itertools.product(range(N), repeat=2))
    sid = {s: k for k, s in enumerate(sites)}
    D = np.zeros((3 * len(sites), 3 * len(sites)))
    for (x3, x4) in sites:
        for mu in (0, 1):
            y = ((x3 + 1) % N, x4) if mu == 0 else (x3, (x4 + 1) % N)
            R = adjoint(U0[(x3, x4, mu)])
            i, j = sid[(x3, x4)], sid[y]
            # |phi(x) - R phi(y)|^2 contributes to the quadratic form
            D[3*i:3*i+3, 3*i:3*i+3] += np.eye(3)
            D[3*j:3*j+3, 3*j:3*j+3] += R.T @ R
            D[3*i:3*i+3, 3*j:3*j+3] -= R
            D[3*j:3*j+3, 3*i:3*i+3] -= R.T
    return D


def main():
    out = []
    print("N  lam_min(Delta_0 adj, twisted)  4sin^2(pi/2N)  lam_min(untwisted)")
    for N in [2, 3, 4, 6, 8, 12, 16]:
        ev = np.linalg.eigvalsh(scalar_laplacian(N, True))
        evu = np.linalg.eigvalsh(scalar_laplacian(N, False))
        pred = 4 * np.sin(np.pi / (2 * N))**2
        print(f"{N:2d}  {ev[0]:.12f}  {pred:.12f}  {evu[0]:.2e}  N^2*lam={N*N*ev[0]:.6f}")

    print("\nFibre plaquette Hessian (beta = 1), gauge-invariant part")
    print("N  #zero(H)  dim gauge orbit  lam_min on complement  4sin^2(pi/2N)*c")
    for N in [2, 3, 4, 5]:
        for tw in (True, False):
            H, coords, S0 = hessian(N, tw)
            G = gauge_generators(N, tw)
            # orthonormal basis of the gauge directions, and its complement
            Ug, sg, _ = np.linalg.svd(G, full_matrices=True)
            r = int((sg > 1e-8).sum())
            Gperp = Ug[:, r:]
            Hp = Gperp.T @ H @ Gperp
            evp = np.linalg.eigvalsh((Hp + Hp.T) / 2)
            gauge_leak = np.linalg.norm(H @ Ug[:, :r])
            ev = np.linalg.eigvalsh((H + H.T) / 2)
            nzero = int((np.abs(ev) < 1e-5).sum())
            pred = 4 * np.sin(np.pi / (2 * N))**2
            print(f"{N} {'tw ' if tw else 'per'} S0={S0:.1e} #zero={nzero:3d} rank(G)={r:3d} "
                  f"|H G|={gauge_leak:.1e} min_perp={evp[0]:.8f} ratio_to_4sin2={evp[0]/pred:.6f}")

    print("\nFree transverse mass m(N) = 2 arcsinh(sin(pi/2N)), lattice units; m*N in units of 1/l")
    for N in [2, 3, 4, 8, 16, 32, 64, 1024]:
        m = 2 * np.arcsinh(np.sin(np.pi / (2 * N)))
        print(f"{N:5d}  m={m:.6f}  m*N={m*N:.6f}")


if __name__ == "__main__":
    main()
