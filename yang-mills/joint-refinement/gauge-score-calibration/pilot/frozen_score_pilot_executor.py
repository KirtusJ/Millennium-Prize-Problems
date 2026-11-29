#!/usr/bin/env python3
"""Prespecified calibration, manifest locking, IID baseline and bounded pilot execution.

No stage overwrites an existing artifact. No run extends or tunes itself after data.
"""
import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
from hashlib import sha256
import importlib.util
import json
import math
import os
from pathlib import Path
import subprocess
import sys
import time

import mpmath as mp
import numpy as np

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
ROOT = HERE / "frozen-score-pilot-20261128"
CHECKOUT = HERE.parent / "g4-latest"
SAMPLER = HERE / "frozen_slice_probe.py"
spec = importlib.util.spec_from_file_location("locked_frozen_sampler", SAMPLER)
probe = importlib.util.module_from_spec(spec)
spec.loader.exec_module(probe)
BASE_SEED = 202611280000000
ROLES = ("training", "holdout_a", "holdout_b")
STARTS = ("cold", "hot", "cold")


def now():
    return datetime.now(timezone.utc).isoformat()


def digest(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def write(path, value):
    probe.write_new_json(path, value)


def tilted_quaternions(tilt, count, rng, mc):
    if tilt == 0:
        return probe.haar((count,), rng)
    q0 = probe.a0_safe(np.full(count, tilt, dtype=float), rng, mc)
    direction = rng.normal(size=(count, 3))
    direction /= np.linalg.norm(direction, axis=-1, keepdims=True)
    return np.column_stack((q0, np.sqrt(np.clip(1-q0*q0, 0, 1))[:, None] * direction))


def reference_moments(tilt):
    mp.mp.dps = 80
    a = mp.mpf(str(tilt))
    Z = lambda value: mp.hyp0f1(2, value*value/4)
    normalization = Z(a)
    moments = [mp.diff(Z, a, k) / normalization for k in range(9)]
    if tilt > 0:
        assert abs(moments[1] - mp.besseli(2, a)/mp.besseli(1, a)) < mp.mpf("1e-60")
    return moments


def observable_specs(tilt, count, family_checks):
    m = reference_moments(tilt)
    r2, r4 = 1-m[2], 1-2*m[2]+m[4]
    r8 = 1-4*m[2]+6*m[4]-4*m[6]+m[8]
    entries = []
    for power in range(1, 5):
        entries.append((f"q0_pow_{power}", m[power], m[2*power], 2 if power % 2 else 1))
    for a in range(1, 4):
        entries.extend([(f"q{a}", mp.mpf(0), r2/3, 2),
                        (f"q{a}_pow_2", r2/3, r4/5, 1),
                        (f"q{a}_pow_4", r4/5, r8/9, 1)])
    for a in range(1, 4):
        for b in range(a+1, 4):
            entries.append((f"q{a}_q{b}", mp.mpf(0), r4/15, 1))
        entries.append((f"q0_q{a}", mp.mpf(0), (m[2]-m[4])/3, 1))
    assert len(entries) == 19
    L = mp.log(2*family_checks/mp.mpf("1e-6"))
    results = []
    for name, mean, second, width in entries:
        variance = max(mp.mpf(0), second-mean*mean)
        tolerance = mp.sqrt(2*variance*L/count) + 2*width*L/(3*count) + mp.mpf("1e-12")
        tolerance = mp.ceil(tolerance*10**12)/10**12
        results.append({"name": name, "expected_mean_decimal": mp.nstr(mean, 50),
                        "expected_variance_decimal": mp.nstr(variance, 50),
                        "range_width": width, "absolute_tolerance": float(tolerance)})
    return results, [mp.nstr(value, 50) for value in m]


def prepare_calibration():
    ROOT.mkdir(exist_ok=True)  # All actual artifacts still use exclusive creation.
    probe.load_mc(CHECKOUT)
    tilts = (0., 1., 1.999, 2., 2.001, 3.5, 8., 24.)
    count, checks = 65536, len(tilts)*19
    settings = []
    for index, tilt in enumerate(tilts):
        obs, moments = observable_specs(tilt, count, checks)
        label = str(tilt).replace(".", "p")
        settings.append({"tilt": tilt, "seed": BASE_SEED+10000+index,
                         "samples": count, "observables": obs, "q0_moments_0_to_8": moments,
                         "samples_path": str(ROOT / "sampler-calibration" / ("tilt_"+label+".npz")),
                         "receipt_path": str(ROOT / "sampler-calibration" / ("tilt_"+label+".json"))})
    manifest = {"schema": "prespecified-iid-sampler-calibration-v1", "locked_at_utc": now(),
                "sampler_path": str(SAMPLER), "sampler_sha256": digest(SAMPLER),
                "executor_path": str(Path(__file__).resolve()), "executor_sha256": digest(__file__),
                "source_commit": probe.SOURCE_PIN, "mc_sha256": probe.MC_SHA256,
                "reference": "Z(a)=0F1(;2;a^2/4)=2 I1(a)/a, continuous value 1 at a=0. E[q0^k]=Z^(k)/Z; conditional vector direction is uniform S2. Evaluated at 80 decimal digits, not an interval certificate.",
                "moment_rule": "19 bounded moments per tilt. Each tolerance is ceil_1e-12(sqrt(2*v*log(2*K/1e-6)/n)+2*range_width*log(2*K/1e-6)/(3*n)+1e-12), K=152. This is a conservative Bernstein calibration rule under the intended IID law, not a production inference guarantee.",
                "family_checks": checks, "unit_norm_tolerance": 1e-12,
                "gate": "All declared moment and unit-norm checks must pass. Retain every failure. No rerun, tolerance revision or adaptive extension.",
                "settings": settings}
    path = ROOT / "sampler-calibration-manifest.json"
    write(path, manifest)
    write(ROOT / "sampler-calibration-lock.json", {"manifest_sha256": digest(path),
                                                   "locked_before_samples_at_utc": now()})
    print(json.dumps({"calibration_manifest": str(path), "sha256": digest(path), "draws_started": False}))


def evaluate_observable(name, q):
    if "_pow_" in name:
        index, power = name.split("_pow_")
        return q[:, int(index[1:])] ** int(power)
    if "_q" in name:
        left, right = name.split("_")
        return q[:, int(left[1:])] * q[:, int(right[1:])]
    return q[:, int(name[1:])]


def calibrate():
    path = ROOT / "sampler-calibration-manifest.json"
    manifest = json.loads(path.read_text())
    lock = json.loads((ROOT / "sampler-calibration-lock.json").read_text())
    assert digest(path) == lock["manifest_sha256"]
    assert digest(SAMPLER) == manifest["sampler_sha256"]
    assert digest(__file__) == manifest["executor_sha256"]
    mc = probe.load_mc(CHECKOUT)
    receipts = []
    for setting in manifest["settings"]:
        started = time.perf_counter()
        q = tilted_quaternions(setting["tilt"], setting["samples"],
                               np.random.default_rng(setting["seed"]), mc)
        samples = Path(setting["samples_path"]); samples.parent.mkdir(parents=True, exist_ok=True)
        with samples.open("xb") as handle:
            np.savez_compressed(handle, quaternions=q)
        checks = []
        for target in setting["observables"]:
            value = float(np.mean(evaluate_observable(target["name"], q)))
            expected = float(target["expected_mean_decimal"])
            error = abs(value-expected)
            checks.append({"name": target["name"], "mean": value, "expected": expected,
                           "absolute_error": error, "tolerance": target["absolute_tolerance"],
                           "passed": error <= target["absolute_tolerance"]})
        norm_error = float(np.max(abs(np.sum(q*q, axis=-1)-1)))
        receipt = {"tilt": setting["tilt"], "seed": setting["seed"],
                   "samples": setting["samples"], "samples_sha256": digest(samples),
                   "manifest_sha256": digest(path), "checks": checks,
                   "unit_norm_error": norm_error,
                   "passed": all(v["passed"] for v in checks) and norm_error <= manifest["unit_norm_tolerance"],
                   "elapsed_seconds": time.perf_counter()-started}
        write(setting["receipt_path"], receipt)
        receipts.append({"path": setting["receipt_path"], "sha256": digest(setting["receipt_path"]),
                         "tilt": setting["tilt"], "passed": receipt["passed"]})
        print(json.dumps({"calibration_tilt": setting["tilt"], "passed": receipt["passed"]}), flush=True)
    summary = {"schema": "iid-sampler-calibration-summary-v1", "completed_at_utc": now(),
               "manifest_sha256": digest(path), "receipts": receipts,
               "all_passed": all(r["passed"] for r in receipts),
               "moment_checks": manifest["family_checks"], "sample_count": sum(s["samples"] for s in manifest["settings"])}
    write(ROOT / "sampler-calibration-summary.json", summary)
    if not summary["all_passed"]:
        raise SystemExit(1)


def setting_label(background, beta, period):
    return f"{background}_beta{'1' if beta == 1 else '3p5'}_M{period}"


def lock_study():
    gate = ROOT / "sampler-calibration-summary.json"
    assert json.loads(gate.read_text())["all_passed"]
    prior = json.loads((HERE / "frozen-slice-controls.json").read_text())
    assert prior["all_passed"] and prior["sampler_sha256"] == digest(SAMPLER)
    probe.load_mc(CHECKOUT)
    wilson, electric, locks = [], [], {}
    setting_index = 0
    for background in ("identity", "nearflat"):
        for beta in (1., 3.5):
            for period in (4, 8):
                label = setting_label(background, beta, period)
                for role_index, role in enumerate(ROLES):
                    parameters = dict(N=3, M=period, beta=beta,
                                      init_seed=BASE_SEED+30000+100*setting_index+10*role_index+1,
                                      update_seed=BASE_SEED+30000+100*setting_index+10*role_index+2,
                                      warmup=256, draws=512, thin=2, batch_size=32, nor=1,
                                      start=STARTS[role_index], frozen=background, nearflat_amplitude=0.1)
                    X = probe.frozen_field(3, background, 0.1)
                    mpath = ROOT / "manifests/wilson" / label / (role+".json")
                    write(mpath, probe.manifest(argparse.Namespace(**parameters), X))
                    locks[str(mpath.relative_to(ROOT))] = digest(mpath)
                    output = ROOT / "wilson" / label / (role+".json")
                    command = [sys.executable, "-B", str(SAMPLER), "run", "--source-checkout", str(CHECKOUT)]
                    for key, value in parameters.items():
                        command += ["--"+key.replace("_", "-"), str(value)]
                    command += ["--manifest", str(mpath), "--output", str(output)]
                    wilson.append({"id": label+"_"+role, "condition": label, "role": role,
                                   "parameters": parameters, "manifest_path": str(mpath),
                                   "manifest_sha256": digest(mpath), "result_path": str(output),
                                   "samples_path": str(output.with_suffix(".npz")), "command": command})
                setting_index += 1
    for beta_index, beta in enumerate((0., 1., 3.5)):
        label = "beta"+str(beta).replace(".0", "").replace(".", "p")
        m = reference_moments(beta)
        target = float((1-m[2])/3)
        for role_index, role in enumerate(ROLES):
            output = ROOT / "electric" / label / (role+".npz")
            entry = {"id": "electric_"+label+"_"+role, "condition": label, "role": role,
                     "beta": beta, "seed": BASE_SEED+20000+10*beta_index+role_index,
                     "draws": 512, "links_per_draw": 81, "tangent_dimension": 243,
                     "density": "Independent SU2 Haar variables tilted by exp(beta*q0), independently over edges and draws.",
                     "expected_tangent_variance": target, "expected_scalar_mean": float(m[1]),
                     "array_schema": {"aligned": [512, 243], "quaternions": [512, 81, 4]},
                     "absent_fields": ["backward", "untransported"],
                     "samples_path": str(output), "receipt_path": str(output.with_suffix(".json"))}
            mpath = ROOT / "manifests/electric" / label / (role+".json")
            write(mpath, entry)
            locks[str(mpath.relative_to(ROOT))] = digest(mpath)
            entry = dict(entry, manifest_path=str(mpath), manifest_sha256=digest(mpath))
            electric.append(entry)
    global_manifest = {"schema": "frozen-score-pilot-global-manifest-v1", "locked_at_utc": now(),
                       "study_root": str(ROOT), "source_commit": probe.SOURCE_PIN,
                       "mc_sha256": probe.MC_SHA256, "sampler_sha256": digest(SAMPLER),
                       "executor_sha256": digest(__file__), "calibration_summary_sha256": digest(gate),
                       "maximum_parallel_subprocesses": 3,
                       "thread_limits": {"OPENBLAS_NUM_THREADS": "1", "OMP_NUM_THREADS": "1", "MKL_NUM_THREADS": "1", "NUMEXPR_NUM_THREADS": "1"},
                       "wilson_array_schema": {"aligned": [512,243], "backward": [512,243],
                                               "untransported": [512,243], "diagnostics": [512,7], "frozen_X": [3,3,3,3,4]},
                       "coordinate_order": "C-order (spatial direction,x,y,z,left-tangent color)",
                       "diagnostic_columns": ["q", "q_squared", "r", "mean_aligned_scalar", "loop_probe", "q_times_loop", "plaquette"],
                       "wilson": wilson, "electric": electric,
                       "decision_rule": "No tuning, replacement, extension, or rerun after outcomes. Preserve all primary arrays, checkpoints, receipts and failures.",
                       "limits": "Descriptive finite-period fixed-X pilot. Independent seed streams and different starts are recorded, not an equilibration certificate. Execution does not make public claims."}
    write(ROOT / "global-manifest.json", global_manifest)
    locks["global-manifest.json"] = digest(ROOT / "global-manifest.json")
    write(ROOT / "manifest-lock.json", {"locked_at_utc": now(), "hashes": locks,
                                        "before_any_electric_or_wilson_samples": True})
    print(json.dumps({"global_manifest": str(ROOT / "global-manifest.json"),
                      "sha256": locks["global-manifest.json"], "wilson_chains": len(wilson),
                      "electric_arrays": len(electric), "lock_sha256": digest(ROOT / "manifest-lock.json")}))


def checked_study():
    lock = json.loads((ROOT / "manifest-lock.json").read_text())
    for path, expected in lock["hashes"].items():
        assert digest(ROOT/path) == expected, path
    manifest = json.loads((ROOT / "global-manifest.json").read_text())
    assert digest(SAMPLER) == manifest["sampler_sha256"]
    assert digest(__file__) == manifest["executor_sha256"]
    return manifest


def run_electric():
    manifest = checked_study()
    mc = probe.load_mc(CHECKOUT)
    receipts = []
    for entry in manifest["electric"]:
        started = time.perf_counter()
        q = tilted_quaternions(entry["beta"], 512*81,
                               np.random.default_rng(entry["seed"]), mc).reshape(512,81,4)
        output = Path(entry["samples_path"]); output.parent.mkdir(parents=True, exist_ok=True)
        with output.open("xb") as handle:
            np.savez_compressed(handle, aligned=q[...,1:].reshape(512,243), quaternions=q)
        receipt = {"id": entry["id"], "manifest_sha256": entry["manifest_sha256"],
                   "seed": entry["seed"], "samples_sha256": digest(output),
                   "unit_norm_max_error": float(np.max(abs(np.sum(q*q,axis=-1)-1))),
                   "array_shapes": {"aligned": [512,243], "quaternions": [512,81,4]},
                   "elapsed_seconds": time.perf_counter()-started, "status": "complete"}
        assert receipt["unit_norm_max_error"] < 1e-12
        write(entry["receipt_path"], receipt)
        receipts.append({"id": entry["id"], "receipt_path": entry["receipt_path"],
                         "receipt_sha256": digest(entry["receipt_path"]), "samples_sha256": digest(output)})
    write(ROOT / "electric-completion.json", {"completed_at_utc": now(), "arrays": receipts, "count": len(receipts)})
    print(json.dumps({"electric_arrays_complete": len(receipts)}))


def run_one(entry, limits):
    output = Path(entry["result_path"]); output.parent.mkdir(parents=True, exist_ok=True)
    prefix = output.with_suffix("")
    outlog, errlog = Path(str(prefix)+".stdout.log"), Path(str(prefix)+".stderr.log")
    launch = Path(str(prefix)+".launch.json")
    finish = Path(str(prefix)+".execution.json")
    started = time.perf_counter()
    with outlog.open("x") as stdout, errlog.open("x") as stderr:
        environment = dict(os.environ, **limits)
        process = subprocess.Popen(entry["command"], stdout=stdout, stderr=stderr, env=environment)
        write(launch, {"id": entry["id"], "started_at_utc": now(), "pid": process.pid,
                       "command": entry["command"], "manifest_sha256": entry["manifest_sha256"],
                       "thread_limits": limits})
        code = process.wait()
    record = {"id": entry["id"], "completed_at_utc": now(), "exit_code": code,
              "elapsed_seconds": time.perf_counter()-started,
              "stdout_sha256": digest(outlog), "stderr_sha256": digest(errlog),
              "launch_sha256": digest(launch), "manifest_sha256": entry["manifest_sha256"],
              "status": "complete" if code == 0 else "failed"}
    if code == 0:
        result = json.loads(output.read_text())
        expected = {"aligned": (512,243), "backward": (512,243), "untransported": (512,243),
                    "diagnostics": (512,7), "frozen_X": (3,3,3,3,4)}
        with np.load(entry["samples_path"], allow_pickle=False) as data:
            assert all(data[key].shape == shape and np.all(np.isfinite(data[key])) for key,shape in expected.items())
        blocks = Path(result["incremental_blocks_path"])
        block_files = sorted(blocks.glob("block_*.npz"))
        assert len(block_files) == 16
        for block in block_files:
            assert digest(block) == json.loads(block.with_suffix(".json").read_text())["npz_sha256"]
        record.update({"result_sha256": digest(output), "samples_sha256": digest(entry["samples_path"]),
                       "block_count": len(block_files), "arrays_finite_and_shapes_verified": True,
                       "frozen_slice_bitwise_unchanged": result["frozen_slice_bitwise_unchanged"],
                       "checkpoint_hashes_verified": True})
    write(finish, record)
    return record


def run_wilson():
    manifest = checked_study()
    records = []
    with ThreadPoolExecutor(max_workers=3) as pool:
        futures = {pool.submit(run_one, entry, manifest["thread_limits"]): entry for entry in manifest["wilson"]}
        for future in as_completed(futures):
            entry = futures[future]
            try:
                record = future.result()
            except BaseException as error:
                record = {"id": entry["id"], "status": "execution-or-integrity-failed",
                          "error_type": type(error).__name__, "error": str(error), "at_utc": now()}
                write(Path(entry["result_path"]).with_suffix(".failure.json"), record)
            records.append(record)
            print(json.dumps({"completed": len(records), "total": 24,
                              "id": record["id"], "status": record["status"]}), flush=True)
    summary = {"schema": "frozen-score-pilot-completion-v1", "completed_at_utc": now(),
               "global_manifest_sha256": digest(ROOT/"global-manifest.json"),
               "manifest_lock_sha256": digest(ROOT/"manifest-lock.json"),
               "chains": sorted(records, key=lambda row:row["id"]), "total": len(records),
               "successful": sum(r["status"] == "complete" for r in records),
               "no_tuning_or_extensions": True, "maximum_parallel_subprocesses": 3}
    write(ROOT / "wilson-completion.json", summary)
    if summary["successful"] != 24:
        raise SystemExit(1)


def inventory():
    checked_study()
    paths = sorted(p for p in ROOT.rglob("*") if p.is_file())
    value = {"schema": "frozen-score-pilot-artifact-index-v1", "indexed_at_utc": now(),
             "files": [{"path": str(p.relative_to(ROOT)), "bytes": p.stat().st_size,
                        "sha256": digest(p)} for p in paths],
             "file_count": len(paths), "total_bytes": sum(p.stat().st_size for p in paths)}
    write(ROOT/"artifact-index.json", value)
    print(json.dumps({"files": len(paths), "bytes": value["total_bytes"],
                      "artifact_index_sha256": digest(ROOT/"artifact-index.json")}))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stage", choices=("prepare-calibration", "calibrate", "lock-study", "run-electric", "run-wilson", "inventory"))
    arguments = parser.parse_args()
    {"prepare-calibration": prepare_calibration, "calibrate": calibrate, "lock-study": lock_study,
     "run-electric": run_electric, "run-wilson": run_wilson, "inventory": inventory}[arguments.stage]()
