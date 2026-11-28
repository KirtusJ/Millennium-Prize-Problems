#!/usr/bin/env python3
"""Bounded deterministic G4 rotor replay and independently marked gauge integral.

No Wilson-chain or full four-dimensional control is executed. Output is exclusive.
"""
import argparse
import ast
from hashlib import sha256
import json
import math
from pathlib import Path
import subprocess

import mpmath as mp
import numpy as np
import sympy as sp

PIN = "f69e3d5615ece4087805bf49731f71b1f7ff2346"
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--source-checkout", type=Path, required=True)
parser.add_argument("--output", type=Path, required=True)
args = parser.parse_args()
if args.output.exists():
    raise SystemExit("Refusing to overwrite " + str(args.output))
REPO = args.source_checkout
DIRECTORY = REPO / "yang-mills/joint-refinement/tree-coarse-decorrelation/finite-time-residual"
actual_pin = subprocess.check_output(["git", "rev-parse", "HEAD"],
                                     cwd=REPO, text=True).strip()
if actual_pin != PIN:
    raise SystemExit("The worktree is not at the commissioned pin: " + actual_pin)
EXPECTED_HASHES = {
    "README.md": "4edf5cf65fa338418729c6e547371b62888520dbfecd62c00dc4fe84fd81e0df",
    "boundary_checks.py": "087a338ad360754bb46881e48202b1f8c24e4aad201f9abbaa2a95aa05d3db24",
    "matched_ring.py": "aa83aededd70a421538333080a6c011787b90a561b5c78514943867be369f2b0",
}
for name, expected in EXPECTED_HASHES.items():
    observed = sha256((DIRECTORY / name).read_bytes()).hexdigest()
    if observed != expected:
        raise SystemExit("Pinned source content differs: " + name)

# Execute the unchanged published pure rotor definitions, not its main() or imports.
source = (DIRECTORY / "boundary_checks.py").read_text()
tree = ast.parse(source)
selected = [node for node in tree.body
            if isinstance(node, ast.FunctionDef) and node.name in {"close", "bessel", "rotor"}]
assert {node.name for node in selected} == {"close", "bessel", "rotor"}
namespace = {"np": np, "math": math}
exec(compile(ast.Module(body=selected, type_ignores=[]),
             str(DIRECTORY / "boundary_checks.py"), "exec"), namespace)
published_rotor = namespace["rotor"]

BETAS = (0.5, 3.196581051, 3.493705679)
ALPHAS = (0.0, 0.5, 1.0, 2.0)
PERIODS = (3, 4, 5, 8, 10)
NTHETA, NANGLE, NCHAR = 36, 48, 48
theta = np.pi * np.arange(1, NTHETA + 1) / (NTHETA + 1)
ct, st = np.cos(theta), np.sin(theta)
haar_sqrt = np.sqrt(2 / (NTHETA + 1)) * st
u, angular_weights = np.polynomial.legendre.leggauss(NANGLE)
angular_weights /= 2
mp.mp.dps = 70
rows = []
matrix_errors = []
negative_controls = []

for beta in BETAS:
    # Integrate the raw kernel and raw differentiated mark over u=axis dot axis.
    raw = np.exp(beta * (ct[:, None, None] * ct[None, :, None]
                        + st[:, None, None] * st[None, :, None] * u))
    raw_score = beta * (-st[:, None, None] * ct[None, :, None]
                        + ct[:, None, None] * st[None, :, None] * u)
    integrated_kernel = np.einsum("ijk,k->ij", raw, angular_weights)
    weighted_kernel = integrated_kernel * np.outer(haar_sqrt, haar_sqrt)
    normalization = np.linalg.eigvalsh(weighted_kernel)[-1]
    T = weighted_kernel / normalization
    b_mp = mp.mpf(str(beta))
    eigenvalues = np.array([float(mp.besseli(j + 1, b_mp) / mp.besseli(1, b_mp))
                            for j in range(NCHAR + 1)])
    # Construct A by matrix commutation, not by the README's raising/lowering formula.
    multiply = np.diag(np.ones(NCHAR), 1) + np.diag(np.ones(NCHAR), -1)
    degree = np.arange(NCHAR + 1)
    laplacian = np.diag(-degree * (degree + 2))
    for alpha in ALPHAS:
        raw_R = (1 - alpha) * 2 * ct[:, None, None] \
                - (4 * alpha / 3) * st[:, None, None] * raw_score
        integrated_mark = np.einsum("ijk,ijk,k->ij", raw, raw_R, angular_weights)
        B = integrated_mark * np.outer(haar_sqrt, haar_sqrt) / normalization
        zz = beta * np.outer(st, st)
        analytic_kernel = np.exp(beta * np.outer(ct, ct)) * np.sinh(zz) / zz
        analytic_score = -beta * np.outer(st, ct) \
                         + beta * np.outer(ct, st) * (1 / np.tanh(zz) - 1 / zz)
        analytic_R = (1 - alpha) * 2 * ct[:, None] \
                     - (4 * alpha / 3) * st[:, None] * analytic_score
        analytic_mark = analytic_kernel * analytic_R
        matrix_errors.append({"beta": beta, "alpha": alpha,
                              "kernel_max_absolute_difference": float(np.max(np.abs(integrated_kernel - analytic_kernel))),
                              "marked_kernel_max_absolute_difference": float(np.max(np.abs(integrated_mark - analytic_mark)))})
        A = multiply + (alpha / 3) * (laplacian @ multiply - multiply @ laplacian)
        # The last output character retains raising from the final input character.
        A_input = A[:, :NCHAR]
        B_char = A_input * eigenvalues[:NCHAR][None, :]
        for period in PERIODS:
            retained = published_rotor(beta, alpha, period)
            mass = np.trace(np.linalg.matrix_power(T, period))
            middle = np.linalg.matrix_power(T, period - 2)
            q_before = np.trace(B @ middle @ B.T) / mass
            q_cyclic = np.trace(middle @ B.T @ B) / mass
            char_mass = np.sum(eigenvalues[:NCHAR] ** period)
            q_char = np.sum((B_char ** 2)
                            * eigenvalues[:NCHAR][None, :] ** (period - 2)) / char_mass
            purity_matrix = np.trace(np.linalg.matrix_power(T, 2 * period)) / mass ** 2
            errors = {"published_vs_mark_before_average": float(abs(retained[0] - q_before)),
                      "published_vs_independent_character_commutator": float(abs(retained[0] - q_char)),
                      "trace_cyclic_BstarB_identity": float(abs(q_before - q_cyclic)),
                      "purity_vs_direct_doubled_trace": float(abs(retained[2] - purity_matrix))}
            assert max(errors.values()) < 5e-12, (beta, alpha, period, errors)
            rows.append({"beta": beta, "alpha": alpha, "period": period,
                         "published": {"q_M": float(retained[0]), "q_2M": float(retained[1]),
                                       "purity": float(retained[2]), "lower": float(retained[3]),
                                       "upper": float(retained[4]), "source_comparison_error": float(retained[5])},
                         "mark_before_average_trace": float(q_before),
                         "independent_character_trace": float(q_char),
                         "comparison_errors": errors})
            if beta == BETAS[1] and alpha == 1 and period == 5:
                wrong_order = np.trace(middle @ B @ B.T) / mass
                # Flat-averaging the mark drops the transfer-weighted E[u].
                flat_R = (1 - alpha) * 2 * ct[:, None] \
                         + (4 * alpha * beta / 3) * st[:, None] ** 2 * ct[None, :]
                flat_B = flat_R * T
                flat_trace = np.trace(flat_B @ middle @ flat_B.T) / mass
                # Removing angular Gauss averaging is a different operator/kernel.
                fixed_u_kernel = np.exp(beta * (np.outer(ct, ct) + np.outer(st, st)))
                negative_controls.extend([
                    {"name": "BBstar substituted for BstarB next to the time factor",
                     "correct_trace": float(q_before), "wrong_trace": float(wrong_order),
                     "absolute_discrepancy": float(abs(wrong_order - q_before)),
                     "rejected": bool(abs(wrong_order - q_before) > 1e-6)},
                    {"name": "flat gauge average of mark instead of transfer-weighted average",
                     "correct_trace": float(q_before), "wrong_trace": float(flat_trace),
                     "absolute_discrepancy": float(abs(flat_trace - q_before)),
                     "rejected": bool(abs(flat_trace - q_before) > 1e-6)},
                    {"name": "fix relative angular alignment instead of Gauss projection",
                     "kernel_max_absolute_discrepancy": float(np.max(np.abs(fixed_u_kernel - integrated_kernel))),
                     "rejected": bool(np.max(np.abs(fixed_u_kernel - integrated_kernel)) > 1e-6)}
                ])

# A separate exact group-algebra control of the temporal transport direction.
I = sp.I
paulis = [sp.Matrix([[0, 1], [1, 0]]),
          sp.Matrix([[0, -I], [I, 0]]),
          sp.Matrix([[1, 0], [0, -1]])]
def unit(axis, numerator, denominator):
    # Rational Pythagorean unitary: 3/5 + i 4/5 sigma, or 5/13 + i 12/13 sigma.
    cosine = sp.Rational(numerator, denominator)
    sine = sp.sqrt(1 - cosine ** 2)
    return cosine * sp.eye(2) + I * sine * paulis[axis]

L = unit(0, 3, 5)
R = unit(1, 5, 13)
U = unit(2, 3, 5)
g_prev_l, g_prev_r = unit(1, 3, 5), unit(2, 5, 13)
g_now_l, g_now_r = unit(2, 3, 5), unit(0, 5, 13)
Lp = g_prev_l * L * g_now_l.H
Rp = g_prev_r * R * g_now_r.H
Up = g_prev_l * U * g_prev_r.H
previous = L.H * U * R
previous_transformed = Lp.H * Up * Rp
covariance_residual = sp.simplify(previous_transformed - g_now_l * previous * g_now_r.H)
assert covariance_residual == sp.zeros(2)
wrong_previous = L * U * R.H
wrong_previous_transformed = Lp * Up * Rp.H
wrong_residual = sp.simplify(wrong_previous_transformed - g_now_l * wrong_previous * g_now_r.H)
wrong_squared_norm = sp.simplify(sp.trace(wrong_residual.H * wrong_residual))
assert wrong_squared_norm > 0
transport = {"arithmetic": "exact rational complex 2x2 SU(2) matrices",
             "preceding_link_formula": "L^* U_previous R",
             "correct_covariance_residual": str(covariance_residual),
             "wrong_forward_oriented_formula": "L U_previous R^*",
             "wrong_covariance_squared_Frobenius_norm": str(wrong_squared_norm),
             "wrong_orientation_rejected": True,
             "scope": "Independent algebraic check of the expression inspected in matched_ring.residual_branches; no four-dimensional lattice configuration or sweep was run."}

assert len(rows) == 60
assert all(control["rejected"] for control in negative_controls)
result = {
    "schema": "gauss-seam.rotor-replay.v1",
    "repository": "KirtusJ/Millennium-Prize-Problems", "commit": actual_pin,
    "source_hashes": {name: sha256((DIRECTORY / name).read_bytes()).hexdigest()
                      for name in ("README.md", "boundary_checks.py", "matched_ring.py")},
    "program": "rotor_checks.py",
    "program_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
    "versions": {"numpy": np.__version__, "mpmath": mp.__version__, "sympy": sp.__version__},
    "replay_method": "Unchanged AST definitions close, bessel and rotor from the pinned published checker; omitted all top-level imports and main, hence no Wilson initialization, four_dimensional check or chain.",
    "source_rotor_settings_replayed": len(rows),
    "independent_control": {"class_angle_nodes": NTHETA, "relative_axis_Gauss_Legendre_nodes": NANGLE,
                            "input_characters": NCHAR, "character_output_rows": NCHAR + 1,
                            "Bessel_working_decimal_digits": mp.mp.dps,
                            "character_operator_construction": "A=M_chi1+(alpha/3)[Delta,M_chi1] as a matrix, retaining the final raised output character",
                            "primary_comparison_tolerance": 5e-12},
    "maximum_source_reported_comparison_error": max(row["published"]["source_comparison_error"] for row in rows),
    "maximum_independent_comparison_errors": {key: max(row["comparison_errors"][key] for row in rows)
                                               for key in rows[0]["comparison_errors"]},
    "matrix_comparisons": matrix_errors,
    "rows": rows,
    "negative_controls": negative_controls,
    "transport_orientation": transport,
    "all_checks_passed": True,
    "limits": ["The rotor series and angular integrations are finite numerical approximations, not interval-enclosed infinite-series proofs.",
               "No error certificate for a Wilson continuum or infinite-volume limit is obtained.",
               "No full Monte Carlo, Wilson chain, existing pilot rerun, or remote posting.",
               "Same-model-family bounded review, not external refereeing."]
}
args.output.parent.mkdir(parents=True, exist_ok=True)
with args.output.open("x", encoding="utf-8") as handle:
    handle.write(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
print(json.dumps({"output": str(args.output), "settings": len(rows),
                  "maximum_source_error": result["maximum_source_reported_comparison_error"],
                  "maximum_independent_errors": result["maximum_independent_comparison_errors"],
                  "negative_controls": negative_controls, "transport": transport,
                  "sha256": sha256(args.output.read_bytes()).hexdigest()}, indent=2))
