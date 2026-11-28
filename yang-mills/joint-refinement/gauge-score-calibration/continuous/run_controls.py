#!/usr/bin/env python3
"""Bounded continuous score controls; immutable pre-run predicates are adjacent."""
from pathlib import Path
from fractions import Fraction
from datetime import datetime, timezone
import hashlib
import json
import platform
import sys
import time
import mpmath as mp

BASE = Path(__file__).resolve().parent
PREDICATES = BASE / "predicates.json"
ANALYSIS = BASE / "analysis.json"
RESULTS = BASE / "results.json"
PROGRESS = BASE / "progress.jsonl"

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def utc():
    return datetime.now(timezone.utc).isoformat()

def dec(x, digits=75):
    return mp.nstr(x, digits)

def rotor_primary(beta_s, dps, odd=False):
    with mp.workdps(dps):
        beta = mp.mpf(beta_s)
        a = mp.mpf(1)
        shift = beta * (a + 1/(4*a))
        points = [mp.mpf(0), mp.pi/6, mp.pi/3, mp.pi/2]
        def kernel(theta):
            st, ct = mp.sin(theta), mp.cos(theta)
            return ct * mp.exp(a*beta*st*st-shift) * mp.sinh(beta*ct)
        i0 = 4/(mp.pi*beta) * mp.quad(kernel, points, method="tanh-sinh")
        i2 = 4/(mp.pi*beta) * mp.quad(
            lambda th: mp.sin(th)**2 * kernel(th),
            points, method="tanh-sinh")
        ans = {"scaled_i0": i0, "scaled_i2": i2,
               "variance": i2/i0, "log_normalizer": mp.log(i0)+shift}
        if odd:
            signed_points = [-mp.pi/2, -mp.pi/3, mp.mpf(0), mp.pi/3, mp.pi/2]
            i1 = 2/(mp.pi*beta) * mp.quad(
                lambda th: mp.sin(th)*kernel(th),
                signed_points, method="tanh-sinh")
            ans["signed_mean"] = i1/i0
        return ans

def rotor_reverse(beta_s, dps):
    with mp.workdps(dps):
        beta = mp.mpf(beta_s)
        a = mp.mpf(1)
        shift = beta * (a + 1/(4*a))
        points = [mp.mpf(0), mp.pi/6, mp.pi/3, mp.pi/2,
                  2*mp.pi/3, 5*mp.pi/6, mp.pi]
        def inner(r, p):
            if r <= 0:
                return mp.mpf(0)
            return (2*r**(p+1)/(p+1) *
                    mp.hyp1f1(mp.mpf(p+1)/2, mp.mpf(p+3)/2,
                              a*beta*r*r))
        def moment(p):
            return mp.quad(
                lambda th: mp.sin(th)*mp.exp(beta*mp.cos(th)-shift)*
                           inner(mp.sin(th), p),
                points, method="gauss-legendre") / mp.pi
        i0, i2 = moment(0), moment(2)
        return {"scaled_i0": i0, "scaled_i2": i2,
                "variance": i2/i0, "log_normalizer": mp.log(i0)+shift}

def electric(kappa_s):
    with mp.workdps(110):
        kappa = mp.mpf(kappa_s)
        if kappa == 0:
            return {"kappa": "0", "normalizer": "1", "mean_rho": "0",
                    "parallel_second_moment": "0.25",
                    "parallel_variance": "0.25",
                    "tangent_variance": "0.25",
                    "evaluation": "exact separate Haar branch",
                    "checks": {"E2": True}}
        z = 2*mp.besseli(1, kappa)/kappa
        rho = mp.besseli(2, kappa)/mp.besseli(1, kappa)
        tangent = rho/kappa
        radial = 1-3*rho/kappa-rho*rho
        points = [mp.mpf(0), mp.pi/4, mp.pi/2, 3*mp.pi/4, mp.pi]
        def w(th):
            return mp.sin(th)**2*mp.exp(kappa*mp.cos(th))
        q0 = 2/mp.pi*mp.quad(w, points, method="tanh-sinh")
        q1 = 2/mp.pi*mp.quad(lambda th: mp.cos(th)*w(th),
                             points, method="tanh-sinh")
        q2 = 2/mp.pi*mp.quad(lambda th: mp.cos(th)**2*w(th),
                             points, method="tanh-sinh")
        mean_q = q1/q0
        second_q = q2/q0
        tangent_q = (1-second_q)/3
        errs = {"relative_normalizer": abs(q0/z-1),
                "mean": abs(mean_q-rho),
                "tangent_variance": abs(tangent_q-tangent)}
        return {"kappa": kappa_s, "normalizer": dec(z),
                "mean_rho": dec(rho),
                "parallel_second_moment": dec(1-3*rho/kappa),
                "parallel_variance": dec(radial),
                "tangent_variance": dec(tangent),
                "angular_quadrature": {
                    "normalizer": dec(q0), "mean": dec(mean_q),
                    "parallel_second_moment": dec(second_q),
                    "tangent_variance": dec(tangent_q)},
                "errors": {k: dec(v, 20) for k,v in errs.items()},
                "evaluation": "Bessel formula and independent angular quadrature",
                "checks": {"E1": all(v < mp.mpf("1e-60") for v in errs.values())}}

def stringify_moments(a):
    return {k: dec(v) for k,v in a.items()}

def main():
    if RESULTS.exists() or PROGRESS.exists():
        raise SystemExit("Refusing existing results.json or progress.jsonl.")
    predicates = json.loads(PREDICATES.read_text())
    assert predicates["status"] == "FIXED_BEFORE_NUMERICAL_EXECUTION"
    assert predicates["rotor"]["betas"] == ["1","4","16","64"]
    assert predicates["electric"]["betas"] == ["0","1","3.5","8"]
    mp.mp.dps = 110
    start = time.monotonic()
    result = {
        "schema": "a4-continuous-score-calibration-results-v1",
        "started_at_utc": utc(),
        "predicates_sha256": sha(PREDICATES),
        "analysis_sha256": sha(ANALYSIS),
        "program_sha256": sha(Path(__file__)),
        "runtime": {"python": platform.python_version(), "mpmath": mp.__version__},
        "precision_caveat": "Values are checked for precision stability and independent quadrature agreement; they are not interval-arithmetic enclosures.",
        "scope": "Manufactured rotor and electric-link conditional controls only; no Wilson simulation and no Monte Carlo.",
        "rotor": [], "electric": [], "sample_rank": []}
    with PROGRESS.open("x") as stream:
        def event(kind, data):
            record = {"utc": utc(), "elapsed_seconds": round(time.monotonic()-start,3),
                      "kind": kind, **data}
            stream.write(json.dumps(record, sort_keys=True)+"\n")
            stream.flush()
            print(json.dumps(record, sort_keys=True), flush=True)
        event("start", {"predicates_sha256":result["predicates_sha256"]})
        rotor_values = {}
        for bs in predicates["rotor"]["betas"]:
            a80 = rotor_primary(bs, 80)
            a110 = rotor_primary(bs, 110, odd=True)
            b110 = rotor_reverse(bs, 110)
            errors = {
                "precision_variance": abs(a80["variance"]-a110["variance"]),
                "precision_relative_normalizer":
                    abs(a80["scaled_i0"]/a110["scaled_i0"]-1),
                "reverse_variance": abs(b110["variance"]-a110["variance"]),
                "reverse_relative_normalizer":
                    abs(b110["scaled_i0"]/a110["scaled_i0"]-1),
                "absolute_signed_mean": abs(a110["signed_mean"])}
            checks = {
                "R1": errors["precision_variance"]<mp.mpf("1e-60") and
                      errors["precision_relative_normalizer"]<mp.mpf("1e-60"),
                "R2": errors["reverse_variance"]<mp.mpf("1e-60") and
                      errors["reverse_relative_normalizer"]<mp.mpf("1e-60"),
                "R3": errors["absolute_signed_mean"]<mp.mpf("1e-65"),
                "R4": 0<a110["variance"]<1}
            beta = mp.mpf(bs)
            variance = a110["variance"]
            rotor_values[bs] = variance
            row = {"a":"1","beta":bs,"exact_mean":"0","variance":dec(variance),
                   "score_variance":dec(beta**2*variance),
                   "score_variance_over_beta":dec(beta*variance),
                   "limiting_variance":"3/4",
                   "distance_to_limit":dec(abs(variance-mp.mpf(3)/4)),
                   "primary_80":stringify_moments(a80),
                   "primary_110":stringify_moments(a110),
                   "reverse_110":stringify_moments(b110),
                   "errors":{k:dec(v,20) for k,v in errors.items()},
                   "checks":checks}
            result["rotor"].append(row)
            event("rotor", {"beta":bs,"variance":dec(variance,18),
                            "beta_times_variance":dec(beta*variance,18),
                            "checks":checks})
        result["rotor_limit_check"] = {
            "R5": bool(rotor_values["64"]>mp.mpf(1)/2 and
                       abs(rotor_values["64"]-mp.mpf(3)/4) <
                       abs(rotor_values["16"]-mp.mpf(3)/4))}
        e_cache = {}
        for bs in predicates["electric"]["betas"]:
            beta = mp.mpf(bs)
            for law, kappa in [
                ("vacuum_next_step", beta),
                ("bridge_z_plus_x", 2*beta),
                ("bridge_z_minus_x", mp.mpf(0))]:
                ks = mp.nstr(kappa,20).rstrip("0").rstrip(".") if kappa else "0"
                if ks not in e_cache:
                    e_cache[ks] = electric(ks)
                data = e_cache[ks]
                cov = mp.mpf(data["tangent_variance"])
                row = {"beta":bs,"law":law,"kappa":ks,
                       "rho_of_kappa":data["mean_rho"],
                       "tangent_variance":data["tangent_variance"],
                       "beta_times_tangent_variance":dec(beta*cov),
                       "first_edge_score_variance":dec(beta**2*cov),
                       "boundary_derivative_convention":"z is held fixed",
                       "calculation":data}
                result["electric"].append(row)
            event("electric_beta_complete",{"beta":bs})
        n = 128
        for N in [3,5,10]:
            D = 9*N**3
            assert n-1<D
            f = Fraction(D,n-1)
            result["sample_rank"].append(
                {"N":N,"n":n,"D":D,"rank_upper_bound":n-1,
                 "exact_inflation_factor":str(f),
                 "decimal_inflation_factor":dec(mp.mpf(f.numerator)/f.denominator),
                 "positive_beta_bound":
                    "E[beta*lambda_max(S_hat)] >= ("+str(f)+")*rho(beta)",
                 "beta_zero_unscaled_bound":str(Fraction(D,4*(n-1))),
                 "basis":"exact IID sample covariance rank and expected trace; no random draws"})
        minus8 = next(x for x in result["electric"]
                      if x["beta"]=="8" and x["law"]=="bridge_z_minus_x")
        next8 = next(x for x in result["electric"]
                     if x["beta"]=="8" and x["law"]=="vacuum_next_step")
        result["electric_boundary_check"] = {
            "E3": bool(mp.mpf(minus8["beta_times_tangent_variance"])==2 and
                       mp.mpf(next8["beta_times_tangent_variance"])<1)}
        all_checks = []
        all_checks.extend(v for row in result["rotor"] for v in row["checks"].values())
        all_checks.extend(result["rotor_limit_check"].values())
        all_checks.extend(v for row in e_cache.values() for v in row["checks"].values())
        all_checks.extend(result["electric_boundary_check"].values())
        result["all_fixed_predicates_met"] = all(all_checks)
        result["completed_at_utc"] = utc()
        result["elapsed_seconds"] = time.monotonic()-start
        with RESULTS.open("x") as out:
            out.write(json.dumps(result,indent=2)+"\n")
        event("complete",{"all_fixed_predicates_met":result["all_fixed_predicates_met"],
                          "results_sha256":sha(RESULTS)})
    return 0 if result["all_fixed_predicates_met"] else 2

if __name__=="__main__":
    sys.exit(main())
