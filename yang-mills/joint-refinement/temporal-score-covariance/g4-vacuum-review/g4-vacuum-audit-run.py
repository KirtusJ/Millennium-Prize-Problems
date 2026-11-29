#!/usr/bin/env python3
"""Reconstruct the bounded deterministic G4 vacuum-moment audit.

PROVENANCE: This driver was reconstructed after the original inline command
was no longer available in the retained session context. It is not that
original command. The original audit-results.json is retained unchanged; a
separate comparison record tests every deterministic output field, excluding
only elapsed_seconds. The output schema intentionally matches that record.

Only the original bounded cases are replayed: the two deposited rational cap
covers, trace/support and colour budgets, independent side-ten spatial-face
enumeration, the deposited terminal-link cases r=2,3,4, and exact scalar
consequences. No native graph, Monte Carlo, Haar Gram, moment optimization,
or formal-proof compilation is performed.

Example:
    python3 research/g4-vacuum-audit-run.py \
        --source-dir research/g4-vacuum-audit-cc9348b \
        --output research/g4-vacuum-audit-reconstructed.json

The output path must be fresh. The source directory must contain the exact
manifest and its eight pinned files. Optimized Python is refused because
the original deposited cap and terminal routines use assert gates.
"""

import sys

if sys.flags.optimize != 0 or not __debug__:
    print(
        "Refusing optimized Python: pinned G4 cap and terminal checks require "
        "active assert gates. No replay was run.",
        file=sys.stderr,
    )
    raise SystemExit(2)

import argparse
import ast
from collections import Counter, defaultdict
from fractions import Fraction as F
import hashlib
import importlib.util
from itertools import combinations, product
import json
from pathlib import Path
from time import perf_counter


COMMIT = "cc9348b84fe28ff514a2465d8d50e5d6781836ba"
PREFIX = "yang-mills/joint-refinement/tree-coarse-decorrelation/vacuum-moments/"
MANIFEST_SHA256 = "72fe08142933f7c7bc7fadf632502815fe716ba9fb87562fbb497032776f4852"
ORIGINAL_RESULTS_SHA256 = "ae528128bbbe2ee079ec277eb96b0e9c8293ef9c31bd2101a71235de43a07fcf"
SOURCE_FILES = {
    "checks.py",
    "colour_budget.py",
    "degree-two-minors.json",
    "haar_words.py",
    "jacobi.py",
    "matched-caps.json",
    "strong-coupling-caps.json",
    "tilted_cap.py",
}
SCOPE = (
    "Pinned rational cap replay, deterministic support/colour/terminal geometry "
    "and scalar consequences only; no native numerical graph, Monte Carlo, "
    "full Haar Gram or moment-hierarchy optimization replay."
)


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def verify_sources(source_dir):
    raw = (source_dir / "source-manifest.json").read_bytes()
    require(sha256(raw) == MANIFEST_SHA256, "Pinned manifest SHA256 mismatch")
    manifest = json.loads(raw)
    require(manifest["commit"] == COMMIT, "Source commit mismatch")
    require(manifest["prefix"] == PREFIX, "Source repository prefix mismatch")
    require(set(manifest["sha256"]) == SOURCE_FILES, "Manifest file set mismatch")
    for name, expected in sorted(manifest["sha256"].items()):
        require(
            sha256((source_dir / name).read_bytes()) == expected,
            f"Pinned source SHA256 mismatch: {name}",
        )


def load_module(source_dir, name):
    spec = importlib.util.spec_from_file_location(name, source_dir / f"{name}.py")
    require(spec is not None and spec.loader is not None, f"Cannot load {name}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def extract_terminal_counter(source_dir):
    """Compile only the pinned pure-Python function, avoiding native imports."""
    path = source_dir / "checks.py"
    tree = ast.parse(path.read_text(encoding="utf8"), filename=str(path))
    matches = [
        node
        for node in tree.body
        if isinstance(node, ast.FunctionDef) and node.name == "leaf_count"
    ]
    require(len(matches) == 1, "Expected one deposited leaf_count function")
    isolated = ast.Module(body=matches, type_ignores=[])
    namespace = {
        "Counter": Counter,
        "defaultdict": defaultdict,
        "product": product,
    }
    exec(compile(isolated, str(path), "exec"), namespace)
    return namespace["leaf_count"]


def independent_face_check(active_links, source_colour):
    """Enumerate all 3,000 periodic side-ten faces without deposited geometry."""
    side = 10

    def edge_label(axis, site):
        return 1 + axis * side**3 + site[0] * side**2 + site[1] * side + site[2]

    def shifted(site, axis):
        out = list(site)
        out[axis] = (out[axis] + 1) % side
        return tuple(out)

    def coordinates(edge):
        axis, position = divmod(edge - 1, side**3)
        x, yz = divmod(position, side**2)
        y, z = divmod(yz, side)
        return axis, (x, y, z)

    def selected_colour(edge, mask):
        axis, site = coordinates(edge)
        base = 2 * axis + sum(site) % 2
        require(base == source_colour(edge), "Independent base-colour disagreement")
        return base ^ ((mask >> site[axis]) & 1)

    touching = []
    face_count = 0
    for site in product(range(side), repeat=3):
        for mu, nu in combinations(range(3), 2):
            # The third and fourth oriented edges are reversed in a face word;
            # orientation is irrelevant to incidence and conditional colours.
            edges = (
                edge_label(mu, site),
                edge_label(nu, shifted(site, mu)),
                edge_label(mu, shifted(site, nu)),
                edge_label(nu, site),
            )
            require(len(set(edges)) == 4, "Degenerate periodic spatial face")
            face_count += 1
            selected = tuple(edge for edge in edges if edge in active_links)
            if selected:
                touching.append(selected)
    require(face_count == 3000, "Incorrect complete spatial-face count")
    require(len(touching) == 273, "Incorrect active spatial-face count")
    checks = 0
    for mask in range(0, 16, 2):
        for edges in touching:
            colours = [selected_colour(edge, mask) for edge in edges]
            require(len(colours) == len(set(colours)), "Colour collision on a face")
            checks += 1
    require(checks == 2184, "Incorrect face/mask check count")
    return len(touching), checks


def replay(source_dir):
    start = perf_counter()
    verify_sources(source_dir)
    words_module = load_module(source_dir, "haar_words")
    colour_module = load_module(source_dir, "colour_budget")
    cap_module = load_module(source_dir, "tilted_cap")

    matched_caps = json.loads((source_dir / "matched-caps.json").read_bytes())
    weak_caps = json.loads((source_dir / "strong-coupling-caps.json").read_bytes())
    cap_module.replay(matched_caps, 21, cap_module.CAPS)
    cap_module.replay(weak_caps, 2, cap_module.WEAK)
    require(len(matched_caps["intervals"]) == 106, "Matched interval count mismatch")
    require(len(weak_caps["intervals"]) == 64, "Weak interval count mismatch")
    tail = cap_module.verify_tail()

    words = words_module.expansion()
    trace_summary = words_module.summary(words)
    active_links = {abs(edge) for word in words for edge in word}
    require(len(active_links) == 156, "Active-link count mismatch")
    require(set(colour_module.families()) == active_links, "Word/profile support mismatch")
    require(trace_summary["words"] == 5231, "Trace word count mismatch")
    require(trace_summary["maximum_length"] == 30, "Trace word length mismatch")
    require(trace_summary["max_casimir"] == 128, "Trace degree ceiling mismatch")

    matched_budget = max(colour_module.optimized(cap_module.CAPS).values())
    weak_budget = max(colour_module.optimized(cap_module.WEAK).values())
    require(matched_budget == 1837, "Matched colour budget mismatch")
    require(weak_budget == F(24531, 100), "Weak colour budget mismatch")
    face_count, face_checks = independent_face_check(active_links, colour_module.colour)

    leaf_count = extract_terminal_counter(source_dir)
    terminal_counts = {r: leaf_count(r) for r in (2, 3, 4)}
    expected_terminal = {
        2: {1: 8, 2: 12, 4: 4},
        3: {1: 8, 2: 16, 3: 4, 4: 8, 6: 4},
        4: {1: 8, 2: 16, 3: 8, 4: 12, 6: 8, 8: 4},
    }
    require(terminal_counts == expected_terminal, "Terminal-link incidence mismatch")

    beta = F(3493705679, 10**9)
    terminal_haar_energy = F(8, 2) + F(12 * 16, 3)
    require(terminal_haar_energy == 68, "Terminal Haar-energy coefficient mismatch")
    b_lower = terminal_haar_energy / (1100 * 64**4)
    r_bound = matched_budget + 18 * beta
    step = F(1, 1024)
    gain = step * (2 - step * r_bound) * b_lower
    physical = b_lower / (r_bound + beta)
    weak_step = F(1, 128)
    weak_r = weak_budget + 6
    weak_gain = weak_step * (2 - weak_step * weak_r) * terminal_haar_energy / (3 * 64**4)

    require(6 * beta < 21 and r_bound < 1900, "Matched range or descent condition failed")
    require(b_lower == F(17, 4613734400), "Terminal energy floor mismatch")
    require(r_bound == F(949943351111, 500000000), "Matched R mismatch")
    require(
        gain == F(1258963031113, 2418925581107200000000000),
        "Charged residual gain mismatch",
    )
    require(physical == F(1328125, 686069661267099648), "Physical lower bound mismatch")
    require(weak_gain == F(7973, 20615843020800), "Weak-coupling gain mismatch")
    require(gain > F(5, 10**13), "Charged residual margin failed")
    require(physical > F(19, 10**13), "Physical-transfer margin failed")
    require(weak_r < 256 and weak_gain > F(38, 10**11), "Weak-coupling margin failed")

    return {
        "B_lower": str(b_lower),
        "R": str(r_bound),
        "active_links": len(active_links),
        "cap_tail_bound": str(tail),
        "charged_residual_gain_lower": str(gain),
        "colour_face_checks": face_checks,
        "commit": COMMIT,
        "elapsed_seconds": round(perf_counter() - start, 3),
        "matched_beta": str(beta),
        "matched_budget": matched_budget,
        "matched_cap_intervals": len(matched_caps["intervals"]),
        "physical_change_lower": str(physical),
        "scope": SCOPE,
        "status": "pass",
        "terminal_counts": terminal_counts,
        "touching_spatial_faces": face_count,
        "trace_summary": trace_summary,
        "weak_budget": str(weak_budget),
        "weak_cap_intervals": len(weak_caps["intervals"]),
        "weak_gain_lower": str(weak_gain),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-dir", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if args.output.exists():
        parser.error("Choose a fresh output; existing audit records are never replaced")
    result = replay(args.source_dir.resolve())
    with args.output.open("x", encoding="utf8") as stream:
        json.dump(result, stream, indent=2, sort_keys=True)
        stream.write("\n")
    print(json.dumps({"status": "pass", "output": str(args.output)}, sort_keys=True))


if __name__ == "__main__":
    main()
