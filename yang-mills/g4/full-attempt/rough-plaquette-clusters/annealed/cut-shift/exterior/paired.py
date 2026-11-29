"""Recompute Wilson exterior covariances under the empirical law of each stream."""
from cut_average import np
from pathlib import Path
import json
import sys


def analyze(origins):
    g,F,mean2,noise=np.array([[x[k] for x in origins] for k in ("g","F","mean2","noise")])
    c=g.mean()
    sd=F.std()
    h=mean2+noise
    original=np.mean((g-c)*(F-F.mean()))/(c*sd)
    def cov(v):return float(np.mean((g-c)*(v-v.mean()))/(c*sd))
    value=cov(h)
    # Ordered pairs, including zero diagonal, with the SAME n² denominator.
    pair=(g[:,None]-g)*(h[:,None]-h)/(2*c*sd)
    central=np.ones(len(g),dtype=bool)
    ranked=np.argsort(g,kind="stable")
    trim=len(g)//10
    if trim:
        central[ranked[:trim]]=False
        central[ranked[-trim:]]=False
    both=central[:,None]&central
    either=central[:,None]^central
    outside=~(both|either)
    cuts=[float(np.mean(pair*mask)) for mask in (both,either,outside)]
    assert abs(sum(cuts)-value)<1e-12 and abs(cov(mean2)+cov(noise)-value)<1e-12
    answer=dict(face_mean=c,original_sd=sd,source_only=original,exterior=value,
                conditional_mean_squared=cov(mean2),conditional_noise=cov(noise),
                retained=int(central.sum()),central_pair=cuts[0],mixed_pair=cuts[1],outer_pair=cuts[2],
                central_face_range=[float(g[central].min()),float(g[central].max())],
                positive_pair=float(np.maximum(pair,0).mean()),negative_pair=float(np.minimum(pair,0).mean()),
                paired_sampling_residual=value-original)
    if "rest" in origins[0]:
        for key in ("rest","long","cross","short_cross"):
            answer[key]=cov(np.array([x[key] for x in origins]))
        assert abs(answer["rest"]+answer["long"]+answer["cross"]-value)<1e-12
        answer["winding_difference"]=answer["cross"]-answer["short_cross"]
    return answer


def summary(stream):
    batches=[r["origins"] for r in stream["readings"]]
    s=analyze(sum(batches,[]))
    leave=[analyze(sum(batches[:i]+batches[i+1:],[]))["exterior"] for i in range(len(batches))]
    s["leave_one_reading_range"]=[min(leave),max(leave)]
    return s


if __name__=="__main__":
    data=json.loads(Path(sys.argv[1]).read_bytes())
    print(json.dumps([summary(s) for s in data["streams"]],indent=2))
