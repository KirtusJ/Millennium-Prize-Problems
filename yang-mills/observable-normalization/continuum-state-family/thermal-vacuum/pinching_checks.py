"""Deterministic exact finite-matrix controls for the proposed pinching bound.

Fresh arithmetic code, not a Wilson simulation or a proof of the infinite-dimensional
statement. SymPy rationals/Gaussian rationals keep every acceptance decision exact.
"""
from itertools import combinations
from pathlib import Path
import hashlib
import json
import sympy as sp

I = sp.I
Q = sp.Rational
ROOT = Path(__file__).resolve().parent


def rpower(eigenvalues, exponent):
    # R^0 = identity, including ker R; no negative exponent is admitted.
    assert exponent >= 0
    if exponent == 0:
        return sp.eye(len(eigenvalues))
    return sp.diag(*[sp.simplify(r ** exponent) for r in eigenvalues])


def pinch(A, eigenvalues):
    # Full equal-eigenvalue blocks are retained, not only basis diagonals.
    return sp.Matrix(A.rows, A.cols,
                     lambda i, j: A[i, j] if eigenvalues[i] == eigenvalues[j] else 0)


def exact_psd(A):
    assert A == A.conjugate().T, "Non-Hermitian matrix"
    minors = []
    for size in range(1, A.rows + 1):
        for indices in combinations(range(A.rows), size):
            determinant = sp.simplify(A.extract(indices, indices).det())
            assert determinant.is_nonnegative is True, (indices, determinant, A)
            minors.append({"indices": indices, "determinant": str(determinant)})
    return {"principal_minors": minors, "all_nonnegative_exactly": True}


def matrix_strings(A):
    return [[str(sp.simplify(A[i, j])) for j in range(A.cols)] for i in range(A.rows)]


def assess(name, eigenvalues, w, M, Xs):
    assert eigenvalues[0] == 1 and all(0 <= r < 1 for r in eigenvalues[1:])
    assert w >= 0 and M >= 2*w + 2
    n = len(eigenvalues)
    Rw = rpower(eigenvalues, w)
    Rmu = rpower(eigenvalues, M-w)
    B = rpower(eigenvalues, M-2*w)
    z = sp.trace(rpower(eigenvalues, M))
    eps = z-1
    mus = [sp.simplify(sp.trace(X*Rmu)/z) for X in Xs]
    nus = [X[0, 0] for X in Xs]
    Ys = [X-mu*Rw for X, mu in zip(Xs, mus)]
    As = [pinch(Y, eigenvalues) for Y in Ys]
    Cs = [Y-A for Y, A in zip(Ys, As)]
    inner = lambda A, D: sp.simplify(sp.trace(B*A.conjugate().T*D)/z)
    gram = lambda mats: sp.Matrix(len(mats), len(mats), lambda j, k: inner(mats[j], mats[k]))
    C, D = gram(Ys), gram(As)
    delta = sp.Matrix([sp.simplify(mu-nu) for mu, nu in zip(mus, nus)])
    d = delta.conjugate()
    P = sp.zeros(n); P[0, 0] = 1
    q = Rw-z*P
    assert inner(q, q) == eps
    for j in range(len(Xs)):
        assert sp.trace(Ys[j]*Rmu) == 0
        assert inner(q, As[j]) == delta[j]
    assert C-D == gram(Cs)
    checks = {"D": exact_psd(D), "C_minus_D": exact_psd(C-D),
              "epsilon_D_minus_dd_star": exact_psd(eps*D-d*d.conjugate().T)}
    return {"name": name, "eigenvalues": list(map(str, eigenvalues)),
            "w": str(w), "M": str(M), "z": str(z), "epsilon": str(eps),
            "inputs": list(map(matrix_strings, Xs)),
            "mu": list(map(str, mus)), "nu": list(map(str, nus)),
            "C": matrix_strings(C), "D": matrix_strings(D),
            "delta": list(map(str, delta)), "checks": checks}, (C, D, delta, eps)


cases = []

# Exact sharpness and a deliberate wrong-complex-orientation control.
X = sp.diag(0, 1)
first, (C, D, delta, eps) = assess("sharp_complex_orientation", [1, Q(1,2)], 0, 2, [X, I*X])
assert eps*D == delta.conjugate()*delta.T
wrong = eps*D-delta*delta.conjugate().T
alpha = sp.Matrix([1, I])
wrong_quadratic = sp.simplify((alpha.conjugate().T*wrong*alpha)[0])
assert wrong_quadratic == -Q(4,25)
first["deliberate_wrong_orientation"] = {"quadratic_value": str(wrong_quadratic),
                                         "expected_outcome": "negative; wrong vector rejected"}
cases.append(first)

def fixed_matrices(n):
    A = sp.Matrix(n, n, lambda i,j: Q((i+1)*(j+2)-3, i+j+2) + I*Q(i-2*j, i+j+3))
    B = sp.Matrix(n, n, lambda i,j: (I if i==j else Q((-1)**(i+j), 1+i+j)))
    C = sp.zeros(n)
    C[1,2] = 2+I
    C[2,1] = 1-2*I
    C[-1,0] = 3+I
    return [A,B,C]

for name, vals, w, M in [
    ("degenerate_excited_and_zero_width_one", [1,Q(1,2),Q(1,2),0], 1,4),
    ("degenerate_excited_and_zero_width_zero", [1,Q(2,3),Q(2,3),Q(1,4),0], 0,2),
    ("fractional_width_and_zero", [1,Q(1,4),Q(1,4),0], Q(1,2),3),
    ("rank_one_zero_thermal_excess", [1,0,0], 0,2),
]:
    row, data = assess(name, vals, w, M, fixed_matrices(len(vals)))
    if name == "rank_one_zero_thermal_excess":
        assert data[1] == sp.zeros(3) and data[2] == sp.zeros(3,1) and data[3] == 0
    cases.append(row)

# The degenerate block really remains inside the pinching.
vals = [1,Q(1,4),Q(1,4),0]
unit = sp.zeros(4); unit[1,2] = 1
assert pinch(unit, vals) == unit

# Admissible embedded translations, including endpoints, fractional shifts, and zeros.
X = fixed_matrices(4)[0]
translations = []
for W, w0, ts in [(1,0,[0,Q(1,2),1]),(0,0,[0])]:
    expected = rpower(vals,W-w0)*pinch(X,vals)
    for t in ts:
        Xt = rpower(vals,t)*X*rpower(vals,W-w0-t)
        assert pinch(Xt,vals) == expected
        translations.append({"W":str(W),"w0":str(w0),"t":str(t),"pinching_identity":True})

# Zero pinching does not imply zero covariance: an exact 2x2 time-difference control.
vals2 = [1,Q(1,2)]
X2 = sp.Matrix([[0,1],[1,0]])
diff = X2*rpower(vals2,1)-rpower(vals2,1)*X2
row, (C,D,delta,eps) = assess("time_difference_nonzero_covariance", vals2,1,4,[diff])
assert D == sp.zeros(1) and delta == sp.zeros(1,1)
assert C[0,0] == Q(5,17)
cases.append(row)

out = {
    "method": "Fresh deterministic SymPy 1.14.0 exact rational/Gaussian-rational finite matrices",
    "scope": "Arithmetic controls only; infinite-dimensional theorem supplied separately by analytical proof",
    "source_pdf_sha256": "c0923925e8cf776a8676fe0293915375335f9adab1a10ae54ca4da8f5e2db410",
    "source_pdf_pages_zero_based": [28,29,30],
    "matrix_cases": cases,
    "translation_controls": translations,
    "all_declared_checks_passed": True,
    "wrong_orientation_deliberately_rejected": True,
    "scientific_simulation_run": False,
}
dest=ROOT / "pinching_checks.json"
dest.write_text(json.dumps(out,indent=2)+"\n")
print(json.dumps({"result":str(dest),"matrix_cases":len(cases),
                  "translation_controls":len(translations),
                  "wrong_orientation_quadratic":str(wrong_quadratic),
                  "zero_pinching_positive_covariance":"5/17",
                  "all_declared_checks_passed":True},indent=2))
