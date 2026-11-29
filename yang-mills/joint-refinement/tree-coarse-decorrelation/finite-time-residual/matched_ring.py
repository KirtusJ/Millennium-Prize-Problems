"""Matched Wilson residual diagnostic on rectangular periodic four-tori. Requires NumPy."""
import argparse
import importlib.util
import json
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("g4_pilot", HERE.parent / "pilot.py")
pilot = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pilot)
mc = pilot.mc
mul, dag, sh = mc.qmul, mc.qdag, mc.sh
BETA = {5: 3.196581051, 10: 3.493705679}


def loop(U):
    return mul(mul(U[0], sh(U[1], 0, 1)), mul(dag(sh(U[0], 1, 1)), dag(U[1])))


def fields(U, r):
    p = loop(U)
    f = 1-p[..., 0]**2
    vec = p.copy()
    vec[..., 0] = 0
    if r == 2:
        for _ in range(2):
            for axis in (2, 1, 0):
                vec = (vec + mul(mul(U[axis], sh(vec, axis, 1)), dag(U[axis])))/2
    elif r != 1:
        raise ValueError("This test supports block sides 1 and 2")
    g = np.sum(vec[..., 1:]**2, axis=-1)
    return g-sh(g, 2, r), f-sh(f, 2, r), p[..., 0]


def tangent(h, u):
    return h - (h*u).sum(axis=-1, keepdims=True)*u


def derivative(U, h, w):
    factors = [U[0], sh(U[1], 0, 1), dag(sh(U[0], 1, 1)), dag(U[1])]
    changes = [h[0], sh(h[1], 0, 1), dag(sh(h[0], 1, 1)), dag(h[1])]
    dw = np.zeros_like(w)
    for i, delta in enumerate(changes):
        a, b, c, d = [delta if j == i else v for j, v in enumerate(factors)]
        dw += mul(mul(a, b), mul(c, d))[..., 0]
    return -2*w*dw


def residual_branches(U, r, beta):
    g, f, w = fields(U, r)
    time = U[3]
    prev = sh(time, 3, -1)
    hplus, hminus = [], []
    for axis in (0, 1):
        next_link = mul(mul(time, sh(U[axis], 3, 1)), dag(sh(time, axis, 1)))
        prev_link = mul(mul(dag(prev), sh(U[axis], 3, -1)), sh(prev, axis, 1))
        total = dag(mc.staple(U, axis))
        diff = next_link-prev_link
        hplus.append(tangent(total+diff, U[axis]))
        hminus.append(tangent(total-diff, U[axis]))
    def result(h):
        slope = derivative(U, h, w)
        return -f + beta*(slope-sh(slope, 2, r))/32
    return g, result(hplus), result(hminus)


def initialize(n, period, start, rng):
    dims = (n, n, n, period)
    U = np.zeros((4, *dims, 4))
    if start == "cold":
        U[..., 0] = 1
    else:
        U = rng.normal(size=U.shape)
        U /= np.linalg.norm(U, axis=-1, keepdims=True)
    count = 3 if any(s % 2 for s in dims) else 2
    index = np.indices(dims)
    color = np.zeros(dims, dtype=int)
    for axis, size in enumerate(dims):
        values = np.arange(size) % 2
        if size % 2:
            values[-1] = 2
        color += values[index[axis]]
    color %= count
    assert all(np.all(color != np.roll(color, 1, axis=i)) for i in range(4))
    return U, [color == i for i in range(count)]


def chain(n, period, start):
    beta = BETA[n]
    seed = 771351 + n*1000 + period*7 + int(start == "hot")
    rng = np.random.default_rng(seed)
    U, masks = initialize(n, period, start, rng)
    for _ in range(32):
        mc.sweep(U, beta, rng, masks, 1)
    batches = []
    for _ in range(4):
        row = []
        for _ in range(6):
            mc.sweep(U, beta, rng, masks, 1)
            g, up, um = residual_branches(U, n//5, beta)
            row.append([mc.plaquette(U), np.mean(g*g), np.mean(g*(up+um)),
                        np.mean(up*um), np.mean((g+up)*(g+um)),
                        np.mean(((g+up)**2+(g+um)**2)/2)])
        batches.append(np.mean(row, axis=0).tolist())
    checks = np.max(np.abs((U**2).sum(axis=-1)-1))
    assert checks < 1e-10
    return {"N": n, "period": period, "start": start, "beta": beta, "seed": seed,
            "burn": 32, "batches": batches, "sweeps_per_batch": 6,
            "columns": ["plaquette", "g2", "linear", "quadratic", "twin_unit", "single_square"]}


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("N", type=int, choices=BETA)
    p.add_argument("period", type=int)
    p.add_argument("start", choices=("hot","cold"))
    p.add_argument("output", type=Path)
    a = p.parse_args()
    if a.period not in (a.N, 2*a.N):
        p.error("Choose a period equal to N or 2N")
    if a.output.exists():
        p.error("Choose a fresh output path")
    out = chain(a.N, a.period, a.start)
    with a.output.open("xb") as output:
        output.write((json.dumps(out, indent=2)+"\n").encode())
    print(a.N, a.period, a.start, np.mean(out["batches"], axis=0))
