"""Independent path enumeration, Fourier differentiation, gauge and reflection controls."""
import itertools
import sys
from pathlib import Path
import numpy as np
from shape_trial import Shape, branches, ring, BETA, shift


def path_source(links, keys, r):
    """Evaluate each of the r^6 ordered words explicitly, batching configurations."""
    ids = {tuple(k):i for i,k in enumerate(keys)}
    def at(axis,x):
        return links[:,ids[(axis,*x)]]
    offsets = list(itertools.product(range(r),repeat=3))
    def norm(anchor):
        total = np.zeros((len(links),4))
        for u in offsets:
            for v in offsets:
                x = anchor
                path = np.zeros_like(total)
                path[:,0] = 1
                for leg in (u,v):
                    for i,steps in enumerate(leg):
                        for _ in range(steps):
                            path = ring.mul(path,at(i,x))
                            x = shift(x,i)
                p = ring.mul(ring.mul(at(0,x),at(1,shift(x,0))),
                             ring.mul(ring.dag(at(0,shift(x,1))),ring.dag(at(1,x))))
                p[:,0] = 0
                total += ring.mul(ring.mul(path,p),ring.dag(path))
        return np.sum((total[:,1:]/r**6)**2,axis=-1)
    return norm((0,0,0))-norm((0,0,r))


def fourier(shape,r,base):
    count = len(base)
    idx = np.arange(3*count)
    edge = idx//3
    basis = np.eye(4)[1+idx%3]
    samples = []
    angles = 2*np.pi*np.arange(13)/13
    for angle in angles:
        copies = np.broadcast_to(base,(3*count,*base.shape)).copy()
        rotation = np.sin(angle)*basis
        rotation[:,0] = np.cos(angle)
        copies[idx,edge] = ring.mul(base[edge],rotation)
        samples.append(path_source(copies,shape.keys,r))
    modes = np.arange(-6,7)
    harmonics = np.exp(-1j*np.outer(modes,angles))/13
    first = ((1j*modes)@harmonics).real@np.array(samples)
    second = ((-modes**2)@harmonics).real@np.array(samples)
    g,lap,grad = shape.jets(base[None])
    return max(abs(g[0]-samples[0])),max(abs(grad.ravel()-first)),abs(lap[0]-sum(second))


def check(dll):
    rng = np.random.default_rng(42593)
    for n in BETA:
        shape = Shape(n//5,dll)
        U,_ = ring.initialize(n,n,"hot",rng)
        origins = rng.integers(0,n,size=(8,4))
        base = U[shape.indices(U,origins[:1])][0]
        err = fourier(shape,n//5,base)
        assert max(err)<3e-10,err
        outputs = np.array(branches(U,origins,shape,BETA[n]))
        g = ring.fields(U,n//5)[0][tuple(origins.T)]
        assert np.max(abs(g-outputs[0]))<3e-13
        if n==5:
            _,qp,qm = ring.residual_branches(U,1,BETA[n])
            assert np.max(abs(qp[tuple(origins.T)]-outputs[1]/32))<2e-13
            assert np.max(abs(qm[tuple(origins.T)]-outputs[2]/32))<2e-13
        h = rng.normal(size=U[0].shape)
        h /= np.linalg.norm(h,axis=-1,keepdims=True)
        ug = np.stack([ring.mul(ring.mul(h,u),ring.dag(ring.sh(h,i,1))) for i,u in enumerate(U)])
        gauge = np.max(abs(outputs-np.array(branches(ug,origins,shape,BETA[n]))))
        rev = np.take(U,(-np.arange(n))%n,axis=4)
        rev[3] = ring.dag(ring.sh(rev[3],3,1))
        reverse_origins = origins.copy()
        reverse_origins[:,3] = -origins[:,3]%n
        reflection = np.max(abs(outputs[[0,2,1,3]]-np.array(branches(rev,reverse_origins,shape,BETA[n]))))
        assert max(gauge,reflection)<2e-11
        print("N", n, "Fourier errors (value, gradient, Laplacian)",err,"gauge",gauge,"reflection",reflection)


if __name__=="__main__":
    check(Path(sys.argv[1]))
