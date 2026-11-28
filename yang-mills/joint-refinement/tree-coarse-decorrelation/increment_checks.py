"""Deterministic controls and a two-lag read of the four archived evaluation chains."""
from fractions import Fraction
from pathlib import Path

import numpy as np


def hidden_sign_controls():
    # In the balanced shape / orthogonal residual basis, the two-time kernel
    # on the centered subspace is rho times the projection onto the hidden sign.
    for rho in (Fraction(1, 2), Fraction(49, 50), Fraction(999, 1000)):
        first = rho / 2
        second = rho**2 / 2
        mixed = rho / 2
        deficit = 1 - first
        cosine = mixed / deficit
        shape_return = 1 + rho / (2 * (1 - rho))
        assert mixed**2 == second - first**2
        assert 1 - cosine**2 == 1 / (deficit * shape_return)
        assert cosine == rho / (2 - rho)
        for steps in (1, 2, 5):
            pure_return = rho**steps / 2
            assert 2 * pure_return == rho**steps
    print("Exact hidden-sign identities passed for 3 transfer eigenvalues.")


def unbalanced_control():
    # eta is the squared shape projection of the slow parity.
    for eta in (Fraction(1, 10), Fraction(1, 100), Fraction(1, 1000)):
        rho = 1 - eta**2
        first, second = rho * eta, rho**2 * eta
        residual_deficit = 1 - rho * (1 - eta)
        cosine_squared = rho**2 * eta * (1 - eta) / ((1 - first) * residual_deficit)
        assert first <= eta and second <= eta
        assert cosine_squared * residual_deficit <= eta / (1 - eta)
        assert cosine_squared > 1 - 2 * eta and residual_deficit < 2 * eta
    print("Vanishing shape return can coexist with nearly parallel increments when the residual is slow.")


def hidden_fine_control():
    # Eight equally indexed states with unequal stationary weights for H and X.
    states = [(h, x, z) for h in (-1, 1) for x in (-1, 1) for z in (-1, 1)]
    hidden, shape, plane = np.asarray(states).T
    weights = (1 + hidden * shape / np.sqrt(2)) / 8
    # All residuals given X span Z and XZ in this full observed algebra.
    residual = np.column_stack((plane, shape * plane))
    rho = .999
    transfer = (1 + rho * np.outer(hidden, hidden)) * weights
    assert np.allclose(transfer.sum(axis=1), 1)
    assert np.allclose(transfer @ residual, 0)
    shape_resolvent = np.linalg.solve(np.eye(8) - transfer + weights, shape)
    integrated = np.dot(weights * shape, shape_resolvent)
    assert np.isclose(integrated, 1 + rho / (2 * (1 - rho)))
    print(f"Hidden fine state: integrated shape return {integrated:.1f}, mixed block zero.")


def lag_statistics(values, lag):
    centered = values - values.mean()
    variance = np.mean(centered**2)
    if variance <= 0:
        raise ValueError("Constant coordinate has no normalized increment")
    def moment(steps):
        other = np.roll(centered, -steps * lag, axis=1)
        return np.mean(centered * other) / variance
    first, second = moment(1), moment(2)
    return first, second, second - first**2


def archived_rows():
    folder = Path(__file__).resolve().parent
    print("side start coordinate  m1       m2       spread   half1    half2")
    for side in (5, 10):
        for role in ("cold", "hot"):
            with np.load(folder / f"resolution-{side}-{role}.npz") as archive:
                raw, lag = archive["gram"], int(archive["lag"])
            assert raw.shape == (128, side) and lag == side // 5
            for label, values in (("Gram", raw), ("sign", np.sign(raw))):
                full = lag_statistics(values, lag)
                halves = [lag_statistics(block, lag)[2] for block in np.split(values, 2)]
                print(f"{side:4} {role:5} {label:6}", " ".join(f"{x:8.4f}" for x in (*full, *halves)))


if __name__ == "__main__":
    hidden_sign_controls()
    unbalanced_control()
    hidden_fine_control()
    archived_rows()
