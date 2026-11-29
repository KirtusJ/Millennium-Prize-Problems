"""rotorchain.py -- Test 1/Test 2 of SCIENCE_LESSONS.md on quantum rotor chains (Hamiltonian limit of the 2D
O(N) models): H = (g/2) sum_i L_i^2 - (1/g) sum_i n_i . n_{i+1}, periodic ring of L sites, O(2) (planar rotors,
charges |l| <= lmax2) and O(3) (rotors on S^2, angular momentum l <= lmax3, real spherical-harmonic basis built
by quadrature).
Quantities per (model, g, L): gap E1-E0 (all sectors), and the thermal correction D_L(T) = sum_{i>=1} e^{-T(E_i-E0)}
over the lowest K levels (K = 40; a lower bound for D).
Predicates (fixed before the first run):
 R0 (control): single rotor (no coupling) gaps: O(2) g/2, O(3) g (L^2 = l(l+1)).
 R1 (reported): L * gap for L = 2..6 at g in {0.8, 1.5}; Test 1 expectation: O(2) L*gap roughly constant at
    small g (massless), O(3) gap tending to a constant (massive) -- reported, not pass/fail.
 R2 (reported): D_L(T0) with T0 = 2 at each L: a window-type (B*) criterion needs D_L(T0) <= gamma*L small and
    shrinking under the doubling ascent; reported for both models.
Writes rotorchain_result.txt; refuses to overwrite.
"""
import os, sys, numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla
from scipy.special import sph_harm_y
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "rotorchain_result.txt")
if os.path.exists(OUT): sys.exit("refusing to overwrite " + OUT)
lmax2, lmax3, K = 4, 2, 40

def site_o2():
    q = np.arange(-lmax2, lmax2 + 1); d = len(q)
    L2 = np.diag(q.astype(float) ** 2)
    up = np.diag(np.ones(d - 1), -1)  # e^{i theta}: q -> q+1
    nx = (up + up.T) / 2; ny = (up - up.T) / (2j)
    return L2, [nx, ny]

def site_o3():
    lm = [(l, m) for l in range(lmax3 + 1) for m in range(-l, l + 1)]
    xg, wg = np.polynomial.legendre.leggauss(20); ph = np.linspace(0, 2 * np.pi, 41)[:-1]
    th = np.arccos(xg); TH, PH = np.meshgrid(th, ph, indexing='ij'); W = np.outer(wg, np.full(40, 2 * np.pi / 40))
    def real_Y(l, m):
        y = sph_harm_y(l, abs(m), TH, PH)
        if m > 0: return np.sqrt(2) * (-1) ** m * y.real
        if m < 0: return np.sqrt(2) * (-1) ** m * y.imag
        return y.real
    B = [real_Y(l, m) for l, m in lm]
    n = [np.sin(TH) * np.cos(PH), np.sin(TH) * np.sin(PH), np.cos(TH)]
    mats = [np.array([[np.sum(W * a * c * b) for b in B] for a in B]) for c in n]
    L2 = np.diag([l * (l + 1.0) for l, m in lm])
    return L2, mats

def ham(site, Lsites, g):
    L2, ns = site; d = L2.shape[0]; I = sp.identity(d, format='csr')
    def op(o, i):
        out = None
        for j in range(Lsites):
            f = sp.csr_matrix(o) if j == i else I
            out = f if out is None else sp.kron(out, f, format='csr')
        return out
    H = sum(op(L2, i) for i in range(Lsites)) * (g / 2)
    for i in range(Lsites):
        j = (i + 1) % Lsites
        if Lsites == 2 and i == 1: break
        for c in ns: H = H - (1 / g) * (op(c, i) @ op(c.conj(), j))
    return (H + H.getH()) / 2

lines = []; log = lines.append
log("rotorchain.py; command: python3 rotorchain.py; lmax2=%d lmax3=%d K=%d" % (lmax2, lmax3, K))
for name, site in [("O2", site_o2()), ("O3", site_o3())]:
    e = np.linalg.eigvalsh(ham(site, 1, 1.0).toarray()); e = np.sort(e - e[0])
    log(f"R0 {name}: single-rotor gap at g=1: {e[1]:.6f} (expected {'0.5' if name=='O2' else '1.0'})")
for g in [0.8, 1.5]:
    for name, site in [("O2", site_o2()), ("O3", site_o3())]:
        for Ls in range(2, 7):
            if name == "O3" and Ls > 5: break
            H = ham(site, Ls, g); k = min(K, H.shape[0] - 2)
            e = np.sort(sla.eigsh(H, k=k, which='SA', return_eigenvectors=False)); e = e - e[0]
            gap = e[1]; D = np.sum(np.exp(-2.0 * e[1:]))
            log(f"g={g} {name} L={Ls}: gap={gap:.5f} L*gap={Ls*gap:.4f} D_L(T0=2)>={D:.4e}")
open(OUT, "x").write("\n".join(lines) + "\n"); print("\n".join(lines))
