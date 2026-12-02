"""Check midpoint-pivot geometry, gauge transports and SU(2) conditional integrations."""
from collections import defaultdict, deque
from itertools import combinations, product
import json
from pathlib import Path
import sys
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from subdivision import haar, inv, mul


def shift(x, axis, n):
    return tuple((v+(i == axis)) % n for i, v in enumerate(x))


def face(x, i, j, n):
    return ((x, i), (shift(x, i, n), j), (shift(x, j, n), i), (x, j))


def geometry(n):
    sites = list(product(range(n), repeat=3))
    marks = [x for x in sites if tuple(v % 2 for v in x) == (0, 0, 1)]
    pivots = {(x, 0) for x in marks}
    coarse = {(x, i) for x in sites for i in range(3)
              if all(x[j] % 2 == 0 for j in range(3) if j != i)}
    assert not coarse & pivots
    conflicts = defaultdict(set)
    spatial_faces = []
    for x in sites:
        for i, j in combinations(range(3), 2):
            f = face(x, i, j, n)
            spatial_faces.append(f)
            assert len(pivots.intersection(f)) <= 1
            for e in f:
                conflicts[e].update(set(f)-{e})
    tree = set()
    for z in range(1, n, 2):
        tree.update(((x, y, z), 1) for x in range(n) for y in range(n-1))
        tree.update(((x, 1, z), 0) for x in range(n-1))
    tree.update(((1, 1, z), 2) for z in range(1, n-1))
    initial = (((0, 0, 0), 0), ((1, 0, 0), 1), ((1, 1, 0), 2))
    assert not tree & (coarse | pivots) and not pivots.intersection(initial)
    adjacency = defaultdict(list)
    for e in tree:
        x, i = e
        y = shift(x, i, n)
        adjacency[x].append((y, e, 1))
        adjacency[y].append((x, e, -1))
    root = (1, 1, 1)
    paths = {root: []}
    queue = deque([root])
    while queue:
        x = queue.popleft()
        for y, e, sign in adjacency[x]:
            if y not in paths:
                paths[y] = paths[x]+[(e, sign)]
                queue.append(y)
    assert len(paths) == len(tree)+1 and set(paths) == set(adjacency)
    selected_max = 0
    for x, y in combinations(marks, 2):
        tail = {e for e, _ in paths[x]} ^ {e for e, _ in paths[y]}
        excluded = set(initial) | set(face(x, 0, 1, n)) | set(face(y, 0, 1, n))
        available = tail-excluded
        chosen = []
        for e in sorted(available):
            if not conflicts[e].intersection(chosen):
                chosen.append(e)
        distance = sum(min(abs(i-j), n-abs(i-j)) for i, j in zip(x, y))
        assert 13*len(chosen) >= len(available) >= distance-11
        selected_max = max(selected_max, len(chosen))
    stencils = 0
    if n % 4 == 0:
        bases = {x for x in marks if tuple(v % 4 for v in x) == (0, 0, 1)}
        marked = {(x, 0) for x in bases}
        for x in bases:
            for offset in product((0, 1), repeat=3):
                y = tuple((a+b) % n for a, b in zip(x, offset))
                hits = marked.intersection(face(y, 0, 1, n))
                assert hits == ({(x, 0)} if not any(offset) else set())
                stencils += 1
    rng = np.random.default_rng(293+n)
    links = {(x, i): haar(rng, ()) for x in sites for i in range(3)}
    gauges = {x: haar(rng, ()) for x in sites}
    changed = {(x, i): mul(mul(gauges[x], v), inv(gauges[shift(x, i, n)]))
               for (x, i), v in links.items()}

    def hol(word, field):
        out = np.array([1., 0., 0., 0.])
        for e, sign in word:
            out = mul(out, field[e] if sign == 1 else inv(field[e]))
        return out

    axis = np.array([0., 1., 0., 0.])
    new_axis = mul(mul(gauges[(0, 0, 0)], axis), inv(gauges[(0, 0, 0)]))
    err = 0.
    for x in marks:
        word = [(e, 1) for e in initial]+paths[x]
        loop = list(zip(face(x, 0, 1, n), (1, 1, -1, -1)))
        def value(field, h):
            tr = hol(word, field)
            v = mul(mul(inv(tr), h), tr)
            return np.dot(v[1:], hol(loop, field)[1:])
        err = max(err, abs(value(changed, new_axis)-value(links, axis)))
    assert err < 1e-12
    return dict(n=n, sites=len(sites), marks=len(marks), comparisons=len(marks)*(len(marks)-1)//2,
                max_selected=selected_max, stencil_faces=stencils, gauge_error=float(err))


def conditional():
    theta = np.pi*(np.arange(8192)+.5)/8192
    c = np.cos(theta)
    rows = []
    for s in (0., 1., 6., 60., 600.):
        weight = np.exp(s*(c-1))*np.sin(theta)**2
        weight /= sum(weight)
        adjoint = float(np.dot(weight, (4*c*c-1)/3))
        assert abs(adjoint) <= s/(4+s)+2e-13
        least = float(min(np.dot(weight, 1-c*c), 1-np.dot(weight, 1-c*c)/3))
        assert least*(1+s) >= .7
        z = max(1., s)*(1-c)
        matrix = np.array([d*z**(d-1) for d in (1, 2, 3)])
        moment = (matrix*(weight*z*(1+c))) @ matrix.T
        assert np.linalg.eigvalsh(moment)[0] > .005
        rows.append(dict(s=s, adjoint=adjoint, scaled_gradient_min=least*(1+s),
                         polynomial_min=float(np.linalg.eigvalsh(moment)[0])))
    return rows


if __name__ == "__main__":
    print(json.dumps(dict(geometry=[geometry(n) for n in (4, 6, 8)],
                          one_link=conditional()), indent=2))
