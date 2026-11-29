"""Exact subdivision/reconstruction identities on random periodic SU(2) arrays."""
import json
import numpy as np


def haar(rng, shape):
    v = rng.normal(size=(*shape,4))
    return v/np.linalg.norm(v,axis=-1,keepdims=True)


def mul(a,b):
    s = a[...,:1]*b[...,:1]-np.sum(a[...,1:]*b[...,1:],axis=-1,keepdims=True)
    v = a[...,:1]*b[...,1:]+b[...,:1]*a[...,1:]+np.cross(a[...,1:],b[...,1:])
    return np.concatenate((s,v),axis=-1)


def inv(a):
    return a*np.array([1,-1,-1,-1])


def slices(x, axis, sign):
    key = [slice(None)]*x.ndim
    key[axis] = slice(sign,None,2)
    return tuple(key)


def extract(fine, axis):
    low = fine[slices(fine,axis+1,0)]
    mid = fine[slices(fine,axis+1,1)]
    a = low[axis].copy()
    old = low.copy()
    old[axis] = mul(a, mid[axis])
    loops = {}
    for j in range(3):
        if j!=axis:
            loops[j] = mul(mul(mul(a,mid[j]),inv(np.roll(a,-1,j))),inv(old[j]))
    return old,a,loops


def restore(old, axis, a, loops):
    shape = list(old.shape)
    shape[axis+1] *= 2
    fine = np.empty(shape)
    low = fine[slices(fine,axis+1,0)]
    mid = fine[slices(fine,axis+1,1)]
    low[:] = old
    low[axis] = a
    mid[axis] = mul(inv(a),old[axis])
    for j,y in loops.items():
        mid[j] = mul(mul(mul(inv(a),y),old[j]),np.roll(a,-1,j))
    return fine


def path(fine, base, i, j, lj):
    shape = np.array(fine.shape[1:4])
    at = np.array(base)
    v = np.array([1.,0.,0.,0.])
    edges = [(i,1)]+[(j,1)]*lj+[(i,-1)]+[(j,-1)]*lj
    for axis,sg in edges:
        if sg<0:
            at[axis]=(at[axis]-1)%shape[axis]
        edge=fine[(axis,*at)]
        v=mul(v,edge if sg>0 else inv(edge))
        if sg>0:
            at[axis]=(at[axis]+1)%shape[axis]
    assert list(at)==list(base)
    return v


def check(n, rng):
    fine = haar(rng,(3,n,n,n))
    current = fine
    layers = []
    err = 0.
    actions = []
    for axis in (2,1,0):
        old,a,loops = extract(current,axis)
        layers.append((axis,a,loops))
        g = haar(rng,a.shape[:-1])
        transformed = current.copy()
        low = transformed[slices(transformed,axis+1,0)]
        mid = transformed[slices(transformed,axis+1,1)]
        low[axis]=mul(low[axis],inv(g))
        mid[axis]=mul(g,mid[axis])
        for j in loops:
            mid[j]=mul(mul(g,mid[j]),inv(np.roll(g,-1,j)))
        gold,ga,gy=extract(transformed,axis)
        err=max(err,float(np.max(abs(gold-old))),float(np.max(abs(ga-mul(a,inv(g))))))
        for j,y in loops.items():
            err=max(err,float(np.max(abs(y-gy[j]))))
            for origin in np.ndindex(y.shape[:-1]):
                lengths=np.array([1 if s<axis else 2 for s in range(3)])
                base=lengths*origin
                rectangle=path(fine,base,axis,j,int(lengths[j]))
                err=max(err,float(np.max(abs(y[origin]-rectangle))))
                x=1-rectangle[0]
                total=0.
                for k in range(lengths[j]):
                    p=base.copy()
                    p[j]=(p[j]+k)%n
                    total+=1-path(fine,p,axis,j,1)[0]
                assert x<=lengths[j]*total+2e-14
                actions.append(x)
        current=old
    for axis,a,loops in reversed(layers):
        current=restore(current,axis,a,loops)
    err=max(err,float(np.max(abs(current-fine))))
    assert err<1e-13 and len(actions)==14*(n//2)**3
    return dict(side=n,cycles=len(actions),maximum_error=err)


if __name__=="__main__":
    rng=np.random.default_rng(2911)
    print(json.dumps([check(n,rng) for n in (4,6,8)],indent=2))
