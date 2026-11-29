"""VERSION 2 of chessbound.py. Version 1 (kept, with chessbound_result.txt) met K0-K3, but its table T1 and its
expectation E1 used a wrong chessboard exponent: the plaquette lies in a face of the unit block, so each image
plaquette is hit by two blocks (four in 3+1), while there are V blocks. The correct bound is
P(s_p >= eta) <= exp(-beta eta/2) Z^(-1/V) in 2+1 and exp(-beta eta/4) Z^(-1/V) in 3+1 (version 1 had
exp(-beta eta) Z^(-2/V)). Changes, fixed before the first run of this version: claim (c), T1 and E1 use the correct
exponent, and c is re-optimised (c = 3/16 again in 2+1; c = 1/8 in 3+1). K0-K3 are unchanged. Found by the author
while writing the proof.

Large fields in SU(2) Wilson theory along the refinement in 2+1 dimensions (NOTE.md section 14, Lemma G.18).

Setting: periodic lattice N1 x N2 x N3, all sides even, V sites, 3V links, 3V plaquettes, weight
exp(-beta sum_p s_p), s_p = 1 - (1/2) Tr U_p in [0,2], Haar measure. For SU(2), (1/2) Tr U = cos(phi), phi in [0,pi],
Haar density of phi is (2/pi) sin(phi)^2. Claims of section 14:
 (a) Haar volume v(rho) of {phi <= rho} satisfies v(rho) >= (2/pi)(rho^3/3 - rho^5/15) for 0 <= rho <= 1.
 (b) If the four links of p have phi <= rho, then s_p <= 8 rho^2 (bi-invariant distance; 1 - cos x <= x^2/2).
 (c) Chessboard bound with site reflections (orbit of one plaquette orientation has V/2 elements):
     P(s_p >= eta) <= exp(-beta eta/2) Z^(-1/V),   Z >= v(rho)^(3V) exp(-24 V beta rho^2),
     so with rho^2 = c/beta, c = 3/16:  P(s_p >= eta) <= b(beta, eta) :=
       exp(-beta eta/2) exp(24 c) [ (2/pi)(rho^3/3)(1 - rho^2/5) ]^(-3).
 (d) Refinement beta = 4N/gamma on N x N x n, n = tau N: P(some plaquette has s_p >= eta) <= 3 V b with V = tau N^3
     (and 6 tau N^3 b on the doubled torus), which tends to 0.
PREDICATES (fixed before the first run).
 K0 control: the Haar density integrates to 1 (midpoint rule with 2e6 points, error < 1e-9, an error bound for the
    midpoint rule of a smooth periodic-type integrand on [0, pi] with second derivative <= 4/pi: (pi^3/24)(4/pi)/n^2).
 K1 (theorem (a)): for rho in a grid of 200 points of (0, 1], the integral v(rho) (midpoint, 1e5 points, error
    < 1e-9 by the same rule) is >= the lower bound.
 K2 (theorem (b)): for 200,000 random quadruples of SU(2) elements with phi <= rho (rho from {0.05, 0.2, 0.5, 1, 1.5}),
    s_p <= 8 rho^2 (relative 1e-12; rounding of 4 quaternion products).
 K3 hand value before the run: c = 3/16 gives exp(48c) = exp(9) = 8103.08 (to 1e-2).
 T1 (table, no predicate): for gamma in {0.5, 1, 2, 2 pi}, eta in {0.05, 0.2}, tau = 1: the smallest even N such
    that the bound on P(some rough plaquette) on the doubled torus is <= 0.01, and the value at that N.
 E1 (expectation, either outcome kept): in 3+1 dimensions at matched coupling beta = (11/(3 pi^2)) log N + 2.5, the
    same argument (with 6 links ... see section 14) gives no bound below 1 for any N <= 1e12 at eta <= 2.
Usage: python3 chessbound_v2.py OUT       (numpy only)"""
import sys, math
import numpy as np
rng = np.random.default_rng(20261129)
out = []
def say(x):
    out.append(x); print(x, flush=True)

# K0
n = 2_000_000; x = (np.arange(n) + 0.5)*math.pi/n
tot = (2/math.pi)*np.sin(x)**2; I0 = tot.sum()*math.pi/n
K0 = abs(I0 - 1) < 1e-9
say("K0 Haar density integrates to %.12f  %s" % (I0, "MET" if K0 else "FAILED"))

# K1
def v(rho, m=100_000):
    x = (np.arange(m) + 0.5)*rho/m
    return ((2/math.pi)*np.sin(x)**2).sum()*rho/m
def vlow(rho):
    return (2/math.pi)*(rho**3/3 - rho**5/15)
K1 = True; worst = 1e9
for rho in np.linspace(0.005, 1.0, 200):
    a, b = v(rho), vlow(rho); worst = min(worst, a - b)
    if a < b - 1e-9: K1 = False
say("K1 v(rho) >= (2/pi)(rho^3/3 - rho^5/15) on 200 points of (0,1]: min difference %.3e  %s" % (worst, "MET" if K1 else "FAILED"))

# K2
def qmul(a, b):
    a0, a1, a2, a3 = a.T; b0, b1, b2, b3 = b.T
    return np.stack([a0*b0 - a1*b1 - a2*b2 - a3*b3, a0*b1 + a1*b0 + a2*b3 - a3*b2,
                     a0*b2 - a1*b3 + a2*b0 + a3*b1, a0*b3 + a1*b2 - a2*b1 + a3*b0], 1)
def conj(a):
    return a*np.array([1, -1, -1, -1])
def rand_ball(m, rho):
    ax = rng.standard_normal((m, 3)); ax /= np.linalg.norm(ax, axis=1)[:, None]
    phi = rho*rng.random(m)**(1/3)
    return np.concatenate([np.cos(phi)[:, None], np.sin(phi)[:, None]*ax], 1)
K2 = True; worst2 = 0.0
for rho in (0.05, 0.2, 0.5, 1.0, 1.5):
    m = 40_000; U = [rand_ball(m, rho) for _ in range(4)]
    P = qmul(qmul(U[0], U[1]), qmul(conj(U[2]), conj(U[3])))
    s = 1 - P[:, 0]; r = (s/(8*rho**2)).max(); worst2 = max(worst2, r)
    if r > 1 + 1e-12: K2 = False
say("K2 s_p <= 8 rho^2 for 200,000 random quadruples: max ratio %.6f  %s" % (worst2, "MET" if K2 else "FAILED"))

# K3
c = 3/16
K3 = abs(math.exp(48*c) - 8103.08) < 1e-2
say("K3 exp(48 c) = %.4f  %s" % (math.exp(48*c), "MET" if K3 else "FAILED"))

def logb(beta, eta):
    rho = math.sqrt(c/beta)
    return -beta*eta/2 + 24*c - 3*math.log((2/math.pi)*(rho**3/3)*(1 - rho**2/5))

# T1
for gam in (0.5, 1.0, 2.0, 2*math.pi):
    for eta in (0.05, 0.2):
        N = 2
        while True:
            beta = 4*N/gam; tau = 1; lp = math.log(6*tau*N**3) + logb(beta, eta)
            if lp <= math.log(0.01): break
            N += 2
        say("T1 gamma %.4f eta %.2f: N = %d (beta = %.1f): bound on P(rough somewhere, doubled torus) = %.3e"
            % (gam, eta, N, 4*N/gam, math.exp(lp)))

# E1: 3+1 dimensions: 6V plaquettes, 4V links, orbit of one orientation V/2 (site reflections in the two
# directions normal to the plaquette move it by 2, in the two in-plane directions by 1): Z^(-2/V) with
# Z >= v^(4V) exp(-6 V beta 8 rho^2):  P(s_p >= eta) <= exp(-beta eta) exp(96 c') v^(-8), optimised c' = 8/32... use
# c' chosen to minimise 96 c' - 12 log c' : c' = 1/8.
cc = 1/8
def logb4(beta, eta):
    rho = math.sqrt(cc/beta)
    return -beta*eta/4 + 48*cc - 4*math.log((2/math.pi)*(rho**3/3)*(1 - rho**2/5))
best = min(math.log(12*Nn**4) + logb4((11/(3*math.pi**2))*math.log(Nn) + 2.5, 2.0) for Nn in [10**k for k in range(1, 13)])
E1 = best > 0
say("E1 3+1 at matched coupling, eta = 2: min over N = 10..1e12 of log(bound) = %.2f (no bound below 1: %s)" % (best, "held" if E1 else "did NOT hold"))
say("K0 %s  K1 %s  K2 %s  K3 %s" % tuple("MET" if v_ else "FAILED" for v_ in (K0, K1, K2, K3)) + "  E1 " + ("held" if E1 else "did NOT hold"))
open(sys.argv[1], 'x').write("\n".join(out) + "\n")
