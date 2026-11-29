"""constrbloch_rig.py -- a certified (up to floating-point rounding) lower bound for the constrained symbol of
constrbloch.py on ALL block momenta (NOTE section 20).

Argument. For lam >= 0, H(th) = M_th + lam P_th^* P_th agrees with M_th on ker P_th, so
  min over ker P_th of <v, M_th v>/|v|^2  >=  lambda_min(H(th)).
H(th) = sum_{n in {-1,0,1}^3} H_n e^{i th.n} exactly (links couple neighbouring cells only); the H_n are
recovered exactly by a 3^3 discrete Fourier transform. Weyl: |lambda_min(H(th)) - lambda_min(H(th'))|
<= ||H(th) - H(th')|| <= Lip * |th - th'|_2, Lip = sum_n |n|_2 ||H_n||_2. On a grid of spacing h every
th is within h*sqrt(3)/2 of a grid point, so for all th:
  lambda_min(H(th)) >= min_grid lambda_min - Lip * h * sqrt(3)/2.

Predicates (fixed before the first run): lam = 20, grid 64^3.
 R0 (control): the 3^3 Fourier reconstruction reproduces H(th) at 20 random th to 1e-10.
 R1: certified bound = min_grid - Lip*h*sqrt(3)/2 > 0.
 R2 (reported): the certified value, to compare with the constrained minimum 0.2245.
Writes constrbloch_rig_result.txt; refuses to overwrite.
"""
import os, sys, itertools, math
import numpy as np
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "constrbloch.py")).read()
_defs = _src[_src.index("Lb = 2"):_src.index("lines = []")]
exec(_defs)  # the function definitions of constrbloch.py (link, symbols, cmin), unchanged

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "constrbloch_rig_result.txt")
if os.path.exists(OUT):
    sys.exit("refusing to overwrite " + OUT)
lam = 20.0


def H(th):
    M, P = symbols(np.array(th))
    return M + lam * P.conj().T @ P


ns = list(itertools.product((-1, 0, 1), repeat=3))
g3 = [2 * np.pi * k / 3 for k in range(3)]
samples = {th: H(th) for th in itertools.product(g3, g3, g3)}
Hn = {}
for n in ns:
    acc = 0
    for th, h in samples.items():
        acc = acc + h * np.exp(-1j * np.dot(th, n))
    Hn[n] = acc / 27
lines = []
log = lines.append
log("constrbloch_rig.py; numpy " + np.__version__ + "; command: python3 constrbloch_rig.py")
rng = np.random.default_rng(7)
err = 0.0
for _ in range(20):
    th = rng.uniform(0, 2 * np.pi, 3)
    rec = sum(Hn[n] * np.exp(1j * np.dot(th, n)) for n in ns)
    err = max(err, float(np.abs(rec - H(th)).max()))
log(f"R0: max reconstruction error {err:.2e}")
R0 = err < 1e-10
Lip = sum(math.sqrt(sum(c * c for c in n)) * np.linalg.norm(Hn[n], 2) for n in ns)
G = 64
h = 2 * np.pi / G
mins = np.inf
gr = [2 * np.pi * k / G for k in range(G)]
ga = np.array(gr)
for a in gr:
    for b in gr:
        Hb = np.zeros((G, 24, 24), complex)
        for n in ns:
            Hb += Hn[n][None] * np.exp(1j * (a * n[0] + b * n[1] + ga * n[2]))[:, None, None]
        m = float(np.linalg.eigvalsh(Hb)[:, 0].min())
        if m < mins:
            mins = m
cert = mins - Lip * h * math.sqrt(3) / 2
log(f"lam={lam} grid={G}^3 min_grid={mins:.6f} Lip={Lip:.4f} slack={Lip*h*math.sqrt(3)/2:.6f}")
log(f"R2: certified lower bound for all th: {cert:.6f}")
R1 = cert > 0
for k, v in [("R0", R0), ("R1", R1)]:
    log(f"{k}: {'PASS' if v else 'FAIL'}")
with open(OUT, "x") as fh:
    fh.write("\n".join(lines) + "\n")
print("\n".join(lines))
