#!/usr/bin/env python3
"""Finite geometry/algebra controls and eight-sweep timing; no production chain."""
import argparse
from hashlib import sha256
import importlib.util
import json
from pathlib import Path
import sys
import time

import numpy as np
import sympy as sp

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("private_frozen_probe", HERE / "frozen_slice_probe.py")
probe = importlib.util.module_from_spec(spec)
spec.loader.exec_module(probe)
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--source-checkout", type=Path, required=True)
parser.add_argument("--output", type=Path, required=True)
args = parser.parse_args()
if args.output.exists():
    raise FileExistsError(args.output)
mc = probe.load_mc(args.source_checkout)
records = []


def close(name, a, b, tolerance=2e-11):
    err = float(np.max(np.abs(np.asarray(a) - np.asarray(b))))
    records.append({"name": name, "maximum_absolute_error": err,
                    "tolerance": tolerance, "passed": err <= tolerance})
    if err > tolerance:
        raise AssertionError((name, err))


def boolean(name, value):
    records.append({"name": name, "passed": bool(value)})
    if not value:
        raise AssertionError(name)


def action(U, beta):
    return beta * 6 * np.prod(U.shape[1:5]) * mc.plaquette(U)


for period in (4, 8):
    masks, active = probe.geometry(3, period)
    boolean(f"M={period}: all temporal links active", np.all(active[3]))
    boolean(f"M={period}: only spatial t0 frozen", np.sum(~active) == 3 * 3**3)
    boolean(f"M={period}: masks partition each active set",
            all(np.array_equal(sum(mask.astype(int) for mask in masks[mu]), active[mu])
                for mu in range(4)))
    boolean(f"M={period}: no simultaneous same-direction plaquette neighbors",
            all(not np.any(mask & np.roll(mask, 1, axis=nu))
                for mu in range(4) for mask in masks[mu] for nu in range(4) if nu != mu))

X = probe.frozen_field(3, "nearflat", 0.1)
U = probe.initialize(3, 4, X, "hot", 2026112801)
rng = np.random.default_rng(2026112802)
yp, ym, yr = probe.aligned_links(U, mc)
cp = probe.tangent_coordinates(yp, X, mc)
tangent = yp - np.sum(yp * X, axis=-1, keepdims=True) * X
close("left-frame norm equals ambient tangent norm", np.sum(cp*cp, axis=-1),
      np.sum(tangent*tangent, axis=-1))
close("tangent orthogonal to frozen X", np.sum(tangent*X, axis=-1), 0)

# Arbitrary site gauge transformation, including the central slice.
g = probe.haar((3, 3, 3, 4), rng)
Ug = probe.gauge_action(U, g, mc)
Xg = Ug[:3, :, :, :, 0, :]
g0 = g[:, :, :, 0, :]
ypg, ymg, _ = probe.aligned_links(Ug, mc)
predicted = np.stack([mc.qmul(mc.qmul(g0, yp[mu]), mc.qdag(mc.sh(g0, mu, 1)))
                      for mu in range(3)])
close("forward aligned link gauge covariance", ypg, predicted)
pure = np.concatenate((np.zeros_like(cp[..., :1]), cp), axis=-1)
predicted_c = np.stack([mc.qmul(mc.qmul(g0, pure[mu]), mc.qdag(g0))[..., 1:]
                        for mu in range(3)])
close("left tangent coordinates transform in central adjoint frame",
      probe.tangent_coordinates(ypg, Xg, mc), predicted_c)
close("Wilson action gauge invariance", action(Ug, 3.5), action(U, 3.5))

# A free future-slice gauge transformation fixes X and the aligned observation.
future = np.zeros_like(g); future[..., 0] = 1
future[:, :, :, 1, :] = g[:, :, :, 1, :]
Uf = probe.gauge_action(U, future, mc)
yf, _, rawf = probe.aligned_links(Uf, mc)
close("future-slice gauge fixes frozen X", Uf[:3, :, :, :, 0, :], X, 0)
close("future-slice gauge leaves aligned Y invariant", yf, yp)
boolean("untransported Y changes under that same free gauge",
        np.max(np.abs(rawf - yr)) > 0.1)

indices = (-np.arange(4)) % 4
reverse = np.take(U, indices, axis=4)
reverse[3] = mc.qdag(mc.sh(reverse[3], 3, 1))
rp, rm, _ = probe.aligned_links(reverse, mc)
close("time reflection preserves frozen spatial slice", reverse[:3, :, :, :, 0, :], X, 0)
close("time reflection swaps forward and backward aligned links", rp, ym)
close("time reflection swaps backward and forward aligned links", rm, yp)
close("time reflection preserves action", action(reverse, 3.5), action(U, 3.5))

# Full spatial center twist at all times; separate from one-link boundary stress.
twisted = U.copy(); twisted[0, 2, :, :, :, :] *= -1
Xt = twisted[:3, :, :, :, 0, :]
yt, _, _ = probe.aligned_links(twisted, mc)
close("center plane twist preserves Wilson action", action(twisted, 3.5), action(U, 3.5))
close("center twist preserves aligned left-frame coordinates",
      probe.tangent_coordinates(yt, Xt, mc), cp)

# Check source staple orientation against the full periodic action, at two active links.
for mu, site in [(0, (0, 1, 2, 1)), (3, (2, 0, 1, 3))]:
    A = mc.staple(U, mu)[site]
    replacement = probe.haar((), rng)
    changed = U.copy()
    old = U[(mu, *site)].copy()
    changed[(mu, *site)] = replacement
    predicted_delta = 3.5 * mc.qmul(replacement - old, A)[0]
    close(f"local action/staple density orientation mu={mu}",
          action(changed, 3.5) - action(U, 3.5), predicted_delta)

masks, _ = probe.geometry(3, 4)
relaxed = U.copy()
probe.overrelax(relaxed, 3, masks[3][0], mc)
close("one masked overrelaxation preserves action", action(relaxed, 3.5), action(U, 3.5))
probe.overrelax(relaxed, 3, masks[3][0], mc)
close("same masked overrelaxation is an involution", relaxed, U)

# beta=0 refresh forgets every unfrozen initial link in exactly one full sweep.
Ua = probe.initialize(3, 4, X, "hot", 111)
Ub = probe.initialize(3, 4, X, "cold", 222)
probe.sweep(Ua, 0, np.random.default_rng(333), masks, 1, mc)
probe.sweep(Ub, 0, np.random.default_rng(333), masks, 1, mc)
boolean("beta0 full sweep is an exact state-independent refresh", np.array_equal(Ua, Ub))
boolean("beta0 refresh preserves frozen slice bitwise", np.array_equal(Ua[:3, :, :, :, 0, :], X))
close("beta0 refreshed links remain unit quaternions", np.sum(Ua*Ua, axis=-1), 1)

# An exact zero staple at one active spatial link, with all six paths +/- identity.
Uz = probe.initialize(3, 4, probe.frozen_field(3, "identity"), "cold", 1)
site = (0, 0, 0, 1); mu = 0
for nu in (1, 2, 3):
    neighbor = list(site)
    neighbor[nu] = (neighbor[nu] - 1) % Uz.shape[nu + 1]
    Uz[(mu, *neighbor)] *= -1
close("constructed staple is exactly zero", mc.staple(Uz, mu)[site], 0, 0)
single = np.zeros(Uz.shape[1:5], dtype=bool); single[site] = True
old = Uz.copy()
probe.overrelax(Uz, mu, single, mc)
boolean("zero-staple overrelaxation uses identity", np.array_equal(Uz, old))
probe.heatbath(Uz, mu, single, 3.5, np.random.default_rng(555), mc)
close("zero-staple heatbath is finite and unit", np.sum(Uz[(mu, *site)]**2), 1)
test_a0 = probe.a0_safe(np.array([0., 1e-16, 0.1, 1.999, 2., 8.]), rng, mc)
boolean("small-a and positive-a sampler returns finite valid coordinates",
        np.all(np.isfinite(test_a0)) and np.max(np.abs(test_a0)) <= 1)

# Exactly integrate the first four S3 Haar moments with a finite fourth-moment design.
nodes = []
for axis in range(4):
    for sign in (-1, 1):
        v = [sp.Integer(0)] * 4; v[axis] = sp.Integer(sign)
        nodes.append((v, sp.Rational(1, 24)))
from itertools import product
for signs in product((-1, 1), repeat=4):
    nodes.append(([sp.Rational(sign, 2) for sign in signs], sp.Rational(1, 24)))
# The 24-cell vertices have equal weights; eight axial and sixteen half-diagonal points.
for a in range(4):
    boolean(f"exact Haar design mean {a}", sum(w*v[a] for v,w in nodes) == 0)
    boolean(f"exact Haar design variance {a}", sum(w*v[a]**2 for v,w in nodes) == sp.Rational(1,4))
    boolean(f"exact Haar design fourth moment {a}", sum(w*v[a]**4 for v,w in nodes) == sp.Rational(1,8))
    for b in range(a):
        boolean(f"exact Haar design cross covariance {a}{b}", sum(w*v[a]*v[b] for v,w in nodes) == 0)
        boolean(f"exact Haar design mixed fourth moment {a}{b}", sum(w*v[a]**2*v[b]**2 for v,w in nodes) == sp.Rational(1,24))

X0 = probe.frozen_field(3, "identity")
xi, d, norm2, h = probe.probes(X0, mc)
close("identity local gauge direction has squared norm six", norm2, 6, 0)
divergence = sum(h[mu] - mc.sh(h[mu], mu, -1) for mu in range(3))
close("identity loop direction has zero lattice divergence", divergence, 0, 0)
close("identity loop direction has unit norm", np.sum(h*h), 1, 0)
close("prespecified gauge and horizontal loop directions are orthogonal",
      np.sum(probe.tangent_coordinates(d, X0, mc) * h), 0, 0)

# Bounded update benchmark only: eight sweeps in each of four small settings.
timings = []
for period in (4, 8):
    for beta in (1.0, 3.5):
        Ubench = probe.initialize(3, period, X, "hot", 700 + period)
        bench_masks, active = probe.geometry(3, period)
        bench_rng = np.random.default_rng(800 + period + int(beta * 10))
        times = []
        for _ in range(8):
            start = time.perf_counter()
            probe.sweep(Ubench, beta, bench_rng, bench_masks, 1, mc)
            times.append(time.perf_counter() - start)
        boolean(f"benchmark M={period} beta={beta} freezes X", np.array_equal(Ubench[:3, :, :, :, 0, :], X))
        close(f"benchmark M={period} beta={beta} unitarity", np.sum(Ubench*Ubench, axis=-1), 1)
        start = time.perf_counter()
        for _ in range(8):
            probe.measure(Ubench, X, probe.probes(X, mc), mc)
        measure_time = (time.perf_counter() - start) / 8
        timings.append({"N": 3, "M": period, "beta": beta, "overrelaxations": 1,
                        "update_sweeps": 8, "active_links": int(active.sum()),
                        "seconds_per_sweep": times, "median_seconds_per_sweep": float(np.median(times)),
                        "mean_seconds_per_sweep": float(np.mean(times)),
                        "seconds_per_measurement_including_probe_construction": measure_time,
                        "production_samples_retained": 0})

result = {"schema": "private-frozen-slice-controls-v1", "source_commit": probe.SOURCE_PIN,
          "mc_sha256": probe.MC_SHA256,
          "sampler_sha256": sha256((HERE / "frozen_slice_probe.py").read_bytes()).hexdigest(),
          "control_program_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
          "numpy_version": np.__version__, "sympy_version": sp.__version__,
          "checks": records, "checks_count": len(records),
          "all_passed": all(record["passed"] for record in records), "timings": timings,
          "limits": ["No production chain or physical covariance estimate was run.",
                     "The finite S3 design checks listed moments, not equality with Haar for arbitrary functions.",
                     "Stationarity follows from the declared conditional kernels; these controls do not establish a mixing time.",
                     "Eight update sweeps per timing setting are performance measurements only."]}
probe.write_new_json(args.output, result)
print(json.dumps({"output": str(args.output), "checks": len(records), "all_passed": result["all_passed"],
                  "timings": [{key: row[key] for key in ["M", "beta", "median_seconds_per_sweep", "seconds_per_measurement_including_probe_construction"]} for row in timings],
                  "sha256": sha256(args.output.read_bytes()).hexdigest()}, indent=2))
