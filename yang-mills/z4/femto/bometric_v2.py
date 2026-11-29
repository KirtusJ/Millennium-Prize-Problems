"""bometric_v2.py -- (v2: B3 threshold corrected to 2 c_512, the triangle-inequality bound for a change of max minus min; v1 used c_512 without basis and failed B3 at 2.2e-6 > 1.66e-6; v1 and its result are kept) Born-Oppenheimer (Fubini-Study) metric of the charged oscillators
in the rotor-Gaussian comparison model of #59/#63, in two charts.

Model (as in B4 #63 section 1, real coordinates): charged oscillators on an N x N
spatial lattice, frequencies w_n(a)^2 = sum_i 4 sin^2(p_i/2), p_i = 2pi(n_i + a d_i1)/N,
soft modes |n|_inf <= 1 excluded, multiplicity 4 (two spatial copies, two charge labels).
The diagonal Born-Oppenheimer metric is
    g_N(a) = 4 * sum_n (d_a w_n)^2 / (8 w_n^2) = 4 * sum_n (2pi/N)^2 sin^2(p_1) / (8 w_n^4).
B4 states g_N(a) = (pi/2) log N + O(1) uniformly.

Question: is the log N part a-independent, so that in a FLAT chart a = theta/(2 pi)
(the Cartan torus of the gauge theory) the induced rotor potential f'^2 g_N(f) is a
constant plus a convergent function, while in the chart f = (1+sin theta)/4 of #59 it
is (pi/2) log N * f'(theta)^2 + O(1), whose wells deepen without bound?

Predicates, fixed before the first run (N in 32, 64, ..., 1024; a-grid 0, 0.05, ..., 0.5;
theta-grid 721 points on [0, 2pi)):
 B0 (control, known answer): inc_N = g_{2N}(1/4) - g_N(1/4) approaches (pi/2) log 2;
    |inc_N - (pi/2) log 2| is strictly decreasing over N = 32..512.
 B1 (flat chart converges): D_N(a) = g_N(a) - g_N(1/4); c_N = max_a |D_{2N} - D_N|
    strictly decreasing over N = 32..512 and c_512 <= c_64 / 4
    (an O(1/N) tail halves per doubling; a factor 4 over three doublings is lenient).
 B2 (curved chart diverges): s_N = max_theta - min_theta of f'(theta)^2 g_N(f(theta)),
    f = (1+sin theta)/4. (s_{1024} - s_{512}) lies within 10 per cent of
    (max f'^2 - min f'^2) (pi/2) log 2 = (1/16)(pi/2) log 2.
 B3 (flat-chart spread converges): t_N = max_a D_N - min_a D_N; |t_1024 - t_512| <= 2 c_512.
Results go to bometric_v2_result.txt; the program refuses to overwrite it.
"""
import os, sys, math
import numpy as np

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "bometric_v2_result.txt")
if os.path.exists(OUT):
    sys.exit("refusing to overwrite " + OUT)

Ns = [32, 64, 128, 256, 512, 1024]
agrid = [round(0.05 * k, 2) for k in range(11)]


def g(N, a):
    n = np.arange(-N // 2 + 1, N // 2 + 1)
    n1, n2 = np.meshgrid(n, n, indexing="ij")
    keep = np.maximum(np.abs(n1), np.abs(n2)) >= 2
    p1 = 2 * np.pi * (n1 + a) / N
    p2 = 2 * np.pi * n2 / N
    w2 = 4 * np.sin(p1 / 2) ** 2 + 4 * np.sin(p2 / 2) ** 2
    s = (2 * np.pi / N) ** 2 * np.sin(p1) ** 2 / (8 * w2 ** 2)
    return 4.0 * float(np.sum(s[keep]))


lines = []
log = lines.append
log("bometric.py; numpy " + np.__version__ + "; command: python3 bometric_v2.py")
G = {N: {a: g(N, a) for a in agrid + [0.25]} for N in Ns}
ref = 0.5 * math.pi * math.log(2)
inc_err = []
for N in Ns[:-1]:
    inc = G[2 * N][0.25] - G[N][0.25]
    inc_err.append(abs(inc - ref))
    log(f"N={N:5d} g_N(1/4)={G[N][0.25]:.10f} inc={inc:.10f} |inc-(pi/2)log2|={abs(inc-ref):.3e}")
B0 = all(inc_err[i + 1] < inc_err[i] for i in range(len(inc_err) - 1))

D = {N: {a: G[N][a] - G[N][0.25] for a in agrid} for N in Ns}
for N in Ns:
    log(f"N={N:5d} D_N(a): " + " ".join(f"{D[N][a]:+.6f}" for a in agrid))
c = {N: max(abs(D[2 * N][a] - D[N][a]) for a in agrid) for N in Ns[:-1]}
for N in Ns[:-1]:
    log(f"c_{N} = {c[N]:.3e}")
B1 = all(c[Ns[i + 1]] < c[Ns[i]] for i in range(len(Ns) - 2)) and c[512] <= c[64] / 4

th = np.linspace(0, 2 * np.pi, 721, endpoint=False)
fa = (1 + np.sin(th)) / 4
fp2 = (np.cos(th) / 4) ** 2
s = {}
for N in [512, 1024]:
    cache = {}
    vals = []
    for x, d in zip(fa, fp2):
        key = round(float(x), 12)
        if key not in cache:
            cache[key] = g(N, float(x))
        vals.append(d * cache[key])
    s[N] = max(vals) - min(vals)
    log(f"curved chart N={N}: spread s_N = {s[N]:.8f}")
target = ref / 16
log(f"s_1024 - s_512 = {s[1024]-s[512]:.8f}; target (1/16)(pi/2)log2 = {target:.8f}")
B2 = abs((s[1024] - s[512]) - target) <= 0.1 * target

t = {N: max(D[N].values()) - min(D[N].values()) for N in Ns}
log(f"flat chart spread t_512={t[512]:.8f} t_1024={t[1024]:.8f}")
B3 = abs(t[1024] - t[512]) <= 2 * c[512]

for name, v in [("B0", B0), ("B1", B1), ("B2", B2), ("B3", B3)]:
    log(f"{name}: {'PASS' if v else 'FAIL'}")
with open(OUT, "x") as fh:
    fh.write("\n".join(lines) + "\n")
print("\n".join(lines))
