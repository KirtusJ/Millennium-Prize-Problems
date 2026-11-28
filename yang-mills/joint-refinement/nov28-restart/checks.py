"""Finite controls for the scalar formula, the two-time bound and the block map."""
from itertools import combinations, product
import numpy as np


def spectral(matrix, function):
    values, basis = np.linalg.eigh(matrix)
    return (basis * function(values)) @ basis.T


def scalar_controls(rng):
    worst = 0.
    for step, dim, depth in product((.25, 1., 1.5), (3, 5), (1, 2)):
        raw = rng.normal(size=(dim, dim))
        stiffness = np.eye(dim) + raw.T @ raw
        fibre = np.linalg.qr(rng.normal(size=(dim, depth)))[0]
        omega = spectral(stiffness, lambda k: np.sqrt(k + (step*k/2)**2))
        v = np.linalg.inv(np.eye(dim)/step + step*stiffness/2 + omega)
        r = v/step
        invroot = spectral(fibre.T @ (2*omega) @ fibre, lambda w: w**-.5)
        z = np.linalg.eigvalsh(invroot @ (fibre.T @ v @ fibre) @ invroot / step**2)[-1]
        fine = np.linalg.qr(spectral(omega, np.sqrt) @ fibre)[0]
        inverse_gap = np.linalg.eigvalsh(fine.T @ np.linalg.solve(np.eye(dim)-r@r, fine))[-1]
        worst = max(worst, abs(inverse_gap-1-z))
        nu = np.sqrt(np.linalg.eigvalsh(stiffness)[0])
        energy = -np.log(np.linalg.eigvalsh(r)[-1])/step
        assert np.isclose(energy, 2*np.arcsinh(step*nu/2)/step) and energy < nu
    assert worst < 1.e-12
    print(f"free resolvent maximum absolute error {worst:.3g}")


def flux_control():
    # Uniform reversible kernel. The exceptional vertex 3 communicates only with 2.
    sites = np.arange(4)
    m = np.eye(4)
    for i, j in ((0, 1), (0, 2), (1, 2), (2, 3)):
        m[i, j] = m[j, i] = .1
        m[i, i] -= .1
        m[j, j] -= .1
    assert np.linalg.eigvalsh(m)[0] > 0 and m.min() == 0
    epsilon = 4*m[:3, :3].min()
    k, q = epsilon*(.5-.25), 1-m[3, 3]
    h = k*q/(1+k+q)
    ratios = []
    for size in (1, 2):
        for subset in combinations(sites, size):
            other = np.setdiff1d(sites, subset)
            ratios.append(m[np.ix_(subset, other)].sum()/size)
    gap = 1-np.linalg.eigvalsh(m)[-2]
    assert h <= min(ratios) and h*h/2 <= gap
    print(f"conductance lower bound {h:.8f}, exact {min(ratios):.8f}, gap {gap:.8f}")


def star(x):
    return x.conj().swapaxes(-2, -1)


def su2(rng, shape):
    a, b, c, d = (lambda q: q/np.linalg.norm(q, axis=0))(rng.normal(size=(4, *shape)))
    return np.stack((a+1j*b, c+1j*d, -c+1j*d, a-1j*b), axis=-1).reshape(*shape, 2, 2)


def forward(field, axis):
    return np.roll(field, -1, axis=axis)


def block(links, r):
    # Direction is the leading index. Each spatial field uses the three cyclic axes.
    fields = []
    for i, j in ((0, 1), (0, 2), (1, 2)):
        p = links[i] @ forward(links[j], i) @ star(forward(links[i], j)) @ star(links[j])
        fields.append((p-star(p))/2)
    fields = np.stack(fields)
    for _ in range(2):
        total = np.zeros_like(fields)
        for offset in product(range(r), repeat=3):
            path = np.broadcast_to(np.eye(2), links[0].shape)
            cursor = np.zeros(3, dtype=int)
            for axis, steps in enumerate(offset):
                for _ in range(steps):
                    path = path @ np.roll(links[axis], -cursor, axis=(0, 1, 2))
                    cursor[axis] += 1
            shifted = np.roll(fields, -cursor, axis=(1, 2, 3))
            total += path @ shifted @ star(path)
        fields = total/r**3
    return fields[:, ::r, ::r, ::r]


def invariants(fields):
    coeff = np.stack((fields[..., 0, 0].imag, fields[..., 0, 1].real,
                      fields[..., 0, 1].imag), axis=-1)
    triples = np.moveaxis(coeff, 0, -2)
    return triples @ triples.swapaxes(-2, -1), np.linalg.det(triples)


def block_control(rng):
    n, r = 4, 2
    links = su2(rng, (3, n, n, n))
    g = su2(rng, (n, n, n))
    transformed = np.stack([g @ links[i] @ star(forward(g, i)) for i in range(3)])
    fields = block(links, r)
    shifted = block(transformed, r)
    anchor = g[::r, ::r, ::r]
    err = np.max(abs(shifted-anchor @ fields @ star(anchor)))
    assert err < 1.e-13
    for old, new in zip(invariants(fields), invariants(shifted)):
        np.testing.assert_allclose(old, new, atol=1.e-13)
    twisted = links.copy()
    twisted[0, -1] *= -1
    np.testing.assert_allclose(block(twisted, r), fields, atol=1.e-13)
    print(f"SU(2) covariance maximum absolute error {err:.3g}; center twist passed")


if __name__ == "__main__":
    rng = np.random.default_rng(20261128)
    scalar_controls(rng)
    flux_control()
    block_control(rng)
