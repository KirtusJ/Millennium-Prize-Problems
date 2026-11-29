"""constrgauss.py -- the constrained Gaussian of Balaban's first RG step at the identity background,
abelianized, on 3D tori N x N x T with blocks of side 2 (NOTE section 20; hypothesis of G.25).

Fine links A(x,mu), mu = 0,1,2 (2 = time). Constraints:
  (Q) for each coarse site y and direction mu: L^{-3} sum_{x in B(y)} sum_{s<L} A(x + s e_mu, mu) = 0
      (Balaban's averaging along straight paths from B(y) to B(y+e_mu), abelian version);
  (Ax) axial gauge inside each block: A = 0 on the block tree made of the mu=0 links with x_0 even inside
      the block, the mu=1 links on the x_0-even column, and the mu=2 link at the block's base corner pair
      (all links joining two sites of the same block along the tree from the block's base point).
Quadratic form: sum over plaquettes (dA)^2. S = {A : constraints}. With P the constraint matrix,
  log Z = -1/2 log det(B^T M B) - 1/2 log det(P P^T) + const * dim,  B an orthonormal basis of S.
G(T) = 2 log Z_T - log Z_{2T} (constants per link cancel because dim is site-proportional).

Predicates (fixed before the first run): N = 4, T in {2, 4, 6, 8}, 2T in {4, 8, 12, 16}.
 K0 (control): the unconstrained form |dA|^2 on 4x4x4 has kernel dimension V - 1 (pure gauge) + 3 (harmonic) = V + 2.
 K1: the form restricted to S is positive definite for every T: smallest eigenvalue m_T > 0, and
    min_T m_T / max_T m_T > 0.5 (uniform lower bound, measured).
 K2: |G(T)| is strictly decreasing in T over T = 2, 4, 6, 8.
 K3 (reported): fitted decay rate of log|G(T)|.
Writes constrgauss_result.txt; refuses to overwrite.
"""
import os, sys, math
import numpy as np

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "constrgauss_result.txt")
if os.path.exists(OUT):
    sys.exit("refusing to overwrite " + OUT)
Lb = 2


def build(N, T):
    shape = (N, N, T)
    V = N * N * T
    idx = lambda x: int(np.ravel_multi_index(tuple(np.array(x) % np.array(shape)), shape))
    lnk = lambda x, mu: idx(x) * 3 + mu
    nl = 3 * V
    # plaquette matrix D (rows plaquettes)
    rows = []
    for s in range(V):
        x = np.array(np.unravel_index(s, shape))
        for mu in range(3):
            for nu in range(mu + 1, 3):
                r = np.zeros(nl)
                em = np.eye(3, dtype=int)[mu]; en = np.eye(3, dtype=int)[nu]
                r[lnk(x, mu)] += 1; r[lnk(x + em, nu)] += 1; r[lnk(x + en, mu)] -= 1; r[lnk(x, nu)] -= 1
                rows.append(r)
    D = np.array(rows)
    M = D.T @ D
    # constraints
    P = []
    nb = [N // Lb, N // Lb, T // Lb]
    for yb in np.ndindex(*nb):
        base = np.array(yb) * Lb
        for mu in range(3):
            r = np.zeros(nl)
            for off in np.ndindex(Lb, Lb, Lb):
                x = base + np.array(off)
                for s_ in range(Lb):
                    r[lnk(x + s_ * np.eye(3, dtype=int)[mu], mu)] += 1.0 / Lb ** 3
            P.append(r)
        # axial tree inside block: links (base+(a,b,c)) direction 0 for a < Lb-1 ... use a tree:
        # direction 2 links along (0,0,c), c < Lb-1; direction 1 links along (0,b,c), b < Lb-1; direction 0 links (a,b,c), a < Lb-1
        for c in range(Lb - 1):
            r = np.zeros(nl); r[lnk(base + np.array([0, 0, c]), 2)] = 1; P.append(r)
        for c in range(Lb):
            for b in range(Lb - 1):
                r = np.zeros(nl); r[lnk(base + np.array([0, b, c]), 1)] = 1; P.append(r)
        for c in range(Lb):
            for b in range(Lb):
                for a in range(Lb - 1):
                    r = np.zeros(nl); r[lnk(base + np.array([a, b, c]), 0)] = 1; P.append(r)
    P = np.array(P)
    return M, P, V


def logZ(N, T, log):
    M, P, V = build(N, T)
    # orthonormal basis of S = ker P
    u, s, vt = np.linalg.svd(P)
    rank = int(np.sum(s > 1e-10 * s[0]))
    B = vt[rank:].T
    MS = B.T @ M @ B
    ev = np.linalg.eigvalsh(MS)
    sP = s[:rank]
    lz = -0.5 * np.sum(np.log(ev)) - np.sum(np.log(sP))  # -1/2 log det(P P^T) = -sum log s
    log(f"  N={N} T={T}: links={M.shape[0]} constraints={P.shape[0]} rank={rank} dimS={B.shape[1]} min eig={ev[0]:.6f} max={ev[-1]:.4f}")
    return lz, ev[0], P.shape[0] - rank


lines = []
log = lines.append
log("constrgauss.py; numpy " + np.__version__ + "; command: python3 constrgauss.py")
N = 4
# K0 control: kernel of unconstrained form
M0, _, V0 = build(N, 4)
k0 = int(np.sum(np.linalg.eigvalsh(M0) < 1e-9))
log(f"K0: unconstrained kernel dim on 4x4x4 = {k0}; expected V + 2 = {V0 + 2}")
K0 = k0 == V0 + 2
cache = {}
for T in [2, 4, 6, 8, 12, 16]:
    cache[T] = logZ(N, T, log)
Ts = [2, 4, 6, 8]
G = {T: 2 * cache[T][0] - cache[2 * T][0] for T in Ts}
ms = [cache[T][1] for T in [2, 4, 6, 8, 12, 16]]
for T in Ts:
    log(f"G({T}) = {G[T]:+.6e}")
K1 = min(ms) > 0 and min(ms) / max(ms) > 0.5
K2 = all(abs(G[Ts[i + 1]]) < abs(G[Ts[i]]) for i in range(len(Ts) - 1))
lg = [math.log(abs(G[T])) for T in Ts]
slope = np.polyfit(Ts, lg, 1)[0]
log(f"min eigenvalues over T: {['%.5f' % m for m in ms]}")
log(f"K3: fitted slope of log|G| vs T = {slope:.4f}")
for k, v in [("K0", K0), ("K1", K1), ("K2", K2)]:
    log(f"{k}: {'PASS' if v else 'FAIL'}")
with open(OUT, "x") as fh:
    fh.write("\n".join(lines) + "\n")
print("\n".join(lines))
