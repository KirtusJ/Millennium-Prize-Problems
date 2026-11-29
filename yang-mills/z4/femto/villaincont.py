"""villaincont.py -- continuum limit of the normalized partition function of compact U(1) (Villain) in 2+1
dimensions on N x N x n, n = tau N, beta = N/gamma (NOTE section 18, G.22).

zhat_N(t) = prod_{p in (Z/N)^2, p != 0} (1 - exp(-n w_p))^{-1} * sigma(n/(2 beta))^2 * sigma(2 pi^2 beta n / N^2),
w_p = 2 arsinh |s(p)|, s_i = sin(pi p_i / N), sigma(c) = sum_e exp(-c e^2).
Limit: z_inf(t) = prod_{p in Z^2 \\ 0} (1 - exp(-2 pi tau |p|))^{-1} * sigma(tau gamma/2)^2 * sigma(2 pi^2 tau/gamma).
Monopole bound: log(1+E) <= V log theta(pi^2 beta/6, 0), V = N^2 n.

Predicates (fixed before the first run): gamma in {1, 2pi, 20}, tau in {0.5, 1, 2}, N in 8, 16, ..., 512.
 V0 (control): the photon product at N = 512 agrees with the truncated continuum product (|p| <= 400)
    to relative 1e-3 (both truncations: the discarded continuum tail is below exp(-2 pi * 0.5 * 400)).
 V1: |log zhat_N - log z_inf| decreases strictly in N from 32 on, for every (gamma, tau).
 V2: the monopole bound log(1+E) at N = 512 is below 1e-20 for every (gamma, tau), and decreases in N from 64 on.
Writes villaincont_result.txt; refuses to overwrite.
"""
import os, sys, math
import numpy as np

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "villaincont_result.txt")
if os.path.exists(OUT):
    sys.exit("refusing to overwrite " + OUT)


def sigma(c):
    e = np.arange(-60, 61)
    return float(np.sum(np.exp(-c * e * e)))


def log_photon_lattice(N, n):
    p = np.arange(N)
    s1, s2 = np.meshgrid(np.sin(np.pi * p / N), np.sin(np.pi * p / N), indexing="ij")
    w = 2 * np.arcsinh(np.sqrt(s1 ** 2 + s2 ** 2))
    w = w.ravel()[1:]  # drop p = 0
    return float(-np.sum(np.log1p(-np.exp(-n * w))))


def log_photon_cont(tau, P=400):
    p = np.arange(-P, P + 1)
    a, b = np.meshgrid(p, p, indexing="ij")
    r = np.sqrt(a ** 2 + b ** 2).ravel()
    r = r[r > 0]
    return float(-np.sum(np.log1p(-np.exp(-2 * np.pi * tau * r))))


def log_theta0(c):
    k = np.arange(1, 60)
    return math.log1p(2 * float(np.sum(np.exp(-c * k * k))))


lines = []
log = lines.append
log("villaincont.py; numpy " + np.__version__ + "; command: python3 villaincont.py")
Ns = [8, 16, 32, 64, 128, 256, 512]
V0 = V1 = V2 = True
for gamma in [1.0, 2 * math.pi, 20.0]:
    for tau in [0.5, 1.0, 2.0]:
        lzi = log_photon_cont(tau) + 2 * math.log(sigma(tau * gamma / 2)) + math.log(sigma(2 * math.pi ** 2 * tau / gamma))
        errs, mons = [], []
        for N in Ns:
            n = int(round(tau * N)); beta = N / gamma
            lph = log_photon_lattice(N, n)
            lz = lph + 2 * math.log(sigma(n / (2 * beta))) + math.log(sigma(2 * math.pi ** 2 * beta * n / N ** 2))
            mon = N * N * n * log_theta0(math.pi ** 2 * beta / 6)
            errs.append(abs(lz - lzi)); mons.append(mon)
            if N == 512:
                rel = abs(lph - log_photon_cont(tau)) / max(abs(log_photon_cont(tau)), 1e-300)
                log(f"gamma={gamma:.4f} tau={tau}: photon log at N=512 {lph:.10f} vs continuum {log_photon_cont(tau):.10f} (rel {rel:.2e})")
                V0 &= rel < 1e-3
        log(f"gamma={gamma:.4f} tau={tau}: log z_inf={lzi:.10f}; |log zhat_N - log z_inf| = " + " ".join(f"{e:.2e}" for e in errs))
        log(f"   monopole bound log(1+E): " + " ".join(f"{m:.2e}" for m in mons))
        i32 = Ns.index(32)
        V1 &= all(errs[i + 1] < errs[i] for i in range(i32, len(Ns) - 1))
        i64 = Ns.index(64)
        V2 &= mons[-1] < 1e-20 and all(mons[i + 1] < mons[i] for i in range(i64, len(Ns) - 1))
for k, v in [("V0", V0), ("V1", V1), ("V2", V2)]:
    log(f"{k}: {'PASS' if v else 'FAIL'}")
with open(OUT, "x") as fh:
    fh.write("\n".join(lines) + "\n")
print("\n".join(lines))
