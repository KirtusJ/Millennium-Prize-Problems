"""T1 (block fluctuation covariances) and T2 (last-scale floor) for N = 2^n."""
import sys, json, itertools, time
import numpy as np
from gauss import *

def fit(prof):
    r = np.arange(len(prof))
    ok = (r >= 2) & (r <= len(prof) - 4) & (prof > 1e-12 * prof[0])
    rr, lp = r[ok], np.log(prof[ok])
    if len(rr) < 3:
        return float('nan')
    return float(-np.polyfit(rr, lp, 1)[0])

Ns = [int(a) for a in sys.argv[1].split(',')]
Bg = int(sys.argv[2])
tag = sys.argv[3]
kmin = int(sys.argv[4]) if len(sys.argv) > 4 else 1
res = []
for N in Ns:
    n = int(np.log2(N))
    for k in range(kmin, n):
        t0 = time.time()
        for colour in (1, 2, 3):
            for mu in range(4):
                G, Gk, sg = step_objects(N, Bg, k, colour, mu)
                profs = []
                for x0 in itertools.product((0, 1), repeat=4):
                    v = fluct_column(G, Gk, sg, mu, x0)
                    assert np.abs(v.imag).max() < 1e-10
                    profs.append(base_profile(v, x0))
                profs = np.array(profs)
                env = profs.max(axis=0)
                res.append(dict(N=N, k=k, colour=colour, mu=mu, delta=fit(env),
                                C00=float(env[0]), prof=env.tolist(),
                                Gk_max=float(Gk.max()), Gk_min=float(Gk.min())))
        rows = [r for r in res if r['N'] == N and r['k'] == k]
        print(f"N={N:3d} step k={k} (scale {k-1}->{k}, fibre {N//2**(k-1)}->{N//2**k}): "
              f"delta min {min(r['delta'] for r in rows):.4f} max {max(r['delta'] for r in rows):.4f}; "
              f"sup C(x,x) {max(r['C00'] for r in rows):.5f}; floor of Delta^(k) = 1/max Gamma_k = {1/max(r['Gk_max'] for r in rows):.5f}; "
              f"{time.time()-t0:.0f}s", flush=True)
json.dump(res, open(f"t1_{tag}.json", "w"))
