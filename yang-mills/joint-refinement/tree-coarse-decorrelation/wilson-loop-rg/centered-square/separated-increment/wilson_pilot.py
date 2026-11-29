"""Bounded fixed-box pilot at two program couplings. Run one full chain per call."""
import json
import os
from pathlib import Path
import sys

os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["OMP_NUM_THREADS"] = "1"
import numpy as np

ym_root = next(p for p in Path(__file__).resolve().parents if p.name == "yang-mills")
sys.path.insert(0, str(ym_root / "z4" / "reviews" / "r11-match"))
import ym

COUPLINGS = {5: 3.196581051, 10: 3.493705679}
BURN, BLOCKS, STRIDE = 32, 8, 3


def update_masks(shape):
    # A wrapped odd cycle is not bipartite. Give its last site a third color.
    modulus = 3 if any(n % 2 for n in shape) else 2
    colors = np.zeros(shape, dtype=np.int8)
    for axis, n in enumerate(shape):
        line = np.arange(n, dtype=np.int8) % 2
        if n % 2:
            line[-1] = 2
        dims = [1]*4
        dims[axis] = n
        colors += line.reshape(dims)
    colors %= modulus
    assert all(np.all(colors != np.roll(colors, 1, axis)) for axis in range(4))
    return [colors == i for i in range(modulus)]


def straight(links, axis, m):
    line = links.copy()
    for j in range(1, m):
        line = ym.qmul(line, ym.sh(links, axis, j))
    return line


def orient(bottom, right, left, top):
    return (ym.qmul(bottom,right)*ym.qmul(left,top)).sum(axis=-1)


def square(U, m):
    hx = straight(U[1],1,m)
    hy = straight(U[2],2,m)
    return orient(hx,ym.sh(hy,1,m),hy,ym.sh(hx,2,m))


def mean_link(staple, beta):
    # (I_2(k)/I_1(k))/|staple| times its quaternion conjugate, k=beta*|staple|.
    # The two positive Bessel series have finite limits at zero.
    a = (beta**2/4)*np.sum(staple**2,axis=-1)
    if np.any(a>111):
        raise ValueError("Bessel tail bound only calibrated through k^2/4=111.")
    t1 = np.ones_like(a)
    t2 = t1.copy()
    z1, z2 = t1.copy(), t2.copy()
    for j in range(1,49):
        t1 *= a/(j*(j+1))
        t2 *= a/(j*(j+2))
        z1 += t1
        z2 += t2
    return ym.qdag(staple)*(beta/4*z2/z1)[...,None]


def multihit_square(U, beta, m):
    # Four estimators, each integrating only one complete side of the target.
    hx,hy = straight(U[1],1,m),straight(U[2],2,m)
    right,top = ym.sh(hy,1,m),ym.sh(hx,2,m)
    mx = straight(mean_link(ym.staple(U,1,range(4)),beta),1,m)
    my = straight(mean_link(ym.staple(U,2,range(4)),beta),2,m)
    total = orient(mx,right,hy,top) + orient(hx,ym.sh(my,1,m),hy,top)
    total += orient(hx,right,my,top) + orient(hx,right,hy,ym.sh(mx,2,m))
    return total/4


def sym_shift(q, lag):
    return (np.roll(q, lag, 0) + np.roll(q, -lag, 0))/2


def measure(U, m, beta):
    q = square(U, m)
    # Spatial Wilson flow before forming the observation, s_phys=R^2/16.
    s = m*m/16
    flow = ym.flow(U, [s], 1/32)[2]
    f = square(flow, m)
    change = sym_shift(q, m) - sym_shift(q, 2*m)
    q_hit = multihit_square(U,beta,m)
    hit_change = sym_shift(q_hit,m) - sym_shift(q_hit,2*m)
    # Translation around the time circle makes the sum of change exactly zero.
    assert abs(float(change.mean())) < 2e-14
    assert np.max(np.abs(f)) <= 1+2e-12
    return dict(plaquette=float(ym.mean_plaq(U)), thin=float(q.mean()), flowed=float(f.mean()),
                flowed_second=float((f*f).mean()), bare_drop=float(((q-1)*change).mean()),
                bare_mixed=float(((f-1)*change).mean()), hit_drop=float(((q-1)*hit_change).mean()),
                hit_mixed=float(((f-1)*hit_change).mean()))


def chain(n, start):
    m = n//5
    seed = {5: 470501, 10: 471001}[n] + int(start=="hot")
    rng = np.random.default_rng(seed)
    shape = (2*n,n,n,n)
    U = np.zeros((4,*shape,4))
    U[..., 0] = 1
    if start=="hot":
        U = rng.normal(size=U.shape)
        U /= np.linalg.norm(U,axis=-1,keepdims=True)
    masks = update_masks(shape)
    blocks = []
    for step in range(1, BURN + BLOCKS*STRIDE + 1):
        ym.sweep(U, COUPLINGS[n], rng, masks, 0)
        if step > BURN and (step-BURN) % STRIDE == 0:
            blocks.append(measure(U, m, COUPLINGS[n]))
    return dict(n=n, temporal_sites=2*n, side_links=m, beta=COUPLINGS[n], start=start,
                seed=seed, discarded_sweeps=BURN, separation_sweeps=STRIDE, observations=blocks)


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    n, start = int(sys.argv[1]), sys.argv[2]
    if n not in COUPLINGS or start not in ("cold","hot"):
        raise ValueError("Use spatial side 5 or 10 and start cold or hot.")
    print(json.dumps(chain(n, start), indent=2))
