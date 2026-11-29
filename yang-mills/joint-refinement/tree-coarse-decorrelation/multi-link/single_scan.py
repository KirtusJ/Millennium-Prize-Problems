"""Screen every single active link at the exterior with curvature on the interior plane."""
import argparse
from fractions import Fraction as F
import json
from pathlib import Path
from islands import ROOT, Shape, compact, combine, fibre, values
from outer_scan import interior


def screen(shape):
    D0, B0 = values(shape, interior, ROOT, F(1), F(0))
    assert B0 == 0
    zero = ((F(0), F(0)),) * 3
    rows = []
    for location in shape.keys:
        key = tuple(map(int,location))
        moments, detail = fibre(shape, interior, key, D0)
        _, _, signed = combine(D0, moments, zero)
        rows.append(dict(link=detail["link"], signed=compact(signed),
                         sign=1 if signed[0]>0 else -1 if signed[1]<0 else 0))
    ranked = sorted(rows,key=lambda row:row["signed"][1])
    print("positive / ambiguous / negative", *(sum(r["sign"]==s for r in rows) for s in (1,0,-1)))
    print("best single link",ranked[-1])
    return dict(background="interior", central_drift=str(D0), rows=rows)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("library",type=Path)
    parser.add_argument("output",type=Path)
    args = parser.parse_args()
    if args.output.exists():
        parser.error("Choose a fresh output")
    result = screen(Shape(2,args.library))
    with args.output.open("x",encoding="utf8") as handle:
        json.dump(result,handle,indent=2)
        handle.write("\n")
