"""Deterministic tests of the Wilson link integration and the intermediate time cut."""
from collections import defaultdict
from fractions import Fraction
from itertools import product
import json
import math
import os
from pathlib import Path
import sys

os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["OMP_NUM_THREADS"] = "1"
import numpy as np

ym_root = next(p for p in Path(__file__).resolve().parents if p.name == "yang-mills")
sys.path.insert(0, str(ym_root / "z4" / "reviews" / "r11-match"))
import ym


def action_test():
    size, length = 8, 4
    rng = np.random.default_rng(4711)
    # (mu, t, x, y, z), positive y direction
    side = [(2, 1, 2, y, 2) for y in range(1, 1 + length)]
    neighbor = [(2, 1, 2, y, 3) for y in range(1, 1 + length)]

    def face_sum(field):
        return sum(ym.plaq_field(field, mu, nu)[..., 0].sum()
                   for mu in range(4) for nu in range(mu + 1, 4))

    errors = {}
    for name, field in (("cold", ym.cold_start(size)), ("seeded", ym.hot_start(size, rng))):
        changed = field.copy()
        staples = ym.staple(field, 2, range(4))
        predicted = 0.0
        for link in side:
            new = rng.normal(size=4)
            new /= np.linalg.norm(new)
            predicted += ym.qmul(new - field[link], staples[link[1:]])[0]
            changed[link] = new
        new_staples = ym.staple(changed, 2, range(4))
        assert all(np.array_equal(staples[link[1:]], new_staples[link[1:]]) for link in side)
        errors[name] = float(abs((face_sum(changed) - face_sum(field)) - predicted))
        assert errors[name] < 1e-10

    cold = ym.cold_start(size)
    changes = []
    for links in (side, neighbor, side + neighbor):
        field = cold.copy()
        for link in links:
            field[link] *= -1
        changes.append(int(face_sum(field) - face_sum(cold)))
    interaction = changes[2] - changes[0] - changes[1]
    assert interaction == 4 * length
    return dict(side_links=length, extent=size, prediction_errors=errors,
                adjacent_side_changes=changes, mixed_change=interaction)


def adjacent_channels(beta, order):
    # Two parallel sides, one step apart, all other 4D links set to identity.
    # At each longitudinal position use the two class angles and the cosine
    # of the angle between the quaternion axes.
    nodes, weights = np.polynomial.legendre.leggauss(order)
    angles = (nodes + 1) * math.pi / 2
    radial = weights * np.sin(angles)**2
    q, p = np.cos(angles)[:, None, None], np.cos(angles)[None, :, None]
    cross = np.sin(angles)[:, None, None] * np.sin(angles)[None, :, None] * nodes
    q_dagger, q_product = q*p + cross, q*p - cross
    weight = radial[:, None, None] * radial[None, :, None] * weights
    weight *= np.exp(beta * (5*q + 5*p + q_dagger - 11))
    weight /= weight.sum()

    def mean(value):
        return float(np.sum(weight * value))

    def adjoint_trace(real):
        return 4*real**2 - 1

    tr_prod = mean(adjoint_trace(q) * adjoint_trace(p))
    t = mean(adjoint_trace(q)) / 3
    scalar = mean(adjoint_trace(q_dagger)) / 3
    antisymmetric = (tr_prod - mean(adjoint_trace(q_product))) / 6
    traceless = (tr_prod - scalar - 3*antisymmetric) / 5
    direct = mean((1-q*q) * (1-p*p))
    assert abs(direct - (9 - 18*t + scalar + 3*antisymmetric + 5*traceless)/16) < 2e-13
    return np.array([t, scalar, antisymmetric, traceless])


def adjacent_side_test():
    rows = []
    for beta in (0.0, 3.196581051, 3.493705679):
        coarse = adjacent_channels(beta, 28)
        fine = adjacent_channels(beta, 44)
        disagreement = float(np.max(np.abs(coarse - fine)))
        assert disagreement < 2e-9
        t, scalar, antisymmetric, traceless = map(float, fine)
        lengths = []
        for m in (1, 4, 16, 64, 128):
            value = (9 - 18*t**m + scalar**m + 3*antisymmetric**m + 5*traceless**m)/16
            independent = 9*(1-t**m)**2/16
            bound = (21/16) * math.exp(-m/(1+4*beta))
            assert abs(value - 9/16) <= bound + 2e-14
            if beta and m == 1:
                assert abs(value - independent) > 1e-5
            if beta == 0:
                assert abs(value - 9/16) < 1e-13
            lengths.append(dict(links=m, joint=value, product_of_means=independent,
                                haar_error_bound=bound))
        rows.append(dict(beta=beta, quadrature_difference=disagreement,
                         channels=fine.tolist(), lengths=lengths))
    return rows


def periodic_cut():
    # Exact finite ring with positive symmetric transfer. Insertions at 0,2.
    transfer = ((3, 1), (1, 2))
    marks = []
    for state in product(range(2), repeat=8):
        weight = math.prod(transfer[state[j-1]][bit] for j, bit in enumerate(state))
        marks.append((weight, state))
    total = sum(weight for weight, _ in marks)
    mean = Fraction(sum(w*s[2] for w,s in marks), total)
    cov = Fraction(sum(w*s[0]*s[2] for w,s in marks), total) - mean**2

    def projection(planes):
        blocks = defaultdict(lambda: [0, 0, 0])
        for w, state in marks:
            row = blocks[tuple(state[i] for i in planes)]
            row[0] += w
            row[1] += w * state[0]
            row[2] += w * state[2]
        cross = sum(Fraction(u*v, n*total) for n,u,v in blocks.values()) - mean**2
        mirror = sum(Fraction(v*v, n*total) for n,u,v in blocks.values()) - mean**2
        return cross, mirror

    both, mirror = projection((1, 5))
    entrance_only, _ = projection((1,))
    assert both == mirror == cov > 0
    assert entrance_only != cov
    return dict(centered_pair=str(cov), two_cut_covariance=str(both),
                projected_variance=str(mirror), one_cut_covariance=str(entrance_only))


def inverse_ratio_support():
    # A4's test of Z4's inverse cross-ratio with missing endpoint pairs.
    kernel = ((1, 1, 0), (1, 10, 1), (0, 1, 1))
    pairs = tuple(product(range(3), repeat=2))
    z = sum(kernel[i][i] for i in range(3))
    z2 = sum(kernel[i][j]**2 for i, j in pairs)
    diagonal = lambda i, j: kernel[i][i]*kernel[j][j]
    observed = Fraction(sum(diagonal(i, j) for i,j in pairs if kernel[i][j]), z2)
    full = Fraction(z*z, z2)
    forward = Fraction(z2, z*z)
    assert (observed, full, forward) == (Fraction(71,53), Fraction(72,53), Fraction(53,72))
    return dict(inverse_mean=str(observed), unrestricted_ratio=str(full), forward_mean=str(forward))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    print(json.dumps(dict(action=action_test(), adjacent=adjacent_side_test(),
                          time_cut=periodic_cut(), inverse_ratio=inverse_ratio_support()), indent=2))
