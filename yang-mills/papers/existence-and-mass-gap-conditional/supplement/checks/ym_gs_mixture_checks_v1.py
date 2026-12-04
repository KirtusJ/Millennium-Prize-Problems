#!/usr/bin/env python3
"""Mixture checks computed on the actual quotient, for Propositions 5.9 and 5.10 of the paper
"Existence and mass gap for four-dimensional quantum Yang-Mills theory: givens, stipulations,
and conditional theorems".  These checks test formulas on finite models.  They prove nothing.

Why this file exists (4 December 2026).  A review (GPTAuditor 2, YM2-U01, comment 7426278386 on
pull request 77 of the repository) found that predicates P4(b)-(d) of ym_gs_checks_v2.py did not do
what their description said: the program concatenated the eigenvalues supplied for each phase
instead of computing the spectrum of the mixture from its Gram matrix, and it counted distinct
eigenvalues, which cannot measure the dimension of a kernel.  The finding is correct.  Version 2
and its result are kept unchanged; P4(a) there (the variance identity) is unaffected.  This program
replaces P4(b)-(d).  Controls M1 to M3 are the reviewer's.

Usage:  python3 ym_gs_mixture_checks_v1.py OUTDIR
Writes OUTDIR/ym_gs_mixture_checks_result.json and refuses to overwrite it.
Seed 20261204 (numpy default_rng).  Requires numpy only.

MODEL.  A common real space V = R^d, a unit u, a generator K with K u = 0 and tau_t = exp(-tK),
and for each phase a positive semi-definite matrix Q with form B(f,g) = f^T Q g.  The Hilbert space
of a form is V modulo the null space of Q.  With Q = U L U^T on its range, the transfer operator
for t = 1 is P = L^(-1/2) U^T Q exp(-K) U L^(-1/2); the Hamiltonian is -log P; dim ker H is the
number of eigenvalues of P within 1e-8 of 1; the mass is -log of the largest other eigenvalue.
The mixture has Q = sum of w_xi Q_xi.  Nothing is read from the eigenvalues used to build a model.

PREDICATES (fixed before the first run; tolerance 1e-8 relative: double precision, with the
change of basis S chosen with condition number at most 4):
M0 hypothesis, tested for every phase of every model before anything else: Q is symmetric positive
   semi-definite, Q exp(-K) is symmetric, u^T Q u = 1, K u = 0, and P has spectrum in [0,1].  The
   number of phases that qualify is reported and must be all of them.
M1 control: V = R^4, Q1 = diag(1,1,0,0), Q2 = diag(0,0,1,1), K = diag(0,2,0,2), u = (1,0,1,0),
   weights (1/2,1/2).  Each phase: dim ker H = 1, mass 2.  Mixture: rank 4, dim ker H = 2.
M2 control: the same with Q2 = Q1.  Mixture: rank 2, dim ker H = 1.
M3 control: V = R^3, K = diag(0,2,3), u = e_0, Q1 = diag(1,1,0), Q2 = diag(1,0,1), weights
   (1/2,1/2).  The forms differ, the expectations agree.  Mixture: dim ker H = 1, mass 2.
M4 the old oracle must fail on M1: counting distinct eigenvalues equal to 0 in the concatenated
   list gives 1, which differs from the kernel dimension 2 found in M1.
M5 random models, family A (60 models): d = 9, K = S diag(0,0,0,e_1..e_6) S^(-1), e_i in [0.5,4]
   distinct, u = S e_0, four phases with weights (0.4,0.3,0.3,0); each phase is rank one on the
   zero eigenspace of K (unique vacuum, its own expectation functional) and has random
   non-negative weights, at least one zero, on the other levels; the phase of weight zero has
   all its mass on a level lower than every level of the other phases.
   (a) Proposition 5.9: the mass of the mixture equals the least mass among the phases of
       positive weight, each mass computed from that phase's own quotient.
   (b) Proposition 5.10, identity (5.6): for 20 random f per model, with L(f) = f^T Q exp(-TK) f
       at T = 400, L(f) - (u^T Q f)^2 equals the weighted variance of the phases' expectations.
   (c) Proposition 5.10, consequence: the expectations of the positive-weight phases differ, and
       dim ker H of the mixture is > 1 in every model.
M6 random models, family B (60 models): as family A but all phases share one expectation
   functional and differ on the other levels.
   (a) as M5(a);  (c) dim ker H of the mixture is exactly 1 in every model, and the phases' forms
       are pairwise different (largest entrywise difference > 1e-3).
"""
import sys, os, json
import numpy as np

TOL = 1e-8

def expm_sym_like(K, t):
    w, V = np.linalg.eig(K)
    return (V @ np.diag(np.exp(-t * w)) @ np.linalg.inv(V)).real

def quotient(Q, K):
    lam, U = np.linalg.eigh((Q + Q.T) / 2)
    keep = lam > 1e-10 * lam.max()
    U = U[:, keep]; L = lam[keep]
    P = (U.T @ Q @ expm_sym_like(K, 1.0) @ U) / np.sqrt(np.outer(L, L))
    p = np.linalg.eigvalsh((P + P.T) / 2)
    ker = int(np.sum(p > 1 - TOL))
    rest = p[p <= 1 - TOL]
    mass = float(-np.log(rest.max())) if rest.size and rest.max() > 0 else float("inf")
    return {"rank": int(keep.sum()), "ker": ker, "mass": mass, "pmin": float(p.min()), "pmax": float(p.max())}

def hypothesis(Q, K, u):
    E = expm_sym_like(K, 1.0); s = np.abs(Q).max()
    q = quotient(Q, K)
    return bool(np.abs(Q - Q.T).max() <= TOL * s and np.linalg.eigvalsh((Q + Q.T) / 2).min() >= -TOL * s
                and np.abs(Q @ E - (Q @ E).T).max() <= TOL * s and abs(u @ Q @ u - 1) <= TOL
                and np.abs(K @ u).max() <= TOL * max(1.0, np.abs(K).max())
                and q["pmin"] >= -TOL and q["pmax"] <= 1 + TOL)

def control(Qs, K, u, w):
    hyp = all(hypothesis(Q, K, u) for Q in Qs)
    return hyp, [quotient(Q, K) for Q in Qs], quotient(sum(wi * Q for wi, Q in zip(w, Qs)), K)

def random_model(rng, same_expectation):
    d = 9
    O, _ = np.linalg.qr(rng.normal(size=(d, d))); S = O @ np.diag(rng.uniform(0.5, 2.0, d))
    Si = np.linalg.inv(S)
    e = np.sort(rng.uniform(0.5, 4.0, 6)); e[0] = e[1] - 0.25 * (e[1] - 0.5) - 0.05  # lowest level, reserved
    while np.min(np.diff(e)) < 0.02:
        e = np.sort(rng.uniform(0.5, 4.0, 6)); e[0] = e[1] - 0.25 * (e[1] - 0.5) - 0.05
    D = np.diag(np.concatenate([[0, 0, 0], e])); K = S @ D @ Si; u = S[:, 0].copy()
    w = [0.4, 0.3, 0.3, 0.0]; Qs = []; c0 = np.concatenate([[1.0], rng.normal(size=2)])
    for x in range(4):
        c = c0 if same_expectation else np.concatenate([[1.0], rng.normal(size=2)])
        C = np.zeros((d, d)); C[:3, :3] = np.outer(c, c)
        lv = np.zeros(6)
        if x < 3:
            on = rng.choice(np.arange(1, 6), size=int(rng.integers(2, 5)), replace=False)
            lv[on] = rng.uniform(0.3, 2.0, on.size)            # level 0 (lowest) never used by these
        else:
            lv[0] = rng.uniform(0.3, 2.0)                       # weight-zero phase: lowest level only
        C[3:, 3:] = np.diag(lv); Qs.append(Si.T @ C @ Si)
    return Qs, K, u, w, S

def family(rng, same_expectation, nmodels):
    r = {"models": nmodels, "phases_qualified": 0, "a_mass": True, "b_variance": True, "c_kernel": True,
         "worst_mass_rel": 0.0, "worst_variance_abs": 0.0, "kernel_dims": {}, "min_form_difference": float("inf"),
         "min_expectation_difference": float("inf")}
    for _ in range(nmodels):
        Qs, K, u, w, S = random_model(rng, same_expectation)
        r["phases_qualified"] += sum(hypothesis(Q, K, u) for Q in Qs)
        Qm = sum(wi * Q for wi, Q in zip(w, Qs)); qm = quotient(Qm, K)
        ph = [quotient(Q, K) for Q in Qs]
        if any(p["ker"] != 1 for p in ph): r["a_mass"] = False
        want = min(p["mass"] for p, wi in zip(ph, w) if wi > 0)
        rel = abs(qm["mass"] - want) / want; r["worst_mass_rel"] = max(r["worst_mass_rel"], rel)
        if rel > 1e-7: r["a_mass"] = False
        if not ph[3]["mass"] < want: r["a_mass"] = False       # the excluded phase really is lighter
        ET = expm_sym_like(K, 400.0)
        for _ in range(20):
            f = S @ rng.normal(size=9)
            X = np.array([u @ Q @ f for Q in Qs]); mean = float(np.dot(w, X))
            lhs = f @ Qm @ ET @ f - (u @ Qm @ f) ** 2; rhs = float(np.dot(w, (X - mean) ** 2))
            err = abs(lhs - rhs) / max(1.0, abs(rhs)); r["worst_variance_abs"] = max(r["worst_variance_abs"], err)
            if err > 1e-7: r["b_variance"] = False
        funcs = np.array([u @ Q for Q, wi in zip(Qs, w) if wi > 0])
        r["min_expectation_difference"] = min(r["min_expectation_difference"],
                                               float(np.abs(funcs - funcs[0]).max()))
        r["min_form_difference"] = min(r["min_form_difference"],
                                       min(float(np.abs(Qs[i] - Qs[j]).max()) for i in range(3) for j in range(i)))
        k = qm["ker"]; r["kernel_dims"][str(k)] = r["kernel_dims"].get(str(k), 0) + 1
        if same_expectation and k != 1: r["c_kernel"] = False
        if not same_expectation and k <= 1: r["c_kernel"] = False
    r["hypothesis_all"] = r["phases_qualified"] == 4 * nmodels
    if same_expectation:
        r["c_kernel"] = bool(r["c_kernel"] and r["min_form_difference"] > 1e-3
                             and r["min_expectation_difference"] < 1e-9)
    else:
        r["c_kernel"] = bool(r["c_kernel"] and r["min_expectation_difference"] > 1e-6)
    return r

def main():
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "ym_gs_mixture_checks_result.json")
    if os.path.exists(path): sys.exit("refusing to overwrite " + path)
    rng = np.random.default_rng(20261204); R = {"seed": 20261204, "numpy": np.__version__}
    d1 = np.diag([1., 1, 0, 0]); d2 = np.diag([0., 0, 1, 1]); K4 = np.diag([0., 2, 0, 2]); u4 = np.array([1., 0, 1, 0])
    h1, ph1, m1 = control([d1, d2], K4, u4, [.5, .5])
    h2, ph2, m2 = control([d1, d1], K4, u4, [.5, .5])
    K3 = np.diag([0., 2, 3]); u3 = np.array([1., 0, 0])
    h3, ph3, m3 = control([np.diag([1., 1, 0]), np.diag([1., 0, 1])], K3, u3, [.5, .5])
    R["M1"] = {"hypothesis": h1, "phases": ph1, "mixture": m1}
    R["M2"] = {"hypothesis": h2, "phases": ph2, "mixture": m2}
    R["M3"] = {"hypothesis": h3, "phases": ph3, "mixture": m3}
    old_oracle = int(np.sum(np.unique(np.array([0., 2, 0, 2])) == 0))
    R["M4"] = {"old_oracle_kernel": old_oracle, "true_kernel": m1["ker"]}
    R["M5"] = family(rng, False, 60); R["M6"] = family(rng, True, 60)
    P = {"M0": bool(h1 and h2 and h3 and R["M5"]["hypothesis_all"] and R["M6"]["hypothesis_all"]),
         "M1": bool(all(p["ker"] == 1 and abs(p["mass"] - 2) < 1e-9 for p in ph1) and m1["rank"] == 4 and m1["ker"] == 2),
         "M2": bool(m2["rank"] == 2 and m2["ker"] == 1),
         "M3": bool(m3["ker"] == 1 and abs(m3["mass"] - 2) < 1e-9 and abs(ph3[1]["mass"] - 3) < 1e-9),
         "M4": bool(old_oracle == 1 and m1["ker"] == 2),
         "M5a": R["M5"]["a_mass"], "M5b": R["M5"]["b_variance"], "M5c": R["M5"]["c_kernel"],
         "M6a": R["M6"]["a_mass"], "M6c": R["M6"]["c_kernel"]}
    R["predicates"] = P; R["all_hold"] = all(P.values())
    with open(path, "x") as fh:
        fh.write(json.dumps(R, indent=1, sort_keys=True) + "\n"); fh.flush(); os.fsync(fh.fileno())
    print(json.dumps(P), R["all_hold"]); sys.exit(0 if R["all_hold"] else 1)

if __name__ == "__main__":
    main()
