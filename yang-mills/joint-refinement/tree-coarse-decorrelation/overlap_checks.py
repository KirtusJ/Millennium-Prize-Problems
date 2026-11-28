"""Bounded deterministic controls for the static low-mode overlap argument."""

from itertools import combinations, product
import json

import numpy as np

from checks import load_block_definition


def path_support():
    checked = 0
    for r in (1, 2, 3, 4):
        n = 5 * r
        for offsets in product(range(r), repeat=6):
            # Start at a periodic seam and concatenate entire forward legs.
            cursor = [n - 1] * 3
            links = set()
            for step_index, count in enumerate(offsets):
                axis = step_index % 3
                for _ in range(count):
                    key = (axis, *cursor)
                    assert key not in links
                    links.add(key)
                    cursor[axis] = (cursor[axis] + 1) % n
            assert len(links) <= 6 * (r - 1)
            checked += 1
    return checked


def face_colors(n):
    vertices = list(product(range(n), repeat=3))

    def shifted(x, axis):
        return tuple((v + (i == axis)) % n for i, v in enumerate(x))

    conflicts = {(i, x): set() for i in range(3) for x in vertices}
    for x in vertices:
        for i, j in combinations(range(3), 2):
            face = [(i, x), (j, shifted(x, i)), (i, shifted(x, j)), (j, x)]
            for a, b in combinations(face, 2):
                conflicts[a].add(b)
                conflicts[b].add(a)
    colors = {}
    for edge, neighbors in conflicts.items():
        forbidden = {colors[a] for a in neighbors if a in colors}
        colors[edge] = next(i for i in range(13) if i not in forbidden)
    assert max(map(len, conflicts.values())) == 12
    assert all(colors[e] != colors[v] for e in colors for v in conflicts[e])
    return {"side": n, "links": len(colors), "colors_used": max(colors.values()) + 1}


def shape_degree():
    # Vary a shared link in the production twice-averaged block implementation.
    block = load_block_definition()
    n, r = 10, 2
    links = block.su2(np.random.default_rng(424), (3, n, n, n))
    index = (0, 0, 0, 0)
    original = links[index].copy()
    values = []
    for theta in 2 * np.pi * np.arange(32) / 32:
        rot = np.diag(np.exp(1j * theta * np.array([1.0, -1.0])))
        links[index] = original @ rot
        xy = block.block(links, r)[0, 0, 0, 0]
        values.append(np.vdot(xy, xy).real / 2)
    spectrum = np.abs(np.fft.rfft(values)) / len(values)
    assert spectrum[1:7].max() > 1e-5
    assert spectrum[7:].max() < 5e-14
    return {"active_amplitude": float(spectrum[1:7].max()),
            "above_degree_six": float(spectrum[7:].max())}


def wilson_middle_slice():
    # Conditional action from the actual WcW kernel on either side of x.
    block = load_block_definition()
    rng = np.random.default_rng(56)
    beta = 3.49
    left, middle, right = block.su2(rng, (3, 3, 5, 5, 5))

    def score(config):
        value = (np.vdot(left, config).real + np.vdot(right, config).real) / 2
        for i, j in combinations(range(3), 2):
            p = (config[i] @ block.forward(config[j], i)
                 @ block.star(block.forward(config[i], j)) @ block.star(config[j]))
            value += np.trace(p, axis1=-2, axis2=-1).real.sum() / 2
        return beta * value

    first = (0, 0, 0, 0)
    rotations = block.su2(rng, (2,))

    def interaction(second):
        x, y = middle.copy(), middle.copy()
        x[first] = rotations[0]
        y[second] = rotations[1]
        both = x.copy()
        both[second] = rotations[1]
        return score(both) + score(middle) - score(x) - score(y)

    separated = interaction((0, 1, 0, 0))
    adjacent = interaction((1, 0, 0, 0))
    assert abs(separated) < 2e-12 and abs(adjacent) > 1e-3
    basis = [np.eye(2), np.diag([1j, -1j]), np.array([[0, 1], [-1, 0]]),
             np.array([[0, 1j], [1j, 0]])]
    vector = []
    x = middle.copy()
    for rotor in basis:
        x[first] = rotor
        plus = score(x)
        x[first] = -rotor
        vector.append((plus - score(x)) / 2)
    norm = np.linalg.norm(vector)
    assert norm <= 6 * beta + 1e-12
    return {"separated_cross_difference": float(separated),
            "adjacent_cross_difference": float(adjacent), "tilt_per_beta": float(norm / beta)}


def product_order():
    # Exact finite product sums with unequal, nonuniform marginals.
    p = np.array([0.21, 0.34, 0.49, 0.63, 0.72])
    bits = np.array(list(product((0, 1), repeat=len(p))))
    w = np.where(bits, p, 1 - p).prod(axis=1)
    z = (bits - p) / np.sqrt(p * (1 - p))

    def ratio(g):
        variance = w @ ((g - w @ g) ** 2)
        score = 0.0
        for i in range(len(p)):
            other = np.arange(len(g)) ^ (1 << (len(p) - i - 1))
            hold = np.where(bits[:, i], p[i], 1 - p[i])
            avg = hold * g + (1 - hold) * g[other]
            score += w @ ((g - avg) ** 2)
        return score / variance

    order_two = z[:, 0] * z[:, 1] - 0.4 * z[:, 3] * z[:, 4]
    assert abs(ratio(order_two) - 2) < 1e-12
    assert abs(ratio(z.prod(axis=1)) - 5) < 1e-12
    return {"order_two": float(ratio(order_two)), "full_order": float(ratio(z.prod(axis=1)))}


def single_link():
    # p=x_0 on S^3. Its squared gradient is 1-x_0^2 and radial Haar is sin²(theta).
    theta = np.pi * (np.arange(2048) + 0.5) / 2048
    x = np.cos(theta)
    ratios = []
    for tilt in (0, 4, 32, 256):
        weights = np.sin(theta)**2 * np.exp(tilt * (x - 1))
        weights /= weights.sum()
        energy = weights @ (1 - x**2)
        variance = weights @ ((x - weights @ x)**2)
        ratios.append(float(energy / variance))
    assert abs(ratios[0] - 3) < 1e-12
    assert ratios[-1] > 100
    return ratios


def spectral_check():
    # Exercise the q=2 variational claim, incl. a mode exactly at the threshold.
    ell = np.array([1, 1.8, 4, 12, 50, 55, 70.0])
    s = 50
    rng = np.random.default_rng(881)
    trial = rng.normal(size=(len(ell), 3)) * np.array([1, 1, 1, .2, .15, .1, .04])[:, None]
    shapes, _ = np.linalg.qr(trial)
    low = ell < s
    columns = shapes[low].T / np.sqrt(ell[low])
    vals = np.linalg.eigvalsh(columns.T @ columns)[::-1]
    trial_energy, rotations = np.linalg.eigh(shapes.T @ (ell[:, None] * shapes))
    for q in (1, 2, 3):
        R = trial_energy[q - 1]
        gspace = shapes @ rotations[:, :q]
        assert s * vals[q - 1] >= s / R - 1 - 1e-11
        overlap = gspace[ell <= 2 * R]
        assert np.linalg.eigvalsh(overlap.T @ overlap)[0] >= 0.5 - 1e-12
    return {"scaled_third_eigenvalue": float(s * vals[2]),
            "third_lower": float(s / trial_energy[2] - 1)}


if __name__ == "__main__":
    print(json.dumps({"paths": path_support(), "colorings": [face_colors(5), face_colors(6)],
                      "actual_shape_fft": shape_degree(), "middle_wilson": wilson_middle_slice(),
                      "conditional_product": product_order(),
                      "one_link_ratios": single_link(), "spectral": spectral_check()}, indent=2))
