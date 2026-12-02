"""Conditional integration of the Wilson root line, including both endpoint plaquettes."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from cut_average import np,ID,ym,mul,dag,product3,bands,source,cut_data,rotation_moments
import json
import math


def rotate(u,v):
    pure=np.concatenate((np.zeros(v.shape[:-1]+(1,)),v),axis=-1)
    return product3(u,pure,dag(u))[...,1:]


def columns(U,anchor,ell,q):
    t=(anchor[0]+ell//2)%U.shape[1]
    spatial=[np.roll(U[j,t],tuple(-int(x) for x in anchor[1:]),axis=(0,1,2)) for j in (1,2,3)]
    line=spatial[0][:,0,0].copy();n=len(line)
    yz=np.zeros_like(spatial[0]);yz[:,0,0]=ID
    for y in range(1,n):
        yz[:,y,0]=mul(yz[:,y-1,0],spatial[1][:,y-1,0])
    for z in range(1,n):
        yz[:,:,z]=mul(yz[:,:,z-1],spatial[2][:,:,z-1])
    prefix=np.empty_like(line);prefix[0]=ID
    for x in range(1,n):prefix[x]=mul(prefix[x-1],line[x-1])
    const=np.zeros((n,3));linear=np.zeros((n,3,4))
    for j in (1,2):
        side=spatial[j];side_x=np.roll(side,-1,axis=0)
        right=product3(side_x,dag(np.roll(spatial[0],-1,axis=j)),dag(side))
        vec=rotate(yz,mul(spatial[0],right)[...,1:])
        weighted=vec*q[j-1][...,None]
        const+=weighted.sum(axis=(1,2))
        prev=(slice(None),-1,0) if j==1 else (slice(None),0,-1)
        at=(slice(None),0,0)
        const-=weighted[at]+weighted[prev]
        for k,e in enumerate(np.eye(4)):
            direct=mul(e,right[at])[...,1:]
            back=mul(mul(spatial[0][prev],side_x[prev]),dag(mul(side[prev],e)))[...,1:]
            # (side * e)* = e* side*.
            linear[:,:,k]+=q[j-1][at][:,None]*direct+q[j-1][prev][:,None]*rotate(yz[prev],back)
    return const,linear,line,prefix


def link_moments(staples,beta,constant,linear,order=48):
    n=len(staples)
    pole,m,a=rotation_moments(staples,beta)
    pole=pole.copy()
    zero=np.linalg.norm(staples,axis=1)==0
    pole[zero]=ID
    t=beta*np.linalg.norm(staples,axis=1)
    theta=np.pi*np.arange(1,order+1)/(order+1);h=np.cos(theta)
    weight=np.sin(theta)**2*np.exp(t[:,None]*(h-1));weight/=weight.sum(axis=1,keepdims=True)
    # Angular averages of degree <=3 are cubic polynomials in h. Four
    # interpolation values suffice; the spherical directions integrate cubics exactly.
    sample=np.array([-1.,-.5,.5,1.])
    mix=(weight@np.vander(h,4,increasing=True))@np.linalg.inv(np.vander(sample,4,increasing=True))
    left=np.zeros((n,3));diagonal=np.zeros(n)
    for i,s in enumerate(sample):
        for direction in np.concatenate((np.eye(3),-np.eye(3))):
            u=mul(pole,np.r_[s,math.sqrt(1-s*s)*direction])
            vec=constant+np.einsum("ija,ia->ij",linear,u)
            left+=mix[:,i,None]*rotate(dag(u),vec)/6
            diagonal+=mix[:,i]*np.sum(vec**2,axis=1)/6
    mean=constant+m[:,None]*np.einsum("ija,ia->ij",linear,pole)
    return mean,left,diagonal,pole,1-4*a


def fold(order,mean,left,diag,pole,r):
    prefix=np.zeros(3);energy=0.
    for i in order:
        energy+=diag[i]+2*float(prefix@mean[i])
        prefix=left[i]+r[i]*rotate(dag(pole[i]),prefix)
    return energy


def observables(U,anchor,ell,q,beta,st):
    n=len(q[0])
    baseline,(idx,_,mat,_)=cut_data(U,anchor,ell,q,beta,st)
    const,linear,line,prefix=columns(U,anchor,ell,q)
    t=(anchor[0]+ell//2)%U.shape[1];indices=(np.array(idx).T+anchor[1:])%n
    loc=(t,*indices.T)
    pole,m,a=rotation_moments(st[loc],beta)
    adjust=np.einsum("ija,ia->ij",mat,m[:,None]*pole-U[(1,*loc)])
    delta=np.zeros((n,3));np.add.at(delta,idx[0],adjust)
    pole_image=np.einsum("ija,ia->ij",mat,pole)
    noise=a*np.sum(mat**2,axis=(1,2))+(1-4*a-m**2)*np.sum(pole_image**2,axis=1)
    by_column=np.bincount(idx[0],weights=noise,minlength=n)
    direct=rotate(prefix,const+np.einsum("ija,ia->ij",linear,line))
    mid=(n+ell+1)//2
    np.testing.assert_allclose(beta*np.sum(direct.sum(axis=0)**2),baseline['F'],atol=2e-13)
    np.testing.assert_allclose(beta*np.sum((direct+delta).sum(axis=0)**2),baseline['mean2'],atol=2e-13)
    X=(np.arange(n)+anchor[1])%n
    line_st=st[t,X,anchor[2],anchor[3]]
    mean,left,diag,pole,r=link_moments(line_st,beta,const+rotate(dag(prefix),delta),linear)
    diag+=by_column
    lo=np.arange(mid);hi=np.arange(mid,n)
    low=fold(lo,mean,left,diag,pole,r)
    high=fold(hi,mean,left,diag,pole,r)
    full=fold(range(n),mean,left,diag,pole,r)
    shortcut=fold(np.r_[hi,lo],mean,left,diag,pole,r)
    return dict(raw=baseline['F'],previous=baseline['mean2']+baseline['noise'],
                low=beta*low,high=beta*high,cross=beta*(full-low-high),
                short_cross=beta*(shortcut-low-high),full=beta*full,
                winding_adjoint_product=float(np.prod(r)))


def run(ell,start):
    n,nt=7*ell,2*ell;shape=(nt,n,n,n)
    beta={2:3.196581051,4:3.493705679}[ell]
    seed=810192+10*ell+int(start=="hot")
    rng,obs=np.random.default_rng(seed),np.random.default_rng(seed+10000)
    U=rng.normal(size=(4,*shape,4)) if start=="hot" else np.broadcast_to(ID,(4,*shape,4)).copy()
    U/=np.linalg.norm(U,axis=-1,keepdims=True)
    parity=np.indices(shape).sum(0)%2;q=bands(ell,n);rows=[]
    for sweep in range(1,73):
        ym.sweep(U,beta,rng,[parity==0,parity==1],0)
        if sweep<=32 or sweep%4:continue
        anchors=obs.integers(shape,size=(16,4))
        dirs=obs.normal(size=(len(anchors),5,3));dirs/=np.linalg.norm(dirs,axis=-1,keepdims=True)
        weights=source(U,anchors,beta,np.concatenate((dirs,-dirs),axis=1),ell)[1].mean(axis=1)
        st=ym.staple(U,1,range(4))
        rows.append(dict(sweep=sweep,origins=[dict(anchor=b.tolist(),g=float(g),**observables(U,b,ell,q,beta,st))
                                              for b,g in zip(anchors,weights)]))
    return dict(ell=ell,n=n,nt=nt,start=start,seed=seed,beta=beta,readings=rows)


if __name__=="__main__":
    data=run(int(sys.argv[1]),sys.argv[2])
    Path(sys.argv[3]).write_text(json.dumps(data,indent=2)+"\n",encoding="utf8")
