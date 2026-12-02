"""Check elementary-face rank, nonabelian seam inversion and reflection multiplicities."""
from collections import Counter
from itertools import combinations, product
import json
import numpy as np
from subdivision import haar, inv, mul


def sites(shape):
    return product(*[range(k) for k in shape])


def step(x,i,shape):
    y=list(x)
    y[i]=(y[i]+1)%shape[i]
    return tuple(y)


def tree(shape):
    for y in sorted(sites(shape),key=sum):
        if any(y):
            j=next(j for j,v in enumerate(y) if v)
            x=list(y)
            x[j]-=1
            yield tuple(x),j,y


def selected(shape):
    dim=len(shape)
    if dim==1:
        return []
    sub,k=shape[:-1],shape[-1]
    axis=dim-1
    plaquettes=[(x+(t,),axis,j) for x in sites(sub) for t in range(k-1) for j in range(axis)]
    plaquettes.extend((x+(k-1,),axis,j) for x,j,_ in tree(sub))
    plaquettes.extend((x+(0,),i,j) for x,i,j in selected(sub))
    return plaquettes


def rank(shape):
    ps=selected(shape)
    dim=len(shape)
    pivots={}
    for x,i,j in ps:
        edges=[(x,i),(step(x,i,shape),j),(step(x,j,shape),i),(x,j)]
        v=0
        for y,h in edges:
            v^=1<<(dim*int(np.ravel_multi_index(y,shape))+h)
        while v:
            k=v.bit_length()-1
            if k not in pivots:
                pivots[k]=v
                break
            v^=pivots[k]
    expected=(dim-1)*int(np.prod(shape))+1-dim
    assert len(pivots)==len(ps)==expected
    return expected


def nonabelian(shape,rng):
    dim=len(shape)
    sub,k=shape[:-1],shape[-1]
    u=haar(rng,(dim,*shape))
    # Axial gauge frames g(t+1)=g(t) U_t on all nonseam time links.
    frames=np.zeros((*shape,4))
    frames[...,0,0]=1
    for t in range(k-1):
        frames[...,t+1,:]=mul(frames[...,t,:],u[-1,...,t,:])
    w=np.stack([mul(mul(frames,u[j]),inv(np.roll(frames,-1,axis=j))) for j in range(dim-1)])
    seam=mul(frames[...,-1,:],u[-1,...,-1,:])
    # Compute actual mixed faces from the unfixed array, then transport the roots.
    faces=[]
    for j in range(dim-1):
        raw=mul(mul(mul(u[-1],np.roll(u[j],-1,axis=dim-1)),
                    inv(np.roll(u[-1],-1,axis=j))),inv(u[j]))
        faces.append(mul(mul(frames,raw),inv(frames)))
    faces=np.stack(faces)
    layers=[w[...,0,:]]
    for t in range(k-1):
        layers.append(mul(faces[...,t,:],layers[-1]))
    err=float(np.max(abs(layers[-1]-w[...,-1,:])))
    reconstructed=np.zeros_like(seam)
    root=(0,)*(dim-1)
    reconstructed[root]=seam[root]
    for x,j,y in tree(sub):
        rebuilt=mul(mul(mul(inv(layers[-1][(j,*x)]),inv(faces[(j,*x,k-1)])),
                         reconstructed[x]),layers[0][(j,*x)])
        reconstructed[y]=rebuilt
    err=max(err,float(np.max(abs(reconstructed-seam))))
    assert err<5e-14
    return err


def orbit(shape):
    dim=len(shape)
    for axes in combinations(range(dim),2):
        counts=Counter()
        for t in sites(shape):
            # Reflect the lower face in each alternate cube, including at periodic seams.
            at=tuple((x+(x%2 if j not in axes else 0))%shape[j] for j,x in enumerate(t))
            counts[at]+=1
        assert set(counts.values())=={2**(dim-2)}
    return 2**(dim-2)


def rectangle_overlap(n):
    counts=Counter()
    for i in range(3):
        lengths=[1 if j<i else 2 for j in range(3)]
        shape=tuple(n//v for v in lengths)
        for origin in sites(shape):
            for j in range(3):
                if j==i:
                    continue
                base=[x*l for x,l in zip(origin,lengths)]
                for offset in range(lengths[j]):
                    at=base[:]
                    at[j]=(at[j]+offset)%n
                    counts[(*at,*sorted((i,j)))]+=1
    assert max(counts.values())==2 and len(counts)<=2*14*(n//2)**3
    return len(counts)


def central_torus():
    # Constant quaternion units give central negative plaquettes on odd periods too.
    axes=np.eye(4)[1:]
    for i,j in combinations(range(3),2):
        commutator=mul(mul(mul(axes[i],axes[j]),inv(axes[i])),inv(axes[j]))
        assert np.array_equal(commutator,np.array([-1.,0.,0.,0.]))
    return True


if __name__=='__main__':
    rng=np.random.default_rng(48790)
    rows=[dict(shape=shape,rank=rank(shape),seam_error=nonabelian(shape,rng),multiplicity=orbit(shape))
          for shape in ((4,6),(4,4,6),(4,4,4,6))]
    print(json.dumps(dict(tori=rows,subdivision_plaquettes=[rectangle_overlap(n) for n in (4,6,8)],
                          central_negative_torus=central_torus()),indent=2))
