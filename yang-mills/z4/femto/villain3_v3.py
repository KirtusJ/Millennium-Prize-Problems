"""VERSION 3 of villain3.py. Version 2 met V0-V7 but stopped in the table V8 (no predicate) on a floating overflow at
gamma = 20 (exp of the monopole term at N0 = 16) before writing its result file; its output is kept as
villain3_v2_log_crashed.txt. The only change: V8 works with logarithms. Predicates V0-V7 are unchanged.

VERSION 2 of villain3.py. Version 1 is kept with its log (villain3_log_crashed.txt): its V5 FAILED (my hand values were
carried to four figures and compared at 2e-4), its V6 FAILED at N = 96 and 128 through a rounding defect of the check
(log(1 + 2.8e-11) taken in double precision and compared at 1e-12 relative), its V1 tolerances were too wide to test
anything on the larger lattices (up to 2.4), and it stopped on a format error before writing a result file.
Changes, fixed before the first run of this version: deeper truncations in V1 and V3 and a third coupling in V1;
V5 compares the same hand values at 5e-3 (three-figure hand arithmetic; the monopole term is exp(-25.13) by hand);
the small theta sums are taken with log1p; V8 added.

Hypothesis Z for compact U(1) with the Villain action in 2+1 dimensions (NOTE.md section 10, Proposition G.12).

Model. Periodic lattice N1 x N2 x N3, angles theta in [-pi,pi) on links, integers n on plaquettes,
  Z = int dtheta sum_n exp(-(beta/2) |d theta - 2 pi n|^2).
Dual form (Poisson on each plaquette, then the theta integral):
  Z = (2 pi)^L (2 pi beta)^(-P/2) sum_{j integer on plaquettes, delta j = 0} exp(-|j|^2 / (2 beta)).           (D)
Claimed identity (section 10): with V sites, Delta the Laplacian on cubes (dual sites), Delta^+ its inverse on sum zero,
  Z = G * sum_{m integer on cubes, sum m = 0} exp(-2 pi^2 beta (m, Delta^+ m)) * prod_lambda theta(2 pi^2 beta a_lambda, s_lambda(m)),   (M)
  G = (2 pi)^(V+2) (2 pi/beta)^(V-1) det'(Delta)^(-1/2),   a_lambda = N_lambda/(N_mu N_nu),
  s_lambda(m) = (1/N_lambda) sum_c x_lambda(c) m(c),   theta(c, s) = sum_{k in Z} exp(-c (k+s)^2).
Consequences used: with Theta = prod_lambda theta(2 pi^2 beta a_lambda, 0) and E = theta(pi^2 beta/6, 0)^V - 1,
  G Theta <= Z <= G Theta (1 + E),
and for the lattices N x N x n and N x N x 2n, with omega(p) = 2 arsinh|s(p)|, s_i = sin(pi p_i/N),
  1 + R0 := (G Theta)_n^2/(G Theta)_2n = prod_{p != 0} coth(n omega(p)/2) * [sig(n/(2 beta))^2/sig(n/beta)]^2 * mu_n^2/mu_2n,   (R0)
  sig(c) = sum_e exp(-c e^2),  mu_n = sig(2 pi^2 beta n/N^2),   and   (1+R0)/(1+E_2n) <= 1 + R <= (1+R0)(1+E_n)^2.
Bound of Proposition G.12, beta = N/gamma, n = tau N, c = 4 arsinh(sqrt2)/sqrt2, q = exp(-c tau/sqrt2), u = pi^2 N/(6 gamma):
  log(1+R) <= 2[((1+q)/(1-q))^2 - 1]/(1 - exp(-c tau)) + log F(gamma,tau) + 4 tau N^3 exp(-u)/(1 - exp(-3u)),
  F = sig(tau gamma/2)^4 mu^2/(sig(tau gamma)^2 mu'),  mu = sig(2 pi^2 tau/gamma), mu' = sig(4 pi^2 tau/gamma).

PREDICATES (fixed before the first run). Truncations: heights and charges in [-t, t]; the tolerance of a comparison of
two truncated sums is 10 times the larger of the two measured changes from t-1 to t, plus 1e-11 (rounding of sums of up
to 5e7 terms of size <= 1); it is printed with each line.
 V0 control (parametrisation of the integer kernel of delta): on 1x1x2, 2x1x1 and 2x1x2 the sum (D) over
    j = d2^T phi + w.planes equals the sum over all j in [-3,3]^P (P = 6) or [-1,1]^P (P = 12) with delta j = 0 filtered
    directly; at beta = 0.12 where the terms outside those boxes are below exp(-4/(0.24)) < 1e-7 relative.
    Tolerance 1e-6 relative (that tail).
 V1 (theorem; a failure is an error in section 10): (D) = (M) on 1x1x2, 2x1x2, 3x2x1, 2x2x2, 3x3x1, 4x2x1, 2x1x4,
    each at beta = 0.25, 0.4 and 0.6, within the truncation tolerance.
 V2 (theorem): the closed form (R0) equals (G Theta)_n^2/(G Theta)_2n computed from the definition of G with the
    determinants taken as products over momenta, for (N,n) in {(2,2),(3,2),(4,4),(6,3),(8,16)} at beta = 0.7 and 5;
    relative 1e-10 (products of fewer than 2100 factors in double precision).
 V3 (theorem): 1 + R from the dual sums (D) on the pairs 1x1x1|1x1x2, 1x1x2|1x1x4, 2x1x1|2x1x2, 2x1x2|2x1x4,
    2x2x1|2x2x2 at beta = 0.25, 0.4, 0.8 lies in [(1+R0)/(1+E_2n), (1+R0)(1+E_n)^2] (truncation tolerance).
 V4 (theorem): n omega(p) >= c tau |p|_2 for every momentum, N in {2,3,4,6,8,12,16,24,32,48,96} (relative 1e-12).
 V5 hand values at gamma = 2 pi, tau = 2, N0 = 96, fixed before the run of version 1, each to 5e-3 relative:
    c = 3.24200; q = 0.010203; photon log-bound 0.083442; F = 1.022599; monopole term 8.585e-5;
    bound on 1 + R = 1.111681; certified gap * L >= 1.441.
 V6 (theorem): for gamma = 2 pi, tau = 2 and N in {96,128,192,256,384,512,1024,2048}: exact 1 + R0 and the upper bound
    (1+R0)(1+E_n)^2 are at most the bound of V5, and the bound is < 2.
 V7 (expectation, either outcome kept): exact R0 at gamma = 2 pi, tau = 2 changes by less than 1e-6 from N = 1024 to
    2048 (the flux part does not depend on N; the photon part should converge like 1/N^2).
 V8 (table, no predicate): for gamma in {0.5, 2, 2 pi, 20, 80}: the smallest integer tau <= 400 and then the smallest
    N0 in {16, 32, 64, ...} with N0 >= 18 gamma/pi^2 for which the bound on 1 + R is below 2, with the certified gap.
Usage: python3 villain3_v3.py OUT        (numpy only)"""
import sys, itertools, math
import numpy as np

out = []
def say(s):
    out.append(s); print(s, flush=True)

def complex_(dims):
    """d0 (sites->links), d1 (links->plaquettes), d2 (plaquettes->cubes) on the periodic lattice dims."""
    N = dims; V = N[0]*N[1]*N[2]
    def idx(x): return (x[0] % N[0])*N[1]*N[2] + (x[1] % N[1])*N[2] + (x[2] % N[2])
    def sh(x, mu): y = list(x); y[mu] += 1; return tuple(y)
    pl = [(0, 1), (0, 2), (1, 2)]
    d0 = np.zeros((3*V, V), dtype=np.int64); d1 = np.zeros((3*V, 3*V), dtype=np.int64); d2 = np.zeros((V, 3*V), dtype=np.int64)
    for x in itertools.product(range(N[0]), range(N[1]), range(N[2])):
        i = idx(x)
        for mu in range(3):
            d0[mu*V+i, idx(sh(x, mu))] += 1; d0[mu*V+i, i] -= 1
        for a, (mu, nu) in enumerate(pl):
            d1[a*V+i, mu*V+i] += 1; d1[a*V+i, nu*V+idx(sh(x, mu))] += 1
            d1[a*V+i, mu*V+idx(sh(x, nu))] -= 1; d1[a*V+i, nu*V+i] -= 1
        # cube: (d n)(x) = [n_12(x+0)-n_12(x)] - [n_02(x+1)-n_02(x)] + [n_01(x+2)-n_01(x)]
        d2[i, 2*V+idx(sh(x, 0))] += 1; d2[i, 2*V+i] -= 1
        d2[i, 1*V+idx(sh(x, 1))] -= 1; d2[i, 1*V+i] += 1
        d2[i, 0*V+idx(sh(x, 2))] += 1; d2[i, 0*V+i] -= 1
    assert not (d1 @ d0).any() and not (d2 @ d1).any()
    # 'tubes' (name kept): the 2-cycle of class lambda, all plaquettes orthogonal to lambda in the plane x_lambda = 0
    tubes = np.zeros((3, 3*V), dtype=np.int64)
    for lam, a in ((2, 0), (1, 1), (0, 2)):
        for x in itertools.product(range(N[0]), range(N[1]), range(N[2])):
            if x[lam] == 0: tubes[lam, a*V+idx(x)] = 1
    assert not (d1.T @ tubes.T).any()
    coords = np.array(list(itertools.product(range(N[0]), range(N[1]), range(N[2]))), dtype=float)
    return V, d0, d1, d2, tubes, coords

def grid(t, k):
    r = np.arange(-t, t+1)
    return np.stack(np.meshgrid(*([r]*k), indexing='ij'), -1).reshape(-1, k).astype(float) if k > 0 else np.zeros((1, 0))

def dual_sum(dims, beta, t, tw):
    """sum over j = d2^T phi + w.planes, phi(0) = 0, phi in [-t,t], w in [-tw,tw]^3 (tw = 12 throughout), of exp(-|j|^2/(2 beta))."""
    V, d0, d1, d2, tubes, _ = complex_(dims)
    B = d2.T[:, 1:].astype(float); A = B.T @ B; ph = grid(t, V-1)
    qa = np.einsum('ki,ij,kj->k', ph, A, ph); w = np.exp(-qa/(2*beta)); ks = np.arange(-tw, tw+1)
    for lam in range(3):   # tubes of different lambda are disjoint, so the sum over w factorises
        jw = tubes[lam].astype(float); bl = ph @ (B.T @ jw)
        w = w*np.exp(-((jw @ jw)*ks[None, :]**2 + 2*ks[None, :]*bl[:, None])/(2*beta)).sum(1)
    return w.sum()

def pref_dual(dims, beta):
    V = dims[0]*dims[1]*dims[2]; return (2*math.pi)**(3*V) * (2*math.pi*beta)**(-1.5*V)

def direct_sum(dims, beta, t):
    V, d0, d1, d2, tubes, _ = complex_(dims); P = 3*V; tot = 0.0; r = np.arange(-t, t+1)
    half = P//2; g = np.stack(np.meshgrid(*([r]*half), indexing='ij'), -1).reshape(-1, half)
    D = d1.T
    for tail in itertools.product(r, repeat=P-half):
        j = np.concatenate([g, np.tile(np.array(tail), (len(g), 1))], 1)
        ok = ~((j @ D.T) != 0).any(1)
        if ok.any(): tot += np.exp(-(j[ok]**2).sum(1)/(2.0*beta)).sum()
    return tot

def lam3(dims):
    ks = [np.arange(n) for n in dims]
    K = np.stack(np.meshgrid(*ks, indexing='ij'), -1).reshape(-1, 3)
    return (4*np.sin(np.pi*K/np.array(dims))**2).sum(1)

def logG(dims, beta):
    V = dims[0]*dims[1]*dims[2]; l = lam3(dims); l = l[l > 1e-12]; assert len(l) == V-1
    return (V+2)*math.log(2*math.pi) + (V-1)*math.log(2*math.pi/beta) - 0.5*np.log(l).sum()

def theta(c, s=0.0):
    K = int(math.ceil(math.sqrt(45.0/c))) + 2; k = np.arange(-K, K+1)
    return np.exp(-c*(k[None, :] + np.atleast_1d(s)[:, None])**2).sum(1)

def a_lam(dims, lam):
    o = [i for i in range(3) if i != lam]; return dims[lam]/(dims[o[0]]*dims[o[1]])

def logTheta(dims, beta):
    return sum(math.log(theta(2*math.pi**2*beta*a_lam(dims, l))[0]) for l in range(3))

def mono_sum(dims, beta, t):
    """sum over m in [-t,t]^V, sum m = 0, of exp(-2 pi^2 beta (m,Delta^+ m)) prod theta(shifted)/theta(0)."""
    V, d0, d1, d2, tubes, coords = complex_(dims)
    Lp = np.linalg.pinv((d2 @ d2.T).astype(float)); tot = 0.0
    th0 = [theta(2*math.pi**2*beta*a_lam(dims, l))[0] for l in range(3)]
    g = grid(t, V-1)
    last = -g.sum(1); ok = np.abs(last) <= t; m = np.concatenate([g[ok], last[ok, None]], 1)
    for i in range(0, len(m), 400000):
        mm = m[i:i+400000]; w = np.exp(-2*math.pi**2*beta*np.einsum('ki,ij,kj->k', mm, Lp, mm))
        for l in range(3):
            w = w*theta(2*math.pi**2*beta*a_lam(dims, l), (mm @ coords[:, l])/dims[l])/th0[l]
        tot += w.sum()
    return tot

def logE(dims, beta):
    return dims[0]*dims[1]*dims[2]*log_theta_small(math.pi**2*beta/6)

def tsel(V):
    return 6 if V <= 4 else (4 if V <= 8 else 3)

def log_theta_small(c):
    k = np.arange(1, int(math.ceil(math.sqrt(45.0/c))) + 3); return math.log1p(2*np.exp(-c*k*k).sum())

# ---------------- V0
V0 = True
for dims, t in (((1, 1, 2), 3), ((2, 1, 1), 3), ((2, 1, 2), 1)):
    b = 0.12; a = dual_sum(dims, b, t+2 if t == 3 else 3, 12); d = direct_sum(dims, b, t)
    ok = abs(a/d-1) < 1e-6; V0 &= ok
    say("V0 %s beta %.2f: parametrised %.12e direct %.12e rel diff %.2e %s" % (dims, b, a, d, a/d-1, "ok" if ok else "FAILED"))

# ---------------- V1
V1 = True; cache = {}
def Zdual(dims, beta):
    """returns (log Z from (D), relative truncation change)."""
    key = (dims, beta)
    if key not in cache:
        V = dims[0]*dims[1]*dims[2]; t = tsel(V)
        a = dual_sum(dims, beta, t, 12); a0 = dual_sum(dims, beta, t-1, 12)
        cache[key] = (math.log(pref_dual(dims, beta)) + math.log(a), abs(a0/a-1))
    return cache[key]
for dims in ((1, 1, 2), (2, 1, 2), (3, 2, 1), (2, 2, 2), (3, 3, 1), (4, 2, 1), (2, 1, 4)):
    for beta in (0.25, 0.4, 0.6):
        V = dims[0]*dims[1]*dims[2]; t = tsel(V)
        lzd, chd = Zdual(dims, beta)
        s1 = mono_sum(dims, beta, t); s0 = mono_sum(dims, beta, t-1); chm = abs(s0/s1-1)
        lzm = logG(dims, beta) + logTheta(dims, beta) + math.log(s1)
        tol = 10*max(chd, chm) + 1e-11; ok = abs(lzd-lzm) <= tol; V1 &= ok
        say("V1 %s beta %.2f: log Z dual %.12f monopole %.12f diff %.2e tol %.2e (monopole factor %.6f) %s"
            % (dims, beta, lzd, lzm, lzd-lzm, tol, s1, "ok" if ok else "FAILED"))

# ---------------- V2
def R0_closed(N, n, beta):
    p = np.arange(N); P = np.stack(np.meshgrid(p, p, indexing='ij'), -1).reshape(-1, 2)[1:]
    om = 2*np.arcsinh(np.sqrt((np.sin(np.pi*P/N)**2).sum(1)))
    lph = (np.log1p(np.exp(-n*om)) - np.log1p(-np.exp(-n*om))).sum()
    sg = lambda c: theta(c)[0]
    lfl = 4*math.log(sg(n/(2*beta))) - 2*math.log(sg(n/beta)) + 2*math.log(sg(2*math.pi**2*beta*n/N**2)) - math.log(sg(4*math.pi**2*beta*n/N**2))
    return lph + lfl, lph, lfl
V2 = True
for N, n in ((2, 2), (3, 2), (4, 4), (6, 3), (8, 16)):
    for beta in (0.7, 5.0):
        a = 2*(logG((N, N, n), beta) + logTheta((N, N, n), beta)) - (logG((N, N, 2*n), beta) + logTheta((N, N, 2*n), beta))
        b = R0_closed(N, n, beta)[0]; ok = abs(a-b) <= 1e-10*max(1.0, abs(b)); V2 &= ok
        say("V2 N %d n %2d beta %.1f: log(1+R0) from G,Theta %.12f closed form %.12f %s" % (N, n, beta, a, b, "ok" if ok else "FAILED"))

# ---------------- V3
V3 = True
for d1_, d2_ in (((1, 1, 1), (1, 1, 2)), ((1, 1, 2), (1, 1, 4)), ((2, 1, 1), (2, 1, 2)), ((2, 1, 2), (2, 1, 4)), ((2, 2, 1), (2, 2, 2))):
    for beta in (0.25, 0.4, 0.8):
        (z1, c1), (z2, c2) = Zdual(d1_, beta), Zdual(d2_, beta)
        lr = 2*z1 - z2
        l0 = 2*(logG(d1_, beta) + logTheta(d1_, beta)) - (logG(d2_, beta) + logTheta(d2_, beta))
        lo = l0 - logE(d2_, beta); hi = l0 + 2*logE(d1_, beta); tol = 10*(2*c1 + c2) + 1e-11
        ok = lo - tol <= lr <= hi + tol; V3 &= ok
        say("V3 %s|%s beta %.2f: log(1+R) %.8f in [%.8f, %.8f] (log(1+R0) %.8f, tol %.1e) %s" % (d1_, d2_, beta, lr, lo, hi, l0, tol, "ok" if ok else "FAILED"))

# ---------------- V4, V5
gam = 2*math.pi; tau = 2.0; c = 4*math.asinh(math.sqrt(2))/math.sqrt(2); q = math.exp(-c*tau/math.sqrt(2))
phb = 2*(((1+q)/(1-q))**2 - 1)/(1 - math.exp(-c*tau))
sg = lambda x: theta(x)[0]
F = sg(tau*gam/2)**4*sg(2*math.pi**2*tau/gam)**2/(sg(tau*gam)**2*sg(4*math.pi**2*tau/gam))
def mono_term(N):
    u = math.pi**2*N/(6*gam); return 4*tau*N**3*math.exp(-u)/(1-math.exp(-3*u))
N0 = 96; Mb = mono_term(N0); bound = math.exp(phb)*F*math.exp(Mb); Rb = bound-1
gapL = math.log((1+math.sqrt(1-Rb*Rb))/Rb)/tau
V4 = True
for N in (2, 3, 4, 6, 8, 12, 16, 24, 32, 48, 96):
    m = np.arange(N); m = np.where(m > N/2, m-N, m); M = np.stack(np.meshgrid(m, m, indexing='ij'), -1).reshape(-1, 2).astype(float)[1:]
    om = 2*np.arcsinh(np.sqrt((np.sin(np.pi*M/N)**2).sum(1))); r = (tau*N*om/(c*tau*np.sqrt((M*M).sum(1)))).min()
    ok = r >= 1-1e-12; V4 &= ok
    say("V4 N %3d: min n omega/(c tau |p|) = %.6f %s" % (N, r, "ok" if ok else "FAILED"))
rel = lambda x, y: abs(x/y-1) < 5e-3
V5 = rel(c, 3.24200) and rel(q, 0.010203) and rel(phb, 0.083442) and rel(F, 1.022599) and rel(Mb, 8.585e-5) and rel(bound, 1.111681) and rel(gapL, 1.441)
say("V5 c %.6f q %.6f photon log-bound %.6f F %.6f monopole term %.4e bound on 1+R %.6f gap*L >= %.4f %s"
    % (c, q, phb, F, Mb, bound, gapL, "MET" if V5 else "FAILED"))
say("   N0 = 96 >= 18 gamma/pi^2 = %.2f (the monopole term decreases in N from there: values at N = 96, 128, 192: %.3e %.3e %.3e)"
    % (18*gam/math.pi**2, mono_term(96), mono_term(128), mono_term(192)))

# ---------------- V6, V7
V6 = bound < 2; R0s = {}
for N in (96, 128, 192, 256, 384, 512, 1024, 2048):
    n = int(tau*N); beta = N/gam; l0, lph, lfl = R0_closed(N, n, beta); lE = tau*N**3*log_theta_small(math.pi**2*beta/6)
    ok = l0 <= math.log(bound) and l0 + 2*lE <= math.log(bound) and lph <= phb and abs(lfl-math.log(F)) < 1e-9 and 2*lE <= mono_term(N)*(1+1e-12) and mono_term(N) <= Mb*(1+1e-12)
    V6 &= ok; R0s[N] = math.expm1(l0)
    say("V6 N %4d beta %7.3f: R0 %.9f (photon log %.3e, flux log %.9f) ; upper bound on R %.9f ; Prop. bound %.6f %s"
        % (N, beta, R0s[N], lph, lfl, math.expm1(l0+2*lE), Rb, "ok" if ok else "FAILED"))
V7 = abs(R0s[2048]-R0s[1024]) < 1e-6
say("V7 |R0(2048) - R0(1024)| = %.3e ; successive differences %s" % (abs(R0s[2048]-R0s[1024]),
    " ".join("%.2e" % abs(R0s[b]-R0s[a]) for a, b in ((128, 256), (256, 512), (512, 1024), (1024, 2048)))))
for g8 in (0.5, 2.0, 2*math.pi, 20.0, 80.0):
    found = None
    for t8 in range(1, 401):
        q8 = math.exp(-c*t8/math.sqrt(2)); p8 = 2*(((1+q8)/(1-q8))**2 - 1)/(1 - math.exp(-c*t8))
        F8 = sg(t8*g8/2)**4*sg(2*math.pi**2*t8/g8)**2/(sg(t8*g8)**2*sg(4*math.pi**2*t8/g8))
        if math.exp(p8)*F8 < 2:
            N8 = 16
            while True:
                u8 = math.pi**2*N8/(6*g8); m8 = math.exp(min(700.0, math.log(4*t8*N8**3) - u8 - math.log1p(-math.exp(-3*u8))))
                if N8 >= 18*g8/math.pi**2 and p8 + math.log(F8) + m8 < math.log(2): break
                N8 *= 2
            R8 = math.exp(p8)*F8*math.exp(m8) - 1; found = (t8, N8, R8, math.log((1+math.sqrt(1-R8*R8))/R8)/t8); break
    say("V8 gamma %7.4f: " % g8 + ("tau %d N0 %d bound on R %.6f certified gap*L %.6f ; flux energies*L: electric %.4f magnetic %.4f photon %.4f"
        % (found + (g8/2, 2*math.pi**2/g8, 2*math.pi)) if found else "none with tau <= 400"))
say("V0 %s  V1 %s  V2 %s  V3 %s  V4 %s  V5 %s  V6 %s" % tuple(("MET" if v else "FAILED") for v in (V0, V1, V2, V3, V4, V5, V6)) + "  V7 " + ("held" if V7 else "did NOT hold"))
open(sys.argv[1], 'x').write(chr(10).join(out) + chr(10))
