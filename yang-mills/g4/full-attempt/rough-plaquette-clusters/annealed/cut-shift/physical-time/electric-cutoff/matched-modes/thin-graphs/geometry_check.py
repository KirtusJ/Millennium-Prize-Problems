"""Incidence, APE dependency and finite Dirichlet controls. No equilibrium sampling."""
import json
from collections import Counter
from itertools import combinations, product

import numpy as np


def add(x, i, step):
    return tuple(v + (step if axis == i else 0) for axis, v in enumerate(x))


def incident_faces(edge):
    x, axis = edge
    return {(base, *sorted((axis, other))) for other in range(4) if other != axis
            for base in (x, add(x, other, -1))}


def square(side, time):
    edges = []
    for x in range(side):
        for y in (0, side):
            edges.append(((x, y, 0, time), 0))
        for y in (0, side):
            edges.append(((y, x, 0, time), 1))
    return edges


def ape_inputs(edge):
    x, axis = edge
    inputs = [edge]
    for other in range(3):
        if other == axis:
            continue
        back = add(x, other, -1)
        inputs.extend([(add(x, other, 1), axis), (back, axis),
                       (x, other), (add(x, axis, 1), other),
                       (back, other), (add(back, axis, 1), other)])
    return inputs


def ape_check(rounds):
    # Count paths for one factor exactly, then translate to all observed factors.
    side = 12 * (rounds + 2)
    origin = (0, 0, 0, 0)
    templates = {}
    for axis in range(2):
        counts = Counter({(origin, axis): 1})
        for _ in range(rounds):
            new = Counter()
            for key, value in counts.items():
                for parent in ape_inputs(key):
                    new[parent] += value
            counts = new
        templates[axis] = counts
        assert counts[(add(origin, 2, rounds), axis)] == 1
    selected = {}
    observed = square(side, 0)
    for key in observed:
        base, axis = key
        if 4 * (rounds + 2) <= base[axis] < side - 4 * (rounds + 2):
            selected[(add(base, 2, rounds), axis)] = key
    used = Counter()
    for key in observed:
        base, axis = key
        for (offset, parent_axis), count in templates[axis].items():
            parent = tuple(a + b for a, b in zip(base, offset)), parent_axis
            if parent in selected:
                assert selected[parent] == key and count == 1
                used[parent] += 1
    assert used == Counter(selected.keys())
    faces = Counter(f for key in selected for f in incident_faces(key))
    assert max(faces.values()) == 1
    return len(selected)


def tube_check(radius):
    side = 12 * (radius + 2)
    owners = {}
    centers = set()
    for time in (0, side // 2):
        for base, axis in square(side, time):
            if not 4 * (radius + 2) <= base[axis] < side - 4 * (radius + 2):
                continue
            center = base, axis
            centers.add(center)
            transverse = [k for k in range(4) if k != axis]
            for shift in product(range(-radius, radius + 1), repeat=3):
                x = list(base)
                for k, step in zip(transverse, shift):
                    x[k] += step
                for face in incident_faces((tuple(x), axis)):
                    assert owners.setdefault(face, center) == center
    return len(centers), len(owners)


def maxwell_star(side):
    # Spectrum of the exact curl projection on a finite four-torus,
    # with zero mode deleted. Use one copy of each six face orientation.
    coords = np.meshgrid(*([np.arange(side)] * 4), indexing='ij')
    w = np.stack([np.expm1(2j * np.pi * k / side) for k in coords], axis=-1)
    norm = np.sum(abs(w) ** 2, axis=-1)
    valid = norm > 0
    faces = list(combinations(range(4), 2))
    trace = sum(np.mean((abs(w[..., i][valid]) ** 2 + abs(w[..., j][valid]) ** 2)
                        / norm[valid]) for i, j in faces)
    # d(1_e) has one positive and one negative face for each transverse axis.
    signed_variance = np.mean(np.sum(abs(w[..., 1:]) ** 2, axis=-1))
    finite_diag = (1 - side**-4) * trace / 6
    mean = 1.5 * (6 * finite_diag - signed_variance / 6)
    assert abs(signed_variance - 6) < 1e-13
    assert abs(mean - (3 - 4.5 / side**4)) < 1e-13
    return float(mean)


if __name__ == '__main__':
    print(json.dumps(dict(ape_private=[ape_check(t) for t in (0, 1, 2, 3)],
                          tube_centers_faces=[tube_check(r) for r in (0, 1, 2)],
                          gaussian_star_means=[maxwell_star(n) for n in (4, 8, 12)]),
                     indent=2))
