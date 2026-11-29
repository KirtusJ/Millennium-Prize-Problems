"""seamratio_v4.py -- (v4: optional 10th argument, a comma-separated list of Gauss node indices, restricts the run to those nodes so that one measurement can be split over parallel processes. Each node then uses seed + 101*index. seamratio_combine.py adds the node contributions. Otherwise as v3.)
 (v3: optional 9th argument sets the seed, so that repeated runs can use independent streams; v2 used seed 1000+7L+n regardless of Q, and G4 found that the two Q1 runs shared seed 1032. Otherwise unchanged.)
 (v2: adds a sensitive control. The v1 control cases have exact log Gamma 3.1e-6 and
2.5e-3, so they test only the absence of bias. v2 control: d=2, (L,n,beta) = (4,2,8) with exact 0.35400 and (2,2,8)
with exact 0.73556. Everything else is unchanged; v1 and its result are kept.)
 Monte Carlo measurement of the partition ratio Gamma = Z(n)^2/Z(2n)
for the SU(2) Wilson action on periodic lattices L^(d-1) x T, by interpolating the two
temporal seams of the 2n-torus into two separate n-tori.

Method. On the 2n-torus the temporal plaquettes leaving slices n-1 and 2n-1 close on
slices n and 0 ("original"). Rewiring them to close on slices 0 and n ("rewired") gives
two disconnected n-tori on the same variables. With S_a = bulk + (1-a) S_orig + a S_rew,
log Gamma = log Z(1) - log Z(0) = -beta * int_0^1 <S_rew - S_orig>_a da.
The integral is done by Gauss-Legendre quadrature on Q nodes; at each node: heatbath +
3 overrelaxation per sweep, THERM sweeps discarded, MEAS sweeps measured, error from
binned (BINS bins) means. Weight exp(-beta * sum_p w_p (1 - Re tr U_p / 2)).

Exact control in d = 2: Z(A) = sum_j ((2/beta) I_{2j+1}(beta))^A e^{-beta A}, A = L*T, so
Gamma = (sum_j r_j^{Ln})^2 / sum_j r_j^{2Ln}, r_j = I_{2j+1}(beta)/I_1(beta).

Predicates (fixed before the first run; the command line selects a case):
 C0 (case 'control'): d=2, (L,n,beta) in {(4,2,8),(2,2,8)}: |log Gamma_hat - exact| <= 4 sigma_stat.
    Quadrature error is not separately allowed for; C0 therefore also tests that it is small.
 M0 (case 'meas'): reported, d=3: Gamma_hat - 1 >= -4 sigma (spectral bound Gamma >= 1).
 M1 (case 'meas'): reported, not pass/fail: whether Gamma_hat + 4 sigma < 2.
Results go to seamratio_<case>_<tag>_result.txt; refuses to overwrite. Seed fixed per case.
Command: python3 seamratio.py control | python3 seamratio.py meas d L n beta Q THERM MEAS
"""
import os, sys, math, time
import numpy as np


def qmul(a, b):
    a0, a1, a2, a3 = a[..., 0], a[..., 1], a[..., 2], a[..., 3]
    b0, b1, b2, b3 = b[..., 0], b[..., 1], b[..., 2], b[..., 3]
    return np.stack([a0*b0 - a1*b1 - a2*b2 - a3*b3,
                     a0*b1 + a1*b0 + a2*b3 - a3*b2,
                     a0*b2 - a1*b3 + a2*b0 + a3*b1,
                     a0*b3 + a1*b2 - a2*b1 + a3*b0], axis=-1)


def qconj(a):
    return a * np.array([1.0, -1.0, -1.0, -1.0])


class Lattice:
    def __init__(self, d, L, n):
        self.d, self.L, self.n = d, L, n
        self.shape = [L] * (d - 1) + [2 * n]
        self.V = int(np.prod(self.shape))
        coords = np.array(np.unravel_index(np.arange(self.V), self.shape)).T
        self.coords = coords
        def site(c):
            c = np.array(c) % np.array(self.shape)
            return int(np.ravel_multi_index(c, self.shape))
        def link(s, mu):
            return s * d + mu
        t = d - 1
        bulk, orig, rew = [], [], []
        for s in range(self.V):
            c = coords[s]
            for mu in range(d):
                for nu in range(mu + 1, d):
                    e_mu = np.eye(d, dtype=int)[mu]; e_nu = np.eye(d, dtype=int)[nu]
                    p = [(link(s, mu), 1), (link(site(c + e_mu), nu), 1),
                         (link(site(c + e_nu), mu), -1), (link(s, nu), -1)]
                    if nu == t and c[t] in (n - 1, 2 * n - 1):
                        orig.append(p)
                        cr = c.copy(); cr[t] = 0 if c[t] == n - 1 else n
                        q = [p[0], p[1], (link(site(cr), mu), -1), p[3]]
                        rew.append(q)
                    else:
                        bulk.append(p)
        self.nlinks = self.V * d
        self.plaqs = bulk + orig + rew
        self.nb, self.no, self.nr = len(bulk), len(orig), len(rew)
        P = np.array([[l for l, _ in p] for p in self.plaqs])
        O = np.array([[o for _, o in p] for p in self.plaqs])
        self.P, self.O = P, O
        # staple table: for each link, entries (plaquette, position)
        entries = [[] for _ in range(self.nlinks)]
        for pi, p in enumerate(self.plaqs):
            for k, (l, o) in enumerate(p):
                entries[l].append((pi, k))
        K = max(len(e) for e in entries)
        self.K = K
        self.ent_p = np.full((self.nlinks, K), -1)
        self.ent_k = np.zeros((self.nlinks, K), dtype=int)
        for l, e in enumerate(entries):
            for j, (pi, k) in enumerate(e):
                self.ent_p[l, j] = pi; self.ent_k[l, j] = k
        # greedy colouring: links sharing a plaquette conflict
        nbrs = [set() for _ in range(self.nlinks)]
        for p in P:
            for a in p:
                nbrs[a].update(p)
        colour = -np.ones(self.nlinks, dtype=int)
        for l in range(self.nlinks):
            used = {colour[m] for m in nbrs[l] if m != l and colour[m] >= 0}
            c = 0
            while c in used:
                c += 1
            colour[l] = c
        self.classes = [np.where(colour == c)[0] for c in range(colour.max() + 1)]

    def weights(self, a):
        return np.concatenate([np.ones(self.nb), (1 - a) * np.ones(self.no), a * np.ones(self.nr)])


def staples(lat, U, links, w):
    W = np.zeros((len(links), 4))
    for j in range(lat.K):
        pi = lat.ent_p[links, j]
        ok = pi >= 0
        if not ok.any():
            continue
        li, pij = links[ok], pi[ok]
        k = lat.ent_k[li, j]
        prod = np.tile(np.array([1.0, 0, 0, 0]), (len(li), 1))
        for step in (1, 2, 3):
            kk = (k + step) % 4
            l2 = lat.P[pij, kk]; o2 = lat.O[pij, kk]
            f = U[l2]
            f = np.where((o2 < 0)[:, None], qconj(f), f)
            prod = qmul(prod, f)
        own = lat.O[pij, k]
        prod = np.where((own < 0)[:, None], qconj(prod), prod)
        W[ok] += w[pij][:, None] * prod
    return W


def heatbath(rng, U, links, W, beta):
    k = np.linalg.norm(W, axis=1)
    Vq = W / np.maximum(k, 1e-300)[:, None]
    a = beta * k
    m = len(links)
    x0 = np.empty(m)
    todo = np.arange(m)
    while len(todo):
        u = rng.random(len(todo)); aa = a[todo]
        y = np.where(aa > 1e-12, 1 + np.log(u + (1 - u) * np.exp(-2 * aa)) / np.maximum(aa, 1e-12), 2 * u - 1)
        acc = rng.random(len(todo)) < np.sqrt(np.clip(1 - y * y, 0, 1))
        x0[todo[acc]] = y[acc]
        todo = todo[~acc]
    g = rng.normal(size=(m, 3)); g /= np.linalg.norm(g, axis=1)[:, None]
    X = np.concatenate([x0[:, None], g * np.sqrt(np.clip(1 - x0 * x0, 0, 1))[:, None]], axis=1)
    # weight exp(beta Re tr(U W)/2) = exp(a Re(U Vq)); set X = U Vq, U = X Vq^-1
    U[links] = qmul(X, qconj(Vq))


def overrelax(U, links, W):
    k = np.linalg.norm(W, axis=1)
    Vq = W / np.maximum(k, 1e-300)[:, None]
    Vi = qconj(Vq)
    U[links] = qmul(qmul(Vi, qconj(U[links])), Vi)


def plaq_s(lat, U, idx):
    prod = np.tile(np.array([1.0, 0, 0, 0]), (len(idx), 1))
    for k in range(4):
        f = U[lat.P[idx, k]]
        f = np.where((lat.O[idx, k] < 0)[:, None], qconj(f), f)
        prod = qmul(prod, f)
    return 1 - prod[:, 0]


def run(d, L, n, beta, Q, therm, meas, bins, seed, log, only=None):
    lat = Lattice(d, L, n)
    rng = np.random.default_rng(seed)
    nodes, wts = np.polynomial.legendre.leggauss(Q)
    alphas = 0.5 * (nodes + 1); wts = 0.5 * wts
    io = np.arange(lat.nb, lat.nb + lat.no); ir = np.arange(lat.nb + lat.no, lat.nb + lat.no + lat.nr)
    log(f"lattice {lat.shape} links={lat.nlinks} plaquettes bulk/orig/rew={lat.nb}/{lat.no}/{lat.nr} colours={len(lat.classes)} K={lat.K}")
    total, var = 0.0, 0.0
    for idx, (a, wq) in enumerate(zip(alphas, wts)):
        if only is not None:
            if idx not in only:
                continue
            rng = np.random.default_rng(seed + 101 * idx)
        w = lat.weights(a)
        U = np.tile(np.array([1.0, 0, 0, 0]), (lat.nlinks, 1))
        series = []
        for sweep in range(therm + meas):
            for cls in lat.classes:
                heatbath(rng, U, cls, staples(lat, U, cls, w), beta)
            for _ in range(3):
                for cls in lat.classes:
                    overrelax(U, cls, staples(lat, U, cls, w))
            if sweep >= therm:
                series.append(plaq_s(lat, U, ir).sum() - plaq_s(lat, U, io).sum())
        series = np.array(series)
        bm = series[: (len(series) // bins) * bins].reshape(bins, -1).mean(axis=1)
        mean = bm.mean(); err = bm.std(ddof=1) / math.sqrt(bins)
        total += -beta * wq * mean; var += (beta * wq * err) ** 2
        log(f"  node={idx} a={a:.6f} w={wq:.6f} <dS>={mean:+.6f} +- {err:.6f}")
    return total, math.sqrt(var)


def exact2d(L, n, beta):
    from scipy.special import ive
    r = np.array([ive(2 * j + 1, beta) / ive(1, beta) for j in [x / 2 for x in range(0, 200)]])
    A = L * n
    return math.log((r ** A).sum() ** 2 / (r ** (2 * A)).sum())


def main():
    case = sys.argv[1]
    here = os.path.dirname(os.path.abspath(__file__))
    only = None
    if case == "control":
        tag = "d2v2"
        jobs = [(2, 4, 2, 8.0, 12, 200, 4000, 20, 21), (2, 2, 2, 8.0, 12, 200, 4000, 20, 22)]
    else:
        d, L, n = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
        beta, Q, th, me = float(sys.argv[5]), int(sys.argv[6]), int(sys.argv[7]), int(sys.argv[8])
        tag = f"d{d}L{L}n{n}b{beta:g}Q{Q}" + (f"s{sys.argv[9]}" if len(sys.argv) > 9 else "")
        seed = int(sys.argv[9]) if len(sys.argv) > 9 else 1000 + 7 * L + n
        jobs = [(d, L, n, beta, Q, th, me, 20, seed)]
        only = [int(x) for x in sys.argv[10].split(',')] if len(sys.argv) > 10 else None
        if only is not None:
            tag += "nodes" + "-".join(str(x) for x in only)
    out = os.path.join(here, f"seamratio_v4_{case}_{tag}_result.txt")
    if os.path.exists(out):
        sys.exit("refusing to overwrite " + out)
    fh = open(out, "x")
    def log(s):
        fh.write(s + "\n"); fh.flush(); print(s, flush=True)
    log("seamratio_v4.py; numpy " + np.__version__ + "; command: python3 seamratio_v4.py " + " ".join(sys.argv[1:]))
    allpass = True
    for (d, L, n, beta, Q, th, me, bins, seed) in jobs:
        t0 = time.time()
        log(f"case d={d} L={L} n={n} beta={beta} Q={Q} therm={th} meas={me} bins={bins} seed={seed}")
        lg, err = run(d, L, n, beta, Q, th, me, bins, seed, log, only if case != 'control' else None)
        log(f"log Gamma = {lg:.5f} +- {err:.5f}; Gamma = {math.exp(lg):.5f}; time {time.time()-t0:.0f}s")
        if case == "control":
            ex = exact2d(L, n, beta)
            ok = abs(lg - ex) <= 4 * err
            allpass &= ok
            log(f"exact log Gamma = {ex:.5f}; |diff|/sigma = {abs(lg-ex)/err:.2f}; C0 {'PASS' if ok else 'FAIL'}")
        else:
            log(f"M0 {'PASS' if math.exp(lg) - 1 >= -4 * err * math.exp(lg) else 'FAIL'}; "
                f"M1 (observed) Gamma+4sigma<2: {math.exp(lg + 4 * err) < 2}")
    if case == "control":
        log(f"C0 overall: {'PASS' if allpass else 'FAIL'}")
    fh.close()


if __name__ == "__main__":
    main()
