"""Full interacting Z2 Wilson transfer on a finite spatial cube periodic in x."""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
os.environ['OMP_NUM_THREADS']='1'
from itertools import product
import json
import numpy as np


def geometry():
    pts=list(product(range(2),repeat=3))
    def shift(x,i):
        v=list(x);v[i]=1-v[i]
        return tuple(v)
    links=[(x,i) for x in pts for i in range(3) if i==0 or x[i]==0]
    idx={e:j for j,e in enumerate(links)}
    faces=[]
    for x in pts:
        for i,j in [(0,1),(0,2),(1,2)]:
            if (i and x[i]) or x[j]:
                continue
            faces.append([idx[(x,i)],idx[(shift(x,i),j)],idx[(shift(x,j),i)],idx[(x,j)]])
    paths={pts[0]:0};tree=set()
    while len(paths)<len(pts):
        for e,(x,i) in enumerate(links):
            y=shift(x,i)
            if (x in paths)!=(y in paths):
                old,new=(x,y) if x in paths else (y,x)
                paths[new]=paths[old]^(1<<e)
                tree.add(e)
    chords=[e for e in range(len(links)) if e not in tree]
    fund=[(1<<e)^paths[x]^paths[shift(x,i)] for e,(x,i) in enumerate(links) if e in chords]
    cycle=[]
    for j in range(1<<len(fund)):
        m=0
        for i,f in enumerate(fund):
            if (j>>i)&1:
                m^=f
        cycle.append(m)
    index={v:i for i,v in enumerate(cycle)}
    perm=[]
    for m in cycle:
        dst=0
        for e,(x,i) in enumerate(links):
            if (m>>e)&1:
                dst|=1<<idx[(shift(x,0),i)]
        perm.append(index[dst])
    f_labels=[index[sum(1<<e for e in f)] for f in faces]
    assert (len(links),len(faces),len(cycle))==(16,10,512)
    return np.array([v.bit_count() for v in cycle]),np.array(perm),f_labels


def parity_basis(permutation,selected,sign):
    cols=[]
    valid=set(selected)
    for i in selected:
        j=int(permutation[i]); assert j in valid
        if i>j or (i==j and sign<0):
            continue
        v=np.zeros(len(permutation));v[i]=1
        if j!=i:
            v[j]=sign
        cols.append(v/np.linalg.norm(v))
    return np.stack(cols,axis=1)


def run(beta):
    lengths,perm,faces=geometry()
    n=len(perm)
    states=np.arange(n)
    F=np.array([[(-1)**((i&j).bit_count()%2) for j in range(n)] for i in range(n)]) / np.sqrt(n)
    # The temporal convolution has one Fourier multiplier per cycle.
    temporal=(F.T*(np.tanh(beta)**lengths))@F
    wall=np.exp(-beta/2*np.sum(1-F[faces]*np.sqrt(n),axis=0))
    T=wall[:,None]*temporal*wall
    T=(T+T.T)/2
    assert T.min()>0
    k=3
    slab=T@T@T
    prob=slab/slab.sum()
    M=(F@prob@F.T)*n
    assert abs(M[0,0]-1)<1e-12 and abs(M-M[perm][:,perm]).max()<1e-11
    base=F@T@F.T
    U=base/np.linalg.eigvalsh(base)[-1]
    E=np.linalg.eigvalsh(parity_basis(perm,states,1).T@U@parity_basis(perm,states,1))
    O=np.linalg.eigvalsh(parity_basis(perm,states,-1).T@U@parity_basis(perm,states,-1))
    assert min(E[0],O[0])>=-1e-14
    target=float(O[-1]**k)
    assert 0<target<1
    cuts=[]
    for c in [4,6,8,12,16]:
        sel=states[lengths<=c]
        exc=states[lengths>c]
        tail=float(np.linalg.norm(U[exc],ord=2)) if len(exc) else 0.
        even=parity_basis(perm,sel,1);odd=parity_basis(perm,sel,-1)
        ratio=float(np.linalg.eigvalsh(odd.T@M@odd)[-1]/np.linalg.eigvalsh(even.T@M@even)[-1])
        assert (1-tail**2)*ratio-1e-11<=target<=ratio+tail**2+1e-11
        cuts.append([c,len(sel),tail,ratio])
    assert abs(cuts[-1][-1]-target)<1e-12
    A=[]
    for r in [1,2,4,8]:
        # Order-two translation makes |D| a projector, so compute the positive version too.
        V=np.sum(E**(2*k*r))+np.sum(O**(2*k*r))
        twisted=np.sum(E**(2*k*r))-np.sum(O**(2*k*r))
        moment=np.sum(O**(2*k*r))
        assert abs((V-twisted)/2-moment)<1e-13
        V2=np.sum(E**(4*k*r))+np.sum(O**(4*k*r))
        upper=float((moment*V/V2)**(1/(2*r)))
        assert upper+1e-12>=target
        A.append([r,upper])
    return dict(beta=beta,states=n,one_step_target_gap=float(-np.log(sorted([*E,*O])[-2])),
                k=k,shift_norm=target,cuts=cuts,shifted_trace_upper=A)


if __name__=='__main__':
    print(json.dumps([run(b) for b in (0.36,0.75)]))
