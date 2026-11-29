"""constrbloch.py -- Bloch (block-momentum) analysis of the constrained Gaussian of constrgauss.py on the
infinite 3D lattice (NOTE section 20). Unit cell: one block of side 2 (8 sites, 24 links). For block
momentum th in [0, 2pi)^3 the form M_th (24x24 Hermitian) and constraints P_th (10x24: 3 averages Q,
7 axial-tree links) are the Bloch symbols; the constrained symbol is M_th restricted to ker P_th.

Predicates (fixed before the first run):
 B0 (control): at th = 0 without constraints, M_0 has kernel dimension 8 (pure gauge, one per cell site)
    + 3 (constant harmonic forms) = 11.
 B1: on a 33^3 grid of th (including 0 and pi in each direction), the smallest eigenvalue of the
    constrained symbol is >= 0.2. (Expectation from constrgauss: 0.2245 on the 4x4xT tori, whose block
    momenta are a subset of this grid.)
 B2 (reported): the minimum over the grid and the momentum where it is attained; and the minimum over a
    refined 9^3 grid around that point.
Writes constrbloch_result.txt; refuses to overwrite.
"""
import os, sys, itertools
import numpy as np

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "constrbloch_result.txt")
if os.path.exists(OUT):
    sys.exit("refusing to overwrite " + OUT)
Lb = 2
sites = list(itertools.product(range(Lb), repeat=3))
sidx = {s: i for i, s in enumerate(sites)}
nl = 3 * len(sites)


def link(x, mu, th):
    """Bloch coefficient vector for link (x, mu), x any integer point: reduce to cell, phase e^{i th.n}."""
    x = np.array(x)
    n = x // Lb
    r = tuple(x % Lb)
    v = np.zeros(nl, complex)
    v[sidx[r] * 3 + mu] = np.exp(1j * np.dot(th, n))
    return v


def symbols(th, constrained=True):
    rows = []
    E = np.eye(3, dtype=int)
    for s in sites:
        x = np.array(s)
        for mu in range(3):
            for nu in range(mu + 1, 3):
                rows.append(link(x, mu, th) + link(x + E[mu], nu, th) - link(x + E[nu], mu, th) - link(x, nu, th))
    D = np.array(rows)
    M = D.conj().T @ D
    if not constrained:
        return M, None
    P = []
    for mu in range(3):
        r = np.zeros(nl, complex)
        for s in sites:
            for k in range(Lb):
                r += link(np.array(s) + k * E[mu], mu, th) / Lb ** 3
        P.append(r)
    for c in range(Lb - 1):
        P.append(link([0, 0, c], 2, th))
    for c in range(Lb):
        for b in range(Lb - 1):
            P.append(link([0, b, c], 1, th))
    for c in range(Lb):
        for b in range(Lb):
            for a in range(Lb - 1):
                P.append(link([a, b, c], 0, th))
    return M, np.array(P)


def cmin(th):
    M, P = symbols(np.array(th))
    u, s, vh = np.linalg.svd(P)
    rank = int(np.sum(s > 1e-10))
    B = vh[rank:].conj().T
    return float(np.linalg.eigvalsh(B.conj().T @ M @ B)[0])


lines = []
log = lines.append
log("constrbloch.py; numpy " + np.__version__ + "; command: python3 constrbloch.py")
M0, _ = symbols(np.zeros(3), constrained=False)
k0 = int(np.sum(np.linalg.eigvalsh(M0) < 1e-9))
log(f"B0: unconstrained kernel dim at th=0: {k0} (expected 11)")
B0 = k0 == 11
g = np.linspace(0, 2 * np.pi, 33, endpoint=False)
best = (np.inf, None)
for th in itertools.product(g, g, g):
    m = cmin(th)
    if m < best[0]:
        best = (m, th)
log(f"B2: grid min {best[0]:.6f} at th = {tuple(round(t, 4) for t in best[1])}")
h = g[1] - g[0]
ref = min(cmin(np.array(best[1]) + h * np.array(d) / 4) for d in itertools.product(range(-4, 5), repeat=3))
log(f"B2: refined min near that point {ref:.6f}")
B1 = best[0] >= 0.2
for k, v in [("B0", B0), ("B1", B1)]:
    log(f"{k}: {'PASS' if v else 'FAIL'}")
with open(OUT, "x") as fh:
    fh.write("\n".join(lines) + "\n")
print("\n".join(lines))
