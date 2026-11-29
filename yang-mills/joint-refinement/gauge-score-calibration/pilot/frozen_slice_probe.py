#!/usr/bin/env python3
"""Private draft: finite periodic Wilson conditional probe with one spatial slice fixed.

plan writes an exclusive prespecified manifest. run requires matching explicit
parameters and that manifest. This program does not target an unknown vacuum law.
"""
import argparse
from hashlib import sha256
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import time

import numpy as np

sys.dont_write_bytecode = True
SOURCE_PIN = "f69e3d5615ece4087805bf49731f71b1f7ff2346"
MC_RELATIVE = "yang-mills/z4/reviews/r9-mc/mc.py"
MC_SHA256 = "478b295ae43c1961d43851bfb748ece09be15a788d05142eb795ae8ee4fc0755"
FROZEN_CHOICES = ("identity", "nearflat", "local_center_flip", "center_twist")


def load_mc(checkout):
    checkout = Path(checkout).resolve()
    head = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=checkout,
                                   text=True).strip()
    path = checkout / MC_RELATIVE
    if head != SOURCE_PIN or sha256(path.read_bytes()).hexdigest() != MC_SHA256:
        raise ValueError("Source checkout or mc.py content differs from the reviewed pin")
    spec = importlib.util.spec_from_file_location("reviewed_wilson_mc", path)
    mc = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mc)
    return mc


def digest_array(array):
    return sha256(np.ascontiguousarray(array, dtype="<f8").tobytes()).hexdigest()


def write_new_json(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("x", encoding="utf-8") as handle:
        json.dump(value, handle, indent=2, ensure_ascii=False, allow_nan=False)
        handle.write("\n")


def haar(shape, rng):
    value = rng.normal(size=(*shape, 4))
    return value / np.linalg.norm(value, axis=-1, keepdims=True)


def frozen_field(n, kind, amplitude=0.1):
    X = np.zeros((3, n, n, n, 4), dtype=np.float64)
    X[..., 0] = 1
    if kind != "identity":
        ix, iy, iz = np.indices((n, n, n))
        for mu in range(3):
            for a in range(3):
                code = (11 * ix + 7 * iy + 5 * iz + (mu + 1) * (a + 2)
                        + 3 * (a + 1) * ix + 2 * (mu + 1) * iy) % 17 - 8
                X[mu, ..., a + 1] = amplitude * code / 8
        X /= np.linalg.norm(X, axis=-1, keepdims=True)
    if kind == "local_center_flip":
        X[0, 0, 0, 0] *= -1  # Local frustrated boundary; not a center symmetry.
    elif kind == "center_twist":
        X[0, n - 1, :, :] *= -1  # Noncontractible spatial center plane.
    return X


def geometry(n, period):
    if n < 3 or period < 4:
        raise ValueError("Require N>=3 and M>=4")
    dims = (n, n, n, period)
    count = 3 if any(size % 2 for size in dims) else 2
    index = np.indices(dims)
    color = np.zeros(dims, dtype=int)
    for axis, size in enumerate(dims):
        values = np.arange(size) % 2
        if size % 2:
            values[-1] = 2
        color += values[index[axis]]
    color %= count
    if not all(np.all(color != np.roll(color, 1, axis=a)) for a in range(4)):
        raise AssertionError("Invalid periodic coloring")
    active = np.ones((4, *dims), dtype=bool)
    active[:3, :, :, :, 0] = False
    masks = [[(color == c) & active[mu] for c in range(count)] for mu in range(4)]
    return masks, active


def initialize(n, period, X, start, seed):
    rng = np.random.default_rng(seed)
    if start == "hot":
        U = haar((4, n, n, n, period), rng)
    else:
        U = np.zeros((4, n, n, n, period, 4))
        U[..., 0] = 1
    U[:3, :, :, :, 0, :] = X
    return U


def a0_safe(a, rng, mc):
    """Exact target density in real arithmetic; no division by tiny/zero a.

    Haar rejection for a<2 accepts exp(a*(q0-1)); KP source used for a>=2.
    """
    result = np.empty_like(a)
    small = a < 2
    todo = np.flatnonzero(small)
    while todo.size:
        proposal = haar((todo.size,), rng)[:, 0]
        accepted = rng.random(todo.size) <= np.exp(a[todo] * (proposal - 1))
        result[todo[accepted]] = proposal[accepted]
        todo = todo[~accepted]
    if np.any(~small):
        result[~small] = mc.sample_a0(a[~small], rng)
    return result


def heatbath(U, mu, mask, beta, rng, mc):
    count = int(mask.sum())
    if not count:
        return
    if beta == 0:
        U[mu][mask] = haar((count,), rng)
        return
    A = mc.staple(U, mu)[mask]
    k = np.linalg.norm(A, axis=-1)
    new = np.empty_like(A)
    zero = k == 0
    if np.any(zero):
        new[zero] = haar((int(zero.sum()),), rng)
    nz = ~zero
    if np.any(nz):
        V = A[nz] / k[nz, None]
        q0 = a0_safe(beta * k[nz], rng, mc)
        direction = rng.normal(size=(q0.size, 3))
        direction /= np.linalg.norm(direction, axis=-1, keepdims=True)
        Q = np.column_stack((q0, np.sqrt(np.clip(1 - q0*q0, 0, 1))[:, None] * direction))
        new[nz] = mc.qmul(Q, mc.qdag(V))
    new /= np.linalg.norm(new, axis=-1, keepdims=True)
    U[mu][mask] = new


def overrelax(U, mu, mask, mc):
    if not np.any(mask):
        return
    A = mc.staple(U, mu)[mask]
    k = np.linalg.norm(A, axis=-1)
    old = U[mu][mask]
    nz = k > 0
    if np.any(nz):
        Vd = mc.qdag(A[nz]) / k[nz, None]
        old[nz] = mc.qmul(mc.qmul(Vd, mc.qdag(old[nz])), Vd)
        old[nz] /= np.linalg.norm(old[nz], axis=-1, keepdims=True)
    U[mu][mask] = old  # Zero staple uses the identity update.


def sweep(U, beta, rng, masks, nor, mc):
    for mu in range(4):
        for mask in masks[mu]:
            heatbath(U, mu, mask, beta, rng, mc)
    if beta > 0:  # At beta=0 each full heat bath is an exact independent refresh.
        for _ in range(nor):
            for mu in range(4):
                for mask in masks[mu]:
                    overrelax(U, mu, mask, mc)


def aligned_links(U, mc):
    temporal = U[3]
    previous = mc.sh(temporal, 3, -1)
    plus, minus, raw = [], [], []
    for mu in range(3):
        yp = mc.qmul(mc.qmul(temporal, mc.sh(U[mu], 3, 1)),
                     mc.qdag(mc.sh(temporal, mu, 1)))
        ym = mc.qmul(mc.qmul(mc.qdag(previous), mc.sh(U[mu], 3, -1)),
                     mc.sh(previous, mu, 1))
        plus.append(yp[:, :, :, 0, :])
        minus.append(ym[:, :, :, 0, :])
        raw.append(U[mu, :, :, :, 1, :])
    return np.stack(plus), np.stack(minus), np.stack(raw)


def tangent_coordinates(Y, X, mc):
    # Left frame i*sigma_a X; scalar part is normal to the unit quaternion X.
    return mc.qmul(Y, mc.qdag(X))[..., 1:]


def gauge_action(U, g, mc):
    return np.stack([mc.qmul(mc.qmul(g, U[mu]), mc.qdag(mc.sh(g, mu, 1)))
                     for mu in range(4)])


def probes(X, mc):
    n = X.shape[1]
    xi = np.zeros((n, n, n, 4))
    xi[0, 0, 0, 1] = 1
    d = np.stack([mc.qmul(xi, X[mu]) - mc.qmul(X[mu], mc.sh(xi, mu, 1))
                  for mu in range(3)])
    norm2 = float(np.sum(d*d))
    if norm2 <= 0:
        raise ValueError("Chosen local generator has zero action on X")
    h = np.zeros((3, n, n, n, 3))
    h[0, 0, 0, 0, 0] = 0.5
    h[1, 1, 0, 0, 0] = 0.5
    h[0, 0, 1, 0, 0] = -0.5
    h[1, 0, 0, 0, 0] = -0.5
    return xi, d, norm2, h


def measure(U, X, probe, mc):
    yp, ym, raw = aligned_links(U, mc)
    cp, cm, cr = [tangent_coordinates(Y, X, mc) for Y in (yp, ym, raw)]
    xi, d, norm2, h = probe
    Gy = np.stack([mc.qmul(xi, yp[mu]) - mc.qmul(yp[mu], mc.sh(xi, mu, 1))
                   for mu in range(3)])
    q = float(np.sum(d * yp) / np.sqrt(norm2))
    rhs = float(np.sum(d * Gy) / norm2)
    scalar = float(np.mean(mc.qmul(yp, mc.qdag(X))[..., 0]))
    horizontal = float(np.sum(h * cp))
    diagnostic = [q, q*q, rhs, scalar, horizontal, q*horizontal, float(mc.plaquette(U))]
    return cp.reshape(-1), cm.reshape(-1), cr.reshape(-1), diagnostic


PARAMETERS = ("N", "M", "beta", "init_seed", "update_seed", "warmup", "draws",
              "thin", "nor", "start", "frozen", "nearflat_amplitude", "batch_size")


def settings(args):
    value = {key: getattr(args, key) for key in PARAMETERS}
    if args.N < 3 or args.M < 4 or not np.isfinite(args.beta) or args.beta < 0:
        raise ValueError("Require N>=3, M>=4, finite beta>=0")
    if args.warmup < 0 or args.draws < 2 or args.thin < 1 or args.nor < 0:
        raise ValueError("Invalid update budget")
    if args.batch_size < 2 or args.draws % args.batch_size:
        raise ValueError("Require draws divisible by batch_size>=2")
    if not np.isfinite(args.nearflat_amplitude) or args.nearflat_amplitude < 0:
        raise ValueError("Invalid near-flat amplitude")
    return value


def manifest(args, X):
    return {"schema": "frozen-spatial-slice-prespecified-v1", "status": "planned-not-executed",
            "parameters": settings(args), "source_commit": SOURCE_PIN,
            "mc_source_sha256": MC_SHA256, "frozen_shape": list(X.shape),
            "sampler_program_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
            "frozen_sha256_little_endian_float64": digest_array(X),
            "frozen_definition": "identity; otherwise normalized (1, deterministic modular vector). local_center_flip flips one x-link; center_twist flips one full x-cross-section.",
            "target": "Periodic Wilson law conditioned on all spatial links at t=0 equal to X; temporal links remain dynamic.",
            "observation": "Forward/backward temporally transported links and raw t=1 links in the fixed left tangent frame vector(Y X*).",
            "score_normalization": "One-bond log-weight score is beta*c. The R residual drift uses 2*beta*c. Stored c itself is unscaled.",
            "probe": "One prespecified color-1 generator at vertex (0,0,0); unit xy plaquette circulation in color 1.",
            "diagnostic_columns": ["ward_q", "ward_q_squared", "ward_rhs", "mean_aligned_scalar", "loop_probe", "ward_q_times_loop", "plaquette"],
            "exact_references": {"untransported_mean": "0 at every beta",
                                 "untransported_tangent_covariance": "I/4 at every beta for N>=3",
                                 "aligned_beta_zero_covariance": "I/4",
                                 "ward": "beta E[q^2]=E[r], E[q]=0, conditional on the gauge-invariant periodic tail. At identity X, E[r]=mean aligned scalar; the loop direction is horizontal only for identity X."},
            "inference_limits": "Finite-period, fixed-X diagnostic. No vacuum replacement, uniform-in-X bound, independent-branch assumption or effective-sample guarantee."}


def run(args, X, mc):
    specification = manifest(args, X)
    retained = json.loads(args.manifest.read_text())
    if retained != specification:
        raise ValueError("Explicit settings or source/X identity do not match the prespecified manifest")
    result_path, samples_path = args.output, args.output.with_suffix(".npz")
    blocks_path = args.output.parent / (args.output.stem + "_blocks")
    if result_path == samples_path or result_path.exists() or samples_path.exists():
        raise FileExistsError("Choose fresh .json output and companion .npz paths")
    result_path.parent.mkdir(parents=True, exist_ok=True)
    blocks_path.mkdir(exist_ok=False)
    write_new_json(blocks_path / "manifest.json", specification)
    masks, active = geometry(args.N, args.M)
    U = initialize(args.N, args.M, X, args.start, args.init_seed)
    rng = np.random.default_rng(args.update_seed)
    probe = probes(X, mc)
    started = time.perf_counter()
    for _ in range(args.warmup):
        sweep(U, args.beta, rng, masks, args.nor, mc)
    with (blocks_path / "warmup.npz").open("xb") as handle:
        np.savez_compressed(handle, final_U=U, frozen_X=X,
                            rng_state_json=np.asarray(json.dumps(rng.bit_generator.state)))
    cp, cm, cr, diagnostics = [], [], [], []
    for draw in range(args.draws):
        for _ in range(args.thin):
            sweep(U, args.beta, rng, masks, args.nor, mc)
        if not np.array_equal(U[:3, :, :, :, 0, :], X):
            raise AssertionError("Frozen spatial slice changed")
        measured = measure(U, X, probe, mc)
        for destination, value in zip((cp, cm, cr, diagnostics), measured):
            destination.append(value)
        if (draw + 1) % args.batch_size == 0:
            number = (draw + 1) // args.batch_size - 1
            block = blocks_path / f"block_{number:04d}.npz"
            with block.open("xb") as handle:
                np.savez_compressed(handle, aligned=np.asarray(cp[-args.batch_size:]),
                                    backward=np.asarray(cm[-args.batch_size:]),
                                    untransported=np.asarray(cr[-args.batch_size:]),
                                    diagnostics=np.asarray(diagnostics[-args.batch_size:]),
                                    final_U=U,
                                    rng_state_json=np.asarray(json.dumps(rng.bit_generator.state)))
            write_new_json(block.with_suffix(".json"),
                           {"first_draw": draw + 2 - args.batch_size, "last_draw": draw + 1,
                            "npz_sha256": sha256(block.read_bytes()).hexdigest(),
                            "elapsed_seconds": time.perf_counter() - started,
                            "frozen_slice_bitwise_unchanged": True,
                            "unit_norm_max_error": float(np.max(abs(np.sum(U*U, axis=-1) - 1)))})
    cp, cm, cr, diagnostics = [np.asarray(v) for v in (cp, cm, cr, diagnostics)]
    deviation = float(np.max(abs(np.sum(U*U, axis=-1) - 1)))
    if deviation > 1e-10:
        raise AssertionError("Unit-quaternion defect")
    result_path.parent.mkdir(parents=True, exist_ok=True)
    with samples_path.open("xb") as handle:
        np.savez_compressed(handle, aligned=cp, backward=cm, untransported=cr,
                            diagnostics=diagnostics, frozen_X=X)
    covariances = {}
    for name, data in (("aligned", cp), ("backward", cm), ("untransported", cr)):
        cov = np.cov(data, rowvar=False, ddof=1)
        covariances[name] = {"mean": data.mean(axis=0).tolist(),
                             "empirical_covariance": cov.tolist(),
                             "empirical_eigenvalue_range": [float(v) for v in np.linalg.eigvalsh(cov)[[0, -1]]]}
    batch_means = diagnostics.reshape(-1, args.batch_size, diagnostics.shape[-1]).mean(axis=1)
    result = {"schema": "frozen-spatial-slice-probe-result-v1", "status": "executed",
              "manifest": specification, "manifest_sha256": sha256(args.manifest.read_bytes()).hexdigest(),
              "program_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
              "samples_path": str(samples_path), "samples_sha256": sha256(samples_path.read_bytes()).hexdigest(),
              "incremental_blocks_path": str(blocks_path),
              "elapsed_seconds": time.perf_counter() - started, "active_links": int(active.sum()),
              "unit_norm_max_error": deviation, "frozen_slice_bitwise_unchanged": True,
              "covariances": covariances, "diagnostic_batch_means": batch_means.tolist(),
              "diagnostic_means": diagnostics.mean(axis=0).tolist(),
              "ward_paired_batch_deviations": (args.beta * batch_means[:, 1] - batch_means[:, 2]).tolist(),
              "ward_centered_full_sample_deviation": float(args.beta * np.var(diagnostics[:, 0], ddof=1) - diagnostics[:, 2].mean()),
              "limits": "Empirical covariances and batch deviations are descriptive; draws can be autocorrelated. No confidence interval, stationarity certificate, vacuum interpretation or operator-norm bound is claimed."}
    write_new_json(result_path, result)
    return {"result": str(result_path), "samples": str(samples_path),
            "elapsed_seconds": result["elapsed_seconds"]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="mode", required=True)
    for mode in ("plan", "run"):
        p = sub.add_parser(mode)
        p.add_argument("--source-checkout", type=Path, required=True)
        p.add_argument("--N", type=int, required=True)
        p.add_argument("--M", type=int, required=True)
        p.add_argument("--beta", type=float, required=True)
        p.add_argument("--init-seed", type=int, required=True)
        p.add_argument("--update-seed", type=int, required=True)
        p.add_argument("--warmup", type=int, required=True)
        p.add_argument("--draws", type=int, required=True)
        p.add_argument("--thin", type=int, required=True)
        p.add_argument("--batch-size", type=int, required=True)
        p.add_argument("--nor", type=int, required=True)
        p.add_argument("--start", choices=("cold", "hot"), required=True)
        p.add_argument("--frozen", choices=FROZEN_CHOICES, required=True)
        p.add_argument("--nearflat-amplitude", type=float, default=0.1)
        p.add_argument("--output", type=Path, required=True)
        if mode == "run":
            p.add_argument("--manifest", type=Path, required=True)
    args = parser.parse_args()
    settings(args)
    mc = load_mc(args.source_checkout)
    X = frozen_field(args.N, args.frozen, args.nearflat_amplitude)
    if args.mode == "plan":
        write_new_json(args.output, manifest(args, X))
        print(json.dumps({"manifest": str(args.output), "production_chain_started": False}))
    else:
        print(json.dumps(run(args, X, mc)))


if __name__ == "__main__":
    main()
