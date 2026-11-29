"""Five-slice free-field calibration. Run here with Python and NumPy."""

import argparse
from fractions import Fraction
import hashlib
from itertools import product
import json
from pathlib import Path
import subprocess

import numpy as np


T = 1.0
SAMPLES = 32768
SEED = 24763
HERE = Path(__file__).resolve().parent


def model(mass, length, spacing):
    """Two cosine modes, anti-periodic in x. spacing=0 uses fixed-box limits."""
    p = np.pi * np.array([1., 3.]) / length
    if spacing:
        a = spacing
        assert round(length/a) >= 8 and np.isclose(round(T/a)*a, T)
        omega = np.hypot(mass, 2*np.sin(a*p/2)/a)
        energy = 2*np.arcsinh(a*omega/2)/a
        rho = np.exp(-a*energy)
        var = a*rho / (-np.expm1(-2*a*energy))
        b = 2*np.cos(a*p)+4
        diag = 8+(a*mass)**2
        factor = rho*((rho+b)**2+1)/diag**2
        np.testing.assert_allclose(diag-b, rho+1/rho)
    else:
        energy = np.hypot(mass, p)
        var = 1/(2*energy)
        factor = np.full(2, 25/32)
    weights = np.sqrt(var/var.sum())
    rate = 1/var
    source = np.outer(weights, weights)
    exact = source/(rate[:, None]+rate[None, :])
    shape_only = source/(2*np.dot(weights**2, rate))
    # V=G z for independent standard normal central modes z.
    gradients = [np.sqrt(2/var)[:, None]*A for A in (exact, shape_only)]
    score_forms = [G.T @ ((factor/T)[:, None]*G) for G in gradients]
    values = [float(np.trace(form)) for form in score_forms]
    lag_corr = np.dot(weights**2, np.exp(-T*energy))**2
    return {"exact": values[0], "shape_only": values[1], "lag_deficit": float(1-lag_corr),
            "edge": float(2*energy[0])}, (energy, var, gradients, score_forms)


def sample(rng, mass, length, a):
    values, (energy, var, gradients, forms) = model(mass, length, a)
    rho = np.exp(-a*energy)
    p = np.pi * np.array([1., 3.])/length
    b = 4 + 2*np.cos(a*p)
    z = rng.standard_normal((SAMPLES, 2))
    x = np.sqrt(var)*z
    def branch():
        y = rho*x + np.sqrt(a*rho)*rng.standard_normal(x.shape)
        end = rho*y + np.sqrt(a*rho)*rng.standard_normal(x.shape)
        return (x + b*y + end)/(8+(mass*a)**2)
    diff = branch() - branch()
    for name, G, form in zip(("exact", "shape_only"), gradients, forms):
        # Half the squared branch difference divided by k=T/a.
        dot = np.sum((z @ G.T)*diff, axis=1)
        draws = dot**2/(2*a*T)
        mean = float(draws.mean())
        trace = values[name]
        se = float(np.sqrt((2*trace**2 + 6*np.trace(form @ form))/SAMPLES))
        values[name+"_mc"] = mean
        values[name+"_se"] = se
    return values


def residual_control():
    # Exact Gaussian quadrature for a deliberately misspecified Poisson field.
    m, length, a = 0., 4., .25
    _, (energy, var, gradients, _) = model(m, length, a)
    rho = np.exp(-a*energy)
    omega2 = (2*np.sinh(a*energy/2)/a)**2
    G = gradients[1]
    weights = np.sqrt(var/var.sum())
    nodes, weights1 = np.polynomial.hermite.hermgauss(4)
    indices = np.array(list(product(range(4), repeat=6)))
    normal = np.sqrt(2)*nodes[indices]
    weights6 = (weights1[indices]/np.sqrt(np.pi)).prod(axis=1)
    z = normal[:, :2]
    x = z*np.sqrt(var)
    V = z @ G.T
    neighbors = [x*rho + np.sqrt(a*rho)*noise for noise in (normal[:, 2:4], normal[:, 4:])]
    source = ((z @ weights)**2-1)/np.sqrt(2)
    base = source + np.sum(np.diag(G)/np.sqrt(var))
    true_residual = base - np.sum(V*x/var, axis=1)
    estimates = [base+np.sum(V*(-a*omega2*x + 2*(y-x)/a), axis=1) for y in neighbors]
    correct = float(weights6 @ true_residual**2)
    twin = float(weights6 @ (estimates[0]*estimates[1]))
    self_square = float(weights6 @ estimates[0]**2)
    np.testing.assert_allclose(twin, correct, atol=1e-12)
    assert correct > 1e-3 and self_square > correct + 1e-2
    # A length-four periodic time loop: given slice zero, slices one and three
    # have positive conditional covariance via slice two.
    kernel = np.diag(np.repeat(2/a+a*omega2[0], 3))
    kernel += np.diag(np.repeat(-1/a, 2), 1) + np.diag(np.repeat(-1/a, 2), -1)
    ring_cov = float(np.linalg.inv(kernel)[0, 2])
    assert ring_cov > 0
    return {"residual_norm_squared": correct, "twin_product": twin,
            "single_branch_square": self_square, "four_slice_ring_covariance": ring_cov}


def stencil_control():
    # Full spatial stencil, signed seam, and Fourier projection independently
    # check the projected prediction with arbitrary high-mode content present.
    n, a, mass = 12, .25, .7
    rng = np.random.default_rng(3008)
    x, y, end = rng.normal(size=(3, n, n, n))
    nn = np.zeros_like(y)
    for i, shift in product(range(3), (-1, 1)):
        neighbor = np.roll(y, shift, axis=i)
        if i == 0:
            neighbor[0 if shift == 1 else -1] *= -1
        nn += neighbor
    field = (x+end+nn)/(8+a*a*mass**2)
    errors = []
    for j in (1, 3):
        mode = np.broadcast_to(np.cos(np.pi*j*np.arange(n)/n)[:, None, None], y.shape)
        mode = mode/np.linalg.norm(mode)
        pred = (np.vdot(mode, x)+np.vdot(mode, end)
                + (4+2*np.cos(np.pi*j/n))*np.vdot(mode, y))/(8+a*a*mass**2)
        errors.append(float(abs(pred - np.vdot(mode, field))))
    assert max(errors) < 1e-12
    return max(errors)


def projection_control():
    # Fine compression can stay positive while the whole-space fine inequality fails.
    fine = np.diag([1., 0.])
    deficit = np.array([[.5, .499], [.499, .5]])
    delta = .4
    smallest = float(np.linalg.eigvalsh(deficit - delta*fine)[0])
    assert deficit[0, 0] > delta and smallest < 0
    inverse_fine = float(np.linalg.inv(deficit)[0, 0])
    assert inverse_fine > 1/delta
    return {"fine_compression": .5, "claimed_delta": delta,
            "smallest_difference_eigenvalue": smallest,
            "inverse_cost_of_fine_vector": inverse_fine}


def plot_spec(continuum):
    def point(v):
        return str(Fraction(round(v*10**6), 10**6))
    series = []
    for mass, label in [(0, "Massless"), (1, "Mass = 1")]:
        series.append({"name": label, "data": [[row["L"], point(row["exact"]), point(row["exact"])]
                       for row in continuum if row["m"] == mass]})
    return {"title": "Collective score after fixed-box continuum refinement",
            "source": "Free scalar, two modes, t = 1. Exact limits rounded to six decimals.",
            "provenance": "model", "x_label": "Physical box side L", "y_label": "J / k",
            "x_domain": [0, 32], "y_domain": [0, 2], "series": series}


def write_json(path, value):
    path.write_bytes((json.dumps(value, indent=2, allow_nan=False)+"\n").encode("utf-8"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=HERE)
    parser.add_argument("--plot-host", type=Path, help="PCP OS plot-enabled Rust executable")
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    rng = np.random.default_rng(SEED)
    rows, continuum = [], []
    for m, length in product((0, 1), (2, 4, 8, 16, 32)):
        limit, _ = model(m, length, 0)
        continuum.append({"m": m, "L": length, **limit})
        for a in (.25, .125, .0625, .03125):
            rows.append({"m": m, "L": length, "a": a, **sample(rng, m, length, a)})
        if m == 0:
            np.testing.assert_allclose(limit["shape_only"]/limit["exact"], 32/37)
            np.testing.assert_allclose(limit["exact"], (25/32)*37*length/(192*np.pi*T))
    zmax = max(abs(r[n+"_mc"]-r[n])/r[n+"_se"] for r in rows for n in ("exact", "shape_only"))
    data = {"seed": SEED, "iid_five_slice_samples_per_setting": SAMPLES, "physical_lag": T,
            "numpy_version": np.__version__, "maximum_absolute_standardized_mc_error": zmax,
            "full_stencil_projection_error": stencil_control(), "residual_control": residual_control(),
            "fine_projection_control": projection_control(),
            "finite": rows, "fixed_box_continuum": continuum}
    write_json(args.out/"data.json", data)
    spec = plot_spec(continuum)
    if args.plot_host:
        svg = subprocess.check_output([args.plot_host, "plot"], input=json.dumps(spec).encode())
        digest = hashlib.sha256(svg).hexdigest()
        request = json.dumps({"plot": spec, "expected_svg_sha256": digest})
        receipt = subprocess.check_output([args.plot_host, "instrument", "visualization.ranges", request])
        assert b"SVG digest matches" in receipt
        (args.out/"collective-score.svg").write_bytes(svg)
        print(receipt.decode().strip())
    print(f"{len(rows)} finite settings; maximum absolute MC error / SE = {zmax:.3f}")


if __name__ == "__main__":
    main()
