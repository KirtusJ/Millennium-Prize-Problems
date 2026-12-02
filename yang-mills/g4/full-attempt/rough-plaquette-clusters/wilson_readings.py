"""Small fixed-volume SU(2) checks of the unflowed plaquette geometry."""
from itertools import combinations, product
from pathlib import Path
import argparse
import json
import os
import sys
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["OMP_NUM_THREADS"] = "1"
import numpy as np

YM = next(p for p in Path(__file__).resolve().parents if p.name == "yang-mills")
sys.path.insert(0, str(YM/"z4/reviews/r11-match"))
import ym

BETA = {6: 3.276133577, 8: 3.399810242}
THRESHOLDS = (0.5, 1.0, 1.5)
AXES = tuple(range(4))
PLANES = tuple(combinations(AXES, 2))


def neighbor_table(n):
    sites = np.arange(n**4, dtype=np.int32).reshape((n,)*4)
    return np.stack([np.roll(sites, shift, axis=AXES).ravel()
                     for shift in product((-1,0,1), repeat=4) if any(shift)], axis=1)


def largest(marked, neighbors):
    remaining = marked.ravel().copy()
    maximum = 0
    for root in np.flatnonzero(remaining):
        if not remaining[root]:
            continue
        remaining[root] = False
        stack = [root]
        size = 0
        while stack:
            vertex = stack.pop()
            size += 1
            adjacent = neighbors[vertex]
            fresh = adjacent[remaining[adjacent]]
            remaining[fresh] = False
            stack.extend(fresh)
        maximum = max(maximum, size)
    return maximum


def cells_from_faces(faces):
    marked = np.zeros_like(next(iter(faces.values())), dtype=bool)
    for plane, field in faces.items():
        alpha, gamma = (i for i in AXES if i not in plane)
        for i,j in product((0,-1),repeat=2):
            marked |= np.roll(field,(i,j),axis=(alpha,gamma))
    return marked


def measure(U, neighbors):
    fields = {ij: 1-ym.plaq_field(U,*ij)[...,0] for ij in PLANES}
    assert all(np.isfinite(s).all() and -1e-12 <= s.min() and s.max() <= 2+1e-12
               for s in fields.values())
    out = {}
    for eta in THRESHOLDS:
        flags = {ij: s>=eta for ij,s in fields.items()}
        cells = cells_from_faces(flags)
        rough = int(sum(np.count_nonzero(v) for v in flags.values()))
        count = int(cells.sum())
        assert count <= 4*rough and rough <= 6*count
        out[str(eta)] = dict(rough_faces=rough, bad_cells=count, max_component=largest(cells,neighbors))
    return dict(mean_action_density=float(np.mean([s.mean() for s in fields.values()])),
                max_action=float(max(s.max() for s in fields.values())),
                weakest_xy_slice_max=float(fields[1,2].max(axis=(1,2,3)).min()), threshold=out)


def run(n,start):
    seed = 572800 + 100*n + (start=="hot")
    rng = np.random.default_rng(seed)
    U = ym.cold_start(n) if start=="cold" else ym.hot_start(n,rng)
    masks, neigh = ym.parity_masks(n), neighbor_table(n)
    rows = []
    for sweep in range(1,65):
        ym.sweep(U,BETA[n],rng,masks,0)
        if sweep>32 and sweep%8==0:
            rows.append(dict(sweep=sweep,**measure(U,neigh)))
    return dict(n=n,beta=BETA[n],start=start,seed=seed,burn=32,stride=8,measurements=rows)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use assertions for the geometry checks.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("n", type=int, choices=BETA)
    parser.add_argument("start", choices=("cold","hot"))
    args = parser.parse_args()
    print(json.dumps(run(args.n,args.start),indent=2))
