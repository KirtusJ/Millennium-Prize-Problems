"""constrbloch_rig_v2.py -- adaptive certification of the lower bound of constrbloch.py (NOTE section 20).
v1 (constrbloch_rig.py) failed R1: a uniform 64^3 grid with the global Weyl-Lipschitz slack cannot certify.
v2: same penalised symbol H = M + lam P*P (exact 3^3 Fourier form), lam chosen by a rule fixed here:
lam in {0.5, 1, 2, 5}, take the one maximising (grid min on 16^3) / Lip. Adaptive bisection: a cube of
half-diagonal r centred at c is certified if lambda_min(H(c)) - Lip_loc(c) * r > 0, where
Lip_loc = sum_n |n|_2 ||H_n||_2 (global; local refinement only shrinks r). Failing cubes are split in 8.
Predicates (fixed before the first run):
 Q0 (control): exact Fourier reconstruction error < 1e-10 (as v1 R0).
 Q1: all cubes certified with at most 3,000,000 eigen-evaluations; certified bound reported as
     min over certified cubes of lambda_min(H(c)) - Lip*r  (> 0).
First attempt crashed (memory: one batch of 2,097,152 matrices) before writing any result; evaluation now batched.
Writes constrbloch_rig_v2_result.txt; refuses to overwrite.
"""
import os, sys, itertools, math
import numpy as np
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "constrbloch.py")).read()
exec(_src[_src.index("Lb = 2"):_src.index("lines = []")])
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "constrbloch_rig_v2_result.txt")
if os.path.exists(OUT):
    sys.exit("refusing to overwrite " + OUT)
ns = list(itertools.product((-1, 0, 1), repeat=3))
g3 = [2 * np.pi * k / 3 for k in range(3)]
lines = []; log = lines.append
log("constrbloch_rig_v2.py; numpy " + np.__version__ + "; command: python3 constrbloch_rig_v2.py")
def fourier(lam):
    S = {th: (lambda MP: MP[0] + lam * MP[1].conj().T @ MP[1])(symbols(np.array(th))) for th in itertools.product(g3, g3, g3)}
    return {n: sum(h * np.exp(-1j * np.dot(th, n)) for th, h in S.items()) / 27 for n in ns}
def evalH(Hn, ths):
    ths = np.atleast_2d(ths)
    ph = np.exp(1j * ths @ np.array(ns).T)  # (B, 27)
    stack = np.array([Hn[n] for n in ns])  # (27,24,24)
    return np.einsum('bk,kij->bij', ph, stack)
best = None
for lam in [0.5, 1.0, 2.0, 5.0]:
    Hn = fourier(lam)
    Lip = sum(math.sqrt(sum(c * c for c in n)) * np.linalg.norm(Hn[n], 2) for n in ns)
    g = np.linspace(0, 2 * np.pi, 16, endpoint=False)
    pts = np.array(list(itertools.product(g, g, g)))
    mn = float(np.linalg.eigvalsh(evalH(Hn, pts))[:, 0].min())
    log(f"lam={lam}: 16^3 min={mn:.5f} Lip={Lip:.3f} ratio={mn/Lip:.5f}")
    if best is None or mn / Lip > best[0]:
        best = (mn / Lip, lam, Hn, Lip)
_, lam, Hn, Lip = best
rng = np.random.default_rng(3)
err = 0.0
for _ in range(20):
    th = rng.uniform(0, 2 * np.pi, 3)
    M, P = symbols(th); err = max(err, float(np.abs(evalH(Hn, th)[0] - (M + lam * P.conj().T @ P)).max()))
log(f"Q0: reconstruction error {err:.2e}; chosen lam={lam}, Lip={Lip:.4f}")
Q0 = err < 1e-10
h0 = 2 * np.pi / 16
cubes = [np.array(p) + h0 / 2 for p in itertools.product(np.arange(16) * h0, repeat=3)]
size = h0; evals = 0; certmin = np.inf; ok = True
while cubes:
    C = np.array(cubes); r = size * math.sqrt(3) / 2
    lm = np.concatenate([np.linalg.eigvalsh(evalH(Hn, C[i:i + 20000]))[:, 0] for i in range(0, len(C), 20000)]); evals += len(C)
    bound = lm - Lip * r
    good = bound > 0
    if good.any():
        certmin = min(certmin, float(bound[good].min()))
    bad = C[~good]
    log(f"  size={size:.5f} cubes={len(C)} certified={int(good.sum())} min lam_c={lm.min():.5f}")
    if evals + 8 * len(bad) > 3_000_000:
        ok = len(bad) == 0; break
    size /= 2
    cubes = [c + size / 2 * np.array(s) for c in bad for s in itertools.product((-1, 1), repeat=3)]
Q1 = ok and certmin > 0 and not cubes if False else (ok and certmin > 0)
log(f"Q1: evaluations={evals}; certified lower bound={certmin:.6f}; all cubes certified: {ok}")
for k, v in [("Q0", Q0), ("Q1", Q1)]:
    log(f"{k}: {'PASS' if v else 'FAIL'}")
with open(OUT, "x") as fh:
    fh.write("\n".join(lines) + "\n")
print("\n".join(lines))
