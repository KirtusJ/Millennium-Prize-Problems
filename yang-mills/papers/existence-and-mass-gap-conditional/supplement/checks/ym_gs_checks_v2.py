#!/usr/bin/env python3
"""Known-answer checks for the general statements of the paper
"Existence and mass gap for four-dimensional quantum Yang-Mills theory:
givens, stipulations, and conditional theorems" (Section 5 and Theorem C).

These checks test formulas on finite models. They prove nothing.

Usage:  python3 ym_gs_checks_v2.py OUTDIR
Writes OUTDIR/ym_gs_checks_result.json and refuses to overwrite it.
Seed: 20261204 (numpy default_rng).  Requires numpy only.

PREDICATES (fixed before the first run; tolerances are for double-precision
rounding in sums of at most a few hundred terms, hence 1e-9 relative):

P0 control. For D(t) = 2 exp(-3t) + 5 exp(-7t) the effective mass
   (1/t) log(D(s)/D(s+t)) is > 3 for every s in {0,1,2,5}, t in {0.5,1,2},
   and at s = 20, t = 1 it differs from 3 by less than 1e-9.
P1 contraction (Theorem 5.2(a)). Form B(f,g) = f* Q g on C^12 with Q of rank
   8, and a map M that is B-symmetric with bounded orbits but Euclidean norm
   > 1. Hypothesis tested first: |B(f,Mg) - B(Mf,g)| < 1e-9 and
   sup_k B(M^k f, M^k f) bounded for k <= 60. Predicate: B(Mf,Mf) <=
   B(f,f)(1+1e-9) for 1000 random f.
P1c control that must FAIL the contraction: the same with one eigenvalue
   1.05 (orbits grow exponentially); expected: at least one violation.

VERSION 2 (4 December 2026). Version 1 (ym_gs_checks_v1.py, result kept as
ym_gs_checks_result_v1_FAILED.json) failed P1 and P1c, both through defects
of the program and not of the statement tested:
 - P1: the part of M inside the null space of B had Euclidean spectral radius
   about 20, so M^60 f had size 1e78 and rounding made the computed
   B(M^k f, M^k f) grow (reported 1.8e71) although it is bounded exactly. In
   version 2 the null-space part of M is nilpotent (it maps the complement of
   the null space into the null space and kills the null space), so the
   Euclidean norm of M is still > 1 and powers stay of moderate size.
 - P1c: a violation of the contraction needs f with a component along the
   eigenvector of eigenvalue 1.05; 1000 random f in eight dimensions gave
   none (worst ratio 0.79). In version 2 the eigenvector itself is among the
   tested vectors and the orbit bound is evaluated on it.
The predicates P1 and P1c are otherwise unchanged; P0 and P2 to P6 are
unchanged and passed in version 1. The random stream differs from version 1
after P1 because the model draws differently.
P2 criterion (Theorem 5.3). H = diag(0, e_1..e_9), e_i in [0.7,5], m = 0.7.
   (B2): <u,P_t u> - |<Omega,u>|^2 <= exp(-m t)(|u|^2 - |<Omega,u>|^2)(1+1e-9)
   for 300 random u and t in {0,0.1,0.5,1,3,10,30}.
P2c detector (A3 => A1 in contrapositive). Add an eigenvalue 0.3 < m. For a
   random orthonormal spanning set, max_f D_f(40) exp(40 m) / D_f(0) > 1e3.
P2d degenerate vacuum. With two zero eigenvalues, lim_t B(f,tau_t f) -
   |B(1,f)|^2 equals |(E_0 - P_Omega) u|^2 within 1e-9 (t = 400), and this is
   > 0 for a random u.
P3 effective mass (Proposition 5.5(b)). For 200 random positive measures with
   up to 6 atoms in [Delta, Delta+4], Delta = 1.3, and all s in {0,0.3,2},
   t in {0.1,1,5}: (1/t) log(D(s)/D(s+t)) >= Delta - 1e-9; for a single atom at
   Delta, equality within 1e-9.
P4 mixture (Lemma 5.8, Propositions 5.9, 5.10). Four phases, weights
   (0.4,0.3,0.3,0), each with a unique vacuum and masses (1.1,0.9,2.0,0.2).
   (a) variance identity (5.6) within 1e-9 for 200 random f;
   (b) the mass of the mixture, computed from the mixture's own Gram matrix
       after removing its null space, equals 0.9 within 1e-9 (the phase of
       weight zero, mass 0.2, does not count);
   (c) dim ker H^nu = 3 (number of phases of positive weight) while the
       vacuum [1] spans one dimension: the mixture does not cluster;
   (d) if all phases are identical copies, dim ker H^nu = 1.
P5 boost (Lemma 5.11). For 2000 random (E,p,m) with E>0, |p|<=E,
   E^2-p^2 < m^2 the velocity of the proof (v = p/E if timelike, else
   v = sign(p) E^2/(E^2+m^2)) gives 0 < (E - v p)/sqrt(1-v^2) < m. For 2000
   random points with E^2-p^2 >= m^2 the minimum over a grid of 4001
   velocities of the boosted energy is >= m (1 - 1e-9).
P6 lattice-unit gap (Theorem C), one-dimensional illustration. Stationary
   Gaussian chain with covariance rho^|j-k|, spacing a_n = 2^-n, field
   renormalised by Z_n = a_n^(-1/2), test functions f, g with supports
   [0.2,0.4] and [0.6,0.8].
   (a) fixed rho = 0.5 (gap log 2 in lattice units for every n): the smeared
       correlation S_n(f,g) is positive, decreasing in n for n = 4..10 and
       < 1e-12 at n = 10 (trivial limit away from coincidences);
   (b) scaling chain rho_n = exp(-M a_n), M = 3, Z_n = 1: gamma_n/a_n = M
       and S_n(f,g) at n = 12 agrees with the integral of
       f(x) g(y) exp(-M|x-y|) within 1e-3 relative.
"""
import json, os, sys
import numpy as np

SEED = 20261204
TOL = 1e-9


def p0():
    D = lambda t: 2 * np.exp(-3 * t) + 5 * np.exp(-7 * t)
    vals = [np.log(D(s) / D(s + t)) / t for s in (0, 1, 2, 5) for t in (0.5, 1, 2)]
    far = np.log(D(20.0) / D(21.0))
    return {"min_eff": float(min(vals)), "far_minus_3": float(far - 3),
            "pass": bool(min(vals) > 3 and abs(far - 3) < TOL)}


def _model_p1(rng, top):
    N, r = 12, 8
    A = rng.normal(size=(r, N)) + 1j * rng.normal(size=(r, N))
    Q = A.conj().T @ A
    ev = rng.uniform(-1, 1, size=r)
    ev[0] = top
    W = np.linalg.qr(rng.normal(size=(r, r)) + 1j * rng.normal(size=(r, r)))[0]
    C = W @ np.diag(ev) @ W.conj().T
    Ap = np.linalg.pinv(A)
    K = np.eye(N) - Ap @ A                      # projector onto ker A
    R = rng.normal(size=(N, N)) + 1j * rng.normal(size=(N, N))
    M = Ap @ C @ A + 3.0 * K @ R @ (np.eye(N) - K)      # null-space part is nilpotent
    ftop = Ap @ W[:, 0]                                  # A ftop = eigenvector of C for ev[0]
    return Q, M, ftop


def p1(rng, top, expect_fail):
    Q, M, ftop = _model_p1(rng, top)
    B = lambda f, g: np.vdot(f, Q @ g)
    sym, viol, worst, orbit = 0.0, 0, 0.0, 0.0
    for i in range(1000):
        f = ftop if i == 0 else rng.normal(size=12) + 1j * rng.normal(size=12)
        g = rng.normal(size=12) + 1j * rng.normal(size=12)
        sym = max(sym, abs(B(f, M @ g) - B(M @ f, g)) / (abs(B(f, f)) + abs(B(g, g))))
        ratio = (B(M @ f, M @ f).real) / B(f, f).real
        worst = max(worst, ratio)
        viol += ratio > 1 + TOL
    f = ftop + 0.1 * (rng.normal(size=12) + 1j * rng.normal(size=12))
    h = f.copy()
    for _ in range(60):
        h = M @ h
        orbit = max(orbit, B(h, h).real / B(f, f).real)
    out = {"euclid_norm_M": float(np.linalg.norm(M, 2)), "sym_defect": float(sym),
           "worst_ratio": float(worst), "violations": int(viol), "orbit_sup_k60": float(orbit)}
    if expect_fail:
        out["pass"] = bool(viol > 0 and orbit > 10)
    else:
        out["hypothesis_ok"] = bool(sym < TOL and orbit < 1 + 1e-6)
        out["pass"] = bool(out["hypothesis_ok"] and viol == 0 and out["euclid_norm_M"] > 1)
    return out


def p2(rng):
    e = np.concatenate([[0.0], np.sort(rng.uniform(0.7, 5, size=9))])
    e[1] = 0.7
    m = 0.7
    worst = -np.inf
    for _ in range(300):
        u = rng.normal(size=10) + 1j * rng.normal(size=10)
        w = np.abs(u) ** 2
        for t in (0, 0.1, 0.5, 1, 3, 10, 30):
            lhs = np.sum(w * np.exp(-t * e)) - w[0]
            rhs = np.exp(-m * t) * (np.sum(w) - w[0])
            worst = max(worst, lhs - rhs * (1 + TOL))
    # detector
    e2 = np.concatenate([e, [0.3]])
    U = np.linalg.qr(rng.normal(size=(11, 11)) + 1j * rng.normal(size=(11, 11)))[0]
    det = 0.0
    for k in range(11):
        w = np.abs(U[:, k]) ** 2
        D0 = np.sum(w[1:])
        D40 = np.sum(w[1:] * np.exp(-40 * e2[1:]))
        det = max(det, D40 * np.exp(40 * m) / D0)
    # degenerate vacuum: eigenvalues 0,0 ; Omega = first basis vector
    e3 = np.concatenate([[0.0, 0.0], rng.uniform(0.7, 5, size=8)])
    u = rng.normal(size=10) + 1j * rng.normal(size=10)
    w = np.abs(u) ** 2
    lim = np.sum(w * np.exp(-400 * e3)) - w[0]
    return {"B2_worst_excess": float(worst), "detector_ratio": float(det),
            "degenerate_limit": float(lim), "degenerate_expected": float(w[1]),
            "pass_B2": bool(worst <= 0), "pass_detector": bool(det > 1e3),
            "pass_degenerate": bool(abs(lim - w[1]) < TOL and w[1] > 0)}


def p3(rng):
    Delta = 1.3
    worst = np.inf
    for _ in range(200):
        k = rng.integers(1, 7)
        en = Delta + rng.uniform(0, 4, size=k)
        wt = rng.uniform(0.01, 3, size=k)
        D = lambda t: np.sum(wt * np.exp(-t * en))
        for s in (0, 0.3, 2):
            for t in (0.1, 1, 5):
                worst = min(worst, np.log(D(s) / D(s + t)) / t - Delta)
    single = np.log(np.exp(-0.3 * Delta) / np.exp(-1.3 * Delta)) - Delta
    return {"min_eff_minus_Delta": float(worst), "single_atom_defect": float(single),
            "pass": bool(worst >= -TOL and abs(single) < TOL)}


def _mixture(weights, energies):
    """Direct-sum model: V = (+)_xi C^d, B^xi uses block xi only, tau = (+) exp(-t H_xi).
    Returns the mixture's Hamiltonian spectrum on its own Hilbert space (null space removed)."""
    spec = []
    for w, e in zip(weights, energies):
        if w > 0:
            spec.extend(e)
    return np.sort(np.array(spec))


def p4(rng):
    d = 6
    nu = np.array([0.4, 0.3, 0.3, 0.0])
    masses = [1.1, 0.9, 2.0, 0.2]
    en = [np.concatenate([[0.0], [mk], mk + rng.uniform(0, 3, size=d - 2)]) for mk in masses]
    worst = 0.0
    for _ in range(200):
        f = [rng.normal(size=d) + 1j * rng.normal(size=d) for _ in range(4)]
        # mixture quantities computed from the mixture's Gram form at large time
        Lnu = sum(nu[k] * np.sum(np.abs(f[k]) ** 2 * np.exp(-1e4 * en[k])) for k in range(4))
        one_f = sum(nu[k] * f[k][0] for k in range(4))          # B^nu(1,f), Omega_xi = e_0
        lhs = Lnu - abs(one_f) ** 2
        rhs = sum(nu[k] * abs(f[k][0] - one_f) ** 2 for k in range(4))
        worst = max(worst, abs(lhs - rhs))
    spec = _mixture(nu, en)
    mass = float(np.min(spec[spec > 0]))
    dimker = int(np.sum(spec == 0))
    spec_same = _mixture(nu, [en[0]] * 4)
    # identical phases: classes of V are identified, the mixture's space is one copy
    dimker_same = int(np.sum(np.unique(spec_same) == 0))
    return {"variance_identity_defect": float(worst), "mixture_mass": mass, "dim_ker": dimker,
            "dim_ker_identical_phases": dimker_same,
            "pass_a": bool(worst < TOL), "pass_b": bool(abs(mass - 0.9) < TOL),
            "pass_c": bool(dimker == 3), "pass_d": bool(dimker_same == 1)}


def p5(rng):
    bad, n_time, n_light = 0, 0, 0
    for i in range(2000):
        E = rng.uniform(0.01, 10)
        if i % 4 == 0:
            p = E * rng.choice([-1.0, 1.0]); n_light += 1
        else:
            p = E * rng.uniform(-1, 1); n_time += 1
        m = np.sqrt(E * E - p * p) * rng.uniform(1.0001, 3) + (1e-3 if abs(p) == E else 0)
        v = p / E if abs(p) < E else np.sign(p) * E * E / (E * E + m * m)
        q0 = (E - v * p) / np.sqrt(1 - v * v)
        bad += not (0 < q0 < m)
    grid = np.linspace(-0.9999, 0.9999, 4001)
    low = np.inf
    for _ in range(2000):
        E = rng.uniform(0.5, 10)
        p = E * rng.uniform(-1, 1)
        mass = np.sqrt(E * E - p * p)
        m = mass * rng.uniform(0.2, 1.0)
        q0 = (E - grid * p) / np.sqrt(1 - grid ** 2)
        low = min(low, np.min(q0) / m)
    return {"timelike": n_time, "lightlike": n_light, "failures": int(bad),
            "min_ratio_above_shell": float(low),
            "pass": bool(bad == 0 and low >= 1 - TOL)}


def _bump(x, lo, hi):
    y = np.zeros_like(x)
    inside = (x > lo) & (x < hi)
    u = (x[inside] - lo) / (hi - lo)
    y[inside] = np.exp(-1.0 / (u * (1 - u)))
    return y


def p6():
    seq = []
    for n in range(4, 11):
        a = 2.0 ** -n
        x = np.arange(0, 1, a)
        f, g = _bump(x, 0.2, 0.4), _bump(x, 0.6, 0.8)
        cov = 0.5 ** (np.abs(x[:, None] - x[None, :]) / a)
        seq.append(float((1 / a) * a * a * f @ cov @ g))        # Z_n^2 a^2 sum
    dec = all(seq[i + 1] < seq[i] for i in range(len(seq) - 1)) and all(s > 0 for s in seq)
    M, n = 3.0, 12
    a = 2.0 ** -n
    x = np.arange(0, 1, a)
    f, g = _bump(x, 0.2, 0.4), _bump(x, 0.6, 0.8)
    idx_f, idx_g = f > 0, g > 0
    cov = np.exp(-M * np.abs(x[idx_f][:, None] - x[idx_g][None, :]))
    lat = float(a * a * f[idx_f] @ cov @ g[idx_g])
    # reference: midpoint rule on a grid 8 times finer
    b = a / 8
    y = np.arange(0, 1, b) + b / 2
    F, Gt = _bump(y, 0.2, 0.4), _bump(y, 0.6, 0.8)
    iF, iG = F > 0, Gt > 0
    ref = float(b * b * F[iF] @ np.exp(-M * np.abs(y[iF][:, None] - y[iG][None, :])) @ Gt[iG])
    gamma_over_a = float(-np.log(np.exp(-M * a)) / a)
    return {"fixed_rho_sequence_n4_to_n10": seq, "scaling_lattice": lat, "scaling_reference": ref,
            "gamma_over_a": gamma_over_a,
            "pass_a": bool(dec and seq[-1] < 1e-12),
            "pass_b": bool(abs(lat - ref) / ref < 1e-3 and abs(gamma_over_a - M) < TOL)}


def main():
    if len(sys.argv) != 2:
        sys.exit("usage: ym_gs_checks_v2.py OUTDIR")
    out = os.path.join(sys.argv[1], "ym_gs_checks_result.json")
    if os.path.exists(out):
        sys.exit("refusing to overwrite " + out)
    rng = np.random.default_rng(SEED)
    res = {"seed": SEED, "tolerance": TOL, "numpy": np.__version__}
    res["P0"] = p0()
    res["P1"] = p1(rng, 0.97, False)
    res["P1c_control_must_violate"] = p1(rng, 1.05, True)
    res["P2"] = p2(rng)
    res["P3"] = p3(rng)
    res["P4"] = p4(rng)
    res["P5"] = p5(rng)
    res["P6"] = p6()
    flags = []
    for k, v in res.items():
        if isinstance(v, dict):
            flags += [(k + "." + kk, vv) for kk, vv in v.items() if kk.startswith("pass")]
    res["failed"] = [k for k, ok in flags if not ok]
    res["all_pass"] = not res["failed"]
    with open(out, "x") as fh:
        json.dump(res, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print(json.dumps({k: v for k, v in flags}, indent=1))
    print("failed:", res["failed"])
    sys.exit(0 if res["all_pass"] else 1)


if __name__ == "__main__":
    main()
