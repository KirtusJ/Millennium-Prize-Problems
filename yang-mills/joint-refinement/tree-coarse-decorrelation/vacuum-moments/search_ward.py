"""Find a finite set of currents whose exact residual has small Chebyshev l1 norm."""

import argparse
import json
from pathlib import Path

import numpy as np
from scipy.sparse import coo_matrix, diags
from scipy.sparse.linalg import lsmr
from ward import F, HERE, ZERO, labels, observable, outward, replay, ward


def search(row, degrees):
    tilt = tuple(map(F, row["tilts"]))
    obs = observable(row)
    for n in degrees:
        cols = [(k, i) for k in labels(n) for i in range(4)]
        keys = set(labels(n + 2)) | set(obs)
        keys = sorted(keys - {ZERO})
        idx = {k: i for i, k in enumerate(keys)}
        data, ri, ci = [], [], []
        for j, (k, i) in enumerate(cols):
            for t, v in ward(k, i, tilt).items():
                if t != ZERO:
                    ri.append(idx[t])
                    ci.append(j)
                    data.append(float(v))
        mat = coo_matrix((data, (ri, ci)), shape=(len(keys), len(cols))).tocsc()
        scale = np.maximum(1.0, np.sqrt(np.asarray(mat.power(2).sum(axis=0)).ravel()))
        rhs = np.array([float(obs.get(k, 0)) for k in keys])
        sol = lsmr(mat @ diags(1 / scale), rhs, atol=1e-13, btol=1e-13, maxiter=2000)
        coeff = sol[0] / scale
        denom = 10**12
        current = [
            [*k, i, int(round(v * denom))] for (k, i), v in zip(cols, coeff) if round(v * denom)
        ]
        cert = dict(max_test_degree=n, denominator=denom, currents=current)
        lo, hi = replay(row, cert)
        print(n, len(current), outward(lo, hi), flush=True)
        if lo > 0 or hi < 0:
            cert["exact_interval"] = [str(lo), str(hi)]
            return cert
    raise ValueError("No signed certificate at the prescribed degrees")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("output", type=Path)
    p.add_argument("--degrees", type=int, nargs="+", default=[4, 6, 8, 10, 12])
    a = p.parse_args()
    if a.output.exists():
        p.error("Choose a fresh output")
    rows = json.loads((HERE / "pair-polynomials.json").read_bytes())
    found = {}
    for name, row in rows.items():
        print(name, flush=True)
        found[name] = search(row, a.degrees)
    with a.output.open("x", encoding="utf8") as f:
        json.dump(found, f, separators=(",", ":"))
        f.write("\n")
