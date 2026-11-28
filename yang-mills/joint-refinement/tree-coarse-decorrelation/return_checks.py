"""Periodic flux witnesses, Jensen tiling, and a finite positive-transfer control."""
import math
import numpy as np
from checks import load_block_definition


def flux_links(n):
    phi = 2*math.pi*round(n*n/4)/(n*n)
    grids = np.indices((n, n, n))
    angles = np.zeros((3, n, n, n))
    for i, j in ((0, 1), (0, 2), (1, 2)):
        angles[j] += phi*grids[i]
        angles[i] -= (grids[i] == n-1)*n*phi*grids[j]
    links = np.zeros((*angles.shape, 2, 2), dtype=complex)
    links[..., 0, 0] = np.exp(1j*angles)
    links[..., 1, 1] = np.exp(-1j*angles)
    return links, phi


def actions(links, r, beta):
    block = load_block_definition()
    fields = block.block(links, r)
    squared = np.sum(abs(fields[..., 0, :])**2, axis=-1)
    assert squared.max() <= 1+1.e-13
    coarse = beta*np.mean(np.sum(1-np.sqrt(np.maximum(0, 1-squared)), axis=0))
    fine = 0.
    for i, j in ((0, 1), (0, 2), (1, 2)):
        plaquette = (links[i] @ block.forward(links[j], i)
                     @ block.star(block.forward(links[i], j)) @ block.star(links[j]))
        fine += beta*np.mean(1-plaquette[..., 0, 0].real)
    return coarse, fine


def cap_constant():
    c_h = 2*math.sin(1)**2/(3*math.pi)
    c_z = (math.pi/2)**2.5
    return 4.5+3*math.log(c_z/(c_h*(3/20)**1.5))


def centered_matrix(form, stationary):
    direction = np.sqrt(stationary / stationary.sum())
    basis = np.linalg.qr(direction[:, None], mode="complete")[0][:, 1:]
    return basis.T @ form @ basis


def endpoint_controls(rng):
    for _ in range(48):
        weights = rng.uniform(size=(9, 9))
        joint = weights @ weights.T
        joint /= joint.sum()
        pi = joint.sum(axis=1)
        m = joint/np.sqrt(np.outer(pi, pi))
        lam = np.linalg.eigvalsh(centered_matrix(m, pi))[-1]
        cells = (np.arange(3), np.arange(3, 6), np.arange(6, 9))
        k = np.arange(6)
        ell = np.linalg.eigvalsh(centered_matrix(m[np.ix_(k, k)], pi[k]))[-1]
        eta = np.linalg.eigvalsh(m[6:, 6:])[-1]
        assert ell <= lam+1.e-14 and lam <= ell+eta+1.e-14
        alpha = 1.
        basis = np.zeros((9, len(cells)))
        for i, cell in enumerate(cells):
            basis[cell, i] = np.sqrt(pi[cell]/pi[cell].sum())
            conditional = joint[cell]/pi[cell].sum()
            marg = conditional.sum(axis=1)
            channel = conditional / np.sqrt(np.outer(marg, conditional.sum(axis=0)))
            spectrum = np.linalg.eigvalsh(centered_matrix(channel @ channel.T, marg))
            alpha = min(alpha, 1-spectrum[-1])
        table = basis.T @ m @ basis
        top = np.linalg.eigvalsh(table)[-2]
        assert lam*lam-alpha*top*lam <= 1-alpha+1.e-13
    print("centered bulk and posterior inequalities passed on 48 positive kernels")


def main():
    rng = np.random.default_rng(91)
    print("uniform cost", cap_constant())
    block = load_block_definition()
    for n, r, beta in ((5, 1, 3.196581051), (8, 2, 3.399810242), (10, 2, 3.493705679)):
        links, phi = flux_links(n)
        coarse, fine = actions(links, r, beta)
        assert abs(coarse-3*beta*(1-abs(math.cos(phi)))) < 1.e-6
        assert coarse <= fine+1.e-10
        ceiling = min(cap_constant(), 3*beta-math.log1p(beta**2/8))
        assert coarse > ceiling+.1
        print(n, "flux", round(coarse, 5), "threshold", round(ceiling+.1, 5))
        random_links = block.su2(rng, (3, n, n, n))
        avg, exact = actions(random_links, r, beta)
        assert avg <= exact+1.e-10
    # Positivity and insertion in finite Haar coordinates.
    a = rng.uniform(size=(7, 7))
    c = a @ a.T
    h = np.array([.1, 2., .3, 5., 12., 4., 16.])
    w = np.diag(np.exp(-h/2))
    t = w @ c @ w
    norm = lambda x: np.linalg.norm(x, 2)
    s = t/norm(t)
    d = np.diag((h > 9).astype(float))
    g = np.eye(7)-d
    eta = math.exp(-9)*norm(c)/norm(t)
    for k in (1, 2, 5):
        sk = np.linalg.matrix_power(s, k)
        assert norm(d @ sk @ d) <= eta
        assert norm(sk-np.linalg.matrix_power(g @ s @ g, k)) <= 2*k*math.sqrt(eta)
    print("finite transfer and slab controls passed")
    endpoint_controls(rng)


if __name__ == "__main__":
    main()
