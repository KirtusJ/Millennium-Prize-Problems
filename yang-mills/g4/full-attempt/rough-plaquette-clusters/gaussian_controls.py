"""Open Dirichlet geometry, gauge recovery, harmonic response and bounded Gaussian quadrature."""
from collections import Counter, defaultdict
from itertools import combinations, product
import json
import math
import os
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["OMP_NUM_THREADS"] = "1"
import numpy as np
from wilson_readings import ym

AXES = range(4)
PLANES = tuple(combinations(AXES, 2))
IDENTITY = np.array([1., 0., 0., 0.])


def step(x, axis):
    return tuple(v + (i == axis) for i, v in enumerate(x))


def norm(x):
    return np.linalg.norm(x, axis=-1)


class Cube:
    def __init__(self, side, time_length=None):
        self.side = side
        self.lengths = (side if time_length is None else time_length, side, side, side)
        self.sites = list(product(*(range(n+1) for n in self.lengths)))
        self.edges = [(x, i) for x in self.sites for i in AXES if x[i] < self.lengths[i]]
        self.index = {e: k for k, e in enumerate(self.edges)}
        self.boundary, self.forest, self.free = [], [], []
        for k, (x, i) in enumerate(self.edges):
            tangential = any(x[j] in (0, self.lengths[j]) for j in AXES if j != i)
            incoming = i == 0 and x[0] + 1 < self.lengths[0]
            if tangential:
                self.boundary.append(k)
            elif incoming:
                self.forest.append(k)
            else:
                self.free.append(k)
        faces = [(x, i, j) for x in self.sites for i, j in PLANES
                 if x[i] < self.lengths[i] and x[j] < self.lengths[j]]
        self.faces = faces
        self.words = np.asarray([[self.index[e] for e in ((x, i), (step(x, i), j),
                                                         (step(x, j), i), (x, j))]
                                 for x, i, j in faces])
        self.D = self.curl(np.eye(len(self.edges))[:, self.free])
        self.cholesky = np.linalg.cholesky(self.D.T @ self.D)

    def curl(self, logs):
        i, j, k, l = self.words.T
        return logs[..., i, :] + logs[..., j, :] - logs[..., k, :] - logs[..., l, :]

    def products(self, links):
        i, j, k, l = self.words.T
        return ym.qmul(ym.qmul(links[..., i, :], links[..., j, :]),
                       ym.qmul(ym.qdag(links[..., k, :]), ym.qdag(links[..., l, :])))

    def flux(self, theta):
        field = np.zeros((len(self.edges), 3))
        for k, (x, direction) in enumerate(self.edges):
            if direction == 2:
                field[k, 2] = theta * x[1]
        return field

    def relative_gauge(self, links):
        gauge = {}
        for x in self.sites:
            if any(v in (0, n) for v, n in zip(x, self.lengths)):
                gauge[x] = IDENTITY
            else:
                prev = (x[0] - 1, *x[1:])
                gauge[x] = ym.qmul(gauge[prev], links[self.index[(prev, 0)]])
        return self.transform(links, gauge)

    def transform(self, links, gauge):
        left = np.array([gauge[x] for x, i in self.edges])
        right = np.array([gauge[step(x, i)] for x, i in self.edges])
        return ym.qmul(ym.qmul(left, links), ym.qdag(right))


def geometry(cube, rng):
    ell = cube.side
    D = cube.D
    one = cube.flux(1.)
    harmonic = cube.curl(one)
    M = ell**2 * (ell + 1)**2
    assert np.sum(harmonic**2) == M and not np.any(D.T @ harmonic)
    fixed_edges = set(cube.boundary)
    fixed_flux_faces = sum(bool(h[2]) and all(e in fixed_edges for e in row)
                           for h, row in zip(harmonic, cube.words))
    assert fixed_flux_faces == 4*ell**3 and M-fixed_flux_faces == ell**2*(ell-1)**2
    boundary = one.copy()
    boundary[cube.free] = 0.
    c = cube.curl(boundary)
    Q, _ = np.linalg.qr(D, mode="reduced")
    assert np.max(np.abs(c - Q @ (Q.T @ c) - harmonic)) < 6e-14
    diagonal = (Q*Q).sum(axis=1)
    assert min(diagonal) >= 0 and max(diagonal) <= 1 + 2e-14
    assert len(cube.forest) == (ell - 1)**4

    # A flat, nonconstant pure-gauge boundary has potentially nontrivial top columns.
    frame = {x: ym.qexp(.08 * rng.normal(size=3)) for x in cube.sites}
    frame.update({x: ym.qexp(rng.normal(size=3)) for x in cube.sites if all(0<v<ell for v in x)})
    flat = np.array([ym.qmul(ym.qdag(frame[x]), frame[step(x, i)]) for x, i in cube.edges])
    relative = cube.relative_gauge(flat)
    rel_frame = {x: frame[(0, *x[1:])] if all(0<v<ell for v in x) else frame[x] for x in cube.sites}
    target = np.array([ym.qmul(ym.qdag(rel_frame[x]), rel_frame[step(x, i)]) for x, i in cube.edges])
    assert np.max(np.abs(relative-target)) < 2e-14
    top = [cube.index[((ell-1, *z), 0)] for z in product(range(1, ell), repeat=3)]
    top_distance = float(np.max(norm(relative[top, 1:])))
    assert top_distance > 1e-3 and np.max(np.abs(cube.products(relative)-IDENTITY)) < 1e-13

    # Relative gauge recovers arbitrary noncommuting forest fields after a large interior gauge.
    logs = .06 * rng.normal(size=(len(cube.edges), 3))
    logs[cube.forest] = 0.
    links = ym.qexp(logs)
    frame = {x: ym.qexp(2*rng.normal(size=3)) if all(0<v<ell for v in x) else IDENTITY for x in cube.sites}
    recovered = cube.relative_gauge(cube.transform(links, frame))
    recovery = float(np.max(np.abs(recovered-links)))
    assert recovery < 1e-13
    direct = float(np.sum(1-cube.products(links)[:, 0]))
    alt = float(np.sum(1-cube.products(cube.transform(links, frame))[:, 0]))
    assert abs(direct-alt) < 3e-11
    return dict(side=ell, faces=len(cube.faces), boundary=len(cube.boundary), forest=len(cube.forest),
                free=len(cube.free), max_curl_leverage=float(max(diagonal)), unit_flux_energy_twice=M,
                fixed_flux_faces=fixed_flux_faces,
                max_gauge_recovery_error=recovery, nontrivial_top_column_sine=top_distance)


def tiled_count():
    # Check exactly how face/edge/corner terms recombine on a 2-by-2-by-2-by-2 periodic tiling.
    cube = Cube(2)
    period = 4
    entries = defaultdict(list)
    edge_skeleton = set(cube.boundary)
    for offset in product((0, 2), repeat=4):
        for row, (x, i, j) in enumerate(cube.faces):
            y = tuple((u+v) % period for u, v in zip(x, offset))
            fixed = all(e in edge_skeleton for e in cube.words[row])
            entries[(y, i, j)].append(fixed)
    multiplicity = Counter()
    for (x, i, j), labels in entries.items():
        assert len(set(labels)) == 1
        crossing = sum(x[k] % 2 == 0 for k in AXES if k not in (i, j))
        assert len(labels) == 2**crossing and labels[0] == (crossing > 0)
        assert len(labels) - sum(labels) + int(labels[0]) == 1
        multiplicity[len(labels)] += 1
    assert len(entries) == 6*period**4
    return {str(k): v for k, v in sorted(multiplicity.items())}


def weights(cube, samples, beta, field):
    """Importance weights W/G in principal-log coordinates, including constant boundary plaquettes."""
    total = len(samples)
    weights_out = []
    for offset in range(0, total, 32):
        gaussian = samples[offset:offset+32] / math.sqrt(beta)
        logs = np.broadcast_to(field, (len(gaussian), *field.shape)).copy()
        # The fixed classical solution is already the Gaussian mean in the chosen forest.
        logs[:, cube.free, :] += gaussian
        radii = norm(logs[:, cube.free, :])
        inside = np.all(radii < np.pi, axis=1)
        qr = cube.products(ym.qexp(logs))
        # Near the identity the vector part measures the action without subtractive cancellation.
        action = .5*np.sum((qr[..., 0]-1)**2 + np.sum(qr[..., 1:]**2, axis=-1), axis=1)
        gauss_action = .5*np.sum(cube.curl(logs)**2, axis=(1, 2))
        log_haar = 2*np.sum(np.log(np.abs(np.sinc(radii/np.pi))), axis=1)
        weights_out.extend(np.where(inside, np.exp(log_haar + beta*(gauss_action-action)), 0.))
    return np.array(weights_out)


def pilot(cube):
    # Same Gaussian noise for both boundary conditions and all couplings. No coverage claim.
    seed = 477651
    rng = np.random.default_rng(seed)
    count = 1024
    q = len(cube.free)
    noise = rng.normal(size=(q, count*3))
    normals = np.linalg.solve(cube.cholesky.T, noise).reshape((q, count, 3)).transpose(1, 0, 2)
    rows = []
    for beta in (32, 128, 512):
        M = cube.side**2*(cube.side+1)**2
        zero = weights(cube, normals, beta, cube.flux(0.))
        flux = weights(cube, normals, beta, cube.flux(1/math.sqrt(beta*M)))
        assert np.isfinite(zero).all() and np.isfinite(flux).all() and min(zero) > 0 and min(flux) > 0
        cost = .5 - np.log(np.mean(flux)/np.mean(zero))
        rows.append(dict(beta=beta, ZW_over_ZG_zero=float(np.mean(zero)), ZW_over_ZG_flux=float(np.mean(flux)),
                         estimated_flux_cost=float(cost),
                         estimated_TV_zero=float(.5*np.mean(np.abs(zero/np.mean(zero)-1))),
                         estimated_TV_flux=float(.5*np.mean(np.abs(flux/np.mean(flux)-1)))))
    return dict(side=cube.side, proposal="Dirichlet Maxwell", seed=seed, samples=count,
                prescribed_flux_tau=1, rows=rows)


if __name__ == "__main__":
    rng = np.random.default_rng(490362)
    geometries = [geometry(Cube(n), rng) for n in (2, 3, 4)]
    print(json.dumps(dict(geometry=geometries, tiling=tiled_count(), quadrature=pilot(Cube(2))), indent=2))
