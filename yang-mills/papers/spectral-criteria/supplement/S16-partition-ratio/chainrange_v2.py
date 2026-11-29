"""VERSION 2 of chainrange.py. Version 1 (kept, with chainrange_log_crashed.txt) printed every predicate MET and then
stopped on a format error before writing its result file. Two of its diagnostic ratios (L2: 3.6e32; G1: 18.07) were
dominated by instances where both sides are at the level of rounding and the predicate was decided by the stated
absolute slack. Changes, fixed before the first run of this version: the final line; the L2 ratio is reported only
where tau^(m-2) B >= 1e-8 and the G1 ratio only where the bound is >= 1e-6; the largest absolute excess of each left
side over its right side is also reported. Predicates and seed unchanged.

Chains with interactions of every range (NOTE.md section 12: Lemma G.14, Theorem G.15).

Lemma G.14 (positive kernels, not necessarily self-adjoint). K a positive matrix (or kernel), Perron root mu0,
Delta = projective diameter = max_{i,i'} [max_j log(K_ij/K_i'j) - min_j log(K_ij/K_i'j)], tau = tanh(Delta/4),
B = (e^Delta - 1)(1 - e^-Delta). Every other eigenvalue lambda (with algebraic multiplicity) satisfies
|lambda|/mu0 <= tau, sum_{i>=1} |lambda_i/mu0|^2 <= B, hence |Tr K^m/mu0^m - 1| <= tau^(m-2) B for m >= 2.
Theorem G.15 (chains with interactions of every range). Periodic chain on Z_M, spins in {0..s-1} with weights q,
translation-invariant terms Phi_J (J a finite set of offsets containing 0, anchored at every site). W_r = sum of
sup|Phi_J| over shapes with diam J >= r (per anchor); C = sum_J diam(J) osc(Phi_J) (terms crossing one cut).
For r | n, m = n/r >= 2, with tau, B at Delta = 2C and s_m = tau^(m-2) B, if s_2m < 1:
   log(Xi(n)^2/Xi(2n)) <= 4 n W_r + 2 log(1 + s_m) - log(1 - s_2m).
PREDICATES (fixed before the first run).
 H0 hand values (computed by hand before the run): tanh(1/2) = 0.462117, (e^2-1)(1-e^-2) = 5.524391, to 1e-6.
 C0 control: for K = [[a,b],[b,a]], a > b > 0, |lambda_1|/mu0 = (a-b)/(a+b) = tanh(Delta/4) exactly (1e-12).
 L1 (theorem): on 20,000 random positive matrices (sizes 2..10; symmetric, non-symmetric and skew-weighted
    families; spreads w in {0.1, 0.5, 1, 2, 4}) plus 400 local-search instances maximising |lambda_1|/(mu0 tau):
    |lambda_1|/mu0 <= tau and sum|lambda_i/mu0|^2 <= B. Basis of the tolerance: in double precision a ratio may exceed
    1 by at most 1e-9; every instance with a ratio above 1 - 1e-6 is recomputed with mpmath at 40 digits and must
    be at most 1 + 1e-30 there.
 L2 (theorem): |Tr K^m/mu0^m - 1| <= tau^(m-2) B (1 + 1e-9) for m = 2..10 on the same random matrices.
 C1 control: for the truncated model, the block-transfer trace Tr K_r^(M/r) equals the sliding-window trace, relative 1e-10.
 G1 (theorem): on 300 random chains (s in {2,3}, max diameter rho in 2..5, decay of the terms e^(-kappa diam) with
    kappa in {0.5, 1, 2}): (a) |log Xi(M) - log Xi_r(M)| <= M W_r (+1e-10 M) for every truncation r <= rho+1 and
    M in {n, 2n}; (b) the block kernel has Delta <= 2 C_r; (c) the final bound holds whenever s_2m < 1.
 E1 (expectation, either outcome kept): in at least half of the chains with C <= 1 the bound certifies
    Xi(n)^2/Xi(2n) < 2 at some n <= 72.
Usage: python3 chainrange_v2.py OUT     (numpy, mpmath)"""
import sys, math, itertools
import numpy as np
import mpmath as mp

rng = np.random.default_rng(20261129)
out = []
def say(x):
    out.append(x); print(x, flush=True)

def delta(K):
    L = np.log(K); best = 0.0
    for i in range(len(K)):
        d = L[i][None, :] - L                    # row i against every row i'
        best = max(best, float((d.max(1) - d.min(1)).max()))
    return best

def spec(K):
    ev = np.linalg.eigvals(K); k = int(np.argmax(ev.real)); mu = ev[k].real
    rest = np.delete(ev, k); return mu, rest

# ---- H0, C0
tau1, B1 = math.tanh(0.5), (math.e**2 - 1)*(1 - math.exp(-2))
H0 = abs(tau1 - 0.462117) < 1e-6 and abs(B1 - 5.524391) < 1e-6
say("H0 tanh(1/2) = %.7f  B(2) = %.7f  %s" % (tau1, B1, "MET" if H0 else "FAILED"))
C0 = True
for a, b in ((2.0, 1.0), (5.0, 0.3), (1.0, 0.999)):
    K = np.array([[a, b], [b, a]]); mu, rest = spec(K); D = delta(K)
    C0 &= abs(abs(rest[0])/mu - math.tanh(D/4)) < 1e-12
say("C0 two-state equality %s" % ("MET" if C0 else "FAILED"))

# ---- L1, L2
def ratios(K):
    mu, rest = spec(K); D = delta(K); t = math.tanh(D/4); B = math.expm1(D)*(-math.expm1(-D))
    r1 = (np.abs(rest).max()/mu)/t if t > 0 else 0.0
    r2 = (np.abs(rest/mu)**2).sum()/B if B > 0 else 0.0
    return r1, r2, mu, D, t, B

def mp_check(K):
    mp.mp.dps = 40
    A = mp.matrix(K.tolist()); E, _ = mp.eig(A)
    E = sorted(E, key=lambda z: -mp.re(z)); mu = mp.re(E[0])
    L = [[mp.log(A[i, j]) for j in range(K.shape[0])] for i in range(K.shape[0])]
    D = max(max(L[i][j]-L[k][j] for j in range(K.shape[0])) - min(L[i][j]-L[k][j] for j in range(K.shape[0]))
            for i in range(K.shape[0]) for k in range(K.shape[0]))
    t = mp.tanh(D/4); B = (mp.e**D - 1)*(1 - mp.e**(-D))
    r1 = max(abs(z) for z in E[1:])/mu/t; r2 = sum(abs(z/mu)**2 for z in E[1:])/B
    return r1, r2

L1 = True; L2 = True; worst1 = worst2 = 0.0; worstT = 0.0; exT = -1.0; nmp = 0; mpfail = 0; cnt = 0
def make(kind, n, w):
    G = rng.standard_normal((n, n))
    if kind == 0: G = (G + G.T)/2
    elif kind == 2: G = G + np.outer(rng.standard_normal(n), np.ones(n))*0.0 + np.triu(G)*1.5
    return np.exp(w*G)
for it in range(20000):
    n = int(rng.integers(2, 11)); w = [0.1, 0.5, 1.0, 2.0, 4.0][it % 5]; K = make(it % 3, n, w)
    r1, r2, mu, D, t, B = ratios(K); cnt += 1
    worst1 = max(worst1, r1); worst2 = max(worst2, r2)
    if r1 > 1 + 1e-9 or r2 > 1 + 1e-9: L1 = False
    if r1 > 1 - 1e-6 or r2 > 1 - 1e-6:
        nmp += 1; a1, a2 = mp_check(K)
        if a1 > 1 + mp.mpf('1e-30') or a2 > 1 + mp.mpf('1e-30'): mpfail += 1; L1 = False
    Kn = K/mu; P = np.eye(n)
    for m in range(1, 11):
        P = P @ Kn
        if m >= 2:
            lhs = abs(np.trace(P) - 1.0); rhs = t**(m-2)*B
            if rhs >= 1e-8: worstT = max(worstT, lhs/rhs)
            exT = max(exT, lhs - rhs)
            if lhs > rhs*(1 + 1e-9) + 1e-13: L2 = False
# local search for |lambda_1|/(mu tau)
for it in range(400):
    n = int(rng.integers(2, 6)); K = np.exp(rng.standard_normal((n, n)))
    best = ratios(K)[0]
    for step in range(150):
        K2 = K*np.exp(0.2*rng.standard_normal((n, n)))
        r = ratios(K2)[0]
        if r > best: K, best = K2, r
    r1, r2 = ratios(K)[:2]; worst1 = max(worst1, r1); worst2 = max(worst2, r2); cnt += 1
    if r1 > 1 + 1e-9 or r2 > 1 + 1e-9: L1 = False
    if r1 > 1 - 1e-6 or r2 > 1 - 1e-6:
        nmp += 1; a1, a2 = mp_check(K)
        if a1 > 1 + mp.mpf('1e-30') or a2 > 1 + mp.mpf('1e-30'): mpfail += 1; L1 = False
say("L1 %d matrices: max |lambda_1|/(mu0 tau) = %.12f, max sum|lambda_i/mu0|^2/B = %.6f; %d near-equality instances "
    "rechecked at 40 digits, %d above 1 there  %s" % (cnt, worst1, worst2, nmp, mpfail, "MET" if L1 else "FAILED"))
say("L2 max |Tr K^m/mu0^m - 1|/(tau^(m-2) B) where tau^(m-2) B >= 1e-8: %.6f; largest excess lhs - rhs anywhere %.2e  %s" % (worstT, exT, "MET" if L2 else "FAILED"))

# ---- chains
def window_trace_log(s, qw, shapes, rho, M):
    """log Xi(M) by the sliding-window transfer matrix (windows of rho sites), exact for M > 2 rho."""
    states = list(itertools.product(range(s), repeat=rho)); idx = {w: i for i, w in enumerate(states)}
    N = len(states); T = np.zeros((N, N))
    for w in states:
        for c in range(s):
            full = w + (c,)
            e = sum(tab[tuple(full[j] for j in J)] for J, tab in shapes)
            w2 = w[1:] + (c,); T[idx[w], idx[w2]] += qw[w[0]]*math.exp(-e)
    return trace_power_log(T, M)

def trace_power_log(T, M):
    lg = 0.0; P = np.eye(len(T)); A = T.copy(); e = M
    # exponentiation by squaring with renormalisation
    acc = None; accl = 0.0; base = T.copy(); basel = 0.0
    while e:
        if e & 1:
            if acc is None: acc, accl = base.copy(), basel
            else:
                acc = acc @ base; accl += basel; sc = np.abs(acc).max(); acc /= sc; accl += math.log(sc)
        e >>= 1
        if e:
            base = base @ base; basel *= 2; sc = np.abs(base).max(); base /= sc; basel += math.log(sc)
    return accl + math.log(np.trace(acc))

def block_kernel(s, qw, shapes, r):
    """block transfer on s^r states for shapes of diameter < r."""
    states = list(itertools.product(range(s), repeat=r)); N = len(states)
    U = np.zeros(N); V = np.zeros((N, N)); qv = np.ones(N)
    for i, x in enumerate(states):
        qv[i] = np.prod([qw[a] for a in x])
        for a in range(r):
            for J, tab in shapes:
                if a + max(J) <= r - 1: U[i] += tab[tuple(x[a+j] for j in J)]
    for i, x in enumerate(states):
        for k, y in enumerate(states):
            z = x + y; v = 0.0
            for a in range(r):
                for J, tab in shapes:
                    if a + max(J) >= r: v += tab[tuple(z[a+j] for j in J)]
            V[i, k] = v
    return qv[:, None]*np.exp(-U[:, None] - V), V

C1 = True; G1 = True; E_num = 0; E_den = 0; chains = 0; worstG = 0.0; exG = -1e300
for ch in range(300):
    s = 2 if ch % 3 else 3; rho = int(rng.integers(2, 6)) if s == 2 else int(rng.integers(2, 4))
    kap = [0.5, 1.0, 2.0][ch % 3]; amp = float(rng.choice([0.2, 0.5, 1.0]))
    qw = rng.random(s) + 0.2; qw /= qw.sum()
    shapes = []
    for d in range(0, rho + 1):
        for _ in range(int(rng.integers(1, 3))):
            if d == 0: J = (0,)
            else:
                mid = [j for j in range(1, d) if rng.random() < 0.4]; J = tuple(sorted(set([0, d] + mid)))
            tab = amp*math.exp(-kap*d)*rng.standard_normal((s,)*len(J))
            shapes.append((J, tab))
    diam = lambda J: max(J)
    C = sum(diam(J)*(tab.max() - tab.min()) for J, tab in shapes)
    Wr = lambda r: sum(np.abs(tab).max() for J, tab in shapes if diam(J) >= r)
    chains += 1; certified = False
    for r in range(2, rho + 2):
        tr = [(J, tab) for J, tab in shapes if diam(J) < r]; Cr = sum(diam(J)*(tab.max() - tab.min()) for J, tab in tr)
        if s**r > 729 or s**(2*r) > 600000: continue
        Kb, Vb = block_kernel(s, qw, tr, r); Db = delta(Kb)
        if Db > 2*Cr + 1e-9: G1 = False
        for m in (2, 3, 4, 6, 8, 12):
            n = m*r
            if n <= 2*rho: continue
            lx = {M: window_trace_log(s, qw, shapes, rho, M) for M in (n, 2*n)}
            lr = {M: window_trace_log(s, qw, tr, max(r - 1, 1), M) if r - 1 >= 1 else None for M in (n, 2*n)}
            lb = {M: trace_power_log(Kb, M//r) for M in (n, 2*n)}
            for M in (n, 2*n):
                if lr[M] is not None and abs(lr[M] - lb[M]) > 1e-10*max(1.0, abs(lb[M])): C1 = False
                if abs(lx[M] - lb[M]) > M*Wr(r) + 1e-10*M: G1 = False
            t = math.tanh(Cr/2); B = math.expm1(2*Cr)*(-math.expm1(-2*Cr))
            sm, s2m = t**(m-2)*B, t**(2*m-2)*B
            if s2m < 1:
                bound = 4*n*Wr(r) + 2*math.log1p(sm) - math.log1p(-s2m); lhs = 2*lx[n] - lx[2*n]
                if lhs > bound + 1e-9: G1 = False
                if bound >= 1e-6: worstG = max(worstG, lhs/bound)
                exG = max(exG, lhs - bound)
                if bound < math.log(2) and n <= 72: certified = True
    if C <= 1:
        E_den += 1; E_num += certified
say("C1 block trace = sliding-window trace for the truncated models  %s" % ("MET" if C1 else "FAILED"))
say("G1 %d chains: truncation, block diameter and final bound; max lhs/bound where bound >= 1e-6: %.4f; largest excess lhs - bound %.2e  %s" % (chains, worstG, exG, "MET" if G1 else "FAILED"))
E1 = E_den > 0 and E_num >= E_den/2
say("E1 chains with C <= 1: %d of %d certified R < 1 at some n <= 72  %s" % (E_num, E_den, "held" if E1 else "did NOT hold"))
say("H0 %s  C0 %s  L1 %s  L2 %s  C1 %s  G1 %s" % tuple(("MET" if v else "FAILED") for v in (H0, C0, L1, L2, C1, G1)) + "  E1 " + ("held" if E1 else "did NOT hold"))
open(sys.argv[1], 'x').write("\n".join(out) + "\n")
