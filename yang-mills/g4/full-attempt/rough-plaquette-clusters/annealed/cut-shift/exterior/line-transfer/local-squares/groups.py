"""Independent finite-geometry and noncommuting transport checks for the cut tree."""
from collections import defaultdict
from itertools import combinations, product
from pathlib import Path
import json
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from integrate import ID, dag, mul, np, rotate


def group(site, n, r):
    x, y, z = site
    if z >= n-r:
        return ("z", x, y)
    if y >= n-r:
        return ("y", x)
    return ("x", x >= n-r)


def path(site, n, local=False, radius=0):
    start = [0, 0, 0]
    first = 0
    if local:
        label = group(site, n, radius)
        first = {"x": 0, "y": 1, "z": 2}[label[0]]
        start[:first] = site[:first]
    edges = []
    for axis in range(first, 3):
        distance = site[axis]
        if local and axis == first and distance >= n-radius:
            distance -= n
        for _ in range(abs(distance)):
            if distance < 0:
                start[axis] = (start[axis]-1) % n
            edges.append(((axis, *start), distance < 0))
            if distance > 0:
                start[axis] = (start[axis]+1) % n
    assert tuple(start) == site
    return edges


def word(left, right):
    join = 0
    while join < min(len(left), len(right)) and left[join] == right[join]:
        join += 1
    return [(edge, not inverse) for edge, inverse in reversed(left[join:])] + right[join:]


def plaquette(site, axis, n):
    pos = list(site)
    px = pos.copy()
    px[0] = (px[0]+1) % n
    side = pos.copy()
    side[axis] = (side[axis]+1) % n
    return {(0, *pos), (axis, *px), (0, *side), (axis, *pos)}


def checks(n=12, radius=2):
    rng = np.random.default_rng(71103)
    links = rng.normal(size=(3,n,n,n,4))
    links /= np.linalg.norm(links, axis=-1, keepdims=True)
    def transport(edges):
        u = ID
        for e, inv in edges:
            u = mul(u, dag(links[e]) if inv else links[e])
        return u
    window = list(range(radius+1)) + list(range(n-radius,n))
    sites = list(product(window, repeat=3))
    paths = {v:path(v,n) for v in sites}
    near = {v:path(v,n,True,radius) for v in sites}
    def in_window(i):
        return i in window
    assert all(all(in_window(c) for c in e[1:]) for v in sites for e,_ in near[v])
    orig = defaultdict(lambda:np.zeros(3))
    local = defaultdict(lambda:np.zeros(3))
    for v in sites:
        g = group(v,n,radius)
        probe = rng.normal(size=3)
        orig[g] += rotate(transport(paths[v]),probe)
        local[g] += rotate(transport(near[v]),probe)
    error = max(abs(orig[g]@orig[g]-local[g]@local[g]) for g in orig)
    assert error < 2e-11
    different = same = incidences = 0
    nearest = n*3
    for a,b in combinations(sites,2):
        w = word(paths[a],paths[b])
        assert len(set(e for e,_ in w)) == len(w)
        if group(a,n,radius) != group(b,n,radius):
            different += 1
            nearest = min(nearest,len(w))
            assert len(w) >= n-2*radius
        else:
            same += 1
            assert w == word(near[a],near[b])
        segments = []
        for e,inv in w:
            if not segments or (e[0],inv) != (segments[-1][0][0][0],segments[-1][0][1]):
                segments.append([])
            segments[-1].append((e,inv))
        assert len(segments) <= 5
        biggest = max(segments,key=len)
        for i,j in product((1,2),repeat=2):
            excluded = plaquette(a,i,n) | plaquette(b,j,n)
            selected = [e for e,_ in biggest if e not in excluded]
            assert len(selected) >= len(w)/5-8
            # Collinear geometric edges. Every elementary square has at most one of them.
            assert len({tuple(e[k] for k in range(1,4) if k != e[0]+1) for e in selected}) <= 1
            incidences += 1
    return dict(N=n,radius=radius,sites=len(sites),groups=len(orig),same=same,
                different=different,min_cross_distance=nearest,orientation_tests=incidences,
                noncommuting_square_error=float(error))


if __name__ == "__main__":
    print(json.dumps(checks(),indent=2))
