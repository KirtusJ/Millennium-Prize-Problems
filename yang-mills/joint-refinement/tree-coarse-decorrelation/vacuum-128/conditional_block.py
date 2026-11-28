"""Full Hessian energy for two bounded, flat-exterior side-ten conditional tests."""
from pathlib import Path
import argparse
import json
import numpy as np
from hessian import BETA, Shape, geometry, ring


def fixture(shape):
    U=np.zeros((4,10,10,10,3,4))
    U[...,0]=1
    idx=shape.indices(U,np.array([[0,0,0,0]]))
    masks=[]
    for axis in range(3):
        group=[]
        for parity in range(2):
            mask=np.zeros(U.shape[1:5],dtype=bool)
            for mu,x,y,z in shape.keys:
                if mu==axis and (x+y+z)%2==parity:
                    mask[x,y,z,0]=True
            for direction in range(3):
                if direction!=axis:
                    assert not np.any(mask & np.roll(mask,1,axis=direction))
            group.append(mask)
        masks.append(group)
    assert sum(int(m.sum()) for group in masks for m in group)==len(shape.keys)
    return U,idx,masks


def run(dll):
    shape=Shape(2,dll)
    beta=BETA[10]
    cases=[]
    for number,name in enumerate(("x_even","all_cold","all_hot")):
        U,ix,masks=fixture(shape)
        seed=719331+number
        rng=np.random.default_rng(seed)
        rows=[]
        if name=="x_even":
            active=int(masks[0][0].sum())
            for _ in range(16):
                ring.mc.heatbath(U,0,masks[0][0],beta,rng)
                rows.append(geometry(U[ix][0],shape))
        else:
            active=len(shape.keys)
            if name=="all_hot":
                random=rng.normal(size=(1,active,4))
                U[ix]=random/np.linalg.norm(random,axis=-1,keepdims=True)
            for step in range(32+4*6):
                for axis,group in enumerate(masks):
                    for mask in group:
                        ring.mc.heatbath(U,axis,mask,beta,rng)
                for axis,group in enumerate(masks):
                    for mask in group:
                        ring.mc.overrelax(U,axis,mask)
                if step>=32 and (step-32)%6==5:
                    rows.append(geometry(U[ix][0],shape))
        ratio=sum(row[1] for row in rows)/sum(row[0] for row in rows)
        print(name,active,ratio,flush=True)
        cases.append(dict(case=name,active_links=active,seed=seed,rows=rows,ratio=ratio))
    return dict(beta=beta,columns=["gradient2","hessian2","trace_error"],cases=cases)


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("library",type=Path)
    parser.add_argument("output",type=Path)
    a=parser.parse_args()
    if a.output.exists():
        parser.error("Choose a fresh output")
    result=run(a.library)
    with a.output.open("x",encoding="utf8") as f:
        json.dump(result,f,indent=2)
        f.write("\n")
