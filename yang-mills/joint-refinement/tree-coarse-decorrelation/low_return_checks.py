"""Finite SU(2) geometry and exact non-Wilson spectral controls. No trajectories."""
from fractions import Fraction
from itertools import product
import math

import numpy as np

from checks import load_block_definition, root_vectors


def homogeneous_and_twists():
    block = load_block_definition()
    for r in (1, 2, 3):
        n = 5 * r
        coefficients = []
        for angle in (.02, .01):
            links = np.tile(np.eye(2, dtype=complex), (3, n, n, n, 1, 1))
            c, s = math.cos(angle), math.sin(angle)
            links[0] = np.diag([c + 1j*s, c - 1j*s])
            links[1] = np.array([[c, 1j*s], [1j*s, c]])
            fields = block.block(links, r)
            root = root_vectors(links, fields, r)[0]
            coefficients.append(root @ root / angle**4)
        assert abs(coefficients[1] - 4) < abs(coefficients[0] - 4) < .05
        print(f"r={r}, local squared xy norm / angle^4: {coefficients[0]:.6f}, {coefficients[1]:.6f}")

    r, n = 2, 10
    rng = np.random.default_rng(1204)
    links = block.su2(rng, (3, n, n, n))
    rooted = root_vectors(links, block.block(links, r), r)
    for axis in range(3):
        twisted = links.copy()
        # An interior seam also crosses non-winding root paths.
        index = [axis, slice(None), slice(None), slice(None)]
        index[axis + 1] = 2
        twisted[tuple(index)] *= -1
        moved = root_vectors(twisted, block.block(twisted, r), r)
        np.testing.assert_allclose(rooted, moved, rtol=0, atol=1e-13)
    print("All three independent center twists preserve the full rooted vectors.")


def dyadic_weights():
    # F(x) is the spectral mass of the binary shape in the low window K<=x.
    for levels in (4, 16, 64):
        deficits = [Fraction(1, 2**j) for j in range(2, 2 + levels)]
        masses = [x / 16 for x in deficits]
        cumulative = Fraction(0)
        for x, mass in reversed(list(zip(deficits, masses))):
            cumulative += mass
            assert cumulative <= x / 8
        inverse = sum(w / x for w, x in zip(masses, deficits))
        assert inverse == Fraction(levels, 16)
        fast_mass = 1 - sum(masses)
        deficit_floor = Fraction(3, 4) * fast_mass
        assert deficit_floor >= Fraction(93, 128)
        print(f"{levels} low levels: inverse {float(inverse):g}, normalized >= {float(inverse*deficit_floor):.5f}")

    # At four levels enumerate the hidden states and integrate out the uniform
    # threshold. The conditional expectation has precisely the singleton weights.
    deficits = np.exp2(-np.arange(2, 6, dtype=float))
    states = np.asarray(list(product((-1, 1), repeat=4)))
    response = states @ (np.sqrt(deficits) / 4)
    assert np.max(abs(response)) < 1
    for mask in product((False, True), repeat=4):
        moment = np.mean(response * np.prod(states[:, np.array(mask)], axis=1))
        expected = np.sqrt(deficits[np.array(mask)][0])/4 if sum(mask) == 1 else 0
        assert abs(moment - expected) < 1e-14


def event_and_mixture():
    # Two independent fair signs with transfer deficits x and y. Observe both.
    # The slow sign alone has normalized return one at every cutoff.
    for x in (Fraction(1, 16), Fraction(1, 256)):
        y = 1 - x
        low_inverse = 1/x
        balanced_product = (x+y) * low_inverse / 4
        assert balanced_product == low_inverse / 4
        # The event is slow sign = +1, tested against the slow sign.
        one_way_exit = x / 4
        witness = Fraction(1, 2)**2 / one_way_exit
        assert witness == low_inverse
    print("Balanced mixture and one-way event normalization checked.")


def rare_event():
    # Hidden fair sign H and independent Bernoulli(p) gate G. Each is
    # retained or independently redrawn from stationarity at the stated rate.
    for p in (Fraction(1, 16), Fraction(1, 256), Fraction(1, 1024)):
        slow = 1 - p**2
        weight = p / (2 - p)
        inverse = weight / p**2
        deficit_floor = (1 - weight) * (1 - p)
        assert deficit_floor * inverse > 1 / (3*p)
        for j in (1, 2, 5):
            for plus, gate in product((0, 1), repeat=2):
                next_plus = Fraction(1, 2) + slow**j * (plus - Fraction(1, 2))
                next_gate = p + p**j * (gate - p)
                assert next_plus * next_gate <= 2*p
    print("Rare event: uniform endpoint entry bound with a divergent deep-infrared return.")


def fixed_curvature_control():
    # Reflecting heat in the CDF coordinates of a fixed truncated Gaussian.
    x, weights = np.polynomial.legendre.leggauss(40)
    density = np.exp(-x**2 / 2)
    weights = weights * density / (weights @ density)
    endpoint = math.erf(1 / math.sqrt(2))
    cdf = np.array([(1 + math.erf(v / math.sqrt(2)) / endpoint) / 2 for v in x])
    modes = np.sqrt(2) * np.cos(np.pi * cdf[:, None] * np.arange(1, 4))
    np.testing.assert_allclose(weights @ modes, 0., atol=1e-13)
    np.testing.assert_allclose(modes.T @ (weights[:, None] * modes), np.eye(3), atol=1e-13)
    deficits = [-math.expm1(-speed * math.pi**2) for speed in (1e-2, 1e-4, 1e-6)]
    assert deficits[-1] < 1e-5 and deficits[0] > .09
    print("Fixed slice curvature and fine-detail gap; retained deficits at unit lag:",
          ", ".join(f"{d:.7g}" for d in deficits))


if __name__ == "__main__":
    homogeneous_and_twists()
    dyadic_weights()
    event_and_mixture()
    rare_event()
    fixed_curvature_control()
