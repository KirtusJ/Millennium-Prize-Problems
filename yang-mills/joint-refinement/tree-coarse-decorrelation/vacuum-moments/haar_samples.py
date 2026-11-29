"""Independent Haar draws for the exact trace Gram calculation at beta zero."""

import argparse
import json
from pathlib import Path
import numpy as np
from pair_polynomial import Shape


def sample(dll):
    shape = Shape(2, dll)
    rng = np.random.default_rng(622113)
    rows = []
    for _ in range(32):
        u = rng.normal(size=(128, len(shape.keys), 4))
        u /= np.linalg.norm(u, axis=-1, keepdims=True)
        g, lap, gradient = shape.jets(u)
        rows.append(
            [np.mean(g * g), np.mean(np.square(gradient).sum(axis=(1, 2))), np.mean(lap * lap)]
        )
    return dict(
        seed=622113,
        batches=32,
        samples_per_batch=128,
        columns=["g2", "gradient2", "laplacian2"],
        rows=rows,
        mean=np.mean(rows, axis=0).tolist(),
        batch_se=(np.std(rows, axis=0, ddof=1) / np.sqrt(32)).tolist(),
    )


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("dll", type=Path)
    p.add_argument("output", type=Path)
    a = p.parse_args()
    if a.output.exists():
        p.error("Choose a fresh output")
    results = sample(a.dll)
    print(results["mean"], results["batch_se"])
    with a.output.open("x", encoding="utf8") as f:
        json.dump(results, f, indent=2)
        f.write("\n")
