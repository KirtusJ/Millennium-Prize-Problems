#!/usr/bin/env python3
"""
gauss_limit.py -- test of Section 6 (Lemma 6.2, Prop. 6.3, Thm 6.4(ii),(iii), Thm 6.6,
Cor. 6.7) and of the remark on degenerate vacua, on exactly computable lattice models
in ONE dimension (time only): stationary, reflection-symmetric, site-reflection-positive
Gaussian sequences on a Z, and two-phase mixtures of them.  Section 6 uses only
reflection positivity and lattice symmetry (Remark 6.5(3)), so these are admissible
instances of the abstract setting (the gauge group plays no role in the proofs).

Run:  python3 gauss_limit.py <outfile>
Seed fixed = 20261204.  The result file is never overwritten.

MODELS (a_n = 2^-n, n = 4..9; M = 1)
 SC  "scaling": phi = phi_a + phi_b independent free lattice fields with lattice masses
     M a_n and 2.5 M a_n, weights 1 and 0.7; field O = a_n^{1/2} phi.
     Cov(O_j,O_k) = sum_j w_j a e^{-g_j|j-k|}/(2 sinh g_j), cosh g_j = 1+(M_j a)^2/2.
     Transfer operator = second quantisation of diag(e^{-g_a}, e^{-g_b}); so
     gamma_n = g_a = arccosh(1+(M a_n)^2/2) = 2 asinh(M a_n/2)  (< M a_n).
     Continuum limit: S(x,y) = sum_j w_j e^{-M_j|x-y|}/(2 M_j), Delta = M.
 FX  "fixed lattice mass": lattice mass 1 for all n, O1 = phi, O2 = phi^2 (bounded
     renormalisation Z_n = 1).  gamma_n = arccosh(1.5) for all n, so gamma_n/a_n -> oo.
 MIX "two-phase mixture": mu = (mu_+ + mu_-)/2, mu_+- = law of O +- h, h = 0.6, with O
     from SC (MIXSC) or from FX-O1 (MIXFX).  Translation invariant, reflection positive
     (convex combination), vacuum degenerate.

CLUSTERS f = (f_0, f_1, f_2) in V_+ (constant, one-point, two-point), built from bump
functions exp(-1/(1-u^2)); two-point components are products of bumps with disjoint
supports (so supported away from coincidences), not symmetrised, complex coefficients.
Three fixed clusters and three with seeded random complex coefficients.

Lattice quantities are computed exactly (Wick) from the lattice function F_n of Sec. 6.2:
  D_n(k) = B_mu_n(F_n, tau^k F_n) - |mu_n(F_n)|^2 .
Continuum reference: same formulas with the continuum kernel on the grid a = 2^-10
(the integrands are smooth and compactly supported, so the trapezoid rule is
super-algebraically accurate; the lattice kernel differs from the continuum one by O(a^2)).

PREDICATES (fixed before the first run)
 G0  control: rho=1/4, a=1/64, positions 0 and 1/2: covariance = 2^-64;
     rho = exp(-3a): 0.223130.
 G1  lattice inequality (5.4), model SC, every n, every cluster, 40 values of k in
     [0, 3/a]: |Im D_n(k)| <= 1e-9*scale and D_n(k) <= e^{-gamma_n k} D_n(0) (1+1e-9) + 1e-12*scale,
     scale = B(F,F).
 G2  convergence (Lemma 6.2(a),(c)) and (6.1): for t in {0.25,0.5,1,2,3} and k_n = floor(t/a_n),
     D_n(k_n) -> D(t) (continuum reference); predicate: relative error at n=9 <= 5e-3 for every
     cluster (basis: kernel error O(a^2) plus k_n a_n - t = O(a); a = 2e-3; the errors at
     n = 6..9 are recorded so the rate is measured, not assumed); and
     D(t) <= e^{-M t} D(0) (1+1e-9) for the continuum values.
 G3  Theorem 6.6 on SC: gamma_n/a_n <= M (1+1e-12) for every n and -> M (|gamma_9/a_9 - M| <= 1e-5);
     every effective mass (1/t) log D(s)/D(s+t) over the t-grid of G2 (including s = 0) is
     >= M (1 - 1e-9) for every cluster with D(0) > 0.
 G4  triviality on FX (gamma_n/a_n -> oo): for the words (2), (1,1), (2,2), (1,1,2), (2,2,2)
     and product test functions with disjoint supports, |S^(n)(v;f) - prod_j c_{v_j} * int f|
     with c_1 = 0, c_2 = Cov(0), is <= 1e-6 * |c_2|^(#2) * int|f| at n = 9, and non-increasing
     in n from n = 6 on.  And D_n(floor(0.25/a_n)) <= 1e-9 * D_n(0)... is NOT asserted at
     small n; asserted at n = 9 for the clusters with only one- and two-point parts of O1.
 G5a degenerate vacuum, gamma = 0: in MIXSC, for the bounded witness F = sin(c O_0), c = 1,
     D(k) >= 0.99 * e^{-c^2 Cov(0)} sin^2(c h) > 0 for k = 10^2, 10^3, 10^4, 10^5 lattice steps
     at every n (if gamma were > 0, D(k) <= e^{-gamma k} D(0) -> 0).
 G5b in MIXSC the bound (6.1) with g = M FAILS for the one-point cluster 1:
     D_9(floor(3/a_9)) > 1.1 * e^{-3M} D_9(0).  (Expected; consistent with Prop. 6.3 since g = 0.)
 G5c in MIXFX (limit has H = 0 on a two-dimensional space): L5 holds, D_9(k) > 0, and D is
     constant in t: |D_9(floor(t/a)) / D_9(floor(0.5/a)) - 1| <= 1e-9 for t in {1,2,3}.
     If G5c holds, then "L5 implies finite mass" is false without uniqueness of the vacuum:
     Delta = inf(spec H \\ {0}) = +oo while B(f,f) > |B(1,f)|^2.
"""
import sys, os, json, math
import numpy as np

SEED = 20261204
M = 1.0
MASSES = [(1.0, 1.0), (2.5, 0.7)]      # (mass, weight)
H_SHIFT = 0.6
TGRID = [0.25, 0.5, 1.0, 2.0, 3.0]

def bump(x, c, w):
    u = (np.asarray(x, dtype=float) - c) / w
    out = np.zeros_like(u)
    m = np.abs(u) < 1
    out[m] = np.exp(-1.0 / (1.0 - u[m] ** 2))
    return out

class Cluster:
    def __init__(self, name, c0, ones, twos):
        # ones: list of (coef, c, w); twos: list of (coef, c1, w1, c2, w2), |c1-c2| > w1+w2
        self.name, self.c0, self.ones, self.twos = name, complex(c0), ones, twos
        for (_, c1, w1, c2, w2) in twos:
            assert abs(c1 - c2) > w1 + w2 and c1 - w1 > 0 and c2 - w2 > 0
        for (_, c, w) in ones:
            assert c - w > 0
    def discretise(self, x, a):
        u = np.zeros(x.size, dtype=complex)
        for (co, c, w) in self.ones:
            u += co * bump(x, c, w)
        A = np.zeros((x.size, x.size), dtype=complex)
        for (co, c1, w1, c2, w2) in self.twos:
            A += co * np.outer(bump(x, c1, w1), bump(x, c2, w2))
        A = 0.5 * (A + A.T)
        return a * u, a * a * A

def make_clusters(rng):
    cl = [Cluster("f1 one-point", 0.0, [(1.0, 0.8, 0.4)], []),
          Cluster("f2 two-point", 0.0, [], [(1.0, 0.6, 0.25, 1.4, 0.3)]),
          Cluster("f3 mixed", 0.7 - 0.2j, [(1 + 0.5j, 1.0, 0.5)],
                  [(0.3 - 1.1j, 0.5, 0.2, 1.2, 0.3), (0.4, 2.0, 0.3, 0.9, 0.2)])]
    for i in range(3):
        z = rng.standard_normal(8) + 1j * rng.standard_normal(8)
        cl.append(Cluster(f"f{4+i} random", z[0],
                          [(z[1], 0.7, 0.3), (z[2], 1.6, 0.5)],
                          [(z[3], 0.4, 0.15, 0.9, 0.3), (z[4], 1.5, 0.3, 2.1, 0.25), (z[5], 0.5, 0.2, 2.0, 0.4)]))
    return cl

# ---- kernels: covariance of O at lattice distance k (k integer array) ----
def kern_SC(a):
    gs = [(math.acosh(1 + (m * a) ** 2 / 2), w) for m, w in MASSES]
    f = lambda k: sum(w * a * np.exp(-g * np.abs(k)) / (2 * math.sinh(g)) for g, w in gs)
    return f, gs[0][0]
def kern_cont(a):
    f = lambda k: sum(w * np.exp(-m * a * np.abs(k)) / (2 * m) for m, w in MASSES)
    return f, M * a
def kern_FX(a):
    g = math.acosh(1.5)
    f = lambda k: np.exp(-g * np.abs(k)) / (2 * math.sinh(g))
    return f, g

def D_value(cl, a, kern, k, shift=0.0):
    """returns (D, B(F,F)-scale, mu(F)) for lattice spacing a, kernel function, time shift k steps,
    two-phase mixture with shift +-shift (shift=0: single Gaussian)."""
    imin, imax = 1, int(round(2.7 / a))
    idx = np.arange(imin, imax + 1)
    x = a * idx
    u, A = cl.discretise(x, a)
    C11 = kern(idx[:, None] - idx[None, :])
    C12 = kern(idx[:, None] + idx[None, :] + k)        # cov(O_{-i}, O_{j+k})
    trA = np.sum(A * C11)                               # tr(A C11), A and C11 symmetric
    quad = 2.0 * np.sum(np.conj(A) * (C12 @ A @ C12.T))
    one = np.ones(x.size)
    tot = 0.0; mean = 0.0
    signs = [1.0, -1.0] if shift != 0.0 else [1.0]
    for s in signs:
        cs = cl.c0 + shift ** 2 * (one @ A @ one) + s * shift * (u @ one)
        us = u + 2 * s * shift * (A @ one)
        tot += (abs(cs + trA) ** 2 + np.conj(us) @ C12 @ us + quad) / len(signs)
        mean += (cs + trA) / len(signs)
    return complex(tot - abs(mean) ** 2), complex(tot), complex(mean)

def main():
    out = sys.argv[1]
    if os.path.exists(out):
        print("refusing to overwrite", out); sys.exit(2)
    rng = np.random.default_rng(SEED)
    clusters = make_clusters(rng)
    R = dict(seed=SEED, argv=sys.argv, predicates={}, data={})
    def setp(name, ok, info):
        R["predicates"][name] = dict(holds=bool(ok), **info); print(name, "HOLDS" if ok else "FAILS", json.dumps(info)[:600]); sys.stdout.flush()

    # G0 control
    v1 = 0.25 ** 32; v2 = math.exp(-3 * (1 / 64) * 32)
    setp("G0", v1 == 2.0 ** -64 and f"{v2:.6f}" == "0.223130", dict(v1=v1, log2=math.log2(v1), v2=v2))

    NS = list(range(4, 10))
    # ---------- G1 ----------
    worst = -np.inf; worst_im = 0.0; nchecks = 0; fails = []
    g1data = {}
    for n in NS:
        a = 2.0 ** -n
        kern, gam = kern_SC(a)
        kmax = int(3 / a)
        ks = sorted(set([0, 1, 2, 3] + list(np.linspace(0, kmax, 37).astype(int))))
        for cl in clusters:
            D0, sc, _ = D_value(cl, a, kern, 0)
            for k in ks:
                Dk, _, _ = D_value(cl, a, kern, k)
                nchecks += 1
                exc = (Dk.real - math.exp(-gam * k) * D0.real * (1 + 1e-9)) / abs(sc)
                worst = max(worst, exc); worst_im = max(worst_im, abs(Dk.imag) / abs(sc))
                if exc > 1e-12 or abs(Dk.imag) > 1e-9 * abs(sc):
                    fails.append((n, cl.name, int(k), Dk.real, D0.real, gam))
    setp("G1", len(fails) == 0, dict(nchecks=nchecks, worst_excess_over_scale=worst, worst_im_over_scale=worst_im, fails=fails[:10]))

    # ---------- continuum reference ----------
    af = 2.0 ** -10
    kc, _ = kern_cont(af)
    ref = {}
    for cl in clusters:
        ref[cl.name] = dict(D0=D_value(cl, af, kc, 0)[0].real)
        for t in TGRID:
            ref[cl.name][str(t)] = D_value(cl, af, kc, int(round(t / af)))[0].real
    R["data"]["continuum_D"] = ref

    # ---------- G2 ----------
    err = {}; ok2 = True; ok2b = True
    for cl in clusters:
        err[cl.name] = {}
        for n in (6, 7, 8, 9):
            a = 2.0 ** -n
            kern, gam = kern_SC(a)
            e = 0.0
            for t in TGRID:
                Dk = D_value(cl, a, kern, int(math.floor(t / a)))[0].real
                e = max(e, abs(Dk - ref[cl.name][str(t)]) / abs(ref[cl.name][str(t)]))
            D0 = D_value(cl, a, kern, 0)[0].real
            e0 = abs(D0 - ref[cl.name]["D0"]) / abs(ref[cl.name]["D0"])
            err[cl.name][n] = (e, e0)
        ok2 &= err[cl.name][9][0] <= 5e-3 and err[cl.name][9][1] <= 5e-3
        for t in TGRID:
            ok2b &= ref[cl.name][str(t)] <= math.exp(-M * t) * ref[cl.name]["D0"] * (1 + 1e-9)
    setp("G2_convergence", ok2, dict(rel_err_by_n=err))
    setp("G2_limit_inequality_6.1", ok2b, dict(ratios={c: {str(t): ref[c][str(t)] / (math.exp(-M * t) * ref[c]["D0"]) for t in TGRID} for c in ref}))

    # ---------- G3 ----------
    gams = {n: kern_SC(2.0 ** -n)[1] / 2.0 ** -n for n in NS}
    effs = {}; okeff = True
    for cl in clusters:
        vals = [(0.0, ref[cl.name]["D0"])] + [(t, ref[cl.name][str(t)]) for t in TGRID]
        if vals[0][1] <= 0: continue
        lst = []
        for i in range(len(vals)):
            for j in range(i + 1, len(vals)):
                m_eff = math.log(vals[i][1] / vals[j][1]) / (vals[j][0] - vals[i][0])
                lst.append((vals[i][0], vals[j][0] - vals[i][0], m_eff))
                okeff &= m_eff >= M * (1 - 1e-9)
        effs[cl.name] = dict(min=min(x[2] for x in lst), at_s2_t1=[x[2] for x in lst if x[0] == 2.0][0])
    okg = all(g <= M * (1 + 1e-12) for g in gams.values()) and abs(gams[9] - M) <= 1e-5
    setp("G3", okg and okeff, dict(gamma_over_a=gams, eff_mass=effs))

    # ---------- G4 ----------
    def smear(n, word):
        a = 2.0 ** -n
        kern, gam = kern_FX(a)
        idx = np.arange(1, int(round(2.7 / a)) + 1); x = a * idx
        b1, b2, b3 = bump(x, 0.5, 0.2), bump(x, 1.2, 0.3), bump(x, 2.0, 0.35)
        C0 = float(kern(np.array(0)))
        C = kern(idx[:, None] - idx[None, :])
        if word == (2,):
            return a * np.sum(b1) * C0, C0 * a * np.sum(b1), a * np.sum(b1) * C0
        if word == (1, 1):
            return a * a * (b1 @ C @ b2), 0.0, a * a * np.sum(b1) * np.sum(b2)
        if word == (2, 2):
            return a * a * (b1 @ (C0 ** 2 + 2 * C ** 2) @ b2), C0 ** 2 * a * a * np.sum(b1) * np.sum(b2), C0 ** 2 * a * a * np.sum(b1) * np.sum(b2)
        s1, s2, s3 = np.sum(b1), np.sum(b2), np.sum(b3)
        if word == (1, 1, 2):
            # sum f(x,y,z) [C(x-y) C0 + 2 C(x-z) C(y-z)]
            val = (b1 @ C @ b2) * C0 * s3 + 2 * np.sum((C.T @ b1) * (C.T @ b2) * b3)
            return a ** 3 * val, 0.0, C0 * a ** 3 * s1 * s2 * s3
        if word == (2, 2, 2):
            val = C0 ** 3 * s1 * s2 * s3 + 2 * C0 * ((b1 @ C ** 2 @ b2) * s3 + (b1 @ C ** 2 @ b3) * s2 + (b2 @ C ** 2 @ b3) * s1) \
                  + 8 * np.einsum("i,j,k,ij,jk,ik->", b1, b2, b3, C, C, C, optimize=True)
            return a ** 3 * val, C0 ** 3 * a ** 3 * s1 * s2 * s3, C0 ** 3 * a ** 3 * s1 * s2 * s3
    g4 = {}; ok4 = True
    for word in [(2,), (1, 1), (2, 2), (1, 1, 2), (2, 2, 2)]:
        prev = None; rec = {}
        for n in (6, 7, 8, 9):
            val, target, scale = smear(n, word)
            d = abs(val - target) / abs(scale)
            rec[n] = d
            if prev is not None and d > prev * (1 + 1e-9) + 1e-15: ok4 = False
            prev = d
        ok4 &= rec[9] <= 1e-6
        g4["".join(map(str, word))] = rec
    # D_n -> 0 for O1 clusters under FX
    d4 = {}
    for cl in clusters:
        a = 2.0 ** -9
        kern, gam = kern_FX(a)
        D0 = D_value(cl, a, kern, 0)[0].real
        Dk = D_value(cl, a, kern, int(0.25 / a))[0].real
        d4[cl.name] = (D0, Dk)
        ok4 &= abs(Dk) <= 1e-9 * max(abs(D0), 1e-300) or abs(Dk) < 1e-30
    setp("G4", ok4, dict(rel_dev_from_product_of_constants=g4, D0_and_D_quarter_at_n9=d4,
                         gamma_over_a={n: math.acosh(1.5) / 2.0 ** -n for n in NS}))

    # ---------- G5a ----------
    c = 1.0; ok5a = True; rec5a = {}
    for n in NS:
        a = 2.0 ** -n
        kern, gam = kern_SC(a)
        C0 = float(kern(np.array(0)))
        lim = math.exp(-c * c * C0) * math.sin(c * H_SHIFT) ** 2
        vals = {}
        for k in (0, 10 ** 2, 10 ** 3, 10 ** 4, 10 ** 5):
            Ck = float(kern(np.array(k)))
            # E_s[sin(c X0) sin(c Xk)], X = O + s h : 0.5[ e^{-c^2 (C0-Ck)} - cos(2 c h) e^{-c^2 (C0+Ck)} ]; mean of F is 0 in the mixture
            Dk = 0.5 * (math.exp(-c * c * (C0 - Ck)) - math.cos(2 * c * H_SHIFT) * math.exp(-c * c * (C0 + Ck)))
            vals[k] = Dk
            if k > 0: ok5a &= Dk >= 0.99 * lim and lim > 0
        rec5a[n] = dict(limit=lim, D=vals)
    setp("G5a", ok5a, dict(witness=rec5a))

    # ---------- G5b ----------
    a = 2.0 ** -9
    kern, gam = kern_SC(a)
    cl = clusters[0]
    D0 = D_value(cl, a, kern, 0, shift=H_SHIFT)[0].real
    D3 = D_value(cl, a, kern, int(3 / a), shift=H_SHIFT)[0].real
    setp("G5b_violation_of_6.1_with_g=M_expected", D3 > 1.1 * math.exp(-3 * M) * D0, dict(D0=D0, D3=D3, ratio=D3 / D0, exp_minus_3M=math.exp(-3 * M)))

    # ---------- G5c ----------
    kern, gam = kern_FX(a)
    rec5c = {}; ok5c = True
    for cl in (clusters[0], clusters[2], clusters[3]):
        Dh = D_value(cl, a, kern, int(0.5 / a), shift=H_SHIFT)
        D0 = D_value(cl, a, kern, 0, shift=H_SHIFT)
        r = {}
        for t in (1.0, 2.0, 3.0):
            Dt = D_value(cl, a, kern, int(t / a), shift=H_SHIFT)[0].real
            r[str(t)] = Dt / Dh[0].real - 1
            ok5c &= abs(r[str(t)]) <= 1e-9
        ok5c &= Dh[0].real > 0
        rec5c[cl.name] = dict(D_half=Dh[0].real, D0=D0[0].real, BFF=D0[1].real, absmean2=abs(D0[2]) ** 2, rel_change=r)
    setp("G5c", ok5c, dict(rec=rec5c))

    with open(out, "x") as fh:
        json.dump(R, fh, indent=1, sort_keys=True, default=str)
    print("ALL", {k: v["holds"] for k, v in R["predicates"].items()})

if __name__ == "__main__":
    main()
