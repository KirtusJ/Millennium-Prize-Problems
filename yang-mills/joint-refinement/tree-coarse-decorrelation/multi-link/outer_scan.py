"""Certify every pair of exclusive horizontal links on the two outer shape planes."""
from pathlib import Path
import argparse
import json
from fractions import Fraction as F
from islands import Shape, ROOT, values, flat, striped, fibre, combine, compact


def interior(key):
    mu,x,y,z=key
    return -1 if mu==0 and z==1 and (x*y+y//2)%2 else 1


def scan(shape,bg):
    D0,B0=values(shape,bg,ROOT,F(1),F(0))
    assert B0==0
    layers=[]
    tables=[]
    for z in (0,4):
        keys=[tuple(map(int,key)) for key in shape.keys if key[0] in (0,1) and key[3]==z]
        rows={key:fibre(shape,bg,key,D0) for key in keys}
        layers.append(rows)
        tables.extend(detail for _,detail in rows.values())
    gains=[(combine(D0,l[0],r[0])[2],a,b)
           for a,l in layers[0].items() for b,r in layers[1].items()]
    assert all(v[0]*v[1]>0 for v,a,b in gains)
    small=min(gains,key=lambda row:row[0][0])
    big=max(gains,key=lambda row:row[0][1])
    avg=tuple(sum(v[j] for v,_,_ in gains)/len(gains) for j in (0,1))
    pos=sum(v[0]>0 for v,_,_ in gains)
    result=dict(D0=str(D0),counts=list(map(len,layers)),positive=pos,negative=len(gains)-pos,
                minimum=[compact(small[0]),small[1],small[2]],maximum=[compact(big[0]),big[1],big[2]],
                uniform_pair_average=compact(avg),one_link_polynomials=tables)
    print(bg.__name__,D0,len(gains),pos,compact(small[0]),compact(big[0]),compact(avg),flush=True)
    return result


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("dll",type=Path)
    p.add_argument("output",type=Path)
    a=p.parse_args()
    if a.output.exists():
        p.error("Choose a fresh output path")
    s=Shape(2,a.dll)
    results={bg.__name__:scan(s,bg) for bg in (flat,striped,interior)}
    with a.output.open("x",encoding="utf8") as f:
        json.dump(results,f,indent=2)
        f.write("\n")
