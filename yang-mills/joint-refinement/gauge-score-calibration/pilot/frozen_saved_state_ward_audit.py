#!/usr/bin/env python3
"""Post-outcome code/state diagnostic only; no updates or random draws are called."""
from datetime import datetime, timezone
from hashlib import sha256
import importlib.util
import json
from pathlib import Path
import sys

import numpy as np

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
ROOT = HERE / "frozen-score-pilot-20261128"
PLAN_PATH = HERE / "frozen-ward-audit-plan.json"
plan = json.loads(PLAN_PATH.read_text())
spec = importlib.util.spec_from_file_location("frozen_diagnostic_only", HERE / "frozen_slice_probe.py")
probe = importlib.util.module_from_spec(spec)
spec.loader.exec_module(probe)
mc = probe.load_mc(HERE.parent / "g4-latest")
global_manifest = json.loads((ROOT / "global-manifest.json").read_text())
assert sha256((ROOT / "global-manifest.json").read_bytes()).hexdigest() == plan["global_manifest_sha256"]


def digest(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def action(U, beta):
    return beta * 6 * np.prod(U.shape[1:5]) * mc.plaquette(U)


def diagnostics(series):
    series = np.asarray(series)
    centered = series-series.mean()
    denominator = float(centered@centered)
    acf = {str(lag): float(centered[:-lag]@centered[lag:]/denominator)
           if denominator else 0.0
           for lag in plan["existing_series_diagnostics"]["autocorrelation_lags"]}
    batches = {}
    for size in (16,32,64,128):
        means = series.reshape(-1,size).mean(axis=1)
        batches[str(size)] = {"batch_count": len(means), "means": means.tolist(),
                              "descriptive_SE": float(np.std(means,ddof=1)/np.sqrt(len(means)))}
    return {"mean": float(series.mean()), "sample_sd": float(np.std(series,ddof=1)),
            "quarter_means": series.reshape(4,128).mean(axis=1).tolist(),
            "autocorrelations": acf, "batch_descriptions": batches}


rows = []
for entry in global_manifest["wilson"]:
    if entry["condition"] not in plan["conditions"]:
        continue
    beta = entry["parameters"]["beta"]
    result_path = Path(entry["result_path"])
    result = json.loads(result_path.read_text())
    assert digest(entry["samples_path"]) == result["samples_sha256"]
    with np.load(entry["samples_path"], allow_pickle=False) as archive:
        values = archive["diagnostics"].copy()
        X = archive["frozen_X"].copy()
    manifest = json.loads(Path(entry["manifest_path"]).read_text())
    assert probe.digest_array(X) == manifest["frozen_sha256_little_endian_float64"]
    masks, active = probe.geometry(entry["parameters"]["N"],entry["parameters"]["M"])
    tau_site = (0,0,0,0)
    assert active[(3,*tau_site)]
    assert sum(int(mask[tau_site]) for mask in masks[3]) == 1
    template = probe.probes(X,mc)
    states = []
    blocks = Path(result["incremental_blocks_path"])
    for state_path in [blocks/"warmup.npz", *sorted(blocks.glob("block_*.npz"))]:
        with np.load(state_path,allow_pickle=False) as checkpoint:
            U = checkpoint["final_U"].copy()
            stored = checkpoint["diagnostics"][-1].copy() if "diagnostics" in checkpoint else None
        assert np.array_equal(U[:3,:,:,:,0,:],X)
        measured = np.asarray(probe.measure(U,X,template,mc)[3])
        yp,_,_ = probe.aligned_links(U,mc)
        star_scalar, star_q = 0.0,0.0
        n = X.shape[1]
        for mu in range(3):
            outgoing = (mu,0,0,0)
            site = [0,0,0];site[mu]=n-1;incoming=(mu,*site)
            out_frame=mc.qmul(yp[outgoing],mc.qdag(X[outgoing]))
            in_frame=mc.qmul(mc.qdag(X[incoming]),yp[incoming])
            star_scalar += out_frame[0]+in_frame[0]
            star_q += out_frame[1]-in_frame[1]
        direct_q, direct_r = star_q/np.sqrt(6),star_scalar/6
        tau = U[(3,*tau_site)].copy()
        A = mc.staple(U,3)[tau_site]
        Z = mc.qmul(tau,A)
        staple_q, staple_r = Z[1]/np.sqrt(6),Z[0]/6
        errors={"d_norm_squared_minus_six":abs(template[2]-6),
                "direct_star_q":abs(measured[0]-direct_q),
                "direct_star_r":abs(measured[2]-direct_r),
                "temporal_staple_q":abs(measured[0]-staple_q),
                "temporal_staple_r":abs(measured[2]-staple_r),
                "stored_endpoint_diagnostics":float(np.max(abs(measured-stored))) if stored is not None else 0.0,
                "unit_norm":float(np.max(abs(np.sum(U*U,axis=-1)-1)))}
        angular_errors=[]
        original_action=action(U,beta)
        for angle in (0.37,-0.29):
            transformed=U.copy()
            g=np.array([np.cos(angle),np.sin(angle),0.,0.])
            transformed[(3,*tau_site)]=mc.qmul(g,tau)
            predicted=beta*(6*measured[2]*(np.cos(angle)-1)-np.sqrt(6)*measured[0]*np.sin(angle))
            angular_errors.append(abs((action(transformed,beta)-original_action)-predicted))
        errors["finite_angle_full_action_identity"]=max(angular_errors)
        assert max(errors.values()) < 2e-9, (entry["id"],state_path,errors)
        states.append({"checkpoint":str(state_path),"checkpoint_sha256":digest(state_path),
                       "q":float(measured[0]),"r":float(measured[2]),
                       "mean_aligned_scalar":float(measured[3]),"plaquette":float(measured[6]),
                       "tau":tau.tolist(),"conditional_tilt_beta_staple_norm":float(beta*np.linalg.norm(A)),
                       "errors":{key:float(value) for key,value in errors.items()}})
    series={"q":values[:,0],"r":values[:,2],"ward_residual":beta*values[:,1]-values[:,2],
            "mean_aligned_scalar":values[:,3],"plaquette":values[:,6]}
    desc={key:diagnostics(value) for key,value in series.items()}
    primary=desc["ward_residual"]
    primary["original_batch32_descriptive_units"]=primary["mean"]/primary["batch_descriptions"]["32"]["descriptive_SE"]
    rows.append({"id":entry["id"],"condition":entry["condition"],"role":entry["role"],
                 "start":entry["parameters"]["start"],"init_seed":entry["parameters"]["init_seed"],
                 "update_seed":entry["parameters"]["update_seed"],"warmup_sweeps":entry["parameters"]["warmup"],
                 "draws":entry["parameters"]["draws"],"thin":entry["parameters"]["thin"],
                 "samples_sha256":digest(entry["samples_path"]),"manifest_sha256":digest(entry["manifest_path"]),
                 "frozen_X_hash_verified":True,"temporal_link_in_one_active_mask":True,
                 "saved_states_checked":len(states),
                 "distinct_saved_tau_states":len({tuple(state["tau"]) for state in states}),
                 "pointwise_maximum_errors":{key:max(state["errors"][key] for state in states) for key in states[0]["errors"]},
                 "states":states,"existing_series_descriptions":desc})

report={"schema":"post-hoc-saved-state-ward-audit-v1","completed_at_utc":datetime.now(timezone.utc).isoformat(),
        "audit_plan_sha256":digest(PLAN_PATH),"audit_program_sha256":digest(__file__),
        "selected_chains":len(rows),"saved_states_checked":sum(row["saved_states_checked"] for row in rows),
        "all_pointwise_controls_passed":True,"rows":rows,
        "independent_identity":"For the chosen single unit color generator, ||G_xi X||^2=6. If tau is the single temporal link at the origin on t=0 and A its original Wilson staple, Z=tau*A gives q=Z_1/sqrt(6), r=Z_0/6. Thus the conditional tau density exp(beta Re(tau A)) implies beta E[q^2]=E[r].",
        "disposition":"No concrete q/r, frame, sign, staple, active-mask, frozen-state or checkpoint mismatch was found in the selected saved states. The adverse original Ward statistics remain adverse and are not reclassified as validated.",
        "limitations":["Post-outcome, root-selected diagnostic audit; not a new blinded confirmatory test.",
                       "No random draw, heatbath, overrelaxation, rethermalization, rerun or chain extension was executed.",
                       "Finite-angle transformations were deterministic evaluations of copies of existing states; no saved state was modified.",
                       "Additional block sizes and autocorrelations are descriptive diagnostics and do not replace the original batch32 result.",
                       "Passing algebra and state consistency does not establish stationarity or demonstrate that finite-chain dependence explains the adverse Ward residual."]}
output=Path(plan["output"])
probe.write_new_json(output,report)
print(json.dumps({"output":str(output),"sha256":digest(output),"chains":len(rows),
                  "states":report["saved_states_checked"],"all_pointwise_passed":True,
                  "ward_summaries":[{"id":row["id"],"mean":row["existing_series_descriptions"]["ward_residual"]["mean"],
                                     "batch32_SE":row["existing_series_descriptions"]["ward_residual"]["batch_descriptions"]["32"]["descriptive_SE"],
                                     "quarters":row["existing_series_descriptions"]["ward_residual"]["quarter_means"]}
                                    for row in rows]},indent=2))
