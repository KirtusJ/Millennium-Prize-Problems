#!/usr/bin/env python3
"""Replay only the PR44 matched endpoint and universal scalar certificates.

This reads pinned Git objects without checking out or modifying a branch.
It does not run the trial, geometry, cycle, Monte Carlo or full certificate suite.
"""
import sys

if sys.flags.optimize != 0 or not __debug__:
    raise SystemExit("Optimized Python is refused because the pinned routines use assert gates")

import argparse
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import subprocess


PIN = "c4c8478e5489b827c7e6214de20068e5ef56fd18"
PREFIX = "yang-mills/joint-refinement/tree-coarse-decorrelation/temporal-columns/"


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def read_object(repository, name):
    return subprocess.check_output(["git", "-C", str(repository), "show", PIN + ":" + PREFIX + name])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repository", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    require(not args.output.exists(), "Choose a fresh output path")
    code = read_object(args.repository, "certificates.py")
    saved_bytes = read_object(args.repository, "certificates.json")
    saved = json.loads(saved_bytes)
    namespace = {"__name__": "pinned_g4_column_certificates"}
    exec(compile(code, PIN + ":" + PREFIX + "certificates.py", "exec"), namespace)
    actual = namespace["matched_column"](6, Fraction(1, 200), Fraction(201, 200))
    expected = [row for row in saved["matched_temporal"] if row["spatial"] == "1/200"]
    require(len(expected) == 1, "Expected exactly one stored matched endpoint")
    require(actual == expected[0], "Matched endpoint certificate changed")
    universal = namespace["general"]()
    require(universal == saved["universal"], "Universal scalar certificate changed")
    combined = Fraction(actual["slice_poincare_cap"]) * Fraction(actual["raw_score_over_b_cap"])
    record = {
        "status": "pass",
        "pin": PIN,
        "scope": "One deposited matched endpoint (m=6, s=1/200, z=201/200) and the deposited universal scalar inequalities; no other parameter cases or suites.",
        "python_optimization": sys.flags.optimize,
        "source_sha256": {
            "certificates.py": hashlib.sha256(code).hexdigest(),
            "certificates.json": hashlib.sha256(saved_bytes).hexdigest(),
        },
        "matched_endpoint_equal": True,
        "matched_endpoint": actual,
        "universal_equal": True,
        "universal": universal,
        "derived_poisson_raw_over_b_cap": str(combined),
        "derived_poisson_raw_over_b_cap_rounded_up": str(namespace["round_up"](combined, 3)),
    }
    with args.output.open("x", encoding="utf8") as stream:
        json.dump(record, stream, indent=2, sort_keys=True)
        stream.write("\n")
    print(json.dumps(record, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
