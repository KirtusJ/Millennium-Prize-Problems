"""Bounded incidence, rotation and hidden-parity controls for buffered-orientation.md."""
from itertools import product
import numpy as np

from checks import load_block_definition, root_vectors


def shifted(x, i):
    return tuple(value + (axis == i) for axis, value in enumerate(x))


def path(x, offsets):
    edges = []
    for i, length in enumerate(offsets):
        for _ in range(length):
            edges.append((x, i))
            x = shifted(x, i)
    return edges, x


def local_support(r):
    support = set()
    offsets = list(product(range(r), repeat=3))
    for u in offsets:
        first, y = path((0, 0, 0), u)
        support.update(first)
        for v in offsets:
            second, z = path(y, v)
            support.update(second)
            for i, j in ((0, 1), (0, 2), (1, 2)):
                support.update(((z, i), (shifted(z, i), j), (shifted(z, j), i), (z, j)))
    return support


def geometry():
    count = 0
    for b, r in ((5, 1), (5, 2), (6, 2), (5, 3)):
        n = b*r
        support = local_support(r)
        for j in range(b-3):
            bridge = {((i, 0, 0), 0) for i in range((j+2)*r, (j+3)*r)}
            for anchor in product(range(0, n, r), repeat=3):
                i = anchor[0]//r
                if i in (j+1, j+2):
                    continue
                links = {(tuple((s+c) % n for s, c in zip(site, anchor)), axis)
                         for site, axis in support}
                assert bridge.isdisjoint(links)
                spine, _ = path((0, 0, 0), anchor)
                assert sum(edge in bridge for edge in spine) == (r if i >= j+3 else 0)
                count += 1
            assert ((0, 0, 0), 0) in support  # field at the omitted bridge start uses it
    return count


def common_rotation():
    n, r, j = 10, 2, 0
    block = load_block_definition()
    rng = np.random.default_rng(1917)
    links = block.su2(rng, (3, n, n, n))
    def clusters():
        rooted = root_vectors(links, block.block(links, r), r).reshape(3, 5, 5, 5, 3)
        return rooted[:, :j+1].reshape(-1, 3), rooted[:, j+3:].reshape(-1, 3)
    left, right = clusters()
    links[0, (j+2)*r:(j+3)*r, 0, 0] = block.su2(rng, (r,))
    new_left, new_right = clusters()
    np.testing.assert_allclose(new_left, left, atol=1.e-13)
    rotation = np.linalg.lstsq(right, new_right, rcond=None)[0]
    np.testing.assert_allclose(rotation.T @ rotation, np.eye(3), atol=1.e-13)
    np.testing.assert_allclose(np.linalg.det(rotation), 1., atol=1.e-13)
    np.testing.assert_allclose(right @ rotation, new_right, atol=1.e-13)
    assert np.max(abs(left @ (right-new_right).T)) > 1.e-4


def parity_control():
    bits = np.array(list(product((-1., 1.), repeat=5)))
    sign = bits.prod(axis=1)
    kernel = (1+.97*np.outer(sign, sign))/len(bits)
    np.testing.assert_allclose(np.linalg.eigvalsh(kernel)[-2], .97)
    for omitted in range(5):
        smaller = np.delete(bits, omitted, axis=1)
        _, index = np.unique(smaller, axis=0, return_inverse=True)
        isometry = np.eye(16)[index]/np.sqrt(2)
        np.testing.assert_allclose(isometry.T @ kernel @ isometry, 1./16, atol=1.e-13)


if __name__ == "__main__":
    print("retained anchors checked across cuts:", geometry())
    common_rotation()
    parity_control()
    print("common SO(3) rotation and parity controls passed")
