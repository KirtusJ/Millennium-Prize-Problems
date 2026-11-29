"""Challenger toy for NOTE.md section 19, statements G.23 and G.24.

Predicates fixed before the first run (do not edit after running; add v2 instead):

P0  Control. For a positive self-adjoint trace-class T (finite spectrum in (0, lam0]),
    z(2t) <= z(t) and z(t) <= Gamma(t) = Z(n)^2/Z(2n). Hypothesis tested per instance:
    all eigenvalues > 0 and lam0 = max. Expect 0 failures among qualifying instances.
P0c Counter-control (hypothesis dropped): spectra with a negative eigenvalue of
    modulus < lam0, n odd. Expect at least one failure of z(2t) <= z(t) (shows the
    positivity hypothesis is used).
P1  Massive 1D Gaussian ring, A = -Lap + mu^2 on n sites. 2 log Z(n) - log Z(2n)
    equals log((1 + r^-n)/(1 - r^-n)), r + 1/r = 2 + mu^2, to 1e-9 absolute
    (basis: dense slogdet of size <= 4096, observed rounding ~1e-11).
P2  Loop expansion of log det(2+mu^2)(1-K), K nearest-neighbour hopping/(2+mu^2):
    for each walk length l < n, Tr_n K^l * 2 == Tr_{2n} K^l exactly (integer walk counts):
    non-wrapping closed walks cancel exactly in 2(n) - (2n).
P3  Block-spin RG (L=2, soft constraint a=1, field rescaling L^{1/2}): the effective
    kernel A_k computed on the whole ring. Prediction (literal G.24 step 2 FAILS for
    kernel-defined local activities): the local entries A_k(n)[0,j], |j|<=2, differ
    between rings n and 2n by a nonzero amount above 1e-14 at some scale k>=1 with
    n_k <= 16; and the difference decays at least exponentially in n_k.
P4  Per-scale wrapping term delta_k = -(1/2)[2 logdet M_k(n) - logdet M_k(2n)],
    M_k = A_k + a Q^T Q. (a) RG exactness: sum_k (2E_k(n)-E_k(2n)) + final
    = exact 2logZ(n)-logZ(2n) to 1e-8. (b) sum_k |delta_k| bounded as K grows
    (K=1..9) at fixed n_K = t/eps0 and fixed m t: max over K of the sum <= 2 x value at K=3.
P5  Failure mode outside G.24's structure: massless ring with zero mode removed,
    2 log Z'(n) - log Z'(2n) is unbounded in n (a term neither site-proportional nor
    localized). Expect growth ~ -log n.
"""
import os, sys, math
import numpy as np

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "g24_toy_result.txt")
if os.path.exists(OUT):
    sys.exit("refusing to overwrite " + OUT)
rng = np.random.default_rng(20261129)
lines = []
def log(s):
    print(s); lines.append(s)

# ---------- P0 ----------
fail = qual = 0
for _ in range(20000):
    k = rng.integers(1, 30)
    lam = rng.uniform(0, 1, size=k); lam = np.concatenate([[1.0], lam])
    if not (np.all(lam > 0) and lam.max() == lam[0]):
        continue
    qual += 1
    n = int(rng.integers(1, 40))
    z1 = np.sum((lam/lam[0])**n); z2 = np.sum((lam/lam[0])**(2*n))
    Z1 = np.sum(lam**n); Z2 = np.sum(lam**(2*n))
    G = Z1**2/Z2
    if not (z2 <= z1*(1+1e-14) and z1 <= G*(1+1e-12)):
        fail += 1
log(f"P0 qualifying={qual} failures={fail} -> {'PASS' if fail==0 else 'FAIL'}")
fail = qual = 0
for _ in range(20000):
    k = rng.integers(1, 10)
    lam = rng.uniform(-0.99, 1, size=k); lam = np.concatenate([[1.0], lam])
    if not np.any(lam < 0):
        continue
    qual += 1
    n = int(2*rng.integers(0, 10)+1)
    z1 = np.sum(lam**n); z2 = np.sum(lam**(2*n))
    if z2 > z1*(1+1e-12):
        fail += 1
log(f"P0c (negative eigenvalue, odd n) instances={qual} violations of z(2t)<=z(t)={fail} -> {'PASS (hypothesis needed)' if fail>0 else 'FAIL'}")

# ---------- helpers ----------
def ring_lap(n, mu2):
    A = np.zeros((n, n))
    for i in range(n):
        A[i, i] += 2 + mu2
        A[i, (i+1) % n] -= 1
        A[(i+1) % n, i] -= 1
    if n == 1:
        A = np.array([[mu2]])
    if n == 2:
        A = np.array([[2+mu2, -2.0], [-2.0, 2+mu2]])
    return A
def logdet(M):
    s, v = np.linalg.slogdet(M)
    assert s > 0
    return v
def logZ_gauss(A):
    return 0.5*A.shape[0]*math.log(2*math.pi) - 0.5*logdet(A)

# ---------- P1 ----------
worst = 0.0
for n in [4, 8, 16, 64, 256, 1024, 2048]:
    for mu in [0.5, 0.1, 1.0/n]:
        mu2 = mu*mu
        lhs = 2*logZ_gauss(ring_lap(n, mu2)) - logZ_gauss(ring_lap(2*n, mu2))
        r = ((2+mu2) + math.sqrt((2+mu2)**2-4))/2
        rhs = math.log((1+r**-n)/(1-r**-n))
        worst = max(worst, abs(lhs-rhs))
log(f"P1 max |numeric - closed form| = {worst:.3e} -> {'PASS' if worst<1e-9 else 'FAIL'}")
mt = 1.0
log(f"P1 continuum value log coth(mt/2) at mt=1: {math.log(1/math.tanh(mt/2)):.12f}")

# ---------- P2 ----------
ok = True
for n in [5, 8, 11]:
    def hop(n):
        H = np.zeros((n, n), dtype=object)
        for i in range(n):
            H[i, (i+1) % n] += 1; H[(i+1) % n, i] += 1
        return H
    Hn, H2 = hop(n), hop(2*n)
    Pn, P2m = np.identity(n, dtype=object), np.identity(2*n, dtype=object)
    for l in range(1, 2*n+2):
        Pn = Pn.dot(Hn); P2m = P2m.dot(H2)
        tn = sum(Pn[i, i] for i in range(n)); t2 = sum(P2m[i, i] for i in range(2*n))
        if l < n and 2*tn != t2:
            ok = False
        if l == n:
            log(f"P2 n={n}: at l=n first wrapping walks, 2Tr_n-Tr_2n = {2*tn-t2}")
log(f"P2 non-wrapping closed walks cancel exactly for l<n -> {'PASS' if ok else 'FAIL'}")

# ---------- RG ----------
L, a = 2, 1.0
def Qmat(nk):
    Q = np.zeros((nk//L, nk))
    for B in range(nk//L):
        Q[B, L*B:L*B+L] = 1.0/L
    return Q
def rg(n, mu2, K):
    """Returns list of (E_k, logdet M_k, A_k) and final logZ_K."""
    A = ring_lap(n, mu2); out = []
    nk = n
    for k in range(K):
        Q = Qmat(nk); M = A + a*Q.T@Q
        ld = logdet(M)
        n1 = nk//L
        E = 0.5*n1*math.log(a/(2*math.pi)) + 0.5*nk*math.log(2*math.pi) - 0.5*ld + 0.5*n1*math.log(L)
        out.append((E, ld, A))
        Anew = a*np.identity(n1) - a*a*Q@np.linalg.solve(M, Q.T)
        A = L*Anew; A = 0.5*(A+A.T); nk = n1
    out.append((None, None, A))
    return out, logZ_gauss(A)

# ---------- P3 / P4 ----------
nK = 4
p4a_worst = 0.0; sums = {}
p3_rows = []
for K in range(1, 10):
    n = nK*L**K
    mu2 = (mt/n)**2
    Rn, fn = rg(n, mu2, K); R2, f2 = rg(2*n, mu2, K)
    exact = 2*logZ_gauss(ring_lap(n, mu2)) - logZ_gauss(ring_lap(2*n, mu2))
    tot = sum(2*Rn[k][0]-R2[k][0] for k in range(K)) + 2*fn - f2
    p4a_worst = max(p4a_worst, abs(tot-exact))
    deltas = [-0.5*(2*Rn[k][1]-R2[k][1]) for k in range(K)]
    sums[K] = sum(abs(d) for d in deltas)
    final = 2*fn - f2
    log(f"K={K} n={n} exact={exact:.10f} sum|delta_k|={sums[K]:.3e} final-scale part={final:.6f} "
        f"deltas(fine->coarse)=" + " ".join(f"{d:.2e}" for d in deltas))
    if K == 9:
        for k in range(1, K+1):
            An = Rn[k][2]; A2 = R2[k][2]; nk = An.shape[0]
            d = max(abs(An[0, j % nk] - A2[0, j % (2*nk)]) for j in range(0, 3)) if nk > 4 else float('nan')
            p3_rows.append((k, nk, d))
log(f"P4a RG exactness max err = {p4a_worst:.3e} -> {'PASS' if p4a_worst<1e-8 else 'FAIL'}")
mx = max(sums.values())
log(f"P4b max_K sum|delta| = {mx:.4e}, value at K=3 = {sums[3]:.4e} -> {'PASS' if mx <= 2*sums[3] else 'FAIL'}")
log("P3 kernel entries: scale k, n_k (ring n), max_j<=2 |A_k(n)[0,j]-A_k(2n)[0,j]|")
for k, nk, d in p3_rows:
    log(f"   k={k} n_k={nk} diff={d:.3e}")
p3a = any(nk <= 16 and d > 1e-14 for k, nk, d in p3_rows if not math.isnan(d))
log(f"P3a literal 'identical activity' fails for kernel-defined locals -> {'CONFIRMED' if p3a else 'NOT CONFIRMED'}")
# exponential decay check: diffs vs n_k, fit slope where diff > 1e-13
pts = [(nk, d) for k, nk, d in p3_rows if not math.isnan(d) and d > 1e-13]
if len(pts) >= 2:
    x = np.array([p[0] for p in pts]); y = np.log([p[1] for p in pts])
    slope = np.polyfit(x, y, 1)[0]
    log(f"P3b fitted log-diff slope per unit n_k = {slope:.3f} (negative = exponential decay) -> {'PASS' if slope<0 else 'FAIL'}")

# ---------- P5 ----------
vals = []
for n in [8, 32, 128, 512, 2048]:
    def ldp(n):
        ev = np.linalg.eigvalsh(ring_lap(n, 0.0)); ev = np.sort(ev)[1:]
        return np.sum(np.log(ev))
    v = -0.5*(2*ldp(n) - ldp(2*n))
    vals.append((n, v))
log("P5 massless ring, zero mode removed: n, -(1/2)[2 logdet'(n) - logdet'(2n)] (closed form -log n + log 2)")
for n, v in vals:
    log(f"   n={n} value={v:.6f} closed={-math.log(n)+math.log(2):.6f}")
log(f"P5 unbounded -> {'CONFIRMED' if vals[-1][1] < vals[0][1]-4 else 'NOT CONFIRMED'}")

with open(OUT, "x") as f:
    f.write("command: python3 g24_toy.py (no arguments); seed 20261129\n")
    f.write("\n".join(lines) + "\n")
