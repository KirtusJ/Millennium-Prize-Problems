"""Exact signed Wilson integrals for the four interior candidates and their translates."""
import argparse
from fractions import Fraction as F
import json
from pathlib import Path

import numpy as np
from islands import (BETA, ROOT, Shape, combine, compact, expectation, fibre, flat,
                     force, interpolate, jets, moment_ratios, plus, rational_nodes,
                     square, striped, times, values)
from outer_scan import interior
from shape_trial import branches


def shifted(key):
    axis,x,y,z = key
    return interior((axis,x,y,(z-2)%10))


LOWER = [(1,2,1,1),(1,1,1,1),(0,1,1,1),(0,1,2,1)]
UPPER = [(mu,x,y,3) for mu,x,y,z in LOWER]


def fibre_gradients(shape, bg, key):
    # Omit the pole sin(theta)=0. Dividing the axial gradient by sin(theta)
    # gives a polynomial in the cosine, of degree bounded by deg(g)-1.
    data = []
    for x,y in list(rational_nodes())[1:9]:
        _,_,grad = jets(shape,bg,key,x,y)
        data.append((x,{e:v/y for e,v in grad.items()}))
    return data


def cross_poly(data, other_force):
    samples = [(x,BETA*sum(v*other_force.get(e,0) for e,v in grad.items()))
               for x,grad in data]
    poly = interpolate(samples[:6])
    assert all(sum(a*x**i for i,a in enumerate(poly))==v for x,v in samples)
    return poly


def weighted_moments(k, poly):
    items = []
    for p in ([F(1)],poly,square(poly)):
        weighted = [F(0)]*(len(p)+2)
        for i,a in enumerate(p):
            weighted[i] += a
            weighted[i+2] -= a
        raw,tail = moment_ratios(k,len(weighted)-1)
        v = expectation(weighted,raw,tail)
        items.append(v)
    return items


def evaluate(poly,x):
    return sum(float(c)*x**j for j,c in enumerate(poly))


def direct_checks(shape,bg,a,b,cp,cq,fa,fb,D0,rng):
    U = np.zeros((4,10,10,10,3,4))
    U[...,0] = 1
    for k in np.ndindex(3,10,10,10):
        U[(*k,0,0)] = bg(k)
    errors = []
    for _ in range(2):
        q = rng.normal(size=(2,4))
        q /= np.linalg.norm(q,axis=1,keepdims=True)
        U[(*a,0)] = bg(a)*q[0]
        U[(*b,0)] = bg(b)*q[1]
        x,y = q[:,0]
        pred = float(D0)+evaluate(fa,x)+evaluate(fb,y)
        pred += np.dot(q[0,1:],q[1,1:])*(evaluate(cp,x)+evaluate(cq,y))
        _,dp,dm,_ = branches(U,np.zeros((1,4),dtype=int),shape,float(BETA))
        errors.extend([abs(dp[0]-pred),abs(dm[0]-pred)])
    return max(errors)


def run(shape,bg):
    D0,B0 = values(shape,bg,ROOT,F(1),F(0))
    assert B0 == 0
    keys = LOWER + UPPER
    single = {e:fibre(shape,bg,e,D0) for e in keys}
    gradients = {e:fibre_gradients(shape,bg,e) for e in keys}
    unit_forces = {e:force(bg,e,F(1)) for e in keys}
    data = []
    rng = np.random.default_rng(749183)
    for a in LOWER:
        for b in UPPER:
            left,dl = single[a]
            right,dr = single[b]
            cp = cross_poly(gradients[a],unit_forces[b])
            cq = cross_poly(gradients[b],unit_forces[a])
            x0,x1,x2 = weighted_moments(F(dl["tilt"]),cp)
            y0,y1,y2 = weighted_moments(F(dr["tilt"]),cq)
            extra = plus(plus(times(x2,y0),times(x0,y2)),times((2,2),times(x1,y1)))
            extra = times((F(1,3),F(1,3)),extra)
            _,_,additive = combine(D0,left,right)
            signed = plus(additive,(-extra[1],-extra[0]))
            err = direct_checks(shape,bg,a,b,cp,cq,list(map(F,dl["drift_increment"])),
                                list(map(F,dr["drift_increment"])),D0,rng)
            assert err < 1e-10 and signed[0]*signed[1]>0
            data.append(dict(lower=a,upper=b,left_cross=list(map(str,cp)),
                             right_cross=list(map(str,cq)),angular_correction=compact(extra),
                             signed=compact(signed),positive=signed[0]>0,check_error=err))
    print(bg.__name__,sum(r["positive"] for r in data),"of",len(data),
          "min/max",min(r["signed"][0] for r in data),max(r["signed"][1] for r in data),
          "largest angular correction",max(r["angular_correction"][1] for r in data),flush=True)
    return data


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("library",type=Path)
    parser.add_argument("output",type=Path)
    args = parser.parse_args()
    if args.output.exists():
        parser.error("Choose a fresh output")
    shape = Shape(2,args.library)
    result = {bg.__name__:run(shape,bg) for bg in (flat,striped,interior,shifted)}
    with args.output.open("x",encoding="utf8") as handle:
        json.dump(result,handle,indent=2)
        handle.write("\n")
