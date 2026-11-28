#!/usr/bin/env python3
"""Exact finite controls for the normalized thermal residual review.

No sampling, Wilson calculation, or proof-assistant verification is performed.
The manuscript proves the general inequalities. This script checks their
displayed rational controls, including the marked trace by direct matrices.
"""
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path
import sys


CHECKS = 0


def require(condition, label):
    global CHECKS
    CHECKS += 1
    if not condition:
        raise RuntimeError(label)


def transpose(a):
    return [list(row) for row in zip(*a)]


def mm(a, b):
    return [[sum((a[i][k]*b[k][j] for k in range(len(b))), F(0))
             for j in range(len(b[0]))] for i in range(len(a))]


def add(a, b, multiplier=F(1)):
    return [[a[i][j]+multiplier*b[i][j] for j in range(len(a[0]))]
            for i in range(len(a))]


def trace(a):
    return sum((a[i][i] for i in range(len(a))), F(0))


def column_squared_norm(a):
    return sum((row[0]**2 for row in a), F(0))


def data(weights, squared_norms):
    purity = sum((w*w for w in weights), F(0))
    q = sum((w*b for w, b in zip(weights, squared_norms)), F(0))
    r = sum((w*w*b for w, b in zip(weights, squared_norms)), F(0))/purity
    return purity, q, r


def interval(p, q, r, lower_occupation):
    l = lower_occupation
    numerator = p*r-(1-l)*q
    denominator = p-l*(1-l)
    require(denominator > 0, "positive improved-bound denominator")
    old = max(F(0), numerator/p)
    improved = max(F(0), numerator/denominator)
    upper = min(q/l, p*r/l**2)
    return old, improved, upper


def main():
    t = [[F(11, 20), F(9, 20)], [F(9, 20), F(11, 20)]]
    a = [[F(-9, 2), F(9, 2)], [F(-9, 2), F(9, 2)]]
    laplacian = [[F(-1), F(1)], [F(1), F(-1)]]
    g = [[F(-9, 2), F(0)], [F(0), F(9, 2)]]
    v = [[F(0), F(0)], [F(0), F(9, 2)]]
    require(t == transpose(t) and all(x > 0 for row in t for x in row),
            "strictly positive symmetric transfer")
    require(all(sum(row) == 1 for row in t), "Markov normalization")
    require(a == add(g, add(mm(laplacian, v), mm(v, laplacian), F(-1))),
            "insertion has multiplication plus commutator form")
    ground, excited = [[F(1)], [F(1)]], [[F(1)], [F(-1)]]
    require(mm(t, ground) == ground, "ground eigenvalue one")
    require(mm(t, excited) == [[F(1, 10)], [F(-1, 10)]], "excited eigenvalue one tenth")
    b0 = column_squared_norm(mm(a, ground))/2
    b1 = column_squared_norm(mm(a, excited))/2
    require(b0 == 0 and b1 == 81, "exact spectral squared residuals")
    b = mm(a, t)
    mark = [[b[i][j]/t[i][j] for j in range(2)] for i in range(2)]
    require(mark == [[F(-9, 11), F(1)], [F(-1), F(9, 11)]], "entrywise marked kernel")
    require(max(abs(x) for row in mark for x in row) == 1, "uniform mark bound one")
    z3 = trace(mm(mm(t, t), t))
    q3_direct = trace(mm(mm(b, t), transpose(b)))/z3
    w = [F(1000, 1001), F(1, 1001)]
    purity, q3, q6 = data(w, [b0, b1])
    require(z3 == F(1001, 1000), "period-three partition trace")
    require(q3_direct == q3 == F(81, 1001), "direct marked trace equals spectral expansion")
    require(q3 > 1-w[0], "reject unsupported vacancy-times-mark-squared bound")
    old, improved, upper = interval(purity, q3, q6, w[0])
    require(old == improved == b0 == 0 and b0 <= upper, "valid purity bounds retain zero vacuum residual")

    weights = [F(2, 5), F(7, 20), F(1, 4)]
    for norms in ([F(1), F(1), F(1)], [F(0), F(19, 7), F(1, 5)]):
        p, q, r = data(weights, norms)
        require(p == F(69, 200) and q == r == 1, "equal-period ambiguity control")
        old, improved, upper = interval(p, q, r, p)
        require(old == improved == 0 <= norms[0] <= upper, "interval preserves both possible vacuum values")

    p, q, r = data([F(9, 10), F(1, 10)], [F(1), F(1)])
    l = F(9, 10)
    require(p == F(41, 50) and 2*p-1 == (2*l-1)**2 and l > F(1, 2),
            "exact improved occupation root")
    old, improved, upper = interval(p, q, r, l)
    require(old == F(36, 41) < improved == F(72, 73) < 1 < upper == F(82, 81),
            "strict improvement with valid two-sided bounds")
    p_minus, p_plus = F(41, 50), F(17, 20)
    lower_mean, upper_mean = F(99, 100), F(101, 100)
    denominator = p_plus-l*(1-l)
    enclosed_lower = max(F(0), (p_minus*lower_mean-(1-l)*upper_mean)/denominator)
    enclosed_upper = min(upper_mean/l, p_plus*upper_mean/l**2)
    require(p_minus <= p <= p_plus and lower_mean <= q == r <= upper_mean,
            "simultaneous enclosures contain the example")
    require(enclosed_lower == F(1777, 1900) < 1 < enclosed_upper == F(1717, 1620),
            "uncertain-data interval contains actual vacuum value")

    print(json.dumps({
        "result": "PASS",
        "scope": "exact finite spectral and marked-matrix controls; no Wilson sampling or universal proof",
        "source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "python_version": sys.version.split()[0],
        "predicate_checks": CHECKS,
        "bounded_mark_control": {"bound_squared": "1", "ground_weight": str(w[0]),
                                  "vacuum_residual": str(b0), "thermal_residual": str(q3_direct),
                                  "incorrect_vacancy_bound": str(1-w[0])},
        "equal_period_means": {"purity": "69/200", "means": ["1", "1"],
                               "compatible_vacuum_residuals": ["0", "1"]},
        "strict_improvement": {"old_lower": str(old), "new_lower": str(improved),
                               "actual": "1", "upper": str(upper)},
        "simultaneous_enclosure": {"lower": str(enclosed_lower), "actual": "1", "upper": str(enclosed_upper)}
    }, indent=2))


if __name__ == "__main__":
    main()
