#!/usr/bin/env python3
"""One frozen exact cochain/thermal control; never imports project programs."""
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from math import comb
from pathlib import Path
import datetime
import json
import traceback


def shifted(x, direction, n):
    y = list(x)
    y[direction] = (y[direction] + 1) % n
    return tuple(y)


def add_to(row, key, value):
    row[key] = row.get(key, 0) + value
    if not row[key]:
        del row[key]


def grid(n):
    vertices = list(product(range(n), repeat=3))
    edges = [(x, j) for x in vertices for j in range(3)]
    faces = []
    for x in vertices:
        for i in range(3):
            for j in range(i + 1, 3):
                faces.append({
                    (x, i): 1,
                    (shifted(x, i, n), j): 1,
                    (shifted(x, j, n), i): -1,
                    (x, j): -1,
                })
    return vertices, edges, faces


def curl(faces, v):
    return [sum(c * v.get(e, 0) for e, c in row.items()) for row in faces]


def hessian(edges, faces, signs, v):
    result = {e: 0 for e in edges}
    for row, sign, value in zip(faces, signs, curl(faces, v)):
        for e, c in row.items():
            result[e] += c * sign * value
    return result


def dot(v, w):
    return sum(value * w.get(e, 0) for e, value in v.items())


def square(m):
    row = {}
    for k in range(m):
        add_to(row, ((k, 0, 0), 0), 1)
        add_to(row, ((m, k, 0), 1), 1)
        add_to(row, ((k, m, 0), 0), -1)
        add_to(row, ((0, k, 0), 1), -1)
    return row


def poly_add(p, q, scale=1):
    r = dict(p)
    for power, value in q.items():
        add_to(r, power, scale * value)
    return r


def poly_mul(p, q):
    r = {}
    for a, x in p.items():
        for b, y in q.items():
            add_to(r, a + b, x * y)
    return r


def haar(p):
    total = F(0)
    for power, value in p.items():
        if power % 2 == 0:
            n = power // 2
            total += value * F(comb(2 * n, n), (n + 1) * 4 ** n)
    return total


def check(report, name, actual, expected):
    record = {"name": name, "actual": actual, "expected": expected}
    record["passed"] = actual == expected
    report["checks"].append(record)
    if not record["passed"]:
        raise AssertionError(name)


def run(report):
    for n in (3, 4):
        vertices, edges, faces = grid(n)
        volume = len(vertices)
        incidence = {e: 0 for e in edges}
        composition_zero = True
        for row in faces:
            boundary = {}
            for (x, j), coefficient in row.items():
                incidence[(x, j)] += 1
                add_to(boundary, shifted(x, j, n), coefficient)
                add_to(boundary, x, -coefficient)
            composition_zero = composition_zero and not boundary
        prefix = "N=" + str(n) + ": "
        check(report, prefix + "curl-gradient composition", composition_zero, True)
        check(report, prefix + "spatial incidence", sorted(set(incidence.values())), [4])
        trace_one_color = sum(c * c for row in faces for c in row.values())
        check(report, prefix + "flat trace per color", trace_one_color, 12 * volume)
        check(report, prefix + "flat SU2 trace", 3 * trace_one_color, 36 * volume)
        defect = ((0, 0, 0), 0)
        signs = [-1 if defect in row else 1 for row in faces]
        check(report, prefix + "negative plaquettes", signs.count(-1), 4)
        check(report, prefix + "defect action", sum(1 - s for s in signs), 8)
        v = {defect: 1}
        signed = hessian(edges, faces, signs, v)
        unsigned = hessian(edges, faces, [1] * len(faces), v)
        check(report, prefix + "signed Rayleigh quotient", dot(v, signed), -4)
        check(report, prefix + "unsigned negative control", dot(v, unsigned), 4)
        check(report, prefix + "six-incidence negative control", all(x == 6 for x in incidence.values()), False)
        if n != 4:
            continue
        center = {}
        for x, j in edges:
            exponent = 0 if j == 0 else x[0] if j == 1 else x[0] + x[1]
            center[(x, j)] = (-1) ** exponent
        center_signs = []
        for row in faces:
            sign = 1
            for e in row:
                sign *= center[e]
            center_signs.append(sign)
        check(report, "N=4: all-negative center plaquettes", set(center_signs), {-1})
        nyquist = {}
        for x, j in edges:
            nyquist[(x, j)] = ((-1) ** sum(x)) * (1 if j == 0 else -1 if j == 1 else 0)
        kv = hessian(edges, faces, [1] * len(faces), nyquist)
        check(report, "Nyquist eigenvalue 12", kv, {e: 12 * value for e, value in nyquist.items()})
        check(report, "Nyquist norm squared", dot(nyquist, nyquist), 2 * volume)
        check(report, "odd-side contour circulation", dot(square(1), nyquist), 4)
        check(report, "even-side Nyquist negative control", dot(square(2), nyquist), 0)
        cosine = (1, 0, -1, 0)
        even_mode = {(x, j): cosine[x[1]] * (-1) ** x[2] if j == 0 else 0 for x, j in edges}
        km = hessian(edges, faces, [1] * len(faces), even_mode)
        check(report, "even-square eigenvalue 6", km, {e: 6 * value for e, value in even_mode.items()})
        check(report, "even-square mode norm squared", dot(even_mode, even_mode), F(volume, 2))
        b = dot(square(2), even_mode)
        check(report, "even-square circulation", b, 4)
        check(report, "even-square normalized circulation squared", F(b * b, dot(even_mode, even_mode)), F(1, 2))

    q = {1: F(1)}
    p1 = {1: F(2)}
    p2 = {0: F(-1), 2: F(4)}
    a = poly_add(p1, p2, -1)
    b = poly_add(p1, p2)
    check(report, "character phi1 mean", haar(p1), 0)
    check(report, "character phi2 mean", haar(p2), 0)
    check(report, "character phi1 norm", haar(poly_mul(p1, p1)), 1)
    check(report, "character phi2 norm", haar(poly_mul(p2, p2)), 1)
    check(report, "character orthogonality", haar(poly_mul(p1, p2)), 0)
    check(report, "u and v orthogonality", haar(poly_mul(a, b)) / 2, 0)
    check(report, "u norm", haar(poly_mul(a, a)) / 2, 1)
    check(report, "v norm", haar(poly_mul(b, b)) / 2, 1)
    check(report, "Q_uu", haar(poly_mul(q, poly_mul(a, a))) / 2, F(-1, 2))
    check(report, "Q_vv", haar(poly_mul(q, poly_mul(b, b))) / 2, F(1, 2))
    check(report, "Q_uv", haar(poly_mul(q, poly_mul(a, b))) / 2, 0)
    check(report, "sqrt(2) Q_0u", haar(poly_mul(q, a)), F(1, 2))
    check(report, "sqrt(2) Q_0v", haar(poly_mul(q, b)), F(1, 2))
    alpha, beta, period = F(1, 20), F(1, 1000), 8
    z = 1 + alpha ** period + beta ** period
    wa = alpha + alpha ** 7 - alpha ** 2 - alpha ** 6
    wb = beta + beta ** 7 - beta ** 2 - beta ** 6
    check(report, "thermal return-weight alpha factorization", wa, alpha * (1 - alpha) * (1 - alpha ** 5))
    check(report, "thermal return-weight beta factorization", wb, beta * (1 - beta) * (1 - beta ** 5))
    check(report, "strict pointwise kernel lower bound", 1 - (alpha + beta) * F(25, 2), F(29, 80))
    check(report, "positive unflowed increment", (wa + wb) / (8 * z) > 0, True)
    cap_ratio = F(3, 2) * F(3, 4)
    check(report, "Haar cap character ratio", cap_ratio, F(9, 8))
    limiting_coefficient = (wa * (1 - cap_ratio) + wb * (1 + cap_ratio)) / (4 * z)
    check(report, "limiting coefficient formula", limiting_coefficient, (-wa + 17 * wb) / (32 * z))
    check(report, "negative limiting mixed increment", limiting_coefficient < 0, True)
    report["exact_thermal_values"] = {
        "Z": str(z), "w_alpha": str(wa), "w_beta": str(wb),
        "D_0": str((wa + wb) / (8 * z)),
        "D_infinity_over_I1": str(limiting_coefficient),
        "note": "I1=7*sqrt(7)/(48*pi)>0; finite-time zero follows from the analytic continuity and limiting-flow proof, not from a root search."
    }


def compact(value):
    if isinstance(value, F):
        return str(value)
    if isinstance(value, dict):
        return {str(k): compact(v) for k, v in value.items()}
    if isinstance(value, (list, tuple, set)):
        return [compact(v) for v in value]
    return value


if __name__ == "__main__":
    here = Path(__file__).resolve().parent
    plan = here / "PLAN.json"
    output = here / "RESULT.json"
    report = {
        "schema": "a4-spatial-flow-exact-control-result-v1",
        "started_at_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "script_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
        "plan_sha256": sha256(plan.read_bytes()).hexdigest(),
        "arithmetic": "exact integers and fractions",
        "checks": []
    }
    with output.open("x", encoding="utf-8") as handle:
        try:
            run(report)
            report["passed"] = True
        except BaseException:
            report["passed"] = False
            report["failure"] = traceback.format_exc()
            raise
        finally:
            report["finished_at_utc"] = datetime.datetime.now(datetime.timezone.utc).isoformat()
            report["check_count"] = len(report["checks"])
            # Large exact vectors are summarized only after equality was checked.
            for record in report["checks"]:
                if record["passed"] and isinstance(record["actual"], dict):
                    record["actual"] = {"entries": len(record["actual"]), "exact_equality_checked": record["passed"]}
                    record["expected"] = {"entries": len(record["expected"])}
            json.dump(compact(report), handle, indent=2, sort_keys=True)
            handle.write("\n")
    print(json.dumps({"passed": report["passed"], "check_count": report["check_count"], "output": str(output)}))
