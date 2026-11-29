"""Bounded ell=2 diagnostic of the local slab insertion in the matched periodic Wilson law."""
from pathlib import Path
import sys
import json
import os
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["OMP_NUM_THREADS"] = "1"
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from wilson_readings import BETA, ym

UNIT = np.eye(4, dtype=int)
ID = np.array([1., 0., 0., 0.])
mul, dag = ym.qmul, ym.qdag


def product3(a, b, c):
    return mul(mul(a, b), c)


def face_weights(U, anchors, side, beta, dirs):
    """All five closed-block staples for each of the two perturbed links."""
    n = U.shape[1]
    def link(mu, delta):
        where = (anchors + delta) % n
        return U[(mu, *where.T)]
    paths = []
    line = ID
    for x in range(3):
        off = x*UNIT[1]
        paths.append(product3(line, link(2, off), link(3, off+UNIT[2])))
        if x < 2:
            line = mul(line, link(1, off))
    logw = np.zeros(dirs.shape[:-1])
    for x in range(2):
        p = x*UNIT[1] + UNIT[2] + UNIT[3]
        old = link(1, p)
        framed = product3(paths[x], old, dag(paths[x+1]))
        vec = framed[:, 1:]
        length = np.linalg.norm(vec, axis=1, keepdims=True)
        principal = vec * np.arctan2(length, framed[:, :1]) / np.where(length == 0, 1., length)
        moved = ym.qexp(principal[:, None, :] + dirs/np.sqrt(beta))
        new = product3(dag(paths[x])[:, None, :], moved, paths[x+1][:, None, :])
        staples = np.zeros_like(old)
        for nu, sign in ((0, side), (2, 1), (2, -1), (3, 1), (3, -1)):
            if sign == 1:
                staples += product3(link(nu, p+UNIT[1]), dag(link(1, p+UNIT[nu])), dag(link(nu, p)))
            else:
                q = p-UNIT[nu]
                staples += product3(dag(link(nu, q+UNIT[1])), dag(link(1, q)), link(nu, q))
        logw += beta*mul(new-old[:, None, :], staples[:, None, :])[..., 0]
    return np.exp(logw)


def directions(rng, count):
    sample = rng.normal(size=(count, 12, 3))
    sample /= np.linalg.norm(sample, axis=-1, keepdims=True)
    return np.concatenate((sample, -sample), axis=1)


def invariances():
    n = 6
    beta = BETA[n]
    rng = np.random.default_rng(829571)
    anchors = rng.integers(n, size=(15, 4))
    dirs = directions(rng, len(anchors))
    cold = face_weights(ym.cold_start(n), anchors, 1, beta, dirs)
    expected = np.exp(10*beta*(np.cos(1/np.sqrt(beta))-1))
    np.testing.assert_allclose(cold, expected, rtol=3e-13, atol=0)
    U = ym.hot_start(n, rng)
    w = face_weights(U, anchors, 1, beta, dirs)
    reflect = (-np.arange(n)) % n
    V = U[:, reflect].copy()
    V[0] = dag(U[0, (reflect-1) % n])
    at = anchors.copy()
    at[:, 0] *= -1
    rw = face_weights(V, at, -1, beta, dirs)
    h = ym.hot_start(n, rng)[0]
    for mu in range(4):
        V[mu] = product3(h, U[mu], dag(np.roll(h, -1, axis=mu)))
    h0 = h[tuple(anchors.T)][:, None, :]
    pure = np.concatenate((np.zeros_like(dirs[..., :1]), dirs), axis=-1)
    transported = product3(h0, pure, dag(h0))[..., 1:]
    gw = face_weights(V, anchors, 1, beta, transported)
    for other in (rw, gw):
        np.testing.assert_allclose(w, other, rtol=5e-12, atol=0)
    return dict(hot_directions_tested=w.size, cold_exact=float(expected),
                reflected_relative_error=float(np.max(abs(rw/w-1))),
                gauge_relative_error=float(np.max(abs(gw/w-1))))


def stream(n, start):
    seed = 459205 + 10*n + int(start=="hot")
    dynam = np.random.default_rng(seed)
    obs = np.random.default_rng(seed+10000)
    U = ym.cold_start(n) if start=="cold" else ym.hot_start(n,dynam)
    masks = ym.parity_masks(n)
    rows = []
    for sweep in range(1,65):
        ym.sweep(U,BETA[n],dynam,masks,0)
        if sweep <= 32 or sweep % 4:
            continue
        anchors = obs.integers(n, size=(128, 4))
        lower = face_weights(U, anchors, 1, BETA[n], directions(obs,len(anchors))).mean(axis=1)
        for m in (2, 4):
            upper = face_weights(U, anchors+m*UNIT[0], -1, BETA[n],
                                 directions(obs,len(anchors))).mean(axis=1)
            rows.append(dict(sweep=sweep, m=m, lower=float(lower.mean()), upper=float(upper.mean()),
                             joint=float(np.mean(lower*upper)), largest_single=float(max(lower.max(),upper.max()))))
    ratios = {}
    for m in (2,4):
        subset = [r for r in rows if r["m"]==m]
        def avg(key):
            return np.mean([r[key] for r in subset])
        ratios[str(m)] = float(avg("joint")/(avg("lower")*avg("upper")))
    return dict(n=n, beta=BETA[n], start=start, seed=seed, observable_seed=seed+10000,
                anchors_per_reading=128, antipodal_pairs_per_face=12, ell=2, burn=32, stride=4,
                readings=rows, estimated_ratios=ratios)


if __name__ == "__main__":
    if len(sys.argv)==1:
        print(json.dumps(invariances(),indent=2))
    else:
        n, start = int(sys.argv[1]), sys.argv[2]
        assert n in BETA and start in ("cold","hot")
        print(json.dumps(stream(n,start),indent=2))
