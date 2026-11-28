"""Reproducible controls, from this directory with NumPy installed."""
import importlib.util
import math
from pathlib import Path

import numpy as np


def load_block_definition():
    path = Path(__file__).resolve().parents[1] / "nov28-restart" / "checks.py"
    spec = importlib.util.spec_from_file_location("g4_block", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def root_vectors(links, fields, r):
    anchors = fields.shape[1:4]
    rooted = np.empty_like(fields)
    for anchor in np.ndindex(anchors):
        cursor = [0, 0, 0]
        path = np.eye(2)
        for axis, distance in enumerate(anchor):
            for _ in range(r*distance):
                path = path @ links[(axis, *cursor)]
                cursor[axis] += 1
        index = (slice(None), *anchor)
        rooted[index] = path @ fields[index] @ path.conj().T
    return np.stack((rooted[..., 0, 0].imag, rooted[..., 0, 1].real,
                     rooted[..., 0, 1].imag), axis=-1).reshape(-1, 3)


def tree_test():
    block = load_block_definition()
    n, r = 12, 2
    links = np.tile(np.eye(2, dtype=complex), (3, n, n, n, 1, 1))
    c, s = math.cos(.6), math.sin(.6)
    first, second = (1, 1, 1, 1), (1, 7, 1, 1)
    links[first] = links[second] = np.diag([c + 1j*s, c - 1j*s])
    old = block.block(links, r)
    rooted = root_vectors(links, old, r)
    links[second] = np.array([[c, 1j*s], [1j*s, c]])
    new = block.block(links, r)
    changed = root_vectors(links, new, r)
    for x, y in zip(block.invariants(old), block.invariants(new)):
        np.testing.assert_allclose(x, y, atol=1.e-14)
    difference = np.max(abs(rooted @ rooted.T - changed @ changed.T))
    assert difference > .001
    rng = np.random.default_rng(20261128)
    g = block.su2(rng, (n, n, n))
    transformed = np.stack([g @ links[i] @ block.star(block.forward(g, i)) for i in range(3)])
    moved = root_vectors(transformed, block.block(transformed, r), r)
    np.testing.assert_allclose(moved @ moved.T, changed @ changed.T, atol=1.e-14)
    print(f"equal local orbit data; rooted Gram difference {difference:.8f}")


def matched_influence():
    p = (math.pi/3-math.sqrt(3)/4)/math.pi
    for beta in (3.196581051, 3.399810242, 3.493705679):
        row = 18/math.sqrt(26)*(.5 + math.log(p)/(math.sqrt(26)*beta))
        assert row > 1.4
        print(f"beta {beta:.9f} exact row sum bounded below by {row:.7f}")


def partition_control():
    # Alternating sign on 64 equal cells. The first 32-cell table is blind to it.
    size, rho = 64, .99
    h = np.tile([1., -1.], size//2)
    m = (1 + rho*np.outer(h, h))/size
    traces, norms = [], []
    for count in (2, 4, 8, 16, 32, 64):
        basis = np.repeat(np.eye(count), size//count, axis=0)/math.sqrt(size//count)
        compressed = basis.T @ m @ basis
        traces.append(np.trace(compressed))
        norms.append(np.linalg.eigvalsh(compressed)[-2])
    np.testing.assert_allclose(norms[:-1], 0., atol=1.e-14)
    np.testing.assert_allclose(traces[-1]-traces[-2], rho, atol=1.e-14)
    for trace, norm in zip(traces, norms):
        assert norm <= rho + 1.e-13 and norm + traces[-1]-trace >= rho - 1.e-13
    print(f"last partition adds {traces[-1]-traces[-2]:.6f} to the trace")


def transverse_multiplier():
    def fourier(h):
        return math.exp(-h*h/2)-.005*(math.exp(-(h-4)**2/2)+math.exp(-(h+4)**2/2))
    value = fourier(4)**3 * fourier(2)**4
    assert fourier(4) < 0 < fourier(2) and value < 0
    print(f"two-face Fourier multiplier (common positive factor omitted) {value:.8g}")


def pilot_coordinate():
    from pilot import signed_coordinate
    block = load_block_definition()
    rng = np.random.default_rng(263)
    for n, r in ((5, 1), (10, 2)):
        q = rng.normal(size=(4, n, n, n, n, 4))
        q /= np.linalg.norm(q, axis=-1, keepdims=True)
        # Z4 uses q0 I + i(q1 sigma1 + q2 sigma2 + q3 sigma3).
        a, b, c, d = np.moveaxis(q[:3], -1, 0)
        matrices = np.stack((a+1j*d, c+1j*b, -c+1j*b, a-1j*d), axis=-1)
        matrices = matrices.reshape(*a.shape, 2, 2)
        signs = signed_coordinate(q, r)
        for time in (0, 2):
            links = matrices[:, :, :, :, time]
            fields = block.block(links, r)
            rooted = root_vectors(links, fields, r).reshape(3, n//r, n//r, n//r, 3)
            assert signs[time] == (rooted[0, 0, 0, 0] @ rooted[0, 1, 0, 0] > 0)
    print("pilot sign agrees with the full matrix-valued tree construction")


def continued_wilson():
    # beta=1, delta=pi/4; integrate the even weight on half the line.
    delta = math.pi/4
    roots, weights = np.polynomial.legendre.leggauss(16)
    results = []
    jump = -math.sin(delta)*math.exp(math.cos(delta))
    for n in (8, 16, 32):
        h = 2*math.pi*n/delta
        total = 0.
        for low, high in ((0., delta), (delta, 16.)):
            edges = np.linspace(low, high, math.ceil((high-low)*h/math.pi) + 1)
            widths = np.diff(edges)[:, None]/2
            x = edges[:-1, None] + widths*(roots+1)
            dx = x-delta
            logw = (np.cos(x) if low == 0. else
                    math.cos(delta)-math.sin(delta)*dx-math.cos(delta)*dx**2/2)
            total += np.sum(widths * weights * np.exp(logw) * np.cos(h*x))
        results.append(2*h**4*total)
    assert max(results) < 0 and abs(results[-1]-2*jump) < .01
    print("continued Wilson scaled Fourier values", [round(v, 5) for v in results])


if __name__ == "__main__":
    tree_test()
    matched_influence()
    partition_control()
    transverse_multiplier()
    pilot_coordinate()
    continued_wilson()
