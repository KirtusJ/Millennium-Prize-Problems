"""Bounded deterministic controls for temporal-score.md. Requires NumPy."""

import json
import numpy as np

from numpy.polynomial.legendre import leggauss


# Midpoint Haar quadrature in the radial angle of the unit three-sphere.
theta = np.pi * (np.arange(192) + 0.5) / 192
c = np.cos(theta)
haar = np.sin(theta)**2
haar /= haar.sum()


def link_partition(t):
    return np.exp(t[..., None] * c) @ haar


def leaf_bridge(beta):
    # Three positive x-links at transverse positions 0,1,2 on side >= 5.
    # Identity exterior and temporal endpoints. The pair terms are y0.y1 and y1.y2.
    # Integrating either leaf gives a single-link partition with tilt beta*(5e0+y1).
    angles, weights = leggauss(14)  # one coordinate of a uniform two-sphere
    transverse = np.sin(theta)[:, None] * angles[None, :]
    t = beta * np.sqrt(26 + 10*c)
    leaf_law = np.exp(t[:, None] * c) * haar
    Z = leaf_law.sum(axis=1)
    leaf_law /= Z[:, None]
    mean = leaf_law @ c
    radial = np.sum(leaf_law * (c - mean[:, None])**2, axis=1)
    middle_weight = haar * np.exp(4*beta*c) * Z**2
    middle_weight /= middle_weight.sum()
    direction_squared = (beta/t)**2 * (1 - c**2)/3
    transverse_var = mean/t
    variance_per_leaf = middle_weight @ (
        transverse_var + (radial - transverse_var) * direction_squared)
    distant_cov = middle_weight @ (mean**2 * direction_squared)

    def log_partition(source, sign):
        # Independent calculation with linear sources on the leaves.
        # Both source signs are measured along the same fixed imaginary quaternion axis.
        def shifted(delta):
            norm2 = t[:, None]**2 + 2*beta*delta*transverse + delta**2
            return link_partition(np.sqrt(norm2))
        angular = (shifted(source) * shifted(sign*source)) @ (weights/2)
        return np.log((haar * np.exp(4*beta*c)) @ angular)

    step = .003
    measured = []
    for sign in (1, -1):
        def curvature(h):
            return (log_partition(h, sign) + log_partition(-h, sign)
                    - 2*log_partition(0, sign)) / h**2
        fd = (4*curvature(step) - curvature(2*step))/3
        prediction = 2*variance_per_leaf + (1+sign)**2 * distant_cov
        assert abs(fd - prediction) < 4e-7
        measured.append(float(fd))
    assert distant_cov > 1e-5
    return {"beta": beta, "leaf_covariance": float(distant_cov),
            "equal_opposite_variances": measured}


def electric_rotor(beta):
    # One SU(2) electric link with conjugacy-invariant source g=x0, u=x0/3.
    law = np.exp(beta * (c-1)) * haar
    law /= law.sum()
    rho1 = law @ c
    rho2 = law @ ((4*c**2-1)/3)
    # Real tangent field (e0-x0*x)/3 has mean e0/4 and degree-two remainder.
    norm_v = haar @ (1-c**2)/9
    transverse_var = law @ (1-c**2)/3
    score_var = beta**2 * transverse_var * norm_v
    mixed = beta * (1/16 + rho2 * (norm_v-1/16))
    premature_projection_loss = beta * rho2 * (haar @ (c**2*(1-c**2)))/9
    n2 = haar @ c**2
    projection = n2*rho1**2/(1-rho1**2)
    assert abs(score_var-beta*rho1/12) < 1e-11
    assert score_var >= projection - 1e-12 and mixed > 0
    assert n2/(1-rho1) <= n2 + score_var + mixed + 1e-12
    assert abs(premature_projection_loss-beta*rho2/72) < 1e-12
    return {"beta": beta, "score": float(score_var), "physical_part": float(projection),
            "mixed": float(mixed), "component_projection_loss": float(premature_projection_loss)}


def angular_floor():
    values = []
    for tilt in (0, 1, 6, 32, 256, 1024):
        w = np.exp(tilt*(c-1)) * haar
        w /= w.sum()
        radial = w @ (c - w @ c)**2
        transverse = w @ (1-c**2)/3
        scaled = (1+tilt)**2 * min(radial, transverse)
        assert scaled > .2
        values.append(float(scaled))
    return values


def conditional_graph():
    # Non-product conditional law with a common random exterior Z.
    # Exact enumeration of a three-link Ising chain conditional on the first slice.
    from itertools import product
    states = np.asarray(list(product((-1, 1), repeat=4)))
    y, z = states[:, :3], states[:, 3]
    field = np.array([.5, -.2, .8])
    v = np.array([.9, -.65, .51])
    w = np.exp(y @ field + y.sum(axis=1)*z*.8 + .6*(y[:, 0]*y[:, 1]+y[:, 1]*y[:, 2]))
    w /= w.sum()
    neighbors = np.column_stack((y[:, 1], y[:, 0]+y[:, 2], y[:, 1]))
    h = y*v
    pred = v*np.tanh(field + .8*z[:, None] + .6*neighbors)
    xi = h-pred
    Rmat = xi.T @ (w[:, None]*xi)
    D = np.trace(Rmat)
    R = Rmat.sum()
    def cov(f):
        fc = f - w @ f
        return fc.T @ (w[:, None]*fc)
    I, J = cov(h).sum(), cov(pred).sum()
    assert abs(J - (I-2*D+R)) < 1e-13
    assert abs(Rmat[0, 2]) < 1e-13 and abs(cov(h)[0, 2]-cov(pred)[0, 2]) < 1e-13
    assert abs(cov(h)[0, 2]) > .02
    assert .75*I <= D+J <= 157*I
    return {"variance": float(I), "local": float(D), "predicted": float(J),
            "nonneighbor_covariance": float(cov(h)[0, 2])}


def row_geometry(n):
    from itertools import product
    def label(axis, x):
        j, k = (axis+1) % 3, (axis+2) % 3
        side_color = 2 if n % 2 and x[k] == n-1 else x[k] % 2
        group = (axis, side_color, x[j] >= n//2)
        return group, (x[axis], x[k]), x[j]
    hits, groups = 0, set()
    for x in product(range(n), repeat=3):
        for axis in range(3):
            group, row, position = label(axis, x)
            groups.add(group)
            count = 0
            for other in range(3):
                if other == axis:
                    continue
                for sign in (-1, 1):
                    y = list(x)
                    y[other] = (y[other]+sign) % n
                    peer, peer_row, peer_pos = label(axis, y)
                    if peer == group:
                        assert peer_row == row and abs(position-peer_pos) == 1
                        count += 1
            assert count in (1, 2)
            hits += count
    assert len(groups) <= 18
    return {"side": n, "classes": len(groups), "row_bonds": hits//2}


def tilted_row(beta):
    # Finite angular quadrature tests a different rotation and local tilt per bond.
    rng = np.random.default_rng(813)
    points = rng.normal(size=(16, 4))
    points /= np.linalg.norm(points, axis=1)[:, None]
    fields = rng.normal(size=(7, 4))
    site = np.exp(beta * (fields @ points.T))
    site /= site.sum(axis=1)[:, None]
    bonds = []
    for _ in range(6):
        rotation, _ = np.linalg.qr(rng.normal(size=(4, 4)))
        bonds.append(np.exp(beta * (points @ rotation @ points.T)))
    message, transitions = site[-1], []
    for i in reversed(range(6)):
        kernel = bonds[i] * message[None, :]
        norm = kernel.sum(axis=1)
        transitions.insert(0, kernel / norm[:, None])
        message = site[i] * norm
        message /= message.sum()
    p = np.tanh(beta)
    prod = np.eye(len(points))
    margins = []
    for lag, kernel in enumerate(transitions, start=1):
        prod = prod @ kernel
        tv = np.max(np.abs(prod[:, None, :] - prod[None, :, :]).sum(axis=-1))/2
        assert tv <= p**lag + 1e-13
        obs = prod @ points[:, 1]
        covariance = message @ ((points[:, 0]-message @ points[:, 0])*obs)
        assert abs(covariance) <= p**lag + 1e-13
        margins.append(float(p**lag-tv))
    return {"beta": beta, "smallest_tv_margin": min(margins)}


if __name__ == "__main__":
    print(json.dumps({"three_link_wilson": [leaf_bridge(b) for b in (.3, 3.49, 8.)],
                      "electric_rotor": [electric_rotor(b) for b in (.1, 3.49, 32.)],
                      "scaled_link_floors": angular_floor(), "conditional_graph": conditional_graph(),
                      "row_geometry": [row_geometry(n) for n in (5, 6, 9)],
                      "tilted_rows": [tilted_row(b) for b in (.3, 2, 6)]},
                     indent=2))
