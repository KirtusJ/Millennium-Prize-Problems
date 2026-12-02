"""Recompute the standardized source shifts and leave-one-reading ranges."""
import json
import math
from pathlib import Path
from statistics import mean
import sys


def summarize(rows, channel):
    def avg(name):
        return mean(row[name][channel] if isinstance(row[name],list) else row[name] for row in rows)
    c=avg("G"); f=avg("F"); fnew=avg("GF")/c
    sd=math.sqrt(avg("F2")-f*f)
    result=dict(source_mean=c,baseline_mean=f,baseline_sd=sd,inserted_mean=fnew,standardized=(fnew-f)/sd)
    if "Gparallel" in rows[0]:
        b=avg("Gparallel")/c
        second=avg("Gparallel2")/c
        vpar=second-b*b;vperp=(fnew-second)/2
        coherent=b*b/sd; variance=(vpar+2*vperp-f)/sd
        assert abs(coherent+variance-result["standardized"])<2e-14
        result.update(aligned_mean=b,parallel_variance=vpar,transverse_variance_per_component=vperp,
                      squared_mean_term=coherent,variance_term=variance)
    return result


def table(streams):
    result=[]
    for stream in streams:
        groups=sorted({r.get("lag",stream["ell"]//2) for r in stream["readings"]})
        for lag in groups:
            rows=[r for r in stream["readings"] if r.get("lag",lag)==lag]
            estimates=[]
            for ch in range(len(rows[0]["G"])):
                stat=summarize(rows,ch)
                delete=[summarize(rows[:i]+rows[i+1:],ch)["standardized"] for i in range(len(rows))]
                stat["leave_one_reading_range"]=[min(delete),max(delete)]
                estimates.append(stat)
            result.append(dict(spatial=stream["spatial"],temporal=stream["temporal"],ell=stream["ell"],
                               start=stream["start"],lag=lag,estimates=estimates))
    return result


if __name__=="__main__":
    doc=json.loads(Path(sys.argv[1]).read_bytes())
    print(json.dumps(table(doc["streams"]),indent=2))
