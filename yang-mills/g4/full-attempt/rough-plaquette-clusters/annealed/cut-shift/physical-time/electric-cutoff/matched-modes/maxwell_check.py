"""Eight-alias transverse Maxwell blocks, high occupations and a local slow-mode control."""
from itertools import product
import json
import numpy as np


def polarizations(q):
    direction = np.expm1(1j*q)
    _, _, vh = np.linalg.svd(direction.conj()[None, :], full_matrices=True)
    basis = vh.conj().T[:, 1:]
    assert np.linalg.norm(direction.conj() @ basis) < 1e-12
    return basis, float(np.vdot(direction, direction).real)


def energy(lam):
    return 2*np.arcsinh(np.sqrt(lam)/2)


def alias(p, k):
    coarse, coarse_lam = polarizations(2*p)
    weighted = []
    eigenvalues = []
    for shift in product((0, 1), repeat=3):
        q = p+np.pi*np.array(shift)
        transverse, lam = polarizations(q)
        block = coarse.conj().T @ ((1+np.exp(1j*q))[:, None]*transverse)
        weighted.append(block/(lam*(4+lam))**0.25)
        eigenvalues.extend([energy(lam)]*2)
    obs = np.column_stack(weighted)
    eig, vec = np.linalg.eigh(obs @ obs.conj().T)
    assert eig.min() > 0
    j = obs.conj().T @ ((vec/np.sqrt(eig)) @ vec.conj().T)
    assert np.linalg.norm(j.conj().T @ j - np.eye(2)) < 1e-12
    qproj = np.eye(16)-j @ j.conj().T
    w = np.array(eigenvalues)*k
    d = np.exp(-w)
    weighted_d = d/np.sqrt(-np.expm1(-2*w))
    loss = np.linalg.norm(qproj*weighted_d, 2)
    leak = np.linalg.norm(qproj*d, 2)
    coarse_step = np.exp(-k*energy(coarse_lam)/2)
    comp = np.linalg.eigvalsh(j.conj().T @ (d[:, None]*j))
    denom = min(-np.expm1(-k*energy(coarse_lam)/2), 1-comp.max())
    rel = np.max(abs(comp-coarse_step))/denom
    for count in (1, 2, 17, 512, 10000):
        assert np.max(abs(comp**count-coarse_step**count)) <= rel+1e-11
    return float(loss), float(leak), float(rel)


def main():
    rng = np.random.default_rng(137)
    rows = []
    for k in (2, 8, 32, 128):
        points = [rng.uniform(-np.pi/2, np.pi/2, 3) for _ in range(12)]
        points += [s*np.array([1., .25, -.1])/k for s in (.0001, .01, .5, 1., 2.)]
        vals = np.array([alias(p, k) for p in points])
        axial = np.sqrt(k)*alias(np.array([1/k, 0., 0.]), k)[1]
        loss = np.sqrt(k)*vals[:, 0].max()
        rel = k*vals[:, 2].max()
        assert .05 < axial < 2 and loss < 3 and rel < 4
        rows.append(dict(k=k, scaled_weighted_loss=loss, scaled_compression=rel,
                         scaled_axial_leak=axial))
    ou = []
    t = .2
    for n in (4, 8, 16, 32):
        v = 4*np.sin(np.pi*np.fft.fftfreq(n))**2
        h = 1/n+n*n*(v[:, None, None]+v[None, :, None]+v[None, None, :])
        d = np.exp(-t*h)
        per_site = np.mean(d*d/(-np.expm1(-2*t*h)))
        assert per_site*n*n < 3 and abs(h.min()-1/n) == 0
        ou.append(dict(n=n, scaled_site_trace=float(per_site*n*n),
                       uniform_mode=float(np.exp(-t/n))))
    print(json.dumps(dict(maxwell=rows, local_ou=ou), indent=2))


if __name__ == "__main__":
    main()
