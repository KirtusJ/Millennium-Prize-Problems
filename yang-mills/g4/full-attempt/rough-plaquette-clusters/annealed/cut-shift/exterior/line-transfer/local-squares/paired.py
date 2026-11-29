"""Re-evaluate the sum of the squared groups at the original per-stream scale."""
from pathlib import Path
from statistics import mean, pstdev
import json


def shift(groups):
    rows = [r for group in groups for r in group]
    g = mean(r["g"] for r in rows)
    sd = pstdev(r["raw"] for r in rows)
    def covariance(name):
        h = mean(r[name] for r in rows)
        return mean((r["g"]-g)*(r[name]-h) for r in rows)/(g*sd)
    return covariance("low")+covariance("high")


def readings():
    data = json.loads((Path(__file__).resolve().parents[1]/"measurements.json").read_bytes())
    out = []
    for s in data["streams"]:
        groups = [r["origins"] for r in s["readings"]]
        value = shift(groups)
        expected = s["summary"]["full"]-s["summary"]["cross"]
        assert abs(expected-value)<2e-13
        deleted = [shift(groups[:i]+groups[i+1:]) for i in range(len(groups))]
        out.append(dict(n=s["n"], start=s["start"], shift=value,
                        delete_one=[min(deleted),max(deleted)]))
    return out


if __name__ == "__main__":
    print(json.dumps(readings(),indent=2))
