"""Bounded incidence, single-link integration, and mixed-sector controls."""
from itertools import combinations, product
import math
import numpy as np
from buffer_controls import path, shifted


def axis_checks():
    cases = 0
    for r in (1, 2, 3, 4):
        n = 5*r
        for i, origin in product(range(3), ((0, 0, 0), (n-1, n-2, n-1))):
            offsets = list(product(range(r), repeat=2-i))
            support = set()
            for tail in offsets:
                later, z = path((0, 0, 0), (0,)*(i+1)+tail)
                support.update(later)
                for a, b in combinations(range(3), 2):
                    support.update(((z, a), (shifted(z, a), b), (shifted(z, b), a), (z, b)))
            def edge(x, axis):
                return tuple((origin[k]+x[k]) % n for k in range(3)), axis
            def prefix(length):
                walk = tuple(length if k == i else 0 for k in range(3))
                edges, end = path((0, 0, 0), walk)
                block = {edge(tuple(z[k]+end[k] for k in range(3)), axis)
                         for z, axis in support}
                return [edge(x, axis) for x, axis in edges], block
            for p, q in combinations(range(r), 2):
                near, left = prefix(p)
                far, right = prefix(q)
                bridge = set(far[p+1:])
                assert len(bridge) == q-p-1
                assert bridge.isdisjoint(set(near) | left | right)
                # A face is specified by its two axes and lower corner in spacetime.
                faces = set()
                for xyz, _ in bridge:
                    site = (*xyz, 0)
                    for other in set(range(4))-{i}:
                        back = list(site)
                        back[other] = (back[other]-1) % n
                        faces.update(((i, other, site), (i, other, tuple(back))))
                assert len(faces) == 6*len(bridge)
                cases += 1
    print("axis/offset pairs including seam placements:", cases)


def kernel_checks():
    nodes, weights = np.polynomial.legendre.leggauss(64)
    angles = (nodes+1)*math.pi/2
    for beta in (.1, 1., 3.493705679, 16.):
        d = (4*beta/(1+4*beta))**2
        w = weights*np.sin(angles)**2*np.exp(6*beta*(np.cos(angles)-1))
        spin = np.dot(w, (4*np.cos(angles)**2-1)/3)/sum(w)
        assert 0 < spin < d
        for r in (1, 2, 5, 19):
            direct = sum(d**max(abs(p-q)-1, 0) for p, q in product(range(r), repeat=2))/r**2
            counted = (r+2*sum((r-m)*d**(m-1) for m in range(1, r)))/r**2
            assert abs(direct-counted) < 1.e-13
            assert counted <= min(1., (1+2/(1-d))/r)+1.e-14
    print("one-link spin and pair-count checks passed")


def mixed_mode():
    # Each row stores (hidden sign, observed shape, first plane bit).
    h, x, z1 = np.array(list(product((-1., 1.), repeat=3))).T
    z2 = h*z1
    pi = (1+h*x/math.sqrt(2))/8
    root = np.sqrt(pi)
    rho = .98
    full = np.outer(root, root) + rho*np.outer(root*h, root*h)
    centered = full-np.outer(root, root)
    assert np.isclose(np.linalg.eigvalsh(centered)[-1], rho)
    def projector(labels):
        _, groups = np.unique(labels, axis=0, return_inverse=True)
        cols = root[:, None]*np.eye(groups.max()+1)[groups]
        cols /= np.linalg.norm(cols, axis=0)
        return cols @ cols.T
    c = projector(x[:, None])
    residual = np.eye(len(pi))-c
    pair = []
    for proj in (c, residual):
        f = proj @ (root*h)
        pair.append(f/np.linalg.norm(f))
        assert np.isclose(np.linalg.norm(proj @ centered @ proj, 2), rho/2)
    for plane in (z1, z2):
        partial = projector(np.stack((x, plane), axis=1))
        assert np.isclose(np.linalg.norm(partial @ centered @ partial, 2), rho/2)
    g, f = pair
    coupling = abs(g @ centered @ f)/(1-rho/2)
    assert np.isclose(coupling, rho/(2-rho))
    print(f"pure norms {rho/2:.2f}, full norm {rho:.2f}, increment correlation {coupling:.6f}")


if __name__ == "__main__":
    axis_checks()
    kernel_checks()
    mixed_mode()
