#!/usr/bin/env python3
"""
forms_check_v2.py -- challenger program for Section 5 ("Reflection-positive forms"), version 2.

Usage:  python3 forms_check_v2.py <seed:int> <result_file>

CHANGES FROM VERSION 1 (forms_check.py, result_run1.txt, both kept unchanged):
 * P3a FAILED in run 1 (62 "violations", smallest excess -1.4e-15).  Cause: a defect of the program, not of
   the proposition: the times s, t were Python floats and s+t was rounded in double precision before the
   40-digit evaluation, so the ratio D(s)/D(s+t) of a single-level vector differed from e^{t Delta} by
   ~1e-16/t.  Repair: s, t are exact rationals (s in {0,1/2,3}, t in {1/10,1,6}); predicate text unchanged.
 * P6a FAILED in run 1 (2 of 4000 points failed the test "Lambda^T eta Lambda = eta to 1e-9"; no point
   failed 0 < q^0 < m).  Cause: the threshold 1e-9 had no basis for boosts with large gamma (near-lightlike
   timelike p, gamma^2 * 1e-16 > 1e-9).  Repair: the boost identity gamma^2(1-v^2)=1 and q^0 are evaluated
   with 40 digits (tolerance 1e-30 relative, basis: working precision); the rotation is tested separately
   in double precision (|R^T R - 1| <= 1e-12, det R > 0, R p = (|p|,0,0) to 1e-12 |p|).
 * Added P5i (written before run 2): exact exhibit, X=[0,1] with Lebesgue measure, for the gloss after
   Proposition 5.10 -- see the text of P5i below.
 All other predicates are unchanged.

 P5i  V = C1 + span{p_x : x in [0,1]}, tau_t = id, B^xi(f,g) = conj(f_1 + f(xi)) (g_1 + g(xi)) where
      f = f_1 1 + sum_x f(x) p_x (finite sum).  Each B^xi is a reflection-positive form with a
      one-dimensional Hilbert space (unique vacuum, H^xi = 0); xi -> B^xi(f,g) equals conj(f_1) g_1 off the
      finite set supp f u supp g, so it is measurable and B^nu(f,g) = conj(f_1) g_1.
      Checked exactly on random finitely supported f,g with rational coefficients:
      (i) B^xi(1,p_xi) = 1 and B^xi'(1,p_xi) = 0 for xi' != xi (components pairwise distinct in their
      one-point functionals), (ii) for each fixed f, B^xi(1,f) = B^nu(1,f) except for xi in the finite set
      supp f, (iii) B^nu has rank one (mixture clusters).  expected FAIL of the gloss "a mixture of
      distinct clustering theories never clusters" (attack); Proposition 5.10 itself is not contradicted.

The result file is never overwritten (the program exits with code 3 if it exists).
Exit code 0 means the program ran to the end; it does NOT mean every predicate held.
Each predicate prints HOLDS / FAILS; a predicate marked "expected FAIL (attack)" is an
attack on a sentence of the paper: FAILS there means the sentence read literally is false.

PREDICATES (fixed before the first run; none removed afterwards)

Control
 C0  H=diag(0,2,5), Omega=e1, u=(1,1,1): value at t=1 is e^-2+e^-5 = 0.142073 (6 s.f.), rate m=2.

E1  Theorem 5.2 on forms NOT given as a Hilbert space (exact rational arithmetic, discrete time)
    V=Q^5, tau = M = S L S^-1 (S random integer invertible, L rational diagonal, possibly with
    negative entries and entries of modulus >1), B(f,g)=f^T G g, G = S^-T D S^-1, D>=0 diagonal.
    1 = S e_1, L_1 = 1, D_1 = 1.  Hypothesis test per instance: (P1) G psd and B(1,1)=1,
    (P2) G M = M^T G exactly, (P3) decided exactly: holds iff no i has D_i>0 and |L_i|>1.
 P1a  for every instance satisfying (P1)-(P3): B(M^k f, M^k f) <= B(f,f) exactly, k=1..12, 20 integer f.
 P1b  for every instance satisfying (P1),(P2) but not (P3): the contraction is violated for some f,k
      (control: (P3) is needed).
 P1c  induction step, exact: (x_0^2)^(2^k) <= (c^2)^(2^k - 1) * x_k^2 for k=0..5 (same instances as P1a).
 P1d  instances where M has an eigenvalue of modulus >1 INSIDE the null space of B are present among the
      qualifying ones (count reported), so that tau itself is not a contraction of V.
 P1e  (continuous time, floating point) quantisation routine: from (G, A) alone build R with G=R^*R,
      P_t = R exp(-tA) R^+, H = -log P_1; then |P_t - exp(-tH)| small for t in {0.37, 2.5}; the observed
      maximum is reported next to the eigenvalue separation used as basis (no threshold decides a claim
      other than "<= 1e-6", basis: double precision times cond(S) <= 1e4 gives ~1e-10).

E2  Theorem 5.3 (finite dimension, rational spectrum, integer vectors, mpmath 40 digits)
    H = diag(lam), lam_1 = 0, further zeros allowed (degenerate kernel), Omega = e_1.
    V0 = n random integer vectors; "spans" tested exactly (rank n over Q).
    (A1) decided exactly from lam.  (A3) decided exactly: weight of f on every level in (0,m) is zero.
 P2a  (A1) => (A2): D_f(t) <= e^{-mt} D_f(0) for 20 random f, t in {0.1,1,7,40}  [instances with (A1)].
 P2b  attack on (A3)=>(A1): count instances with (A1) false, V0 spanning, and (A3) true for every f in V0.
      HOLDS iff the count is 0.  V0 is built adversarially: every vector is drawn from the largest
      subspace on which (A3) holds, then tested for spanning.  Qualifying counts reported.
 P2c  numerical reading of (A3) agrees with the exact one: r_j = D_f(t_j) e^{m t_j}, t_j = 2^j, j=0..7:
      when the exact criterion holds, max_j r_j <= D_f(0); when it fails, r_7/r_0 is reported (separation).
 P2d  (B1) <=> (B3) : (B3) decided exactly as [(A3) and weight on ker H orthogonal to Omega is zero];
      count instances with (B1) false, V0 spanning, (B3) true for all f in V0.  HOLDS iff 0.
 P2e  (C) for instances with (B1): inequality for 20 random complex pairs f,g and t in {0,0.3,2,11}.
 P2f  control: with dim ker H = 2 and gap m, (C) and (B2) are violated for some f (so (B) really needs
      the vacuum to be unique), while (A2) still holds.
 P2g  sentence "the bound for f and for g separately implies it for f+g": for pairs f,g with (A3) exact,
      D_{f+g}(t) <= e^{-mt} D_{f+g}(0) on the grid.
 P2h  continuous spectrum, unbounded H: H = multiplication by lam on L^2([m,inf), dlam) + C Omega,
      u(lam)=1/lam (not in the domain of H).  (A2): D(t)e^{mt}/D(0) <= 1 for t in {0.5,1,5,20,80}.
      And with spectrum [m/2, inf): r(t)=D(t)e^{mt} is unbounded (r(80)/r(1) reported).

E3  Proposition 5.5
 P3a  D_f(0)>0 => D_f(t)>0 and Delta <= (1/t) log(D_f(s)/D_f(s+t)), s in {0,0.5,3}, t in {0.1,1,6}.
      smallest excess reported.
 P3b  bracket from the proof: Delta_f - log(D_f(0))/t <= -(1/t) log D_f(t) <= Delta_f - log(w_min)/t
      at t in {50,100,200,400}, w_min = weight of f on its lowest positive level.
 P3c  Delta = min over a spanning V0 of Delta_f (exact).
 P3d  attack on the gloss "every effective mass of every diagonal correlation ... bounds the mass from
      above": expected FAIL when the correlation is B(f,tau_t f) (unsubtracted) or
      F(t)=B(f,tau_t f)-|B(1,f)|^2 with a degenerate vacuum.  Reported: smallest effective mass found
      against Delta.
 P3e  attack on the transfer of (5.5b) to discrete time ("what lattice practice calls an effective mass"):
      T|Omega^perp = diag(1/2, -2/5), u=(1,1): D(k)=<u,T^k u>.  expected FAIL: log(D(1)/D(2)) < gamma=log 2.
      Also recorded: with s even the bound holds whenever D(s+t)>0.

E4  Remark 5.4 (exact rationals)
 P4a  <u,T^k u> <= rho^k |u|^2 with rho = max |eig| on Omega^perp, k=0..15, T with negative eigenvalues.
 P4b  converse: for a spanning set, the largest c with even-moment bound for every f equals gamma:
      c_f := -log max{|l| : weight of u_perp on l nonzero}; min_f c_f == gamma (exact comparison of the
      rationals max|l|).
 P4c  control: T = -1 on Omega^perp: odd moments satisfy the bound with every c, yet gamma = 0
      (so "even" in the Remark is needed; this is not an error of the paper).

E5  Mixtures (Definition 5.7, Lemma 5.8, Propositions 5.9, 5.10), forms built on a common V with a
    common tau and phase-dependent null spaces; H of each form computed from (G,A) by the routine of P1e.
 P5a  the mixture satisfies (P1),(P2) and the contraction (P3 with p=0) on 20 random f, t in {0.2,1,5}.
 P5b  L^nu(f) = sum_w L^xi(f) and D^nu_f(t) = sum_w D^xi_f(t), each side from its own spectral data.
 P5c  Delta^nu = min{Delta^xi : weight>0}; a phase of weight 0 with the smallest gap is included in
      every instance and must NOT lower Delta^nu.
 P5d  variance identity (5.10) when every phase of positive weight has a one-dimensional kernel.
 P5e  dim ker H^nu = dim span{d_xi : weight>0}; equal to 1 iff the d_xi coincide.
 P5f  control: if one phase of positive weight has a two-dimensional kernel the identity of 5.10 fails
      as written (hypothesis needed) and the corrected identity
      L^nu - |B^nu(1,f)|^2 = sum_w (L^xi - |B^xi(1,f)|^2) + variance holds.
 P5g  attack on the gloss "a mixture of distinct clustering theories never clusters": phases with the
      same d_xi (same one-point functional B^xi(1,.)) but different forms B^xi.  expected FAIL of the
      gloss: all phases cluster, are pairwise distinct as forms, and the mixture has a one-dimensional
      kernel.  Reported: min pairwise distance of the G^xi, dim ker H^nu.
 P5h  continuum family for 5.9: V = C1 + polynomials h on [1,2], tau_t h = e^{-t lam} h,
      B^xi(f,g) = conj(f1) g1 + conj(h_f(1+xi)) h_g(1+xi), xi in [0,1] with density rho.
      rho = 2 on [1/2,1], 0 on [0,1/2): Delta^xi = 1+xi, inf = 1, ess inf = 3/2.
      Predicate: -(1/t) log D^nu_h(t) at t=50,200,800 for h=1 decreases towards 3/2 and stays >= 3/2
      (the mass of the mixture is the ESSENTIAL infimum; phases of measure zero do not count).

E6  Lemma 5.11
 P6a  3+1 dimensions: for random p in the closed forward cone, p != 0, p^2 < m^2 (timelike and exactly
      lightlike), an explicit Lambda = boost*rotation in SO^+(1,3) (checked: Lambda^T eta Lambda = eta to
      1e-9, Lambda_00 >= 1) with 0 < (Lambda p)^0 < m.
 P6b  control (<=): for p with p^2 >= m^2, p^0>0, no boost velocity on a grid of 2001 values in (-1,1)
      along the direction of p gives q^0 < m.
 P6c  1+1 dimensions with p^1 < 0 (no rotation available): a velocity v in (-1,1) with 0<q^0<m exists
      (found with v of the sign of p^1).

All random draws use numpy.random.default_rng(seed).
"""
import sys, os, json, math, itertools, hashlib
from fractions import Fraction as Fr

import numpy as np
import mpmath as mp
import sympy as sp

mp.mp.dps = 40

if len(sys.argv) != 3:
    print(__doc__)
    sys.exit(2)
SEED = int(sys.argv[1])
OUT = sys.argv[2]
if os.path.exists(OUT):
    print("result file exists, refusing to overwrite:", OUT)
    sys.exit(3)
rng = np.random.default_rng(SEED)
LINES = []
SUMMARY = {}


def log(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    LINES.append(s)


def verdict(name, ok, detail=""):
    v = "HOLDS" if ok else "FAILS"
    SUMMARY[name] = v
    log("%-5s %s  %s" % (name, v, detail))


log("command line: python3 " + " ".join(sys.argv))
log("seed", SEED, "numpy", np.__version__, "mpmath", mp.__version__, "sympy", sp.__version__)

# ---------------------------------------------------------------- control
val = mp.e ** (-2) + mp.e ** (-5)
verdict("C0", mp.nstr(val, 6) == "0.142073", "value %s, rate m=2" % mp.nstr(val, 6))

# ---------------------------------------------------------------- E1 exact
log("\n== E1  Theorem 5.2, exact rational, discrete time ==")
n = 5
LPOOL = [Fr(1), Fr(1, 2), Fr(-1, 2), Fr(-1), Fr(1, 3), Fr(0), Fr(3, 2), Fr(-2), Fr(9, 10)]
DPOOL = [Fr(0), Fr(0), Fr(1), Fr(1, 2), Fr(3)]


def rand_int_invertible(n):
    while True:
        S = sp.Matrix(n, n, lambda i, j: int(rng.integers(-3, 4)))
        if S.det() != 0:
            return S


n_inst = 120
cnt = dict(P123=0, P12_notP3=0, viol_when_P3=0, noviol_when_notP3=0, growth_in_null=0, step_fail=0,
           hyp_fail=0)
worst_ratio = Fr(0)
for inst in range(n_inst):
    S = rand_int_invertible(n)
    Sinv = S.inv()
    L = [Fr(1)] + [LPOOL[int(rng.integers(len(LPOOL)))] for _ in range(n - 1)]
    D = [Fr(1)] + [DPOOL[int(rng.integers(len(DPOOL)))] for _ in range(n - 1)]
    Ls = sp.diag(*[sp.Rational(x.numerator, x.denominator) for x in L])
    Ds = sp.diag(*[sp.Rational(x.numerator, x.denominator) for x in D])
    M = S * Ls * Sinv
    G = Sinv.T * Ds * Sinv
    one = S[:, 0]
    # hypothesis tests
    p1 = (G - G.T) == sp.zeros(n, n) and all(d >= 0 for d in D) and (one.T * G * one)[0, 0] == 1
    p2 = (G * M - M.T * G) == sp.zeros(n, n)
    p3 = not any(D[i] > 0 and abs(L[i]) > 1 for i in range(n))
    if not (p1 and p2):
        cnt["hyp_fail"] += 1
        continue
    if p3 and any(D[i] == 0 and abs(L[i]) > 1 for i in range(n)):
        cnt["growth_in_null"] += 1
    fs = [sp.Matrix(n, 1, lambda i, j: int(rng.integers(-4, 5))) for _ in range(20)]
    viol = False
    for f in fs:
        c2 = (f.T * G * f)[0, 0]
        g = f
        x2 = {0: c2}
        for k in range(1, 33):
            g = M * g
            x2[k] = (g.T * G * g)[0, 0]
        for k in range(1, 13):
            if x2[k] > c2:
                viol = True
            if p3 and c2 > 0:
                r = Fr(int(sp.numer(x2[k])), int(sp.denom(x2[k]))) / Fr(int(sp.numer(c2)), int(sp.denom(c2)))
                worst_ratio = max(worst_ratio, r)
        if p3:
            # induction step with t = 1 step: x_k = B(M^(2^k) f, M^(2^k) f)^(1/2)
            for k in range(0, 6):
                lhs = x2[1] ** (2 ** k)          # (x_0^2)^(2^k), x_0 = x at time 1
                rhs = c2 ** (2 ** k - 1) * x2[2 ** k]  # (c^2)^(2^k-1) x_k^2, x_k at time 2^k
                if lhs > rhs:
                    cnt["step_fail"] += 1
    if p3:
        cnt["P123"] += 1
        if viol:
            cnt["viol_when_P3"] += 1
    else:
        cnt["P12_notP3"] += 1
        if not viol:
            cnt["noviol_when_notP3"] += 1
log("instances", n_inst, "counts", cnt, "worst ratio B(M^k f,M^k f)/B(f,f) on qualifying:", float(worst_ratio))
verdict("P1a", cnt["viol_when_P3"] == 0 and cnt["P123"] > 0, "qualifying instances %d" % cnt["P123"])
verdict("P1b", cnt["noviol_when_notP3"] == 0 and cnt["P12_notP3"] > 0,
        "instances with (P1),(P2), not (P3): %d; without a violation found: %d" % (cnt["P12_notP3"], cnt["noviol_when_notP3"]))
verdict("P1c", cnt["step_fail"] == 0, "induction-step failures %d" % cnt["step_fail"])
verdict("P1d", cnt["growth_in_null"] > 0, "qualifying instances whose tau grows inside the null space: %d" % cnt["growth_in_null"])


# ---------------------------------------------------------------- quantisation routine (float)
def quantise(G, A, one, tol_rel=1e-9):
    """From the Gram matrix G (psd), generator A (tau_t = expm(-tA)) and the vector `one`:
    R with G = R^* R on the quotient, P_1, H = -log P_1 (eigen-decomposition), Omega = R one."""
    import scipy.linalg as sla
    w, U = np.linalg.eigh((G + G.conj().T) / 2)
    keep = w > tol_rel * w.max()
    sep = (w[keep].min() / max(abs(w[~keep]).max(), 1e-300)) if (~keep).any() else float("inf")
    R = (np.sqrt(w[keep])[:, None]) * U[:, keep].conj().T
    Rp = U[:, keep] / np.sqrt(w[keep])[None, :]

    def P(t):
        return R @ sla.expm(-t * A) @ Rp

    P1 = P(1.0)
    asym = np.abs(P1 - P1.conj().T).max()
    pw, pv = np.linalg.eigh((P1 + P1.conj().T) / 2)
    h = -np.log(np.clip(pw, 1e-300, None))
    return dict(R=R, Rp=Rp, P=P, h=h, V=pv, Omega=R @ one, asym=asym, sep=sep, pmin=pw.min(), pmax=pw.max())


def spectral(q, f, kertol=1e-6):
    """weights of [f] on the eigenvectors of H; L(f); returns (h, weights)."""
    u = q["R"] @ f
    c = q["V"].conj().T @ u
    wts = np.abs(c) ** 2
    return q["h"], wts


def Lf(q, f, kertol=1e-6):
    h, wts = spectral(q, f)
    return wts[np.abs(h) < kertol].sum()


def Df(q, f, t, kertol=1e-6):
    h, wts = spectral(q, f)
    pos = np.abs(h) >= kertol
    return (wts[pos] * np.exp(-t * h[pos])).sum()


def gapof(q, kertol=1e-6):
    h = q["h"]
    pos = h[np.abs(h) >= kertol]
    return pos.min() if len(pos) else float("inf")


def kerdim(q, kertol=1e-6):
    return int((np.abs(q["h"]) < kertol).sum())


POSPOOL = [0.7, 1.3, 2.1, 3.4, 4.6]   # separations >= 0.6: basis for kertol=1e-6 and gap comparisons


def rand_S(n):
    while True:
        S = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
        if np.linalg.cond(S) < 1e3:
            return S


log("\n== E1  P1e: quantisation from (G,A) alone, continuous time ==")
import scipy.linalg as sla
maxerr = 0.0
minsep = float("inf")
maxasym = 0.0
n_ok = 0
for inst in range(40):
    n = 7
    S = rand_S(n)
    Sinv = np.linalg.inv(S)
    lam = np.array([0.0, 0.0, 0.0] + list(rng.choice(POSPOOL, size=4, replace=False)))
    # inside the null space the generator may be negative (tau grows there)
    d = np.array([1.0, 0.0, 0.0] + [rng.uniform(0.5, 2.0) if rng.random() < 0.7 else 0.0 for _ in range(4)])
    lam_used = lam.copy()
    for i in range(3, 7):
        if d[i] == 0.0 and rng.random() < 0.5:
            lam_used[i] = -1.0
    A = S @ np.diag(lam_used) @ Sinv
    G = Sinv.conj().T @ np.diag(d) @ Sinv
    one = S[:, 0]
    q = quantise(G, A, one)
    minsep = min(minsep, q["sep"])
    maxasym = max(maxasym, q["asym"])
    Hm = q["V"] @ np.diag(q["h"]) @ q["V"].conj().T
    for t in (0.37, 2.5):
        maxerr = max(maxerr, np.abs(q["P"](t) - sla.expm(-t * Hm)).max())
    # expected spectrum
    exp_spec = sorted([0.0] + [lam[i] for i in range(3, 7) if d[i] > 0])
    if np.allclose(sorted(q["h"]), exp_spec, atol=1e-6):
        n_ok += 1
log("max |P_t - exp(-tH)| =", maxerr, " max asymmetry of P_1 =", maxasym, " min kept/dropped eigenvalue ratio of G =", minsep,
    " spectra as constructed:", n_ok, "/ 40")
verdict("P1e", maxerr <= 1e-6 and n_ok == 40, "max error %.3e" % maxerr)

# ---------------------------------------------------------------- E2
log("\n== E2  Theorem 5.3 ==")
SPOOL = [Fr(1, 4), Fr(1, 2), Fr(1), Fr(3, 2), Fr(2), Fr(3), Fr(5)]
MPOOL = [Fr(1, 3), Fr(3, 4), Fr(1), Fr(7, 4), Fr(5, 2)]


def mpf(x):
    return mp.mpf(x.numerator) / mp.mpf(x.denominator)


def weights(lam, f):
    """dict level -> weight of the (complex-integer) vector f"""
    w = {}
    for l, c in zip(lam, f):
        w[l] = w.get(l, 0) + (c.real ** 2 + c.imag ** 2 if isinstance(c, complex) else c * c)
    return w


def D_of(lam, f, t):
    w = weights(lam, f)
    tt = mpf(t) if isinstance(t, Fr) else mp.mpf(t)
    return mp.fsum(mp.mpf(int(round(v))) * mp.e ** (-tt * mpf(l)) for l, v in w.items() if l > 0)


def rank_exact(vecs):
    return sp.Matrix([[int(x) for x in v] for v in vecs]).rank()


def rand_int_vec(n, support=None):
    v = [int(rng.integers(-3, 4)) for _ in range(n)]
    if support is not None:
        v = [x if s else 0 for x, s in zip(v, support)]
    return v


n_inst = 400
c2 = dict(A1=0, notA1=0, a2_viol=0, notA1_allA3=0, notA1_allA3_span=0, notA1_span_random=0,
          notA1_span_random_allA3=0, c2c_bad=0, B1=0, notB1=0, notB1_allB3=0, notB1_allB3_span=0,
          C_viol=0, g_viol=0, a3_true_checked=0, a3_false_checked=0)
min_growth = None
TOL = mp.mpf(10) ** (-30)   # basis: 40-digit arithmetic
for inst in range(n_inst):
    n = int(rng.integers(3, 7))
    kdim = int(rng.integers(1, 3))  # dimension of ker H: 1 or 2
    lam = [Fr(0)] * kdim + [SPOOL[int(rng.integers(len(SPOOL)))] for _ in range(n - kdim)]
    m = MPOOL[int(rng.integers(len(MPOOL)))]
    A1 = not any(0 < l < m for l in lam)
    B1 = A1 and kdim == 1
    good = [not (0 < l < m) for l in lam]              # coordinates allowed under (A3)
    goodB = [g and not (l == 0 and i > 0) for i, (g, l) in enumerate(zip(good, lam))]  # allowed under (B3)
    if A1:
        c2["A1"] += 1
        for _ in range(20):
            f = rand_int_vec(n)
            D0 = D_of(lam, f, 0)
            for t in (0.1, 1, 7, 40):
                if D_of(lam, f, t) > mp.e ** (-mpf(m) * t) * D0 * (1 + TOL):
                    c2["a2_viol"] += 1
        # P2g
        for _ in range(10):
            f = rand_int_vec(n); g = rand_int_vec(n)
            fg = [a + b for a, b in zip(f, g)]
            for t in (0.1, 1, 7, 40):
                if D_of(lam, fg, t) > mp.e ** (-mpf(m) * t) * D_of(lam, fg, 0) * (1 + TOL):
                    c2["g_viol"] += 1
    else:
        c2["notA1"] += 1
        # adversarial V0: n vectors (and 3n vectors) from the largest subspace on which (A3) holds
        V0 = [rand_int_vec(n, good) for _ in range(3 * n)]
        allA3 = all(all(v == 0 for l, v in weights(lam, f).items() if 0 < l < m) for f in V0)
        if allA3:
            c2["notA1_allA3"] += 1
            if rank_exact(V0) == n:
                c2["notA1_allA3_span"] += 1
        # random V0: spans (checked), (A3) then fails for some f
        V0r = [rand_int_vec(n) for _ in range(n)]
        if rank_exact(V0r) == n:
            c2["notA1_span_random"] += 1
            if all(all(v == 0 for l, v in weights(lam, f).items() if 0 < l < m) for f in V0r):
                c2["notA1_span_random_allA3"] += 1
        # P2c numerical reading
        for f in V0[:3] + V0r[:3]:
            exact = all(v == 0 for l, v in weights(lam, f).items() if 0 < l < m)
            D0 = D_of(lam, f, 0)
            r = [D_of(lam, f, 2 ** j) * mp.e ** (mpf(m) * 2 ** j) for j in range(8)]
            if exact:
                c2["a3_true_checked"] += 1
                if max(r) > D0 * (1 + TOL):
                    c2["c2c_bad"] += 1
            else:
                c2["a3_false_checked"] += 1
                gr = r[7] / r[0]
                if min_growth is None or gr < min_growth:
                    min_growth = gr
    if B1:
        c2["B1"] += 1
        for _ in range(20):
            f = [complex(int(rng.integers(-3, 4)), int(rng.integers(-3, 4))) for _ in range(n)]
            g = [complex(int(rng.integers(-3, 4)), int(rng.integers(-3, 4))) for _ in range(n)]
            nf = sum(abs(x) ** 2 for x in f[1:]); ng = sum(abs(x) ** 2 for x in g[1:])
            for t in (0, 0.3, 2, 11):
                lhs = abs(sum(np.conj(a) * b * float(mp.e ** (-mpf(l) * t)) for a, b, l in zip(f[1:], g[1:], lam[1:])))
                rhs = float(mp.e ** (-mpf(m) * t)) * math.sqrt(nf * ng)
                if lhs > rhs * (1 + 1e-12):   # basis: double precision
                    c2["C_viol"] += 1
    else:
        c2["notB1"] += 1
        V0 = [rand_int_vec(n, goodB) for _ in range(3 * n)]
        c2["notB1_allB3"] += 1   # by construction every f in V0 satisfies (B3) exactly
        if rank_exact(V0) == n:
            c2["notB1_allB3_span"] += 1
log("instances", n_inst, "counts", c2, "min growth r_7/r_0 when (A3) fails:", mp.nstr(min_growth, 6))
verdict("P2a", c2["a2_viol"] == 0 and c2["A1"] > 0, "instances with (A1): %d" % c2["A1"])
verdict("P2b", c2["notA1_allA3_span"] == 0 and c2["notA1_span_random_allA3"] == 0 and c2["notA1"] > 0,
        "(A1) false: %d; adversarial V0 all-(A3): %d, of these spanning: %d; random spanning V0: %d, of these all-(A3): %d"
        % (c2["notA1"], c2["notA1_allA3"], c2["notA1_allA3_span"], c2["notA1_span_random"], c2["notA1_span_random_allA3"]))
verdict("P2c", c2["c2c_bad"] == 0, "exact-true cases %d, exact-false cases %d, smallest growth %s"
        % (c2["a3_true_checked"], c2["a3_false_checked"], mp.nstr(min_growth, 6)))
verdict("P2d", c2["notB1_allB3_span"] == 0 and c2["notB1"] > 0,
        "(B1) false: %d; adversarial V0 all-(B3): %d, of these spanning: %d" % (c2["notB1"], c2["notB1_allB3"], c2["notB1_allB3_span"]))
verdict("P2e", c2["C_viol"] == 0 and c2["B1"] > 0, "instances with (B1): %d" % c2["B1"])
verdict("P2g", c2["g_viol"] == 0, "")

# P2f control: degenerate kernel
lam = [Fr(0), Fr(0), Fr(2)]
m = Fr(2)
f = [1, 1, 1]
# (A2):
a2ok = all(D_of(lam, f, t) <= mp.e ** (-2 * t) * D_of(lam, f, 0) * (1 + TOL) for t in (0.1, 1, 7))
# (B2): B(f,tau f) - |B(1,f)|^2 = 1 + e^{-2t}  vs e^{-2t} * 2
b2viol = any((1 + mp.e ** (-2 * t)) > mp.e ** (-2 * t) * 2 for t in (0.1, 1, 7))
# (C) with g = f: same quantity
verdict("P2f", a2ok and b2viol, "dim ker H = 2: (A2) holds, (B2)/(C) violated: 1+e^-2t > 2e^-2t for t>0")

# P2h continuous spectrum, unbounded H
m_c = mp.mpf(1)


def Dcont(t, lo):
    return mp.quad(lambda x: mp.e ** (-t * x) / x ** 2, [lo, lo + 1, lo + 10, mp.inf])


D0 = Dcont(0, m_c)
ratios = [(t, Dcont(t, m_c) * mp.e ** (m_c * t) / D0) for t in (0.5, 1, 5, 20, 80)]
r1 = Dcont(1, m_c / 2) * mp.e ** (m_c * 1)
r80 = Dcont(80, m_c / 2) * mp.e ** (m_c * 80)
log("continuous spectrum [m,inf): ratios", [(t, mp.nstr(r, 8)) for t, r in ratios], " spectrum [m/2,inf): r(80)/r(1) =", mp.nstr(r80 / r1, 6))
verdict("P2h", all(r <= 1 for _, r in ratios) and r80 / r1 > 1e6, "")

# ---------------------------------------------------------------- E3
log("\n== E3  Proposition 5.5 ==")
c3 = dict(inst=0, viol=0, nonpos=0, bracket_bad=0, minspan_bad=0, span_inst=0)
min_excess = None
for inst in range(300):
    n = int(rng.integers(3, 7))
    kdim = int(rng.integers(1, 3))
    lam = [Fr(0)] * kdim + [SPOOL[int(rng.integers(len(SPOOL)))] for _ in range(n - kdim)]
    Delta = min(l for l in lam if l > 0)
    f = rand_int_vec(n)
    w = weights(lam, f)
    if not any(v > 0 for l, v in w.items() if l > 0):
        continue   # hypothesis D_f(0) > 0 not satisfied
    c3["inst"] += 1
    for s in (Fr(0), Fr(1, 2), Fr(3)):
        for t in (Fr(1, 10), Fr(1), Fr(6)):
            Ds_, Dst = D_of(lam, f, s), D_of(lam, f, s + t)
            if Dst <= 0:
                c3["nonpos"] += 1
                continue
            eff = mp.log(Ds_ / Dst) / mpf(t)
            ex = eff - mpf(Delta)
            if ex < -TOL:
                c3["viol"] += 1
            if min_excess is None or ex < min_excess:
                min_excess = ex
    Delta_f = min(l for l, v in w.items() if l > 0 and v > 0)
    wmin = w[Delta_f]
    D0 = D_of(lam, f, 0)
    for t in (50, 100, 200, 400):
        val = -mp.log(D_of(lam, f, t)) / t
        lo = mpf(Delta_f) - mp.log(D0) / t
        hi = mpf(Delta_f) - mp.log(mp.mpf(int(wmin))) / t
        if not (lo - TOL <= val <= hi + TOL):
            c3["bracket_bad"] += 1
    V0 = [rand_int_vec(n) for _ in range(n)]
    if rank_exact(V0) == n:
        c3["span_inst"] += 1
        dfs = []
        for g in V0:
            wg = weights(lam, g)
            pos = [l for l, v in wg.items() if l > 0 and v > 0]
            dfs.append(min(pos) if pos else None)
        dfs = [x for x in dfs if x is not None]
        if not dfs or min(dfs) != Delta:
            c3["minspan_bad"] += 1
log("counts", c3, "smallest excess of an effective mass over Delta:", mp.nstr(min_excess, 6))
verdict("P3a", c3["viol"] == 0 and c3["nonpos"] == 0 and c3["inst"] > 0, "instances with D_f(0)>0: %d" % c3["inst"])
verdict("P3b", c3["bracket_bad"] == 0, "")
verdict("P3c", c3["minspan_bad"] == 0 and c3["span_inst"] > 0, "spanning instances %d" % c3["span_inst"])

# P3d attack on the gloss
lam = [Fr(0), Fr(0), Fr(2)]
f = [1, 1, 1]
Delta = 2


def raw(t):   # B(f, tau_t f)
    return 2 + mp.e ** (-2 * t)


def conn(t):  # B(f,tau_t f) - |B(1,f)|^2
    return 1 + mp.e ** (-2 * t)


eff_raw = mp.log(raw(1) / raw(2))
eff_conn = mp.log(conn(1) / conn(2))
eff_D = mp.log(D_of(lam, f, 1) / D_of(lam, f, 2))
log("degenerate vacuum, f=(1,1,1), Delta=2: effective mass (s=1,t=1) of raw correlation %s, of B-|B(1,f)|^2 %s, of D_f %s"
    % (mp.nstr(eff_raw, 6), mp.nstr(eff_conn, 6), mp.nstr(eff_D, 6)))
verdict("P3d", eff_raw >= Delta and eff_conn >= Delta,
        "expected FAIL (attack): 'every effective mass of every diagonal correlation' is true for D_f only")

# P3e discrete time
T = [Fr(1, 2), Fr(-2, 5)]
u = [1, 1]
Dk = lambda k: sum(Fr(x * x) * l ** k for x, l in zip(u, T))
gamma = math.log(2)
e11 = math.log(float(Dk(1) / Dk(2)))
even_ok = True
for s in (0, 2, 4):
    for t in (1, 2, 3):
        if Dk(s + t) > 0:
            if math.log(float(Dk(s) / Dk(s + t))) / t < gamma - 1e-12:
                even_ok = False
log("discrete time T|perp=diag(1/2,-2/5), u=(1,1): D(0..3) =", [str(Dk(k)) for k in range(4)],
    " log(D(1)/D(2)) = %.6f, gamma = log 2 = %.6f; even-s bound holds: %s" % (e11, gamma, even_ok))
verdict("P3e", e11 >= gamma, "expected FAIL (attack): (5.5b) does not transfer to discrete time at odd s unless T>=0")

# ---------------------------------------------------------------- E4
log("\n== E4  Remark 5.4 ==")
TP = [Fr(1, 2), Fr(-1, 2), Fr(-9, 10), Fr(1, 3), Fr(0), Fr(-1), Fr(4, 5), Fr(-1, 5)]
c4 = dict(inst=0, viol=0, conv_bad=0, span=0)
for inst in range(300):
    n = int(rng.integers(2, 6))
    ev = [TP[int(rng.integers(len(TP)))] for _ in range(n)]      # T on Omega^perp
    rho = max(abs(l) for l in ev)
    c4["inst"] += 1
    u = rand_int_vec(n)
    nu2 = sum(x * x for x in u)
    for k in range(16):
        if sum(Fr(x * x) * l ** k for x, l in zip(u, ev)) > rho ** k * nu2:
            c4["viol"] += 1
    V0 = [rand_int_vec(n) for _ in range(n)]
    if rank_exact(V0) == n:
        c4["span"] += 1
        best = Fr(0)
        for g in V0:
            sup = [abs(l) for x, l in zip(g, ev) if x != 0]
            # combine equal levels: weight on level l is sum of squares, nonzero iff some x != 0
            if sup:
                best = max(best, max(sup))
        if best != rho:
            c4["conv_bad"] += 1
log("counts", c4)
verdict("P4a", c4["viol"] == 0, "")
verdict("P4b", c4["conv_bad"] == 0 and c4["span"] > 0, "spanning instances %d" % c4["span"])
oddok = all(-(1) <= 0 for k in (1, 3, 5))   # <u,T^k u> = -|u|^2 <= K e^{-ck} trivially for odd k
verdict("P4c", oddok, "T=-1 on perp: odd moments = -|u|^2 <= K e^{-ck} for every c, while gamma = 0")

# ---------------------------------------------------------------- E5 mixtures
log("\n== E5  Mixtures ==")
c5 = dict(inst=0, p1p2_bad=0, contr_bad=0, L_bad=0, D_bad=0, gap_bad=0, zero_phase_lowest=0, var_bad=0,
          ker_bad=0, comp_kernel_bad=0)
maxerrs = dict(L=0.0, D=0.0, gap=0.0, var=0.0)
TOLF = 1e-7   # basis: double precision (1e-16) times cond(S)^2 <= 1e6, plus log of eigenvalues; observed maxima reported


def build_phase(S, Sinv, lam, dvec, e):
    D = np.zeros((7, 7), dtype=complex)
    D[:3, :3] = np.outer(dvec, dvec.conj())
    for i in range(4):
        D[3 + i, 3 + i] = e[i]
    return Sinv.conj().T @ D @ Sinv


for inst in range(60):
    n = 7
    S = rand_S(n)
    Sinv = np.linalg.inv(S)
    lam = np.array([0.0, 0.0, 0.0] + sorted(rng.choice(POSPOOL, size=4, replace=False)))
    A = S @ np.diag(lam) @ Sinv
    one = S[:, 0]
    N = 4
    wts = np.array([0.0, 0.5, 0.3, 0.2])        # phase 0 has weight zero
    same_d = (inst % 3 == 0)
    dbase = np.array([1.0, rng.normal() + 1j * rng.normal(), rng.normal() + 1j * rng.normal()])
    Gs, ds, es = [], [], []
    for x in range(N):
        dvec = dbase.copy() if same_d and x > 0 else np.array([1.0, rng.normal() + 1j * rng.normal(), rng.normal() + 1j * rng.normal()])
        if x == 0:
            e = np.array([1.0, 1.0, 1.0, 1.0])      # weight-zero phase has the smallest level lam[3]
        else:
            e = np.array([0.0] + [rng.uniform(0.5, 2.0) if rng.random() < 0.6 else 0.0 for _ in range(3)])
        Gs.append(build_phase(S, Sinv, lam, dvec, e)); ds.append(dvec); es.append(e)
    Gnu = sum(w * G for w, G in zip(wts, Gs))
    qs = [quantise(G, A, one) for G in Gs]
    qnu = quantise(Gnu, A, one)
    c5["inst"] += 1
    # component kernels one-dimensional?
    if any(kerdim(q) != 1 for q in qs):
        c5["comp_kernel_bad"] += 1
    # P5a
    if np.abs(Gnu @ A - A.conj().T @ Gnu).max() > 1e-8 * np.abs(Gnu).max() * np.abs(A).max() or abs(one.conj() @ Gnu @ one - 1) > 1e-9:
        c5["p1p2_bad"] += 1
    for _ in range(20):
        f = rng.normal(size=n) + 1j * rng.normal(size=n)
        b0 = (f.conj() @ Gnu @ f).real
        for t in (0.2, 1, 5):
            tf = sla.expm(-t * A) @ f
            if (tf.conj() @ Gnu @ tf).real > b0 * (1 + 1e-9):
                c5["contr_bad"] += 1
        # P5b
        Lnu = Lf(qnu, f); Lmix = sum(w * Lf(q, f) for w, q in zip(wts, qs))
        maxerrs["L"] = max(maxerrs["L"], abs(Lnu - Lmix) / b0)
        if abs(Lnu - Lmix) > TOLF * b0:
            c5["L_bad"] += 1
        for t in (0.2, 1, 5):
            Dn = Df(qnu, f, t); Dm = sum(w * Df(q, f, t) for w, q in zip(wts, qs))
            maxerrs["D"] = max(maxerrs["D"], abs(Dn - Dm) / b0)
            if abs(Dn - Dm) > TOLF * b0:
                c5["D_bad"] += 1
        # P5d
        X = np.array([one.conj() @ G @ f for G in Gs])
        Xbar = (wts * X).sum()
        lhs = Lnu - abs(one.conj() @ Gnu @ f) ** 2
        rhs = (wts * np.abs(X - Xbar) ** 2).sum()
        maxerrs["var"] = max(maxerrs["var"], abs(lhs - rhs) / b0)
        if abs(lhs - rhs) > TOLF * b0:
            c5["var_bad"] += 1
    # P5c
    gaps = [gapof(q) for q in qs]
    expect = min(g for g, w in zip(gaps, wts) if w > 0)
    if gaps[0] < expect - 0.5:
        c5["zero_phase_lowest"] += 1
    maxerrs["gap"] = max(maxerrs["gap"], abs(gapof(qnu) - expect)) if np.isfinite(expect) else maxerrs["gap"]
    if np.isfinite(expect) != np.isfinite(gapof(qnu)) or (np.isfinite(expect) and abs(gapof(qnu) - expect) > 1e-5):
        c5["gap_bad"] += 1
    # P5e
    r = np.linalg.matrix_rank(np.array([d for d, w in zip(ds, wts) if w > 0]), tol=1e-8)
    if kerdim(qnu) != r or (same_d and kerdim(qnu) != 1) or ((not same_d) and kerdim(qnu) == 1):
        c5["ker_bad"] += 1
log("counts", c5, "max relative errors", maxerrs)
verdict("P5a", c5["p1p2_bad"] == 0 and c5["contr_bad"] == 0, "")
verdict("P5b", c5["L_bad"] == 0 and c5["D_bad"] == 0, "max rel. error L %.2e, D %.2e" % (maxerrs["L"], maxerrs["D"]))
verdict("P5c", c5["gap_bad"] == 0 and c5["zero_phase_lowest"] > 0,
        "instances where the weight-zero phase has the strictly smallest gap: %d; max |gap error| %.2e" % (c5["zero_phase_lowest"], maxerrs["gap"]))
verdict("P5d", c5["var_bad"] == 0 and c5["comp_kernel_bad"] == 0, "max rel. error %.2e" % maxerrs["var"])
verdict("P5e", c5["ker_bad"] == 0, "")

# P5f control: a phase with two-dimensional kernel
S = rand_S(7); Sinv = np.linalg.inv(S)
lam = np.array([0.0, 0.0, 0.0, 0.7, 1.3, 2.1, 3.4]); A = S @ np.diag(lam) @ Sinv; one = S[:, 0]
d1 = np.array([1.0, 0.3, 0.0]); d2 = np.array([1.0, -0.4, 0.2])
D1 = np.zeros((7, 7), dtype=complex); D1[:3, :3] = np.outer(d1, d1) + np.outer([0, 0, 1.0], [0, 0, 1.0]); D1[4, 4] = 1.0
G1 = Sinv.conj().T @ D1 @ Sinv
G2 = build_phase(S, Sinv, lam, d2.astype(complex), np.array([0.0, 1.0, 0.0, 1.0]))
w = np.array([0.5, 0.5]); Gnu = 0.5 * G1 + 0.5 * G2
q1, q2, qn = quantise(G1, A, one), quantise(G2, A, one), quantise(Gnu, A, one)
f = rng.normal(size=7) + 1j * rng.normal(size=7)
X = np.array([one.conj() @ G1 @ f, one.conj() @ G2 @ f]); Xb = (w * X).sum()
lhs = Lf(qn, f) - abs(one.conj() @ Gnu @ f) ** 2
var = (w * np.abs(X - Xb) ** 2).sum()
extra = 0.5 * (Lf(q1, f) - abs(X[0]) ** 2) + 0.5 * (Lf(q2, f) - abs(X[1]) ** 2)
log("phase 1 kernel dim", kerdim(q1), "phase 2 kernel dim", kerdim(q2), " lhs", lhs, " variance", var, " lhs-variance", lhs - var, " mean degeneracy term", extra)
verdict("P5f", kerdim(q1) == 2 and abs(lhs - var) > 1e-3 * abs(lhs) and abs(lhs - var - extra) < 1e-8 * abs(lhs), "hypothesis of 5.10 needed; corrected identity holds")

# P5g attack on the gloss
S = rand_S(7); Sinv = np.linalg.inv(S)
A = S @ np.diag(lam) @ Sinv; one = S[:, 0]
dcommon = np.array([1.0, 0.5 + 0.2j, -0.3j])
Gs = [build_phase(S, Sinv, lam, dcommon, e) for e in (np.array([1.0, 0.0, 2.0, 0.0]), np.array([0.5, 1.5, 0.0, 0.0]), np.array([2.0, 1.0, 1.0, 3.0]))]
wts3 = np.array([0.2, 0.3, 0.5])
Gnu = sum(w_ * G for w_, G in zip(wts3, Gs))
qs = [quantise(G, A, one) for G in Gs]; qn = quantise(Gnu, A, one)
dist = min(np.abs(Gs[i] - Gs[j]).max() for i in range(3) for j in range(i))
onept = max(np.abs(one.conj() @ (Gs[i] - Gs[j])).max() for i in range(3) for j in range(i))
log("phases: kernel dims", [kerdim(q) for q in qs], " gaps", [round(float(gapof(q)), 6) for q in qs], " min pairwise max|G^xi-G^xi'| =", dist,
    " max difference of one-point functionals =", onept, " mixture: kernel dim", kerdim(qn), "gap", gapof(qn))
gloss_true = not (all(kerdim(q) == 1 for q in qs) and dist > 1e-3 and kerdim(qn) == 1)
verdict("P5g", gloss_true, "expected FAIL (attack): distinct clustering forms whose mixture clusters (they differ, but not in B(1,.))")

# P5h continuum family
def Dnu(t):
    return mp.quad(lambda x: 2 * mp.e ** (-t * x), [mp.mpf(3) / 2, 2])


vals = [(-mp.log(Dnu(t)) / t) for t in (50, 200, 800)]
log("continuum family: -(1/t) log D^nu(t) at t=50,200,800:", [mp.nstr(v, 10) for v in vals], " inf of component masses = 1, ess inf = 1.5")
verdict("P5h", vals[0] > vals[1] > vals[2] >= mp.mpf(3) / 2 and vals[2] - mp.mpf(3) / 2 < mp.mpf(1) / 50, "")

# P5i exact exhibit (X = [0,1], Lebesgue)
def Bxi(xi, f, g):
    """f, g = (coefficient of 1, dict x -> coefficient of p_x), rational"""
    return (f[0] + f[1].get(xi, Fr(0))) * (g[0] + g[1].get(xi, Fr(0)))   # real coefficients: no conjugation needed


def Bnu(f, g):
    # xi -> Bxi(xi,f,g) equals f_1 g_1 off the finite set supp f u supp g: Lebesgue integral = f_1 g_1
    return f[0] * g[0]


pts = [Fr(k, 97) for k in range(1, 97)]
ok_i = ok_ii = ok_iii = True
one_ = (Fr(1), {})
for trial in range(200):
    def rnd():
        supp = [pts[int(j)] for j in rng.choice(len(pts), size=int(rng.integers(1, 5)), replace=False)]
        return (Fr(int(rng.integers(-3, 4))), {x: Fr(int(rng.integers(1, 4))) for x in supp})
    f, g = rnd(), rnd()
    xi, xi2 = pts[int(rng.integers(len(pts)))], pts[int(rng.integers(len(pts)))]
    pxi = (Fr(0), {xi: Fr(1)})
    if Bxi(xi, one_, one_) != 1 or Bxi(xi, one_, pxi) != 1 or (xi2 != xi and Bxi(xi2, one_, pxi) != 0):
        ok_i = False
    # rank one of each B^xi on span{1, f, g}: Gram determinant 2x2 minors vanish
    vs = [one_, f, g]
    Gm = sp.Matrix(3, 3, lambda a, b: sp.Rational(Bxi(xi, vs[a], vs[b]).numerator, Bxi(xi, vs[a], vs[b]).denominator))
    if Gm.rank() != 1:
        ok_i = False
    for x in pts:
        if x not in f[1] and Bxi(x, one_, f) != Bnu(one_, f):
            ok_ii = False
    Gn = sp.Matrix(3, 3, lambda a, b: sp.Rational(Bnu(vs[a], vs[b]).numerator, Bnu(vs[a], vs[b]).denominator))
    if Gn.rank() > 1 or Bnu(one_, one_) != 1:
        ok_iii = False
log("P5i exhibit: (i) components rank one, pairwise distinct one-point functionals:", ok_i,
    " (ii) for fixed f equality off supp f:", ok_ii, " (iii) mixture rank one:", ok_iii)
verdict("P5i", not (ok_i and ok_ii and ok_iii),
        "expected FAIL (attack): pairwise distinct clustering components (distinct even in B(1,.)), nu non-atomic, mixture clusters")

# ---------------------------------------------------------------- E6 boost
log("\n== E6  Lemma 5.11 ==")
eta = np.diag([1.0, -1.0, -1.0, -1.0])


def rotation_to_x(pvec):
    """proper rotation R with R pvec = (|p|,0,0)"""
    nrm = np.linalg.norm(pvec)
    if nrm == 0:
        return np.eye(3)
    a = pvec / nrm
    # Householder-based: build orthonormal basis with first vector a
    M = np.eye(3)
    M[:, 0] = a
    Q, _ = np.linalg.qr(M)
    if Q[:, 0] @ a < 0:
        Q = -Q
    if np.linalg.det(Q) < 0:
        Q[:, 2] = -Q[:, 2]
    return Q.T


def boost_x(v):
    g = 1 / math.sqrt(1 - v * v)
    L = np.eye(4)
    L[0, 0] = g; L[1, 1] = g; L[0, 1] = -g * v; L[1, 0] = -g * v
    return L


c6 = dict(n=0, bad=0, group_bad=0, rot_bad=0, light=0, ctrl=0, ctrl_bad=0, d2=0, d2_bad=0)
max_gamma = 0.0
for i in range(4000):
    m = rng.uniform(0.2, 3.0)
    pv = rng.normal(size=3) * rng.uniform(0, 5)
    P = np.linalg.norm(pv)
    lightlike = (i % 4 == 0)
    if lightlike:
        E = P                      # exactly lightlike in floating point
        if E == 0:
            continue
        c6["light"] += 1
    else:
        mass = rng.uniform(0, m) * 0.999
        E = math.sqrt(P * P + mass * mass)
        if not (E > 0 and E * E - P * P < m * m and E > P):
            continue
    c6["n"] += 1
    Em, Pm, mm = mp.mpf(E), mp.mpf(P), mp.mpf(m)
    if E > P:
        v = Pm / Em
    else:
        r = min(mm / Em, mp.mpf(1)) / 2
        v = (1 - r * r) / (1 + r * r)
    Rm = rotation_to_x(pv)
    if np.abs(Rm.T @ Rm - np.eye(3)).max() > 1e-12 or np.linalg.det(Rm) <= 0 or np.abs(Rm @ pv - np.array([P, 0, 0])).max() > 1e-12 * max(P, 1e-300):
        c6["rot_bad"] += 1
    g = 1 / mp.sqrt(1 - v * v)
    max_gamma = max(max_gamma, float(g))
    # boost matrix entries (2x2 block): [[g, -g v], [-g v, g]]; Lorentz condition: g^2 - g^2 v^2 = 1, g >= 1, |v| < 1
    if abs(g * g - g * g * v * v - 1) > mp.mpf(10) ** (-30) * g * g or g < 1 or not (-1 < v < 1):
        c6["group_bad"] += 1
    q0 = g * (Em - v * Pm)
    q1 = g * (Pm - v * Em)
    if not (0 < q0 < mm) or abs((q0 * q0 - q1 * q1) - (Em * Em - Pm * Pm)) > mp.mpf(10) ** (-30) * g * g * (Em * Em + 1):
        c6["bad"] += 1
log("largest gamma used:", max_gamma)
for i in range(1000):
    m = rng.uniform(0.2, 3.0)
    P = rng.uniform(0, 5)
    mass = m * (1 + rng.uniform(0, 2))
    E = math.sqrt(P * P + mass * mass)
    c6["ctrl"] += 1
    vs = np.linspace(-0.9995, 0.9995, 2001)
    q0 = (E - vs * P) / np.sqrt(1 - vs * vs)
    if q0.min() < m * (1 - 1e-12):
        c6["ctrl_bad"] += 1
for i in range(1000):
    m = rng.uniform(0.2, 3.0)
    p1 = -rng.uniform(0, 5)
    mass = rng.uniform(0, m) * 0.999 if i % 2 else 0.0
    E = math.sqrt(p1 * p1 + mass * mass)
    if E == 0:
        continue
    c6["d2"] += 1
    if E > abs(p1):
        v = p1 / E
    else:
        r = min(m / E, 1.0) * 0.5
        v = -(1 - r * r) / (1 + r * r)
    q0 = (E - v * p1) / math.sqrt(1 - v * v)
    if not (0 < q0 < m and -1 < v < 1):
        c6["d2_bad"] += 1
log("counts", c6)
verdict("P6a", c6["bad"] == 0 and c6["group_bad"] == 0 and c6["rot_bad"] == 0 and c6["light"] > 0, "points %d of which lightlike %d" % (c6["n"], c6["light"]))
verdict("P6b", c6["ctrl_bad"] == 0, "control points %d" % c6["ctrl"])
verdict("P6c", c6["d2_bad"] == 0, "1+1 points %d" % c6["d2"])

log("\nSUMMARY " + json.dumps(SUMMARY, sort_keys=True))
with open(OUT, "x") as fh:
    fh.write("\n".join(LINES) + "\n")
print("written", OUT)
