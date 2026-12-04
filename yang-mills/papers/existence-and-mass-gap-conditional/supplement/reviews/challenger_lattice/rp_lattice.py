#!/usr/bin/env python3
"""
rp_lattice.py -- exact test of Lemma 3.1 (site-reflection positivity of the Wilson
measure on a torus of even time period 2L) by full enumeration on tiny tori.

Run:  python3 rp_lattice.py <outfile> [quick|full]
(seed fixed = 20261204; the result file is never overwritten.)

Object computed.  For a finite gauge group G, torus dims (T=2L, S1, ...), coupling beta:
enumerate ALL configurations U, weight w(U) = prod_p exp(beta Re chi(U_p)).
For the algebra A_+ = functions of the edges in the closed slab 0<=t<=L, the form
(F,G) -> Z mu(conj(theta F) G) has, in the basis of delta functions of slab
configurations s, the matrix
    K[s', s] = sum_U w(U) [slab(theta^* U) = s'] [slab(U) = s].
Lemma 3.1 for ALL F in A_+  <=>  K is positive semidefinite.  K is computed by brute
force from the definition of theta^* (no use of the proof's factorisation).
theta^*: spatial edge (x,mu) <- U_(theta x, mu); time-like edge (x,0) <- inverse of
U_(theta x - e0, 0)  ("orientation carried along").

PREDICATES (fixed before the first run)
 S0  theta^* preserves the weight: max_U |w(theta^*U) - w(U)| <= 1e-12 * max w.
 R1  K symmetric (max|K-K^T| <= 1e-12 max|K|) and PSD: min eig >= -1e-10 * max eig,
     for every case in the list CASES, beta in {0.3, 1.0, 2.5}.
 R1r 200 random complex F in A_+ (seed fixed): Re F^H K F >= -1e-10*scale.
 R2  (proof's formula  Z mu = int prod_{P0} w |I(U0)|^2 )  each U0-block of K has
     rank <= 1: second-largest eigenvalue <= 1e-10 * largest overall.
 NC1 negative control, MUST VIOLATE positivity: algebra enlarged by one time-like edge
     just outside the slab (t=L -> L+1).  Predicate: min eig < -1e-6 * max eig.
 NC2 negative control, MUST FAIL: theta^* WITHOUT inversion on time-like edges, group
     Z3 / S3.  Predicate: S0 fails OR symmetrised K has min eig < -1e-6 * max eig.
 NC3 negative control, MUST VIOLATE: Wilson weight times exp(-kappa Re chi(U_p) Re chi(U_{theta p}))
     for one time-like plaquette p adjacent to t=0 (theta-invariant measure with an
     antiferromagnetic coupling across the plane), kappa=1.  Predicate: min eig < -1e-6*max.
 X1  exploration (paper states beta>=0 only): site reflection PSD also for beta=-1.0.
     Predicate: min eig >= -1e-10 * max eig.   (If it holds, beta>=0 is not needed in 3.1.)
 X2  exploration of the sentence "Reflections in hyperplanes midway between lattice sites
     are also positive for this action": link reflection t -> 1-t, algebra = functions of
     edges in 1<=t<=L (spatial t=1..L, time-like t=1..L-1).  Predicate X2a: PSD for
     beta in {0.3,1.0,2.5}.  X2b: recorded only -- is it PSD for beta=-1.0?
Tolerances: all quantities are sums of <= 4.4e7 positive doubles of comparable size;
relative rounding is <= ~1e-13, so 1e-10 separates rounding from violation; negative
controls are required to exceed 1e-6, four orders above the tolerance.
"""
import sys, os, itertools, json, time
import numpy as np

SEED = 20261204

# ---------------- groups ----------------
def group_Zn(n):
    mul = (np.arange(n)[:, None] + np.arange(n)[None, :]) % n
    inv = (-np.arange(n)) % n
    rechi = np.cos(2 * np.pi * np.arange(n) / n)       # faithful 1-dim character, real part
    return dict(name=f"Z{n}", q=n, mul=mul.astype(np.uint8), inv=inv.astype(np.uint8), rechi=rechi)

def group_S3():
    perms = list(itertools.permutations(range(3)))
    idx = {p: i for i, p in enumerate(perms)}
    q = 6
    mul = np.zeros((q, q), dtype=np.uint8)
    inv = np.zeros(q, dtype=np.uint8)
    for i, a in enumerate(perms):
        for j, b in enumerate(perms):
            c = tuple(a[b[k]] for k in range(3))
            mul[i, j] = idx[c]
        ia = [0, 0, 0]
        for k in range(3):
            ia[a[k]] = k
        inv[i] = idx[tuple(ia)]
    # character of the 2-dim faithful irrep = (#fixed points) - 1
    rechi = np.array([sum(1 for k in range(3) if p[k] == k) - 1.0 for p in perms])
    return dict(name="S3", q=q, mul=mul, inv=inv, rechi=rechi)

# ---------------- lattice ----------------
class Torus:
    def __init__(self, dims):
        self.dims = tuple(dims)
        self.d = len(dims)
        self.nsites = int(np.prod(dims))
        self.sites = list(itertools.product(*[range(n) for n in dims]))
        self.sidx = {s: i for i, s in enumerate(self.sites)}
        self.nedges = self.nsites * self.d
    def shift(self, s, mu, k=1):
        s = list(s); s[mu] = (s[mu] + k) % self.dims[mu]; return tuple(s)
    def e(self, s, mu):
        return self.sidx[s] * self.d + mu
    def plaquettes(self):
        out = []
        for s in self.sites:
            for mu in range(self.d):
                for nu in range(mu + 1, self.d):
                    out.append((s, mu, nu))
        return out

def theta_site(tor, s, c):
    s = list(s); s[0] = (c - s[0]) % tor.dims[0]; return tuple(s)

def theta_sources(tor, c, invert=True):
    """for each edge e: (source edge, inverted?) such that (theta^*U)_e = U_src^(+-1)."""
    src = np.zeros(tor.nedges, dtype=np.int64)
    invf = np.zeros(tor.nedges, dtype=bool)
    for s in tor.sites:
        ts = theta_site(tor, s, c)
        for mu in range(tor.d):
            if mu == 0:
                src[tor.e(s, 0)] = tor.e(tor.shift(ts, 0, -1), 0)
                invf[tor.e(s, 0)] = invert
            else:
                src[tor.e(s, mu)] = tor.e(ts, mu)
    return src, invf

def weights(tor, grp, beta, cfg, extra=None):
    mul, inv, rechi = grp["mul"], grp["inv"], grp["rechi"]
    logw = np.zeros(cfg.shape[0])
    for (s, mu, nu) in tor.plaquettes():
        a = cfg[:, tor.e(s, mu)]
        b = cfg[:, tor.e(tor.shift(s, mu), nu)]
        c_ = inv[cfg[:, tor.e(tor.shift(s, nu), mu)]]
        d_ = inv[cfg[:, tor.e(s, nu)]]
        g = mul[mul[a, b], mul[c_, d_]]
        logw += beta * rechi[g]
    if extra is not None:
        logw += extra(cfg)
    return np.exp(logw)

def plaq_rechi(tor, grp, cfg, s, mu, nu):
    mul, inv, rechi = grp["mul"], grp["inv"], grp["rechi"]
    a = cfg[:, tor.e(s, mu)]
    b = cfg[:, tor.e(tor.shift(s, mu), nu)]
    c_ = inv[cfg[:, tor.e(tor.shift(s, nu), mu)]]
    d_ = inv[cfg[:, tor.e(s, nu)]]
    return rechi[mul[mul[a, b], mul[c_, d_]]]

def run_case(grp, dims, beta, mode="site", ext=False, invert=True, kappa=0.0, rng=None, label=""):
    tor = Torus(dims)
    T = dims[0]; assert T % 2 == 0
    L = T // 2
    q = grp["q"]
    c = 0 if mode == "site" else 1
    src, invf = theta_sources(tor, c, invert=invert)
    # edge classification
    U0, Ugt = [], []
    for s in tor.sites:
        t = s[0]
        for mu in range(tor.d):
            e = tor.e(s, mu)
            if mode == "site":
                if mu != 0 and t in (0, L):
                    U0.append(e)
                elif mu != 0 and 0 < t < L:
                    Ugt.append(e)
                elif mu == 0 and 0 <= t <= L - 1:
                    Ugt.append(e)
            else:  # link reflection t -> 1-t ; positive half 1<=t<=L
                if mu != 0 and 1 <= t <= L:
                    Ugt.append(e)
                elif mu == 0 and 1 <= t <= L - 1:
                    Ugt.append(e)
    if ext:
        # one time-like edge just outside the slab: from t=L to t=L+1 at spatial origin
        s = tuple([L] + [0] * (tor.d - 1))
        Ugt.append(tor.e(s, 0))
    D0 = q ** len(U0); Dg = q ** len(Ugt)
    E = tor.nedges
    N = q ** E
    extra = None
    if kappa != 0.0:
        s0 = tuple([0] * tor.d)            # time-like plaquette at origin in the (0,1) plane, t=0..1
        sm = tor.shift(s0, 0, -1)          # its reflection: plaquette based at t=-1
        def extra(cfg, s0=s0, sm=sm):
            return -kappa * plaq_rechi(tor, grp, cfg, s0, 0, 1) * plaq_rechi(tor, grp, cfg, sm, 0, 1)
    K = np.zeros(D0 * Dg * Dg)
    s0max = 0.0; wmax = 0.0
    chunk = 1 << 20
    pw0 = q ** np.arange(len(U0), dtype=np.int64)
    pwg = q ** np.arange(len(Ugt), dtype=np.int64)
    inv = grp["inv"]
    for start in range(0, N, chunk):
        idx = np.arange(start, min(N, start + chunk), dtype=np.int64)
        cfg = np.empty((idx.size, E), dtype=np.uint8)
        r = idx.copy()
        for e in range(E):
            cfg[:, e] = r % q
            r //= q
        w = weights(tor, grp, beta, cfg, extra)
        th = cfg[:, src]
        if invf.any():
            th[:, invf] = inv[th[:, invf]]
        wth = weights(tor, grp, beta, th, extra)
        s0max = max(s0max, float(np.max(np.abs(wth - w)))); wmax = max(wmax, float(w.max()))
        i0 = cfg[:, U0].astype(np.int64) @ pw0 if U0 else np.zeros(idx.size, dtype=np.int64)
        i0t = th[:, U0].astype(np.int64) @ pw0 if U0 else np.zeros(idx.size, dtype=np.int64)
        assert np.array_equal(i0, i0t) or not invert, "theta^* must fix U0"
        ig = cfg[:, Ugt].astype(np.int64) @ pwg
        igt = th[:, Ugt].astype(np.int64) @ pwg
        flat = (i0 * Dg + igt) * Dg + ig
        K += np.bincount(flat, weights=w, minlength=D0 * Dg * Dg)
    K = K.reshape(D0, Dg, Dg)
    asym = float(np.max(np.abs(K - np.transpose(K, (0, 2, 1)))))
    Ks = 0.5 * (K + np.transpose(K, (0, 2, 1)))
    ev = np.linalg.eigvalsh(Ks)           # ascending per block
    mn = float(ev[:, 0].min()); mx = float(ev[:, -1].max())
    second = float(ev[:, -2].max()) if Dg > 1 else 0.0
    res = dict(label=label, group=grp["name"], dims=list(dims), beta=beta, mode=mode, ext=ext,
               invert=invert, kappa=kappa, nconfig=int(N), n_U0=len(U0), n_Ugt=len(Ugt),
               S0_maxdiff_rel=s0max / wmax, K_asym_rel=asym / float(np.max(np.abs(K))),
               min_eig=mn, max_eig=mx, min_over_max=mn / mx, second_over_max=second / mx)
    if rng is not None:
        worst = np.inf; worst_im = 0.0
        for _ in range(200):
            b = rng.integers(0, D0)
            F = rng.standard_normal(Dg) + 1j * rng.standard_normal(Dg)
            val = np.conj(F) @ (K[b] @ F)
            sc = float(np.abs(F) @ (np.abs(K[b]) @ np.abs(F))) + 1e-300
            worst = min(worst, val.real / sc); worst_im = max(worst_im, abs(val.imag) / sc)
        res["rand_min_ratio"] = float(worst); res["rand_max_im_ratio"] = float(worst_im)
    return res

def main():
    out = sys.argv[1]
    level = sys.argv[2] if len(sys.argv) > 2 else "quick"
    if os.path.exists(out):
        print("refusing to overwrite", out); sys.exit(2)
    rng = np.random.default_rng(SEED)
    Z2, Z3, Z5, S3 = group_Zn(2), group_Zn(3), group_Zn(5), group_S3()
    CASES = [(Z2, (2, 2)), (Z2, (4, 2)), (Z3, (2, 2)), (Z5, (2, 2)), (S3, (2, 2)), (S3, (4, 1)),
             (Z3, (4, 1)), (Z2, (4, 3))]
    if level == "full":
        CASES += [(Z2, (2, 2, 2)), (Z3, (4, 2))]
    results = []; verdict = {}
    def rec(r, pred, ok):
        r["predicate"] = pred; r["holds"] = bool(ok); results.append(r)
        verdict.setdefault(pred, []).append(bool(ok))
        print(json.dumps(r)); sys.stdout.flush()
    t0 = time.time()
    for grp, dims in CASES:
        for beta in (0.3, 1.0, 2.5):
            r = run_case(grp, dims, beta, rng=rng, label="site RP")
            rec(dict(r), "S0", r["S0_maxdiff_rel"] <= 1e-12)
            rec(dict(r), "R1", r["K_asym_rel"] <= 1e-12 and r["min_over_max"] >= -1e-10)
            rec(dict(r), "R1r", r["rand_min_ratio"] >= -1e-10)
            rec(dict(r), "R2", r["second_over_max"] <= 1e-10)
    # negative controls
    for grp, dims in [(Z2, (4, 2)), (Z3, (2, 2)), (S3, (2, 2)), (Z2, (2, 2)), (Z3, (4, 1))]:
        for beta in (0.3, 1.0, 2.5):
            r = run_case(grp, dims, beta, ext=True, label="NC1 edge outside slab")
            rec(r, "NC1", r["min_over_max"] < -1e-6)
    for grp, dims in [(Z3, (2, 2)), (S3, (2, 2)), (Z3, (4, 1)), (S3, (4, 1))]:
        for beta in (0.3, 1.0, 2.5):
            r = run_case(grp, dims, beta, invert=False, label="NC2 no inversion")
            rec(r, "NC2", (r["S0_maxdiff_rel"] > 1e-12) or (r["min_over_max"] < -1e-6))
    for grp, dims in [(Z2, (4, 2)), (Z3, (2, 2)), (S3, (2, 2))]:
        for beta in (0.3, 1.0, 2.5):
            r = run_case(grp, dims, beta, kappa=1.0, label="NC3 antiferro cross-plane coupling")
            rec(r, "NC3", r["S0_maxdiff_rel"] <= 1e-12 and r["min_over_max"] < -1e-6)
    # explorations
    for grp, dims in [(Z2, (4, 2)), (Z3, (2, 2)), (S3, (2, 2)), (S3, (4, 1)), (Z5, (2, 2))]:
        r = run_case(grp, dims, -1.0, label="X1 beta<0 site")
        rec(r, "X1", r["min_over_max"] >= -1e-10)
    for grp, dims in [(Z2, (4, 2)), (Z3, (2, 2)), (S3, (2, 2)), (S3, (4, 1)), (Z2, (2, 2)), (Z3, (4, 1))]:
        for beta in (0.3, 1.0, 2.5):
            r = run_case(grp, dims, beta, mode="link", label="X2a link reflection beta>=0")
            rec(r, "X2a", r["S0_maxdiff_rel"] <= 1e-12 and r["min_over_max"] >= -1e-10)
        r = run_case(grp, dims, -1.0, mode="link", label="X2b link reflection beta<0 (recorded)")
        rec(r, "X2b_recorded_PSD", r["min_over_max"] >= -1e-10)
    summary = {k: dict(n=len(v), holds=int(sum(v)), fails=int(len(v) - sum(v))) for k, v in verdict.items()}
    print("SUMMARY", json.dumps(summary), "seconds", round(time.time() - t0, 1))
    with open(out, "x") as fh:
        json.dump(dict(seed=SEED, argv=sys.argv, summary=summary, results=results), fh, indent=1, sort_keys=True)

if __name__ == "__main__":
    main()
