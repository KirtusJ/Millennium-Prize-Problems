"""Two further checks on the fibre (base momentum 0):
1. U(1) control: one unit of magnetic flux through the fibre does not remove the
   zero modes of the U(1) fluctuation field (it carries no charge).
2. Illustration of coordinate dependence: the twisted SU(2) quadratic form restricted to
   the non-tree link coordinates of a complete axial gauge, with the Euclidean norm on
   those coordinates. Compared with the gauge-invariant lower bound.
"""
import itertools
import numpy as np
from free_twisted import hessian, links

def u1_hessian(N, flux=1):
    # theta_mu(x) link angles; background in a Landau-like gauge with uniform plaquette angle
    L = links(N)
    idx = {l: k for k, l in enumerate(L)}
    phi = 2 * np.pi * flux / N**2
    # background: theta_3(x) = 0 except column x3 = N-1; theta_4(x) = phi * x3 ... standard
    th = np.zeros(len(L))
    for (x3, x4, mu) in L:
        if mu == 1:
            th[idx[(x3, x4, 1)]] = phi * x3
        if mu == 0 and x3 == N - 1:
            th[idx[(x3, x4, 0)]] = -phi * N * x4
    D = np.zeros((N * N, len(L)))
    pl = np.zeros(N * N)
    for k, (x3, x4) in enumerate(itertools.product(range(N), repeat=2)):
        a = idx[(x3, x4, 0)]; b = idx[(((x3 + 1) % N), x4, 1)]
        c = idx[(x3, ((x4 + 1) % N), 0)]; d = idx[(x3, x4, 1)]
        D[k, a] += 1; D[k, b] += 1; D[k, c] -= 1; D[k, d] -= 1
        pl[k] = th[a] + th[b] - th[c] - th[d]
    # S = sum_p (1 - cos theta_p); Hessian = D^T diag(cos theta_p) D
    H = D.T @ np.diag(np.cos(pl)) @ D
    return H, D, pl

print("U(1) with one unit of flux on the fibre")
for N in [3, 4, 6, 8]:
    H, D, pl = u1_hessian(N)
    ev = np.linalg.eigvalsh(H)
    nzero = int((np.abs(ev) < 1e-9).sum())
    gauge_dim = N * N - 1     # d on 0-forms has a 1-dim kernel (constants)
    print(f"N={N}: plaquette angles mod 2pi all equal: {np.allclose(np.mod(pl - pl[0] + np.pi, 2*np.pi) - np.pi, 0)}, "
          f"angle={np.mod(pl[0], 2*np.pi):.4f} (2pi/N^2={2*np.pi/N**2:.4f}); "
          f"#zero={nzero}, gauge dims={gauge_dim}, extra zero modes={nzero - gauge_dim}")

print("\nTwisted SU(2), complete axial gauge on the fibre, Euclidean norm on remaining coordinates")
for N in [2, 3, 4, 5, 6]:
    H, coords, _ = hessian(N, True)
    tree = set()
    for x3 in range(N):
        for x4 in range(N - 1):
            tree.add((x3, x4, 1))
    for x3 in range(N - 1):
        tree.add((x3, 0, 0))
    keep = [k for k, (l, c) in enumerate(coords) if l not in tree]
    Hk = H[np.ix_(keep, keep)]
    ev = np.linalg.eigvalsh((Hk + Hk.T) / 2)
    nz = ev[ev > 1e-8]
    nzero = int((ev <= 1e-8).sum())
    gi = np.sin(np.pi / (2 * N))**2   # gauge-invariant bound at beta = 1 (from free_twisted.py)
    print(f"N={N}: residual zero modes={nzero}, min nonzero={nz[0]:.6e}, "
          f"gauge-invariant bound={gi:.6e}, ratio={nz[0]/gi:.4f}, N^4*min={N**4*nz[0]:.4f}")
