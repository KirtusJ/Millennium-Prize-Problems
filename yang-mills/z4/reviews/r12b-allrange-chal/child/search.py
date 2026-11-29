"""Counterexample search. Predicates fixed BEFORE first run:
 K = k @ diag(q); mu0 = Perron root (largest real eigenvalue = max modulus);
 D = max log[k_ij k_i'j'/(k_ij' k_i'j)];
 R1 = max_{i>=2}|lambda_i|/(mu0*tanh(D/4));  R2 = sum_{i>=2}|lambda_i/mu0|^2 / ((e^D-1)(1-e^-D)).
 Counterexample = R1 > 1+1e-9 or R2 > 1+1e-9 (float), then confirmed by mpmath 40 digits
 on the top 20 candidates per ratio (confirmed if mp ratio > 1 + 1e-25).
 Exit 0 = no confirmed counterexample, exit 1 = confirmed counterexample.
 Control 2: k=[[e^1,e^-1],[e^-1,e^1]] -> |l2|/mu0 = tanh(1), D = 4.
 Results go to results_<tag>.json (never overwritten; aborts if exists). Seed fixed = 12345.
"""
import numpy as np, mpmath as mp, json, os, sys, time, math
mp.mp.dps = 40
rng = np.random.default_rng(12345)
TAG = "v1"; OUT = f"results_{TAG}.json"
if os.path.exists(OUT): sys.exit("results exist; refusing to overwrite")

def Dof(L):
    n = L.shape[0]; best = -1e300
    for i in range(n):
        for i2 in range(n):
            if i == i2: continue
            best = max(best, np.max(L[i]-L[i2]) + np.max(L[i2]-L[i]))
    return best

def ratios(L, q):
    k = np.exp(L); K = k * q[None, :]
    ev = np.linalg.eigvals(K)
    ix = np.argsort(-ev.real); mu = ev[ix[0]].real
    rest = np.delete(ev, ix[0])
    D = Dof(L)
    a = np.abs(rest) / mu
    r1 = a.max() / math.tanh(D/4) if D > 1e-12 else 0.0
    B = (math.exp(D)-1)*(1-math.exp(-D))
    r2 = (a**2).sum() / B if B > 1e-300 else 0.0
    return r1, r2

def mpratios(L, q):
    n = len(L)
    Lm = mp.matrix([[mp.mpf(float(x)) for x in r] for r in L])
    qm = [mp.mpf(float(x)) for x in q]; s = sum(qm); qm = [x/s for x in qm]
    k = mp.matrix(n, n)
    for i in range(n):
        for j in range(n): k[i, j] = mp.e**Lm[i, j]
    K = mp.matrix(n, n)
    for i in range(n):
        for j in range(n): K[i, j] = k[i, j]*qm[j]
    ev = mp.eig(K, left=False, right=False)
    ev = sorted(ev, key=lambda z: -mp.re(z))
    mu = mp.re(ev[0]); rest = ev[1:]
    D = max(Lm[i, j]+Lm[a, b]-Lm[i, b]-Lm[a, j] for i in range(n) for a in range(n) for j in range(n) for b in range(n))
    r1 = max(abs(z) for z in rest)/mu/mp.tanh(D/4)
    r2 = sum((abs(z)/mu)**2 for z in rest)/((mp.e**D-1)*(1-mp.e**-D))
    return r1, r2

# control 2
Lc = np.array([[1., -1.], [-1., 1.]]); c1, c2 = ratios(Lc, np.array([.5, .5]))
ev = sorted(np.linalg.eigvals(np.exp(Lc)*.5).real)
assert abs(Dof(Lc)-4) < 1e-12 and abs(ev[0]/ev[1]-math.tanh(1)) < 1e-12, "control2 fail"
print("control2 ok, ratio1 =", c1)

cands = []  # (r1, r2, L, q)
def rec(L, q):
    r1, r2 = ratios(L, q); cands.append((r1, r2, L.copy(), q.copy())); return r1, r2
def rq(n, mode):
    return np.ones(n)/n if mode == 0 else (lambda v: v/v.sum())(rng.random(n)**3+1e-3)
count = 0
t0 = time.time()
# random
for _ in range(6000):
    n = int(rng.integers(2, 13)); s = rng.choice([.1, .5, 1, 3, 8])
    rec(rng.normal(0, s, (n, n)), rq(n, rng.integers(0, 2))); count += 1
# near-cyclic / rotation-like / jordan-like
for _ in range(6000):
    n = int(rng.integers(2, 13)); eps = 10.0**rng.uniform(-8, -0.5)
    kind = rng.integers(0, 3)
    M = np.zeros((n, n))
    if kind == 0:
        M[np.arange(n), rng.permutation(n)] = 1
    elif kind == 1:
        M[np.arange(n), (np.arange(n)+1) % n] = 1
        if rng.random() < .5: M += np.eye(n)*rng.random()
    else:
        M = np.eye(n) + np.diag(np.ones(n-1), 1)*rng.uniform(.5, 3)
    M = M + eps*(1+rng.random((n, n))*rng.integers(0, 2))
    rec(np.log(M), rq(n, rng.integers(0, 2))); count += 1
# rotation-like 3x3.. circulant with random weights
for _ in range(3000):
    n = int(rng.integers(3, 13)); c = rng.random(n)**rng.uniform(1, 6)+1e-6
    M = np.array([[c[(j-i) % n] for j in range(n)] for i in range(n)])
    rec(np.log(M), rq(n, rng.integers(0, 2))); count += 1
# hill climbing, 2 objectives
for obj in (0, 1):
    for r in range(60):
        n = int(rng.integers(2, 13)); L = rng.normal(0, 2, (n, n)); q = rq(n, r % 2)
        f = lambda L, q: ratios(L, q)[obj]
        cur = f(L, q); step = 1.0
        for it in range(400):
            L2 = L.copy()
            m = rng.integers(0, 3)
            if m == 0: L2[rng.integers(n), rng.integers(n)] += rng.normal(0, step)
            elif m == 1: L2 += rng.normal(0, step*.2, L.shape)
            else: L2 *= 1+rng.normal(0, .1*step)
            q2 = q
            if r % 2 and rng.random() < .3:
                q2 = np.abs(q*np.exp(rng.normal(0, .2, n))); q2 /= q2.sum()
            v = f(L2, q2); count += 1
            if v > cur:
                L, q, cur = L2, q2, v; rec(L, q)
            else: step = max(step*.995, 1e-3)
        rec(L, q)
print("instances", count, "time", time.time()-t0)
b1 = max(c[0] for c in cands); b2 = max(c[1] for c in cands)
print("float best R1", b1, "R2", b2)
top = {id(c): c for c in sorted(cands, key=lambda c: -c[0])[:20]}
top.update({id(c): c for c in sorted(cands, key=lambda c: -c[1])[:20]})
mpres = []; confirmed = []
for c in top.values():
    m1, m2 = mpratios(c[2], c[3])
    mpres.append(dict(f1=c[0], f2=c[1], m1=mp.nstr(m1, 30), m2=mp.nstr(m2, 30), n=len(c[2])))
    if m1 > 1+mp.mpf(10)**-25 or m2 > 1+mp.mpf(10)**-25:
        confirmed.append(dict(L=c[2].tolist(), q=c[3].tolist(), m1=mp.nstr(m1, 30), m2=mp.nstr(m2, 30)))
viol = [c for c in cands if c[0] > 1+1e-9 or c[1] > 1+1e-9]
print("float violations (>1+1e-9):", len(viol), " mp best m1", max(mp.mpf(x['m1']) for x in mpres), "m2", max(mp.mpf(x['m2']) for x in mpres))
json.dump(dict(instances=count, float_best=[b1, b2], mp=mpres, confirmed=confirmed,
               float_violations=[dict(L=c[2].tolist(), q=c[3].tolist(), r=[c[0], c[1]]) for c in viol[:20]]), open(OUT, "w"), indent=1)
open("notes.md", "a").write(f"- search {TAG}: instances={count}, float best R1={b1:.12g} R2={b2:.12g}, float viol={len(viol)}, confirmed={len(confirmed)}\n")
sys.exit(1 if confirmed else 0)
