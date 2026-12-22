"""Absolute row sums of the step-1 operator H = -Laplacian + Q*Q on Z^4 (periodic 8^4,
no twist; range is 2, so there is no wrap-around), grouped by base displacement j,
and the Combes-Thomas constants."""
import sys, itertools
import numpy as np
sys.path.insert(0, '../step')
from gauss import Qop, Qadj, shift
from scipy.optimize import brentq
sg = (1, 1, 1, 1); shape = (8, 8, 8, 8)
S = {}
for mu in range(4):
    for phi in (0, 1):
        best = {1: 0.0, 2: 0.0, 3: 0.0}
        for x in itertools.product((0, 1), repeat=4):     # one representative per block position
            e = np.zeros(shape); e[tuple(np.array(x) + 2)] = 1
            col = sum(2 * e - shift(e, d, 1, sg) - shift(e, d, -1, sg) for d in range(4)) + Qadj(Qop(e, mu, sg), mu, sg)
            xs = np.indices(shape)[phi]
            dj = np.abs(xs - (x[phi] + 2))
            for j in (1, 2, 3):
                best[j] = max(best[j], np.abs(col[dj == j]).sum())
        S[(mu, phi)] = best
        print(f"mu={mu} phi=x_{phi}: S_1={best[1]:.6f} S_2={best[2]:.6f} S_3={best[3]:.6f}")
S1 = max(s[1] for s in S.values()); S2 = max(s[2] for s in S.values()); S3 = max(s[3] for s in S.values())
c = 0.225
for theta in (0.5,):
    f = lambda eta: S1 * (np.exp(eta) - 1) + S2 * (np.exp(2 * eta) - 1) + S3 * (np.exp(3 * eta) - 1) - theta * c
    eta = brentq(f, 1e-9, 2)
    print(f"c = {c}, theta = {theta}: eta = {eta:.5f}, K = 1/((1-theta)c) = {1/((1-theta)*c):.4f}")
    eta_r = np.floor(eta * 1e4) / 1e4
    print(f"  check at eta = {eta_r}: eps = {f(eta_r) + theta*c:.6f} <= {theta*c}")
