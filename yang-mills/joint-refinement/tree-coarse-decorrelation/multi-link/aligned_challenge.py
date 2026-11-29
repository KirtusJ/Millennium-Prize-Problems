"""Test the 16 inner pairs against a coherent but admissible fixed temporal boundary."""
import argparse
from fractions import Fraction as F
import itertools
import json
from pathlib import Path

import numpy as np
from interior_pairs import (BETA, LOWER, UPPER, ROOT, Shape, compact, cross_poly,
                            flat, fibre, fibre_gradients, weighted_moments, plus,
                            times, values)
from islands import face
from shape_trial import branches, ring


def boundary():
    incidence = {}
    weights = [1,2,1]
    for anchor in (0,2):
        for x,y,z in itertools.product(range(3), repeat=3):
            w = weights[x]*weights[y]*weights[z]
            for e,sgn in face(0,1,(x,y,z+anchor)):
                incidence[e] = incidence.get(e,0)+w*sgn
    return {e:(1 if v>0 else -1) for e,v in incidence.items()
            if v and e not in LOWER+UPPER}


def run(shape):
    aligned = boundary()
    D0,_ = values(shape,flat,ROOT,F(1),F(0))
    baseline = json.loads((Path(__file__).parent/"interior-results.json").read_bytes())["flat"]
    # cross_poly includes one beta. The common temporal mark contributes 2 beta.
    changes = {}
    for e in LOWER+UPPER:
        rows = fibre_gradients(shape,flat,e)
        coeff = cross_poly(rows,aligned)
        _, details = fibre(shape,flat,e,D0)
        square_mean = weighted_moments(F(details["tilt"]),coeff)[2]
        changes[e] = (coeff,times((F(4,3),F(4,3)),square_mean))
    rng = np.random.default_rng(215160)
    records = []
    for row in baseline:
        a,b = tuple(row["lower"]),tuple(row["upper"])
        extra = plus(changes[a][1],changes[b][1])
        lo,hi = map(lambda x:F(str(x)),row["signed"])
        sign = compact((lo-extra[1],hi-extra[0]))
        U = np.zeros((4,10,10,10,3,4))
        U[...,0] = 1
        error = 0.
        for _ in range(3):
            q = rng.normal(size=(2,4))
            q /= np.linalg.norm(q,axis=1,keepdims=True)
            U[(*a,0)],U[(*b,0)] = q
            for e in aligned:
                U[(*e,1)] = U[(*e,2)] = [1,0,0,0]
            origin = np.zeros((1,4),dtype=int)
            _,dp0,dm0,gamma0 = branches(U,origin,shape,float(BETA))
            for e,v in aligned.items():
                U[(*e,1)] = U[(*e,2)] = [0,v,0,0]
            inc = 2*sum(u[1]*sum(float(v)*u[0]**i for i,v in enumerate(changes[e][0]))
                        for u,e in zip(q,(a,b)))
            _,dp,dm,gamma = branches(U,origin,shape,float(BETA))
            gauge = rng.normal(size=U.shape[1:])
            gauge /= np.linalg.norm(gauge,axis=-1,keepdims=True)
            transformed = np.stack([ring.mul(ring.mul(gauge,U[mu]),
                ring.dag(np.roll(gauge,-1,axis=mu))) for mu in range(4)])
            _,gp,gm,ge = branches(transformed,origin,shape,float(BETA))
            error = max(error,abs(dp[0]-dp0[0]-inc),abs(dm[0]-dm0[0]-inc),
                        abs(gamma[0]-gamma0[0]),abs(gp[0]-dp[0]),
                        abs(gm[0]-dm[0]),abs(ge[0]-gamma[0]))
        assert error < 1e-10 and sign[0]*sign[1]>0
        records.append(dict(lower=a,upper=b,additional_square=compact(extra),
                            signed=sign,positive=sign[0]>0,check_error=error))
    print(len(aligned),"coherent frozen marks;",sum(r["positive"] for r in records),
          "of 16 positive; range",min(r["signed"][0] for r in records),
          max(r["signed"][1] for r in records))
    return dict(marks=[[*e,v] for e,v in sorted(aligned.items())],rows=records)


if __name__=="__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("library",type=Path)
    p.add_argument("output",type=Path)
    a = p.parse_args()
    if a.output.exists():
        p.error("Choose a fresh output")
    result = run(Shape(2,a.library))
    with a.output.open("x",encoding="utf8") as f:
        json.dump(result,f,indent=2)
        f.write("\n")
