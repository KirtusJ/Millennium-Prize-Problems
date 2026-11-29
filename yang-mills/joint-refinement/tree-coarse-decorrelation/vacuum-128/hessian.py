"""Compute the full product-round Hessian by finite Fourier differentiation of link gradients."""
import argparse
import json
from pathlib import Path
import sys
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/"shape-trial"))
from shape_trial import BETA, Shape, ring, seed


def geometry(links, shape, degree=6):
    count = len(links)
    directions = np.arange(3*count)
    edge = directions//3
    basis = np.eye(4)[1+directions%3]
    derivative = np.zeros((3*count,3*count))
    # Along a right link rotation every component of the right-frame gradient
    # is a trigonometric polynomial of degree <= 6, even on the varied link.
    size = 2*degree+1
    modes = np.arange(1,degree+1)
    for k in range(1,size):
        angle = 2*np.pi*k/size
        weight = 2*np.sum(modes*np.sin(modes*angle))/size
        values = np.broadcast_to(links,(len(edge),*links.shape)).copy()
        rotation = np.sin(angle)*basis
        rotation[:,0] = np.cos(angle)
        values[directions,edge] = ring.mul(links[edge],rotation)
        grad = shape.jets(values)[2]
        derivative += weight*grad.reshape(derivative.shape)
    hessian = (derivative+derivative.T)/2
    _,lap,gradient = shape.jets(links[None])
    error = abs(np.trace(hessian)-lap[0])
    assert error < 2e-10
    return float(np.sum(gradient**2)),float(np.sum(hessian**2)),float(error)


def micro_check(dll):
    n=5
    shape=Shape(1,dll)
    rng=np.random.default_rng(82516)
    U,_=ring.initialize(n,n,"hot",rng)
    origins = np.array([[0,0,0,0],[2,3,4,1]])
    w=ring.loop(U)[...,0]
    for x in origins:
        links=U[shape.indices(U,x[None])][0]
        y=x.copy()
        y[2]=(y[2]+1)%n
        z=np.array([w[tuple(x)],w[tuple(y)]])
        energy,hessian,_=geometry(links,shape)
        assert abs(energy-sum(16*z**2*(1-z**2)))<1e-10
        assert abs(hessian-sum(64-160*z**2+288*z**4))<1e-9


def measure(root,dll):
    micro_check(dll)
    n=10
    shape=Shape(2,dll)
    cold=np.zeros((len(shape.keys),4))
    cold[:,0]=1
    identity=geometry(cold,shape)
    assert identity[0]<1e-20 and identity[1]>0
    cases=[(n,"cold",0),(n,"hot",0),(2*n,"cold",0),(2*n,"hot",0),(2*n,"hot",480000)]
    runs=[]
    for period,start,offset in cases:
        subroot=root/"confirmation" if offset else root
        rng_seed=seed(n,period,start)+offset+846211
        rng=np.random.default_rng(rng_seed)
        rows=[]
        for snap in (2,8,14,20):
            U=np.load(subroot/f"{n}-{period}-{start}"/f"{snap:02d}.npy",allow_pickle=False)
            origins=rng.integers([n,n,n,period],size=(2,4))
            for x,links in zip(origins,U[shape.indices(U,origins)]):
                energy,hessian,error=geometry(links,shape)
                rows.append(dict(snapshot=snap,origin=x.tolist(),gradient2=energy,hessian2=hessian,
                                 laplacian_error=error))
        ratio=sum(v["hessian2"] for v in rows)/sum(v["gradient2"] for v in rows)
        print(period,start,offset,ratio,flush=True)
        runs.append(dict(N=n,period=period,start=start,seed_offset=offset,origin_seed=rng_seed,
                         ratio=ratio,rows=rows))
    return dict(identity=dict(gradient2=identity[0],hessian2=identity[1]),
                threshold=254-18*BETA[n],runs=runs)


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("snapshots",type=Path)
    parser.add_argument("library",type=Path)
    parser.add_argument("output",type=Path)
    a=parser.parse_args()
    if a.output.exists():
        parser.error("Choose a fresh output")
    data=measure(a.snapshots,a.library)
    with a.output.open("x",encoding="utf8") as f:
        json.dump(data,f,indent=2)
        f.write("\n")
