"""Measure the exact Haar Laplacian and both residual branches of the retained shape."""
import argparse
import ctypes
from functools import lru_cache
import json
from pathlib import Path
import numpy as np
from shape_data import ring, BETA, BATCHES, WIDTH, ORIGINS, generate, seed


def shift(x, axis, distance=1):
    return tuple(a+(distance if i==axis else 0) for i,a in enumerate(x))


class Shape:
    """Sparse computational graph for an ordered transport average at two anchors."""
    def __init__(self, r, dll):
        rows, mappings, supports = [], [], []
        self.keys = []

        @lru_cache(None)
        def node(op,a,b):
            first = len(mappings)
            if op == 0:
                keys = [a]
                mappings.append((-1,-1))
            else:
                keys = sorted(supports[a].keys() | supports[b].keys())
                mappings.extend((supports[a].get(k,-1), supports[b].get(k,-1)) for k in keys)
            supports.append({k:first+i for i,k in enumerate(keys)})
            rows.append((op,a,b,first,len(keys)))
            return len(rows)-1

        @lru_cache(None)
        def link(axis,x):
            key = len(self.keys)
            self.keys.append((axis,*x))
            return node(0,key,0)

        def mul(a,b): return node(1,a,b)
        def dag(a): return node(2,a,a)

        @lru_cache(None)
        def field(x,level):
            if level == 0:
                a = mul(link(0,x),link(1,shift(x,0)))
                b = mul(dag(link(0,shift(x,1))),dag(link(1,x)))
                p = mul(a,b)
                return node(3,p,p)
            axis = (2,1,0)[(level-1)%3]
            u = link(axis,x)
            transport = mul(mul(u,field(shift(x,axis),level-1)),dag(u))
            return node(4,field(x,level-1),transport)

        def square(x):
            a = field(x,6 if r==2 else 0)
            return mul(a,dag(a))

        if r not in (1,2):
            raise ValueError("Only the two matched block sides are implemented")
        root = node(5,square((0,0,0)),square((0,0,r)))
        assert list(supports[root]) == list(range(len(self.keys)))
        self.rows = np.array(rows,dtype=np.int32)
        self.maps = np.array(mappings,dtype=np.int32)
        self.work = [np.empty((len(rows),4)), np.empty((len(rows),4)),
                     np.empty((len(mappings),3,4))]
        self.keys = np.array(self.keys)
        self.lib = ctypes.CDLL(str(dll.resolve()))
        pointer = np.ctypeslib.ndpointer
        ip = pointer(dtype=np.int32,flags="C_CONTIGUOUS")
        fp = pointer(dtype=np.float64,flags="C_CONTIGUOUS")
        self.evaluate = self.lib.shape_eval
        self.evaluate.argtypes = [ctypes.c_int]*3+[ip]*2+[fp]*5
        self.evaluate.restype = None

    def jets(self, links):
        links = np.ascontiguousarray(links,dtype=np.float64)
        batch, count, dim = links.shape
        assert count == len(self.keys) and dim == 4
        out = np.empty((batch,2+3*count))
        self.evaluate(batch,count,len(self.rows),self.rows,self.maps,links,*self.work,out)
        return out[:,0],out[:,1],out[:,2:].reshape(batch,count,3)

    def indices(self,U,origins):
        dims = U.shape[1:5]
        axis = self.keys[None,:,0]
        spatial = [(origins[:,None,i]+self.keys[None,:,i+1]) % dims[i] for i in range(3)]
        return (axis,*spatial,origins[:,None,3])


def drifts(U):
    time = U[3]
    prev = ring.sh(time,3,-1)
    plus, minus = [], []
    for axis in range(3):
        nxt = ring.mul(ring.mul(time,ring.sh(U[axis],3,1)),ring.dag(ring.sh(time,axis,1)))
        old = ring.mul(ring.mul(ring.dag(prev),ring.sh(U[axis],3,-1)),ring.sh(prev,axis,1))
        total = ring.dag(ring.mc.staple(U,axis))
        # Coefficients in the orthonormal frame U*i,U*j,U*k.
        adj = ring.dag(U[axis])
        plus.append(ring.mul(adj,total+(nxt-old))[...,1:])
        minus.append(ring.mul(adj,total-(nxt-old))[...,1:])
    return np.stack(plus),np.stack(minus)


def branches(U,origins,shape,beta):
    ix = shape.indices(U,origins)
    g,lap,grad = shape.jets(U[ix])
    hp,hm = drifts(U)
    qp = lap+beta*np.sum(grad*hp[ix],axis=(1,2))
    qm = lap+beta*np.sum(grad*hm[ix],axis=(1,2))
    return g,qp,qm,np.sum(grad*grad,axis=(1,2))


COLUMNS = ("g2","slope","curvature","gradient2","plaquette")
GRID = (0.,1/256,1/128,1/64,1/32,1/16)


def measure(root,n,period,start,dll,seed_offset=0):
    shape = Shape(n//5,dll)
    runseed = seed(n,period,start)+seed_offset
    rng = np.random.default_rng(runseed+19000000)
    data = []
    for i in range(BATCHES*WIDTH):
        U = np.load(root/f"{n}-{period}-{start}"/f"{i:02d}.npy",allow_pickle=False)
        dims = U.shape[1:5]
        idx = rng.choice(np.prod(dims),size=ORIGINS,replace=False)
        origins = np.stack(np.unravel_index(idx,dims),axis=-1)
        g,qp,qm,gradient2 = branches(U,origins,shape,BETA[n])
        data.append([np.mean(g*g),np.mean(g*(qp+qm)),np.mean(qp*qm),
                     np.mean(gradient2),ring.mc.plaquette(U)])
    blocks = np.mean(np.array(data).reshape(BATCHES,WIDTH,len(COLUMNS)),axis=1)
    return dict(N=n,period=period,start=start,beta=BETA[n],seed=runseed,origin_seed=runseed+19000000,
                warmup=32,sweeps_per_batch=WIDTH,origins_per_sweep=ORIGINS,columns=COLUMNS,batches=blocks.tolist())


def freeze(run):
    _,slope,curve,*_ = np.mean(run["batches"],axis=0)
    return min(GRID,key=lambda c:c*slope+c*c*curve)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root",type=Path)
    parser.add_argument("dll",type=Path)
    parser.add_argument("n",type=int,choices=BETA)
    parser.add_argument("output",type=Path)
    parser.add_argument("--confirmation",action="store_true",
                        help="Generate and test a fresh hot, doubled-period chain at c=1/128")
    args = parser.parse_args()
    if args.output.exists():
        parser.error("Choose a fresh output")
    n = args.n
    if args.confirmation:
        offset = 480000
        generate(n,2*n,"hot",args.root,offset)
        run = measure(args.root,n,2*n,"hot",args.dll,offset)
        with args.output.open("x",encoding="utf8") as f:
            json.dump(dict(fixed=1/128,run=run),f,indent=2)
            f.write("\n")
        raise SystemExit(0)
    training = measure(args.root,n,n,"cold",args.dll)
    coef = freeze(training)
    print("Frozen coefficient",n,coef,flush=True)
    runs = [training]
    for period,start in ((n,"hot"),(2*n,"cold"),(2*n,"hot")):
        runs.append(measure(args.root,n,period,start,args.dll))
    with args.output.open("x",encoding="utf8") as f:
        json.dump(dict(grid=GRID,selected=coef,runs=runs),f,indent=2)
        f.write("\n")
