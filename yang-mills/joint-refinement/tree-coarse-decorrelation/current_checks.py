"""Bounded controls for one-step-current.md. Run with Python and NumPy."""

import json
import numpy as np


def circle_current(beta):
    # Pick phi = W Omega. The kernel phi(x) c(x,y) phi(y) then specifies both
    # W and the positive top eigenfunction exactly, including their derivatives.
    n = 96
    x = 2 * np.pi * np.arange(n) / n
    delta = x[:, None] - x[None, :]
    phi = np.exp(0.45 * np.cos(x) + 0.22 * np.cos(2 * x))
    log_phi_d = -0.45 * np.sin(x) - 0.44 * np.sin(2 * x)
    log_phi_dd = -0.45 * np.cos(x) - 0.88 * np.cos(2 * x)
    temporal = np.exp(beta * np.cos(delta))
    joint = phi[:, None] * temporal * phi[None, :]
    joint /= joint.sum()
    nu = joint.sum(axis=1)
    transition = joint / nu[:, None]
    score = -beta * np.sin(delta)
    pure = -beta * np.cos(delta)
    mean_score = (transition * score).sum(axis=1)
    log_z_dd = (transition * (pure + (score - mean_score[:, None]) ** 2)).sum(axis=1)
    magnetic_dd = (log_phi_dd - log_z_dd) / 2
    du = np.cos(x) - 0.4 * np.sin(2 * x)
    ddu = -np.sin(x) - 0.8 * np.cos(2 * x)
    g = -ddu - (log_phi_d + mean_score) * du
    bx = -ddu[:, None] - (log_phi_d[:, None] + score) * du[:, None]
    j = bx - bx.T
    mixed = np.sum(joint * (-pure) * du[:, None] * du[None, :])
    half_j2 = np.sum(joint * j**2) / 2
    bochner = nu @ (g**2 + ddu**2) / 2 - np.sum(
        joint * (magnetic_dd[:, None] + pure) * du[:, None] ** 2
    )
    variance = np.sum(joint * ((score - mean_score[:, None]) * du[:, None]) ** 2)
    errors = [
        abs(nu @ g),
        np.max(np.abs((transition * j).sum(axis=1) - g)),
        abs(np.sum(joint * bx * bx.T) + mixed),
        abs(np.sum(joint * bx**2) - bochner),
        abs(half_j2 - (nu @ g**2 + variance + mixed)),
    ]
    assert max(errors) < 2e-11, errors
    if beta:
        assert abs(mixed) > 0.05  # Reversing the mixed sign would be visible.
    inverse = np.linalg.solve(np.eye(n) - transition + nu[None, :], g)
    exact_inverse = nu @ (g * inverse)
    assert exact_inverse <= half_j2 + 2e-11
    if beta == 0:
        assert abs(half_j2 - nu @ g**2) < 2e-11
    return {"beta": beta, "identity_error": float(max(errors)),
            "inverse": float(exact_inverse), "current_bound": float(half_j2)}


def central_link():
    # The perturbed configuration stays in a diagonal SU(2) subgroup. Store
    # its two conjugate eigenphases by the positive-eigenangle convention.
    def plaquettes(step):
        angle = np.zeros((5, 5, 5, 3))
        angle[0, 0, 0, 0] = np.pi + step
        loops = []
        for i, j in ((0, 1), (0, 2), (1, 2)):
            loops.append(angle[..., i] + np.roll(angle[..., j], -1, axis=i)
                         - np.roll(angle[..., i], -1, axis=j) - angle[..., j])
        return np.array(loops)

    step = 0.001
    base = plaquettes(0)
    assert np.count_nonzero(np.cos(base) < 0) == 4
    assert np.abs(np.sin(base)).max() < 1e-14
    # Subtract face by face before summing. The Wilson spatial half-weight is 1/2.
    hessian = np.sum(np.cos(plaquettes(step)) + np.cos(plaquettes(-step))
                     - 2 * np.cos(base)) / (2 * step**2)
    assert abs(hessian - 2) < 3e-7
    return {"negative_faces": 4, "magnetic_hessian_per_beta": float(hessian)}


def electric_rotor():
    # Haar radial quadrature and normalized SU(2) character of degree n.
    theta = (np.arange(512) + 0.5) * np.pi / 512
    smallest_slack = float("inf")
    for beta in (0.4, 2, 4, 12):
        weights = np.exp(beta * (np.cos(theta) - 1)) * np.sin(theta) ** 2
        for n in (1, 2, 3):
            character = np.sin((n + 1) * theta) / ((n + 1) * np.sin(theta))
            rho = weights @ character / weights.sum()
            ell = n * (n + 2)
            for k in (1, 3, 12):
                s = (beta + beta**2) / k
                slack = (1 - rho**k) - ell / (ell + s)
                smallest_slack = min(smallest_slack, slack)
    assert smallest_slack > 0
    return {"electric_comparisons": 36, "minimum_slack": float(smallest_slack)}


def fixed_clock():
    t, energy = 1.3, 0.41
    expected = 1 / (-np.expm1(-t * energy))
    for k in (1, 4, 64, 256):
        rho = np.exp(-t * energy / k)
        value = 1 / (1 - rho**k)
        assert abs(value - expected) < 1e-12
        assert value <= 1 - 1 / k + 1 / (k * (1 - rho)) + 1e-12
    return {"fixed_physical_inverse": float(expected)}


def projected_modes():
    # A noncommuting projection and deficit test the direction of the inverse
    # comparison and the use of the low eigenspace projected *into* shapes.
    ell = np.array([0.03, 0.8, 2, 5, 9, 14.0])
    s = 1.0
    rng = np.random.default_rng(194)
    shapes, _ = np.linalg.qr(rng.normal(size=(6, 4)), mode="reduced")
    mix, _ = np.linalg.qr(rng.normal(size=(6, 6)))
    v = mix / np.sqrt(ell[:, None])
    inverse = np.eye(6) + s * (v * np.linspace(0.1, 0.9, 6)) @ v.T
    deficit = np.linalg.inv(inverse)
    low = ell < s
    projected = shapes[low, :].T
    _, singular, right = np.linalg.svd(projected.T, full_matrices=True)
    assert singular.min() > 1e-4
    hi = shapes @ right[low.sum():, :].T
    assert np.max(np.abs(hi[low])) < 1e-12
    assert np.min(np.linalg.eigvalsh(deficit - 0.5 * hi @ hi.T)) >= -1e-12
    dmat = projected / np.sqrt(ell[low])
    gram_norm = np.linalg.eigvalsh(dmat.T @ dmat)[-1]
    shape_inverse = np.linalg.eigvalsh(shapes.T @ inverse @ shapes)[-1]
    assert shape_inverse <= 2 + s * gram_norm
    assert np.linalg.norm(deficit @ np.diag(ell) - np.diag(ell) @ deficit) > 0.1
    return {"unremoved_shapes": hi.shape[1], "shape_inverse": float(shape_inverse),
            "gram_upper": float(2 + s * gram_norm)}


if __name__ == "__main__":
    print(json.dumps({"circle": [circle_current(b) for b in (0, 0.4, 2, 4)],
                      "defect": central_link(), "rotor": electric_rotor(),
                      "clock": fixed_clock(), "projected": projected_modes()}, indent=2))
