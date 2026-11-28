#!/usr/bin/env python3
"""Exact orbit, Gaussian, whitening and finite-chaos controls; no sampling.

Run with Python 3 and SymPy. The full group/chaos results are proved in README.md;
these finite checks exercise witnesses and deliberately incorrect alternatives.
"""
from hashlib import sha256
from itertools import combinations, permutations, product
import argparse
import json
from pathlib import Path

import sympy as s

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
SOURCE = REPO / "yang-mills/papers/spectral-criteria/source/main.tex"
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--output", type=Path, default=HERE / "checks.json",
                    help="New JSON result path; existing files are never overwritten.")
args = parser.parse_args()
target = args.output
if target.exists():
    raise SystemExit(f"Refusing to overwrite {target}; choose a fresh --output path.")
eps, lam = s.symbols("epsilon lambda", positive=True)
x = s.symbols("x0:3", real=True)
y = s.symbols("y0:3", real=True)
aa = s.symbols("a0:9", real=True)
bb = s.symbols("b0:9", real=True)
z = s.symbols("z0:3", real=True)
A, B = s.Matrix(3, 3, aa), s.Matrix(3, 3, bb)
checks = []


def check(name, observed, expected):
    residual = s.simplify(observed - expected)
    ok = residual == 0 or (
        isinstance(residual, s.MatrixBase) and residual == s.zeros(*residual.shape)
    )
    checks.append({"name": name, "observed": str(observed),
                   "expected": str(expected), "exact_pass": bool(ok)})


def expectation(poly, variables):
    """Integrate a polynomial against independent standard real Gaussians exactly."""
    result = s.Integer(0)
    for powers, coefficient in s.Poly(s.expand(poly), *variables).terms():
        if any(power % 2 for power in powers):
            continue
        moment = coefficient
        for power in powers:
            if power:
                moment *= s.factorial2(power - 1)
        result += moment
    return s.expand(result)


def generator(poly, variables, rates):
    return s.expand(sum(rate * (var * s.diff(poly, var) - s.diff(poly, var, 2))
                        for var, rate in zip(variables, rates)))


def dirichlet(poly, variables, rates):
    return expectation(sum(rate * s.diff(poly, var) ** 2
                           for var, rate in zip(variables, rates)), variables)


def polynomial_record(name, poly, variables, rates, eigenvalue, variance):
    hf = generator(poly, variables, rates)
    check(name + ": mean", expectation(poly, variables), s.Integer(0))
    check(name + ": variance", expectation(poly ** 2, variables), variance)
    check(name + ": OU eigenfunction", hf, eigenvalue * poly)
    energy = expectation(poly * hf, variables)
    gradient_energy = dirichlet(poly, variables, rates)
    check(name + ": generator energy", energy, eigenvalue * variance)
    check(name + ": independent gradient energy", gradient_energy, energy)
    return {"polynomial": str(poly), "eigenvalue": str(eigenvalue),
            "mean": "0", "variance": str(variance), "energy": str(energy),
            "variance_over_energy": str(s.cancel(variance / energy))}


rotations = []
for perm in permutations(range(3)):
    for signs in product((-1, 1), repeat=3):
        rot = s.Matrix([[signs[i] if perm[i] == j else 0 for j in range(3)]
                        for i in range(3)])
        if rot.det() == 1:
            rotations.append(rot)
assert len(rotations) == 24
check("proper cube rotations: average first moment",
      sum(rotations, s.zeros(3)) / 24, s.zeros(3))
for k, rot in enumerate(rotations):
    check(f"proper rotation {k}: orthogonality", rot.T * rot, s.eye(3))
    check(f"proper rotation {k}: determinant", rot.det(), s.Integer(1))
for i, j, k, l in product(range(3), repeat=4):
    average = sum(rot[i, j] * rot[k, l] for rot in rotations) / s.Integer(24)
    expected = s.Rational(1, 3) if i == k and j == l else s.Integer(0)
    check(f"rotation second moment {i}{j}{k}{l}", average, expected)

F = sum(xi * yi for xi, yi in zip(x, y))
base = polynomial_record("two-vector invariant", F, x + y,
                         (eps,) * 6, 2 * eps, s.Integer(3))
X, Y = s.Matrix(x), s.Matrix(y)
joint_avg = s.expand(sum(((rot * X).dot(rot * Y)) for rot in rotations) / 24)
separate_avg = s.expand(sum(X.dot(rot * Y) for rot in rotations) / 24)
check("two vectors: common rotation average retains F", joint_avg, F)
check("two vectors: independent rotation average removes F", separate_avg, s.Integer(0))
check("degree-one coordinate is removed by common rotation average",
      sum((rot * X)[0] for rot in rotations) / 24, s.Integer(0))

F_anchor = s.trace(A.T * B)
anchor = polynomial_record("two full-rank anchors", F_anchor, aa + bb,
                           (eps,) * 18, 2 * eps, s.Integer(9))
check("anchors: common rotation average retains cross trace",
      s.expand(sum(s.trace((rot * A).T * (rot * B)) for rot in rotations) / 24),
      F_anchor)
check("anchors: separate rotation average removes cross trace",
      s.expand(sum(s.trace(A.T * rot * B) for rot in rotations) / 24), s.Integer(0))

A0 = s.eye(3)
B0 = s.diag(2, 3, 5)
R0 = s.diag(-1, -1, 1)
B1 = R0 * B0
check("full-rank witness: B Gram unchanged", B1.T * B1, B0.T * B0)
check("full-rank witness: B determinant unchanged", B1.det(), B0.det())
check("full-rank witness: original cross trace", s.trace(A0.T * B0), s.Integer(10))
check("full-rank witness: rotated cross trace", s.trace(A0.T * B1), s.Integer(0))

G = (A[:, 0]).dot(s.Matrix(z))
fine = polynomial_record("genuine retained-fine contraction", G, aa + bb + z,
                         (eps,) * 18 + (lam,) * 3, eps + lam, s.Integer(3))
check("correct retained projection keeps F_anchor", expectation(F_anchor, z), F_anchor)
check("correct retained projection removes G", expectation(G, z), s.Integer(0))
radial_fine = sum(zi ** 2 for zi in z) - 3
radial = polynomial_record("genuine fine radial invariant", radial_fine,
                           aa + bb + z, (eps,) * 18 + (lam,) * 3,
                           2 * lam, s.Integer(6))
check("correct retained projection removes fine radial invariant",
      expectation(radial_fine, z), s.Integer(0))

alpha, beta, gamma = s.symbols("alpha beta gamma", positive=True)
unequal = polynomial_record("two-vector unequal rates", F, x + y,
                            (alpha,) * 3 + (beta,) * 3,
                            alpha + beta, s.Integer(3))
det_poly = s.Matrix.hstack(X, Y, s.Matrix(z)).det()
orientation = polynomial_record("oriented triple", det_poly, x + y + z,
                                (alpha,) * 3 + (beta,) * 3 + (gamma,) * 3,
                                alpha + beta + gamma, s.Integer(6))
reflection = s.diag(-1, 1, 1)
triple = s.Matrix.hstack(X, Y, s.Matrix(z))
check("improper rotation: joint Gram unchanged",
      (reflection * triple).T * (reflection * triple), triple.T * triple)
check("improper rotation: oriented triple sign reversed",
      (reflection * triple).det(), -det_poly)
check("Gram-only two-element symmetry average removes orientation",
      (det_poly + (reflection * triple).det()) / 2, s.Integer(0))

# A genuinely noncommuting observation/energy pair. In the unnormalized basis
# H_k(x) H_(n-k)(y), the Gaussian Gram matrix is diag(k! (n-k)!).
# The rank-one observed vector is H_n((2x+y)/sqrt(5)). Its projection quadratic
# form is ww^T / (n! 5^n), w_k=n! 2^k, which is rational at every n.
omega = s.diag(1, 4)
p = s.Matrix([[4, 2], [2, 1]]) / 5
q = s.eye(2) - p
kappa = s.Rational(2, 5)
check("one-particle p is an orthogonal projection", p * p, p)
check("one-particle exact constant", s.trace(q * omega.inv() * q), kappa)
check("noncommuting witness", p * omega - omega * p,
      s.Matrix([[0, s.Rational(6, 5)], [-s.Rational(6, 5), 0]]))

fock_records = []
for degree in range(1, 7):
    gram = s.diag(*[s.factorial(k) * s.factorial(degree-k)
                    for k in range(degree+1)])
    energy = s.diag(*[k + 4 * (degree-k) for k in range(degree+1)])
    w = s.Matrix([s.factorial(degree) * 2**k for k in range(degree+1)])
    proj_form = w * w.T / (s.factorial(degree) * 5**degree)
    # A quadratic form, not a matrix in an incorrectly normalized chaos basis.
    margin = kappa * gram * energy - gram + proj_form
    minors = []
    for size in range(1, degree+2):
        for subset in combinations(range(degree+1), size):
            minors.append(margin.extract(subset, subset).det())
    ok = all(value >= 0 for value in minors)
    checks.append({"name": f"chaos {degree}: all principal minors",
                   "observed": f"{len(minors)} exact rational principal minors",
                   "expected": "all nonnegative", "exact_pass": bool(ok)})
    check(f"chaos {degree}: projection quadratic form is idempotent",
          proj_form * gram.inv() * proj_form, proj_form)
    fock_records.append({"degree": degree, "dimension": degree+1,
                         "principal_minors_checked": len(minors),
                         "minimum_minor": str(min(minors)),
                         "all_nonnegative": bool(ok)})

# Nonidentity covariance: the raw observation is x+y, but in whitened variables
# it is xi_1+3 xi_2. Euclidean projection on (1,1) gives the wrong premise.
sigma = s.diag(1, 9)
b_white = s.Matrix([[1, 3]])
p_white = b_white.T * (b_white * b_white.T).inv() * b_white
q_white = s.eye(2) - p_white
p_wrong = s.ones(2) / 2
q_wrong = s.eye(2) - p_wrong
energy_white = s.diag(1, 100)
right_constant = s.trace(q_white * energy_white.inv() * q_white)
wrong_constant = s.trace(q_wrong * energy_white.inv() * q_wrong)
check("whitened covariance projection",
      p_white, s.Matrix([[1, 3], [3, 9]]) / 10)
check("correct whitening constant", right_constant, s.Rational(901, 1000))
check("incorrect Euclidean constant", wrong_constant, s.Rational(101, 200))
vector = s.Matrix([300, -1])
wrong_margin = (vector.T * (wrong_constant * energy_white - q_white) * vector)[0]
check("correct whitening boundary witness",
      (vector.T * (right_constant * energy_white - q_white) * vector)[0], s.Integer(0))
slow_energy = expectation(F * generator(F, x+y, (s.Rational(1, 4),) * 6), x+y)
slow_margin = slow_energy - expectation(F**2, x+y)

mutations = [
    {"name": "independent anchor orbits substituted for joint orbit",
     "claim": "the globally invariant scalar product is retained",
     "witness": "F=X dot Y, variance 3, separate orbit average 0",
     "rejected": separate_avg != F},
    {"name": "joint Gram record substituted for SO(3) orbit",
     "claim": "the oriented scalar triple product is retained",
     "witness": "common reflection preserves Gram and reverses determinant",
     "rejected": s.expand((det_poly + (reflection * triple).det()) / 2) != det_poly},
    {"name": "raw-conditioning identity applied to a noninvariant fine function",
     "claim": "the common orbit retains the coordinate X_1",
     "witness": "proper-rotation average of X_1 is 0",
     "rejected": s.expand(sum((rot * X)[0] for rot in rotations) / 24) != x[0]},
    {"name": "Euclidean raw-coordinate projection used before whitening",
     "claim": "kappa=101/200 controls the actual whitened residual",
     "witness": "vector (300,-1) has negative quadratic margin",
     "exact_margin": str(wrong_margin), "rejected": bool(wrong_margin < 0)},
    {"name": "small separate-orbit constant imposed on slow color vectors",
     "claim": "kappa=1 works at alpha=beta=1/4",
     "witness": "variance 3 exceeds kappa times energy 3/2",
     "exact_margin": str(slow_margin), "rejected": bool(slow_margin < 0)},
]
for mutation in mutations:
    mutation["rejected"] = bool(mutation["rejected"])

result = {
    "schema": "exact-orbit-fine-detail-controls-v1",
    "arithmetic": "SymPy exact integers, rationals and polynomial symbolic expressions",
    "sympy_version": s.__version__,
    "random_sampling": False,
    "source_repository_commit": "a7651cd942ff79f9c4917fe325eea281649f64b3",
    "source_path": str(SOURCE.relative_to(REPO)),
    "source_sha256": sha256(SOURCE.read_bytes()).hexdigest(),
    "program_path": "checks.py",
    "program_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
    "model": "Independent standard real Gaussian coordinates, positive OU generator sum_i rate_i*(-d_i^2 + x_i*d_i), simultaneous SO(3) action on all 3-vector columns",
    "base_two_vectors": base,
    "full_rank_anchors": anchor,
    "genuine_fine_contraction": fine,
    "genuine_fine_radial": radial,
    "nontrivial_fine_detail_constants": {
        "correct_joint_orbit": "1/min(epsilon+lambda,2*lambda)",
        "incorrect_separate_anchors": "1/(2*min(epsilon,lambda))",
        "proof_location": "README.md section 4, separate-chaos lower thresholds and attaining polynomials",
        "scope": "Analytic optimality, with exact polynomial witness checks; not inferred from finite numerical spectra."},
    "unequal_rates": unequal,
    "orientation_control": orientation,
    "finite_chaos_control": {"spatial_omega": [[1, 0], [0, 4]],
                             "observation": "(2x+y)/sqrt(5)",
                             "kappa": str(kappa), "sectors": fock_records,
                             "scope": "One-color symmetric sectors 1 through 6; the analytic proof covers every sector and all color replicas."},
    "whitening_control": {"covariance": str(sigma), "raw_observation": "x+y",
                          "whitened_observation": "xi_1+3xi_2",
                          "correct_constant": str(right_constant),
                          "incorrect_constant": str(wrong_constant),
                          "incorrect_quadratic_margin": str(wrong_margin)},
    "rotation_group": {"number": 24, "group": "orientation-preserving signed permutation matrices", "use": "Exact first/second rotation moments and invariance controls, not a claim that the finite group equals Haar measure for arbitrary functions"},
    "full_rank_witness": {"A": "I_3", "B": "diag(2,3,5)", "B_prime": "diag(-2,-3,5)", "A_determinant": "1", "both_B_determinants": "30", "both_B_Grams": "diag(4,9,25)", "cross_traces": [10, 0]},
    "rate_table": [{"epsilon": str(s.Rational(1, den)),
                    "variance": "3", "energy": str(6 * s.Rational(1, den)),
                    "required_constant": str(s.Rational(den, 2))}
                   for den in [1, 2, 4, 16, 256, 4096]],
    "number_of_exact_checks": len(checks),
    "all_checks_passed": all(check["exact_pass"] for check in checks),
    "checks": checks,
    "deliberately_false_alternatives": mutations,
    "all_false_alternatives_rejected": all(m["rejected"] for m in mutations),
    "limits": ["Finite polynomial and rotation calculations do not instantiate the spatial lattice block map.", "Gaussian conditional-expectation and full-rank-almost-sure statements are analytic arguments accompanying these calculations.", "No Monte Carlo, numerical spectral truncation or Yang-Mills mass-gap conclusion."]
}
target.parent.mkdir(parents=True, exist_ok=True)
with target.open("x", encoding="utf-8") as handle:
    handle.write(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
print(json.dumps({"output": str(target), "checks": len(checks),
                  "all_passed": result["all_checks_passed"],
                  "false_alternatives_rejected": result["all_false_alternatives_rejected"],
                  "sha256": sha256(target.read_bytes()).hexdigest()}, indent=2))
raise SystemExit(0 if result["all_checks_passed"] and result["all_false_alternatives_rejected"] else 1)
