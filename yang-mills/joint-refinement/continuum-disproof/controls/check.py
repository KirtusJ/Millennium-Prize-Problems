#!/usr/bin/env python3
"""One frozen exact control; preserves failures and refuses to overwrite a result."""
from pathlib import Path
from fractions import Fraction as F
from itertools import permutations, product
from math import comb
import datetime
import hashlib
import json
import sys
import traceback

HERE = Path(__file__).resolve().parent
OUT = HERE / "result.json"
if OUT.exists():
    raise SystemExit("Refusing another execution: result.json already exists")
if sys.flags.optimize:
    raise SystemExit("Optimization is not permitted for this recorded execution")
PLAN_BYTES = (HERE / "plan.json").read_bytes()
PLAN = json.loads(PLAN_BYTES)
RESULT = {
    "schema": "a4-continuum-disproof-control-result-v1",
    "started_at_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
    "plan_sha256": hashlib.sha256(PLAN_BYTES).hexdigest(),
    "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    "execution_count": 1,
    "Wilson_data_access": False,
    "random_sampling": False,
    "arithmetic": "exact rational",
    "assertion_count": 0,
    "positive_cases": [],
    "rejected_false_variants": [],
}


def check(condition, name):
    RESULT["assertion_count"] += 1
    if not condition:
        raise ArithmeticError(name)


def compose(a, b):
    return tuple(a[b[j]] for j in range(3))


def inverse(a):
    return tuple(a.index(j) for j in range(3))


def sign(a):
    n = sum(a[i] > a[j] for i in range(3) for j in range(i + 1, 3))
    return (-1) ** n


G = list(permutations(range(3)))
IDENTITY = (0, 1, 2)


def mixture(rho, shift):
    return {g: (1 - rho) / 6 + rho * (g == shift) for g in G}


def tv(prob):
    return sum(abs(prob[g] - F(1, 6)) for g in G) / 2


def mm(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(2))
             for j in range(2)] for i in range(2)]


def mp(a, n):
    r = [[F(1), F(0)], [F(0), F(1)]]
    for _ in range(n):
        r = mm(r, a)
    return r


def thermal_case(case):
    rho, M, m = F(case["rho"]), case["period"], case["m"]
    P = [[(1 + rho) / 2, (1 - rho) / 2],
         [(1 - rho) / 2, (1 + rho) / 2]]
    powers = [mp(P, n) for n in range(M + 1)]
    Z = sum(powers[M][i][i] for i in range(2))
    Q = [F(-1), F(1)]
    c = []
    for j in range(M + 1):
        trace_value = sum(
            powers[M-j][i][k] * Q[k] * powers[j][k][i] * Q[i]
            for i in range(2) for k in range(2)
        ) / Z
        check(trace_value == (rho**j + rho**(M-j)) / (1+rho**M),
              "trace versus spectral thermal covariance")
        c.append(trace_value)
    # Intermediate seams at m/4 and m/4+M/2; both insertions are inside.
    left, length = m // 4, M // 2
    times = (m // 2, m)
    bridge_norm = F(0)
    seam_total = F(0)
    for a, b in product(range(2), repeat=2):
        bridge_mass = powers[length][a][b]
        seam_prob = bridge_mass * powers[M-length][b][a] / Z
        seam_total += seam_prob
        means = []
        for time in times:
            d = time - left
            means.append(sum(powers[d][a][x] * Q[x] *
                             powers[length-d][x][b] for x in range(2))
                         / bridge_mass)
        bridge_norm += seam_prob * (means[0] - means[1])**2
    check(seam_total == 1, "thermal two-seam mass")
    reflected = c[m//2] + c[3*m//2] - 2*c[m]
    check(bridge_norm == reflected, "shifted two-seam conditional identity")
    check(0 <= reflected <= c[m//2], "shorter-lag increment upper bound")
    ordinary = 2 * (c[0] - c[m//2])
    check(ordinary > c[m//2], "ordinary-variance false alternative detected")
    # Conditioning only on the left seam is computed from the same thermal law.
    one_seam = (c[times[0]-left] - c[times[1]-left])**2
    check(one_seam != reflected, "omitting the return seam changes the norm")
    RESULT["positive_cases"].append({
        "kind": "finite thermal shifted-seam comparison",
        "rho": rho, "period": M, "m": m,
        "two_seam_norm": reflected, "shorter_pair": c[m//2],
        "ordinary_variance": ordinary, "one_seam_norm": one_seam,
    })
    RESULT["rejected_false_variants"].extend([
        {"kind": "ordinary variance substituted for reflected norm", "rho": rho},
        {"kind": "second periodic seam omitted", "rho": rho},
    ])


try:
    check(len(G) == 6, "S3 group size")
    check(compose((1, 0, 2), (1, 2, 0)) == (0, 2, 1),
          "fixed ordered noncommutative product")
    check(compose((1, 2, 0), (1, 0, 2)) == (2, 1, 0),
          "fixed reverse noncommutative product")
    for case in PLAN["s3_cases"]:
        rho = [F(x) for x in case["rho"]]
        shifts = [G[j] for j in case["shift_indices"]]
        laws = [mixture(x, g) for x, g in zip(rho, shifts)]
        got = {g: F(0) for g in G}
        for word in product(G, repeat=len(laws)):
            val, prob = IDENTITY, F(1)
            for g, law in zip(word, laws):
                val, prob = compose(val, g), prob * law[g]
            got[val] += prob
        total_rho, target = F(1), IDENTITY
        for x, g in zip(rho, shifts):
            total_rho *= x
            target = compose(target, g)
        expected = mixture(total_rho, target)
        check(sum(got.values()) == 1, "enumerated group probability")
        check(got == expected, "enumeration versus convolution formula")
        linfty = max(abs(6*got[g]-1) for g in G)
        l2sq = sum((6*got[g]-1)**2 for g in G) / 6
        check(linfty == 5*total_rho, "relative-density sup norm")
        check(l2sq == 5*total_rho**2, "Haar L2 norm")
        check(tv(got) == F(5, 6)*total_rho, "total variation convention")
        middle = max(rho)**(len(rho)-2)
        bound = 5*rho[0]*rho[-1]*middle
        check(linfty <= bound, "two L2 endpoints and middle contraction")
        RESULT["positive_cases"].append({
            "kind": "S3 independent product", "rho": rho,
            "shift_indices": case["shift_indices"],
            "enumerated_words": 6**len(rho),
            "density_sup_error": linfty, "endpoint_bound": bound,
            "haar_l2_squared": l2sq, "total_variation": tv(got),
        })
    theta = F(1, 2)
    pair = {(g, h): (1-theta)/36 + theta*(h == inverse(g))/6
            for g, h in product(G, repeat=2)}
    check(all(sum(pair[g, h] for h in G) == F(1, 6) for g in G),
          "coupled-link first marginal uniform")
    check(all(sum(pair[g, h] for g in G) == F(1, 6) for h in G),
          "coupled-link second marginal uniform")
    coupled_product = {g: F(0) for g in G}
    for (g, h), prob in pair.items():
        coupled_product[compose(g, h)] += prob
    check(coupled_product == mixture(theta, IDENTITY),
          "dependent inverse-pair product")
    false_tv = F(5, 6)*theta**2
    check(tv(coupled_product) > false_tv, "false product-of-conditional-means")
    RESULT["rejected_false_variants"].append({
        "kind": "independence invented for coupled selected links",
        "actual_TV": tv(coupled_product), "false_TV_bound": false_tv,
    })
    high = {g: (1+theta*sign(g))/6 for g in G}
    avg_perm = [[sum(high[g]*(g[j] == i) for g in G)
                 for j in range(3)] for i in range(3)]
    check(all(x == F(1, 3) for row in avg_perm for x in row),
          "standard-representation matrix average zero")
    sign_mean = sum(high[g]*sign(g) for g in G)
    check(sign_mean == theta and tv(high) == theta/2,
          "unseen irreducible coefficient survives")
    RESULT["rejected_false_variants"].append({
        "kind": "one finite representation test promoted to Haar convergence",
        "standard_matrix_average_on_centered_subspace": 0,
        "sign_mean": sign_mean, "total_variation": tv(high),
    })
    for case in PLAN["thermal_cases"]:
        thermal_case(case)
    weights = [1, -3, 3, -1]
    # Coefficient of t^j s^(3-j) in minus sum w_n [2(nt+s)]^3.
    coefficients = [-8*comb(3, j)*sum(w*n**j
                    for n, w in enumerate(weights, start=1)) for j in range(4)]
    check(coefficients == [0, 0, 0, 48], "eleven-witness cubic coefficients")
    check(sum(weights) == 0, "constant and corner cancellation")
    check(sum(n*w for n, w in enumerate(weights, start=1)) == 0,
          "linear perimeter cancellation")
    RESULT["positive_cases"].append({
        "kind": "formal cubic rectangle-perimeter expansion",
        "coefficients_t_power_0_through_3": coefficients,
        "degree_at_most_one_counterterms_annihilated": True,
    })
    RESULT["status"] = "pass"
except Exception as exc:
    RESULT["status"] = "fail"
    RESULT["failure"] = {"type": type(exc).__name__, "message": str(exc),
                         "traceback": traceback.format_exc()}
finally:
    RESULT["finished_at_utc"] = datetime.datetime.now(datetime.timezone.utc).isoformat()
    with OUT.open("x") as stream:
        stream.write(json.dumps(RESULT, indent=2, default=str) + "\n")
print(json.dumps({"status": RESULT["status"],
                  "assertion_count": RESULT["assertion_count"],
                  "positive_case_count": len(RESULT["positive_cases"]),
                  "negative_type_count": len({x["kind"] for x in RESULT["rejected_false_variants"]}),
                  "result_sha256": hashlib.sha256(OUT.read_bytes()).hexdigest()}))
if RESULT["status"] != "pass":
    raise SystemExit(1)
