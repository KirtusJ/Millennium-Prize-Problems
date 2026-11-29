#!/usr/bin/env python3
"""Check the prescribed-cycle Galerkin eigenpair in quadrature coordinates.

Reuses the fitted eigenpair, then independently applies W A_K W using the
class Haar weights and character kernel, not the Bessel Gram-matrix entries.
This checks the finite kernel/action normalization; it is not an interval
certificate for the untruncated operator. No new beta parameter is added.

Author: Kirtus Justus, with ChatGPT assistance.
Manuscript date: 28 November 2026, America/Vancouver.
The recorded computations occurred on 29 November 2026 UTC.
"""
from pathlib import Path
import argparse
from datetime import datetime, timezone
import hashlib
import importlib.util
import json
import platform
import time
import mpmath as mp


def main():
    started = time.perf_counter()
    here = Path(__file__).resolve().parent
    source = here / "spectral.py"
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--output", type=Path, default=here / "spectral-residual-results.json",
                    help="New result file; defaults beside this script and never overwrites")
    args = ap.parse_args()
    output = args.output
    if output.exists():
        ap.error("Refusing an existing output file")
    spec = importlib.util.spec_from_file_location("prescribed_cycle", source)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    with mp.workdps(80):
        beta, n, nodes = 128, 4, 256
        q_all, coefficients, lam, spectral = module.perron_matrix(beta, n, 80)
        odd = list(coefficients)
        theta = [mp.pi*(mp.mpf(j)+mp.mpf("0.5"))/(2*nodes) for j in range(nodes)]
        weights = [(mp.mpf(2)/nodes)*mp.sin(t)**2 for t in theta]
        W = [mp.exp(beta*(mp.cos(t)**2-1)) for t in theta]
        chars = [[mp.sin(k*t)/mp.sin(t) for t in theta] for k in odd]
        omega = [W[j]*mp.fsum(coefficients[k]*chars[i][j] for i,k in enumerate(odd))/mp.sqrt(lam) for j in range(nodes)]
        temporal_moments = [mp.fsum(weights[j]*row[j]*W[j]*omega[j] for j in range(nodes)) for row in chars]
        applied = [W[j]*mp.fsum(q_all[k-1]*chars[i][j]*temporal_moments[i] for i,k in enumerate(odd)) for j in range(nodes)]
        norm2 = mp.fsum(weights[j]*omega[j]**2 for j in range(nodes))
        r2 = mp.fsum(weights[j]*(applied[j]-lam*omega[j])**2 for j in range(nodes))
        rayleigh = mp.fsum(weights[j]*omega[j]*applied[j] for j in range(nodes))/norm2
        relative_residual = mp.sqrt(r2/norm2)/lam
        rayleigh_relative = abs(rayleigh/lam-1)
        tolerance = mp.mpf("1e-25")
        result = {
            "scope": "Floating check of truncated W A_K W in half-interval class-Haar quadrature coordinates; not an infinite-operator enclosure",
            "beta":beta,"cycle_length":n,"dps":80,"half_interval_nodes":nodes,
            "character_cutoff":spectral["character_cutoff"],
            "vacuum_sector":"odd characters only",
            "relative_transfer_action_residual":module.fmt(relative_residual),
            "relative_Rayleigh_difference":module.fmt(rayleigh_relative),
            "vacuum_norm_error":module.fmt(norm2-1),
            "regression_tolerance":"1e-25; specified for this representation check after the earlier Galerkin exploration, not a rigorous error bound",
            "all_three_checks_passed":bool(relative_residual<tolerance and rayleigh_relative<tolerance and abs(norm2-1)<tolerance),
        }
    result.update({
        "provenance": {"author": "Kirtus Justus", "assistance": "ChatGPT",
                       "manuscript_date": "2026-11-28", "manuscript_timezone": "America/Vancouver",
                       "computed_utc": datetime.now(timezone.utc).isoformat()},
        "versions": {"python": platform.python_version(), "mpmath": mp.__version__},
        "eigenpair_program_sha256":hashlib.sha256(source.read_bytes()).hexdigest(),
        "checker_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "elapsed_seconds":round(time.perf_counter()-started,6),
    })
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("x", encoding="utf-8") as out:
        json.dump(result,out,indent=2,sort_keys=True)
        out.write("\n")
    print(json.dumps(result,indent=2,sort_keys=True))
    if not result["all_three_checks_passed"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
