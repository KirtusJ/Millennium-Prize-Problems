"""Pinned conditional Wilson chains for 48- and 156-link blocks, with paired branch marks."""
import argparse
import json
from pathlib import Path
import sys

import numpy as np
from outer_scan import flat, interior
from islands import HERE, Shape, BETA
from shape_trial import branches, ring

sys.path.insert(0, str(HERE.parent / "vacuum-128"))
from conditional_block import fixture


def run(dll, background_name):
    shape = Shape(2, dll)
    beta = float(BETA)
    background = {"flat": flat, "interior": interior, "aligned": flat}[background_name]
    origin = np.zeros((1, 4), dtype=int)
    cases = []
    for scope_index, scope in enumerate(("outer", "full")):
        if background_name == "aligned" and scope != "full":
            continue
        for start_index, start in enumerate(("centre", "hot")):
            U, _, masks = fixture(shape)
            if background_name == "aligned":
                from aligned_challenge import boundary
                for key, direction in boundary().items():
                    U[(*key, 1)] = U[(*key, 2)] = [0,direction,0,0]
            for key in np.ndindex(3, 10, 10, 10):
                U[(*key, 0, 0)] = background(key)
            updates = []
            for axis, group in enumerate(masks):
                for mask in group:
                    if scope == "outer":
                        mask[:, :, 1:4, :] = False
                        mask[:, :, 5:, :] = False
                        if axis == 2:
                            continue
                    if mask.any():
                        updates.append((axis, mask))
            offset = {"flat": 0, "interior": 100, "aligned": 200}[background_name]
            seed = 294811 + offset + 10 * scope_index + start_index
            rng = np.random.default_rng(seed)
            size = sum(int(mask.sum()) for _, mask in updates)
            assert size == (48 if scope == "outer" else 156)
            if start == "hot":
                for axis, mask in updates:
                    q = rng.normal(size=(int(mask.sum()), 4))
                    U[axis, mask] = q / np.linalg.norm(q, axis=1, keepdims=True)
            rows = []
            for step in range(32 + 6 * 8):
                for axis, mask in updates:
                    ring.mc.heatbath(U, axis, mask, beta, rng)
                for axis, mask in updates:
                    ring.mc.overrelax(U, axis, mask)
                if step >= 32:
                    _, dp, dm, energy = branches(U, origin, shape, beta)
                    assert abs(dp[0] - dm[0]) < 1e-11
                    A = float(dp[0] * dm[0])
                    B = float(energy[0])
                    rows.append([B, A, 256 * B - A])
            batches = np.mean(np.asarray(rows).reshape(6, 8, 3), axis=1)
            print(background_name, scope, start, batches[:, 2].mean(), flush=True)
            cases.append(dict(scope=scope, start=start, active_links=size, seed=seed,
                              batches=batches.tolist(), measurements=rows))
    return dict(background=background_name, beta=beta, warmup=32, batch_length=8,
                columns=["gradient_squared", "branch_product", "scaled_gain"], cases=cases)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("library", type=Path)
    parser.add_argument("background", choices=("flat", "interior", "aligned"))
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    if args.output.exists():
        parser.error("Choose a fresh output")
    result = run(args.library, args.background)
    with args.output.open("x", encoding="utf8") as handle:
        json.dump(result, handle, indent=2)
        handle.write("\n")
