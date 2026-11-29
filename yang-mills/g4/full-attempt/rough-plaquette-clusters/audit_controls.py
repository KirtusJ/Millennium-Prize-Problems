"""Exact global-mode and diagonal controls, finite-mesh constants, and PR 52 raw-readout audit."""
from fractions import Fraction as F
from math import asinh, exp, pi, sin
from pathlib import Path
import json
import subprocess

ROOT = next(p for p in Path(__file__).resolve().parents if (p/".git").exists())
PILOT = ("yang-mills/joint-refinement/tree-coarse-decorrelation/wilson-loop-rg/"
         "centered-square/separated-increment/blocked-graph/measurements.json")


def global_modes():
    x = F(1, 2)
    fixed = (1+x)**4/(1+x*x)**2
    projected = (1+x*x)**2/(1+x**4)
    assert fixed == F(81, 25) and projected == F(25, 17) and projected < 2 < fixed
    return dict(fixed_holonomy=str(fixed), neutral_trace=str(projected))


def pilot():
    data = json.loads(subprocess.check_output(["git", "show", "76ccd41e237540a0628f26c1cd10ac06e7aedce8:"+PILOT], cwd=ROOT))
    means = {}
    fine_neg = 0
    ns = 0
    for chain in data["chains"]:
        reads = chain["readings"]
        assert len(reads) == 12
        scale = chain["side"]
        period, remainder = divmod(chain["spatial_period"], scale)
        assert remainder == 0
        assert scale in (1, 2)
        numerator = sum(row["mixed_hit"] for row in reads)
        denominator = sum(row["thin_hit"] for row in reads)
        means[period,chain["start"],scale] = numerator/denominator
        ns += len(reads)
        if scale == 2:
            fine_neg += sum(row["mixed_hit"]<0 for row in reads)
    assert ns == 96 and fine_neg == 5 and min(means.values())>0
    fine_coarse = {f"{P}R-{s}":means[P,s,2]/means[P,s,1] for P in (5,6) for s in ("cold","hot")}
    assert .352 < min(fine_coarse.values()) < .354 and .556 < max(fine_coarse.values()) < .558
    return dict(individual_readings=ns, negative_fine_mixed=fine_neg, fine_to_coarse=fine_coarse)


if __name__ == "__main__":
    constants = {r:1/(2*r*asinh(sin(pi/(2*r)))) for r in (2,3,4,6,8)}
    assert min(constants.values()) > 1/pi
    # U'' = 2+10 cos(10x), W'' = U''²+U'U'''-U''''/2 at x=pi/10.
    assert (2-10)**2-1000//2 == -436 and 2*exp(-.4)>1
    # With diagonal h(x,x)=2 and off-diagonal 1 the inverse-purity observable is 4 a.s.
    assert F(2*2, 1**2)==4
    print(json.dumps(dict(holonomy=global_modes(), free_coefficients=constants,
                          nonconvex_gap_floor=2*exp(-.4), pilot=pilot()), indent=2))
