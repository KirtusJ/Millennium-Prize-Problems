"""Reconstruct the local signed shift and its colour projection from paired readings."""
from pathlib import Path
from statistics import mean, pstdev
import json


def diagnostics(groups, trial, i):
    rows=[r for g in groups for r in g]
    sd=pstdev(r["raw"] for r in rows)
    c=mean(r["g"] for r in rows)
    def ev(f):
        return mean(f(r,r["local"][i]) for r in rows)
    terms=[ev(lambda r,l: (r["g"]/c-1)*l["terms"][j])/sd for j in range(4)]
    delta=sum(terms)
    norm=sum(w*w for w in trial)
    score=ev(lambda r,l:l["weighted_score"])/c
    centred=ev(lambda r,l:l["weighted_residual"]/c-sum(l["terms"]))/sd
    linear=(2*score-norm)/sd
    assert abs(linear+centred-delta)<2e-13
    best=score**2/(norm*sd)
    # Compute independently after rescaling the trial to its fitted amplitude.
    scale=score/norm
    new_residual=ev(lambda r,l:l["weighted_residual"]/c -sum(l["terms"])
                    -2*(scale-1)*l["weighted_score"]/c
                    +(scale**2-1)*r["g"]*norm/c)/sd
    assert abs(best+new_residual-delta)<2e-12
    return dict(shift=delta,components=terms,original_sd=sd,
                trial_norm_over_sd=norm/sd,score_over_norm=scale,fixed_linear=linear,
                fixed_residual=centred,fitted_alignment=best,fitted_residual=new_residual)


def summarize(data):
    out=[]
    for s in data:
        groups=[b["origins"] for b in s["readings"]]
        for i,(r,trial) in enumerate(s["trial"].items()):
            d=diagnostics(groups,trial,i)
            deleted=[diagnostics(groups[:j]+groups[j+1:],trial,i)["shift"] for j in range(len(groups))]
            out.append(dict(n=s["n"],start=s["start"],radius=int(r),**d,
                            delete_one=[min(deleted),max(deleted)]))
    return out


if __name__=="__main__":
    data=json.loads((Path(__file__).resolve().parent/"measurements.json").read_bytes())
    print(json.dumps(summarize(data["streams"]),indent=2))
