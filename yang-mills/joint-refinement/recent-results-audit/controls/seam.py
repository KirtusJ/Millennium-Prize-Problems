"""Exact finite positive-transfer check; see seam_plan.json for frozen scope."""
from fractions import Fraction as F
from pathlib import Path
import hashlib
import json

HERE = Path(__file__).resolve().parent
PLAN = HERE / "seam_plan.json"


def mm(a, b):
    return [[sum((a[i][k] * b[k][j] for k in range(len(b))), F(0))
             for j in range(len(b[0]))] for i in range(len(a))]


def power(a, n):
    r = [[F(i == j) for j in range(len(a))] for i in range(len(a))]
    for _ in range(n):
        r = mm(r, a)
    return r


def trace(a):
    return sum((a[i][i] for i in range(len(a))), F(0))


def main():
    p = json.loads(PLAN.read_text())
    t = [[F(x) for x in row] for row in p["transfer"]]
    q = list(map(F, p["observable"]))
    n, m, h, j = len(q), p["period"], p["half_period"], p["insertion_steps_inside_half"]
    assert n == 3 and m == 2 * h
    assert all(t[i][k] == t[k][i] and t[i][k] > 0 for i in range(n) for k in range(n))
    minor2 = t[0][0]*t[1][1]-t[0][1]*t[1][0]
    det = (t[0][0]*(t[1][1]*t[2][2]-t[1][2]*t[2][1])
           - t[0][1]*(t[1][0]*t[2][2]-t[1][2]*t[2][0])
           + t[0][2]*(t[1][0]*t[2][1]-t[1][1]*t[2][0]))
    assert t[0][0] > 0 and minor2 > 0 and det > 0
    qm = [[q[i] if i == k else F(0) for k in range(n)] for i in range(n)]
    tm, th = power(t, m), power(t, h)
    z = trace(tm)
    mean = trace(mm(qm, tm))/z
    numerator = mm(mm(power(t, j), qm), power(t, h-j))
    seam = {(x,y): th[x][y]*th[y][x]/z for x in range(n) for y in range(n)}
    prediction = {(x,y): numerator[x][y]/th[x][y] for x,y in seam}
    assert sum(seam.values()) == 1
    assert sum((seam[b]*prediction[b] for b in seam), F(0)) == mean
    joint_variance = sum((seam[b]*(prediction[b]-mean)**2 for b in seam), F(0))

    def cov(lag):
        return trace(mm(mm(mm(qm,power(t,lag)),qm),power(t,m-lag)))/z-mean**2

    assert joint_variance == cov(2*j) and joint_variance > 0
    px = {x:sum((seam[x,y] for y in range(n)),F(0)) for x in range(n)}
    mx = {x:sum((seam[x,y]*prediction[x,y] for y in range(n)),F(0))/px[x] for x in range(n)}
    entrance_variance = sum((px[x]*(mx[x]-mean)**2 for x in range(n)),F(0))
    assert 0 < entrance_variance <= joint_variance
    a, b = p["events"]["A"], p["events"]["B"]
    pa, pb = sum((px[x] for x in a),F(0)), sum((px[x] for x in b),F(0))
    ma = sum((px[x]*mx[x] for x in a),F(0))/pa
    mb = sum((px[x]*mx[x] for x in b),F(0))/pb
    lower = pa*pb/(pa+pb)*(ma-mb)**2
    assert 0 < lower <= entrance_variance and pa+pb < 1
    k2 = F(p["single_loop_counterterm_modulus_squared"])
    renormalized = joint_variance/k2
    assert lower/k2 <= renormalized

    wrong_z = sum((th[x][y] for x,y in seam),F(0))
    wrong = {(x,y):th[x][y]/wrong_z for x,y in seam}
    wrong_mean = sum((wrong[b]*prediction[b] for b in seam),F(0))
    wrong_variance = sum((wrong[b]*(prediction[b]-wrong_mean)**2 for b in seam),F(0))
    raw_second = sum((seam[b]*prediction[b]**2 for b in seam),F(0))
    negative = {
        "discard_return_factor": wrong_variance != joint_variance,
        "wrong_mirror_separation": cov(j) != joint_variance,
        "omit_centering": raw_second != joint_variance,
        "wrong_counterterm_power": joint_variance/F(5) != renormalized,
    }
    assert all(negative.values())
    result = {
        "status":"PASS within the frozen finite-control scope",
        "plan_sha256":hashlib.sha256(PLAN.read_bytes()).hexdigest(),
        "program_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "positive_definite_principal_minors":list(map(str,[t[0][0],minor2,det])),
        "partition_function":str(z),"one_point":str(mean),
        "joint_seam_variance":str(joint_variance),
        "centered_reflected_correlation":str(cov(2*j)),
        "entrance_only_variance":str(entrance_variance),
        "two_event_lower_bound":str(lower),
        "renormalized_norm_squared":str(renormalized),
        "negative_controls_rejected":negative,
        "interpretation":"Exact rational control of a non-Wilson three-state model. No continuum or Wilson calibration inference."
    }
    (HERE/"seam_result.json").write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps(result,indent=2))


if __name__ == "__main__":
    main()
