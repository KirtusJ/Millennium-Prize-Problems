"""Bounded checks of the staple geometry and the conditional Wilson action."""
from collections import Counter
from itertools import combinations, product
import math

import numpy as np

from checks import load_block_definition, root_vectors


def shifted(site, axis, step, sides):
    out = list(site)
    out[axis] = (out[axis] + step) % sides[axis]
    return tuple(out)


def layer_terms(links, base):
    sides = links.shape[1:-2]
    end = shifted(base, 0, 1, sides)
    identity = np.eye(2)
    terms = [(identity, base, identity)]
    for axis in (1, 2):
        left = shifted(base, axis, -1, sides)
        right = shifted(end, axis, -1, sides)
        terms.append((links[(axis, *base)], shifted(base, axis, 1, sides), links[(axis, *end)].conj().T))
        terms.append((links[(axis, *left)].conj().T, left, links[(axis, *right)]))
    return terms


def projected_link(links, terms):
    # Real weights (1/2,1/8,1/8,1/8,1/8) and SU(2) quaternion projection.
    total = sum(weight * left @ links[(0, *site)] @ right
                for weight, (left, site, right) in zip((.5, .125, .125, .125, .125), terms))
    return total / np.sqrt(np.linalg.det(total).real)


def winding(links, y, z, time=0):
    value = np.eye(2)
    for x in range(links.shape[1]):
        value = value @ projected_link(links, layer_terms(links, (x, y, z, time)))
    return np.trace(value).real / 2


def affected_plaquettes(sites, sides):
    count = Counter()
    for site in sites:
        for axis in (1, 2, 3):
            count[(site, axis)] += 1
            count[(shifted(site, axis, -1, sides), axis)] += 1
    return count


def action(links, faces, sides):
    total = 0.
    for site, axis in faces:
        along = shifted(site, 0, 1, sides)
        across = shifted(site, axis, 1, sides)
        face = (links[(0, *site)] @ links[(axis, *along)] @
                links[(0, *across)].conj().T @ links[(axis, *site)].conj().T)
        total += np.trace(face).real / 2
    return total


def main():
    block = load_block_definition()
    rng = np.random.default_rng(7319)
    n, r, t = 10, 2, 1
    sides = (n, n, n, 3)
    links = block.su2(rng, (4, *sides))
    gap = (6, 7)
    centers = ((0, 0), (0, 5), (5, 0), (5, 5))
    groups = [layer_terms(links, (x, y, z, t)) for x, (y, z) in product(gap, centers)]
    footprints = [affected_plaquettes([site for _, site, _ in terms], sides) for terms in groups]
    for faces in footprints:
        assert sum(faces.values()) == 30 and max(faces.values()) == 2
        assert sum(v*v for v in faces.values()) <= 60
    assert all(a.keys().isdisjoint(b.keys()) for a, b in combinations(footprints, 2))
    adjacent = layer_terms(links, (gap[0], 0, 1, t))
    near_faces = affected_plaquettes([site for _, site, _ in adjacent], sides)
    assert not footprints[0].keys().isdisjoint(near_faces.keys())

    # Temporal face supports overlap for adjacent observations only. Use a
    # period of five here so lag two is separated in both time directions.
    periodic = (n, n, n, 5)
    sites = [site for _, site, _ in groups[0]]
    faces_now = affected_plaquettes(sites, periodic)
    for lag in (1, 2):
        later = [shifted(site, 3, lag, periodic) for site in sites]
        faces_later = affected_plaquettes(later, periodic)
        assert faces_now.keys().isdisjoint(faces_later.keys()) == (lag == 2)

    def clusters():
        spatial = links[:3, :, :, :, t]
        v = root_vectors(spatial, block.block(spatial, r), r).reshape(3, 5, 5, 5, 3)
        return v[:, :2].reshape(-1, 3), v[:, 4:].reshape(-1, 3)

    old_left, old_right = clusters()
    first, second = groups[0], groups[1]
    old_winding = winding(links, *centers[0], time=t)
    before = projected_link(links, first)
    other_before = projected_link(links, second)
    dressed = [left @ links[(0, *site)] @ right for left, site, right in first]
    reference = dressed[0]
    rel = [reference.conj().T @ item for item in dressed]
    samples = []
    for i in range(16):
        angle = 2*np.pi*i/16
        v = reference @ np.diag([np.exp(1j*angle), np.exp(-1j*angle)])
        for (left, site, right), relative in zip(first, rel):
            links[(0, *site)] = left.conj().T @ v @ relative @ right.conj().T
        np.testing.assert_allclose(projected_link(links, first), v @ reference.conj().T @ before, atol=1e-13)
        samples.append(action(links, footprints[0], sides))

    spectrum = np.fft.rfft(samples) / len(samples)
    assert np.max(abs(spectrum[3:])) < 1e-13
    curvature_upper = sum(2*k*k*abs(spectrum[k]) for k in (1, 2))
    assert 0 < curvature_upper <= sum(v*v for v in footprints[0].values())
    np.testing.assert_allclose(projected_link(links, second), other_before, atol=1e-13)
    new_winding = winding(links, *centers[0], time=t)
    assert abs(new_winding**2 - old_winding**2) > 1e-5

    for terms in groups:
        for _, site, _ in terms:
            links[(0, *site)] = block.su2(rng, ())
    left, right = clusters()
    np.testing.assert_allclose(left, old_left, atol=1e-13)
    rotation = np.linalg.lstsq(old_right, right, rcond=None)[0]
    np.testing.assert_allclose(old_right @ rotation, right, atol=1e-13)
    np.testing.assert_allclose(rotation.T @ rotation, np.eye(3), atol=1e-13)
    assert math.isclose(np.linalg.det(rotation), 1., abs_tol=1e-13)
    print(f"{len(groups)} disjoint tube layers, overlap mutation detected")
    print(f"conditional log-weight curvature <= {curvature_upper:.6f} on tested geodesic at beta=1")
    print(f"squared winding changed by {abs(new_winding**2-old_winding**2):.6f}; both cluster orbits preserved")


if __name__ == "__main__":
    main()
