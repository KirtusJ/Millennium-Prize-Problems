#!/usr/bin/env python3
"""Recompute two selected StarCert rational certificates; no Lean replay."""
from fractions import Fraction as F
from pathlib import Path
import json


def star_bound(b,T,q):
    c=b/4
    gamma=c*(1+c)/(1-4*c-6*c*c)
    R=(T-3)//2
    m=2*R-1
    boundary=24*m**3+132*m**2+240*m+684
    assert q>=1 and 6*gamma*q<1
    return 192*T**4*b*(1+q)*gamma*boundary/(1-6*gamma*q)/q**R


if __name__ == "__main__":
    rows=[]
    for b,T,q in [(F(1,3),1012,F(575769,500000)),
                  (F(7,20),2860,F(1057293,1000000))]:
        value=star_bound(b,T,q)
        assert value<=F(1,28684)
        rows.append({"b":str(b),"T":T,"q":str(q),
                     "star_bound_decimal":float(value),
                     "target":str(F(1,28684)),
                     "exact_rational_inequality":True})
    report={
        "source":"anaxia-research/4Y-M@5e50d670bbd52b17a8496489ed9d4cf594a6293e/YangMills/StarCert.lean",
        "rows":rows,
        "scope":"Checks explicit rational bound arithmetic; analytic Wilson-to-star inputs and refinement assumption are not proved here.",
        "lean_rebuilt":False,
    }
    p=Path(__file__).with_name("pressure_arithmetic.json")
    p.write_text(json.dumps(report,indent=2)+"\n")
    print(json.dumps(report,indent=2))
