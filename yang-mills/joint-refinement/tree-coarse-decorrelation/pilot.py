"""One prespecified binary coordinate of the root-tree observation on a periodic Wilson torus.

python -B pilot.py 5 cold     # or 5 hot, 10 cold, 10 hot
Each JSON line gives eight successive measurements, using every Euclidean time origin.
"""
import importlib.util
import itertools
import json
import sys
from pathlib import Path

import numpy as np

source = Path(__file__).resolve().parents[2] / "z4/reviews/r9-mc/mc.py"
spec = importlib.util.spec_from_file_location("z4_wilson", source)
mc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mc)


def walk(links, start, offset):
    n = links.shape[1]
    site = list(start)
    transport = np.zeros((n, 4))
    transport[:, 0] = 1.
    for axis, distance in enumerate(offset):
        for _ in range(distance):
            transport = mc.qmul(transport, links[(axis, *site)])
            site[axis] = (site[axis]+1) % n
    return site, transport


def average(links, field, start, r):
    total = np.zeros_like(field[0, 0, 0])
    offsets = list(itertools.product(range(r), repeat=3))
    for u in offsets:
        y, first = walk(links, start, u)
        for v in offsets:
            z, second = walk(links, y, v)
            path = mc.qmul(first, second)
            total += mc.qmul(mc.qmul(path, field[tuple(z)]), mc.qdag(path))
    return total/r**6


def gram_coordinate(links, r):
    # Spatial xy plaquettes with the real part set to zero.
    ux, uy = links[:2]
    field = mc.qmul(mc.qmul(ux, mc.sh(uy, 0, 1)),
                    mc.qmul(mc.qdag(mc.sh(ux, 1, 1)), mc.qdag(uy)))
    field[..., 0] = 0.
    root = (0, 0, 0)
    anchor, connector = walk(links, root, (r, 0, 0))
    left = average(links, field, root, r)
    local = average(links, field, anchor, r)
    right = mc.qmul(mc.qmul(connector, local), mc.qdag(connector))
    return np.sum(left[:, 1:]*right[:, 1:], axis=-1)


def signed_coordinate(links, r):
    return gram_coordinate(links, r) > 0.


def initialize(n, start, seed):
    assert start in ("hot", "cold")
    rng = np.random.default_rng(seed)
    shape = (4, n, n, n, n, 4)
    if start == "cold":
        links = np.zeros(shape)
        links[..., 0] = 1.
    else:
        links = rng.normal(size=shape)
        links /= np.linalg.norm(links, axis=-1, keepdims=True)
    # Correct periodic coloring also on odd sides. Same-direction links of a
    # single colour share no plaquette, so the simultaneous heat baths commute.
    colors = np.arange(n) % 2
    color_count = 2 if n % 2 == 0 else 3
    if n % 2:
        colors[-1] = 2
    palette = sum(colors[axis] for axis in np.indices((n,)*4)) % color_count
    assert all(np.all(palette != np.roll(palette, 1, axis=i)) for i in range(4))
    masks = [palette == i for i in range(color_count)]
    return links, rng, masks


def run(n, start):
    beta = {5: 3.196581051, 10: 3.493705679}[n]
    seed = 2026112800+n+(100 if start == "hot" else 0)
    links, rng, masks = initialize(n, start, seed)
    burn, batches, width = 48, 8, 8
    for _ in range(burn):
        mc.sweep(links, beta, rng, masks, 1)
    r = n//5
    for batch in range(batches):
        counts = np.zeros((2, 2), dtype=int)
        plaq = []
        for _ in range(width):
            mc.sweep(links, beta, rng, masks, 1)
            signs = signed_coordinate(links, r).astype(int)
            np.add.at(counts, (signs, np.roll(signs, -r)), 1)
            plaq.append(mc.plaquette(links))
        assert counts.sum() == width*n and counts[0, 1] == counts[1, 0]
        assert np.max(abs(np.sum(links**2, axis=-1)-1)) < 1.e-10
        print(json.dumps(dict(n=n, beta=beta, start=start, seed=seed, batch=batch,
                              r=r, k=r, counts=counts.tolist(), plaq=np.mean(plaq))), flush=True)


if __name__ == "__main__":
    run(int(sys.argv[1]), sys.argv[2])
