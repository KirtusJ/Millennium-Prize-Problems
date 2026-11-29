"""Measure one Gram coordinate at common physical lag L/5 on fixed-period tori.

Call with SIDE and ROLE (train, hot, cold), then with 'report'.
The stored rows are whole configurations with Euclidean time along the last axis.
"""
from pathlib import Path
import sys
import numpy as np
from pilot import gram_coordinate, initialize, mc

BASE = Path(__file__).resolve().parent
ROLES = ("train", "cold", "hot")


def sample(n, role):
    beta = {5: 3.196581051, 10: 3.493705679}[n]
    seed = 284000 + n + 100*ROLES.index(role)
    links, rng, masks = initialize(n, "cold" if role == "train" else role, seed)
    rows = []
    for sweep in range(96 + 128):
        mc.sweep(links, beta, rng, masks, 1)
        if sweep >= 96:
            rows.append(gram_coordinate(links, n//5))
    assert np.isfinite(rows).all() and np.max(np.abs(rows)) <= 1.+1.e-12
    assert np.max(abs(np.sum(links**2, axis=-1)-1)) < 1.e-10
    np.savez_compressed(BASE/f"resolution-{n}-{role}.npz", gram=rows,
                        beta=beta, seed=seed, burn=96, n=n, lag=n//5)


def table(values, cuts, lag):
    labels = np.searchsorted(cuts, values, side="right")
    m = len(cuts)+1
    counts = np.bincount((m*labels + np.roll(labels, -lag, axis=1)).ravel(),
                         minlength=m*m).reshape(m, m)
    joint = (counts+counts.T)/(2*counts.sum())
    pi = joint.sum(axis=1)
    assert np.min(pi) > 0
    matrix = joint/np.sqrt(np.outer(pi, pi))
    eig = np.linalg.eigvalsh(matrix)
    assert abs(eig[-1]-1.) < 1.e-10
    return np.trace(matrix), eig[-2], eig[0], int(round(np.min(pi)*counts.sum()))


def report():
    for n in (5, 10):
        train = np.load(BASE/f"resolution-{n}-train.npz")["gram"]
        print("side", n, "training rms", np.sqrt(np.mean(train**2)))
        for role in ("cold", "hot"):
            values = np.load(BASE/f"resolution-{n}-{role}.npz")["gram"]
            for cells in (2, 4, 8):
                cuts = np.quantile(train, np.arange(1, cells)/cells)
                trace, top, low, occupancy = table(values, cuts, n//5)
                split = [table(v, cuts, n//5)[1] for v in np.array_split(values, 2)]
                print(n, role, cells, *(f"{s:.4f}" for s in (trace, top, low, *split)), occupancy)


if __name__ == "__main__":
    if sys.argv[1:] == ["report"]:
        report()
    else:
        sample(int(sys.argv[1]), sys.argv[2])
