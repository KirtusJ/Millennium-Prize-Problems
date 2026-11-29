"""Independent checks for the transport obstruction and the two-island arithmetic."""
import itertools
import json
from fractions import Fraction as F
from pathlib import Path
import sys
import numpy as np
from islands import ROOT, TOP, BETA, Shape, flat, striped, face, jets
from shape_trial import branches


def derivative_norm(anchor,mark):
    # At vanishing xy curvature only the derivative of the elementary plaquette
    # survives. Its three tangent coordinates are rotated along the ordered paths.
    cols={}
    offsets=list(itertools.product((0,1),repeat=3))
    for a in offsets:
        for b in offsets:
            x=list(anchor)
            parity=0
            for leg in (a,b):
                for axis,n in enumerate(leg):
                    if n:
                        parity^=((axis,*x)==mark)
                        x[axis]+=1
            rotation=(1,(-1)**parity,(-1)**parity)
            for edge,sgn in face(0,1,tuple(x)):
                for j,v in enumerate(rotation):
                    key=(edge,j)
                    cols[key]=cols.get(key,0)+sgn*v
    return F(sum(v*v for v in cols.values()),64**2)


def main(dll):
    shape=Shape(2,dll)
    # Coordinate degree in each individual link, before restriction to a circle.
    degrees=[]
    for op,a,b,_,_ in shape.rows:
        if op==0:
            row=np.zeros(len(shape.keys),dtype=int)
            row[a]=1
        elif op==1:
            row=degrees[a]+degrees[b]
        elif op in (2,3):
            row=degrees[a]
        else:
            row=np.maximum(degrees[a],degrees[b])
        degrees.append(row)
    assert max(degrees[-1]) <= 6
    print("Maximum single-link degree of shape difference",max(degrees[-1]))
    mark=(2,0,0,0)
    lhs=2*(derivative_norm((0,0,0),mark)-derivative_norm((0,0,2),mark))
    _,lap,grad=jets(shape,flat,mark,F(0),F(1))
    assert lhs==lap and lhs and not grad
    print("All-z fibre rational witness: Delta g",lhs,"signed defect",-lhs**2)
    fixture=json.loads((Path(__file__).parent/"pair-results.json").read_bytes())
    rng=np.random.default_rng(329511)
    errors=[]
    for bg in (flat,striped):
        recorded=fixture[bg.__name__]
        for _ in range(10):
            U=np.zeros((4,10,10,10,3,4));U[...,0]=1
            for axis,x,y,z in itertools.product(range(3),range(10),range(10),range(10)):
                U[axis,x,y,z,0,0]=bg((axis,x,y,z))
            predicted=float(F(recorded["central_drift"]))
            grads=[]
            single=[]
            for key,desc in zip((ROOT,TOP),recorded["fibres"]):
                q=rng.normal(size=4);q/=np.linalg.norm(q)
                x=q[0]
                predicted+=sum(float(F(a))*x**j for j,a in enumerate(desc["drift_increment"]))
                single.append((key,bg(key)*q))
            for key,u in single:
                U[(*key,0)]=u
            origin=np.zeros((1,4),dtype=int)
            _,dp,dm,energy=branches(U,origin,shape,float(BETA))
            errors.append(max(abs(dp[0]-predicted),abs(dm[0]-predicted)))
            # The gradient cross term is present before averaging the two axes.
            both=shape.jets(U[shape.indices(U,origin)])[2]
            for key,u in single:
                U[(*key,0)]=(bg(key),0,0,0)
                grads.append(shape.jets(U[shape.indices(U,origin)])[2])
                U[(*key,0)]=u
            errors.append(float(np.max(abs(both-grads[0]-grads[1]))))
            assert abs(energy[0]-np.sum((grads[0]+grads[1])**2))<1e-11
    assert max(errors)<1e-10
    print("20 independent two-link configurations; max branch/gradient error",max(errors))


if __name__=="__main__":
    main(Path(sys.argv[1]))
