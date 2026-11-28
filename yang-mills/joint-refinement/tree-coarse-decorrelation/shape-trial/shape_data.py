"""Generate matched Wilson snapshots for the shape residual. Each run needs a new directory."""
import argparse
import importlib.util
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("matched_ring", HERE.parent/"finite-time-residual/matched_ring.py")
ring = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ring)
BETA = ring.BETA
BURN, BATCHES, WIDTH, ORIGINS = 32, 4, 6, 96


def seed(n, period, start):
    return 3817200 + 1000*n + 7*period + int(start == "hot")


def generate(n, period, start, root, seed_offset=0):
    target = root/f"{n}-{period}-{start}"
    target.mkdir(parents=True, exist_ok=False)
    rng = np.random.default_rng(seed(n,period,start)+seed_offset)
    U, masks = ring.initialize(n,period,start,rng)
    for step in range(BURN+BATCHES*WIDTH):
        ring.mc.sweep(U,BETA[n],rng,masks,1)
        if step >= BURN:
            assert np.max(np.abs(np.sum(U*U,axis=-1)-1)) < 1e-10
            np.save(target/f"{step-BURN:02d}.npy",U,allow_pickle=False)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("root",type=Path)
    p.add_argument("start",choices=("cold","hot"))
    args = p.parse_args()
    for n in BETA:
        for period in (n,2*n):
            generate(n,period,args.start,args.root)
