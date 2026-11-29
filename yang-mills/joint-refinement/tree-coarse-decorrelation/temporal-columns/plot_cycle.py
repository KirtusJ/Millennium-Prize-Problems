"""Render both cycle diagnostics with the PCP OS Rust Plotters host."""

import argparse
from fractions import Fraction
from hashlib import sha256
import json
from math import log2
from pathlib import Path
import subprocess

HERE = Path(__file__).resolve().parent


def rounded(value):
    return str(Fraction(round(10**6 * value), 10**6))


def render(host, out):
    rows = json.loads((HERE / "cycle-results.json").read_bytes())
    settings = [
        (
            "cycle-raw",
            "Raw temporal score at antipodal holonomy",
            "variance / beta squared",
            "raw_antipode_over_b2",
            ["3/10", "51/100"],
        ),
        (
            "cycle-source",
            "Poisson-source cost on the fundamental cycle",
            "cost / squared source norm",
            "source_normalized_top",
            ["7/100", "1/10"],
        ),
    ]
    results = {}
    for name, title, ylabel, key, domain in settings:
        data = []
        for a, b in zip(rows[::2], rows[1::2]):
            assert a["b"] == b["b"]
            low, high = sorted([a[key], b[key]])
            data.append([rounded(log2(b["b"])), rounded(low), rounded(high)])
        spec = dict(
            title=title,
            provenance="model",
            source="Positive transfer quadrature; bars span the two flux resolutions.",
            x_label="log2(beta)",
            y_label=ylabel,
            x_domain=[1, 8],
            y_domain=domain,
            series=[dict(name="Computed cycle values", data=data)],
        )
        payload = (json.dumps(spec, indent=2) + "\n").encode()
        pic = subprocess.check_output([host, "plot"], input=payload)
        digest = sha256(pic).hexdigest()

        def measure(x):
            call = json.dumps(dict(plot=spec, expected_svg_sha256=x))
            return subprocess.run(
                [host, "instrument", "visualization.ranges", call], capture_output=True
            )

        ok, bad = measure(digest), measure("0" * 64)
        assert ok.returncode == 0 and b"SVG digest matches" in ok.stdout
        assert b"SVG digest matches" not in bad.stdout
        out.mkdir(exist_ok=True)
        (out / (name + ".svg")).write_bytes(pic)
        results[name] = dict(
            specification=spec,
            svg_sha256=digest,
            positive=ok.stdout.decode().strip(),
            different_digest_rejected=(
                bad.returncode != 0 or b"differs" in bad.stdout or b"mismatch" in bad.stdout
            ),
        )
        assert results[name]["different_digest_rejected"]
    (out / "plots.json").write_bytes((json.dumps(results, indent=2) + "\n").encode())


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("pcpos", type=Path)
    p.add_argument("output_directory", type=Path)
    a = p.parse_args()
    render(a.pcpos, a.output_directory)
