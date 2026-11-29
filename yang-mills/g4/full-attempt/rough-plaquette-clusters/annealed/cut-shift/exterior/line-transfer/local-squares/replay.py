"""Paired Wilson replay for contractible squares and their signed colour response."""
import json
from pathlib import Path
import sys
from groups import ID, dag, mul, np, rotate
from integrate import bands, product3, source, ym
from maxwell_check import wave, tensor, derivative


def response_weights(ell,n,nt,q,radii):
    lam=4*np.sin(np.pi*np.arange(n)/n)**2
    w=2*np.arcsinh(np.sqrt(lam[:,None,None]+lam[None,:,None]+lam[None,None,:])/2)
    w[0,0,0]=1.
    k=ell//2
    gain=np.exp(-k*w)*(-np.expm1(-w))*(-np.expm1(-(nt-2*k-1)*w))/(2*np.sinh(w)*(-np.expm1(-nt*w)))
    smooth=np.fft.ifftn(np.fft.fftn(tensor(wave(ell,n)))*gain).real
    per_site=sum(q[i-1]*derivative(smooth,i) for i in (1,2))
    return {r:np.array([per_site[x,:r+1,:r+1].sum() for x in (slice(0,r+1),slice(n-r,n))]) for r in radii}


def cut(U,anchor,ell,q,beta,directions,g_values,trial):
    n=len(q[0])
    t=(anchor[0]+ell//2)%U.shape[1]
    shift=tuple(-int(x) for x in anchor[1:])
    A=[np.roll(U[i,t],shift,axis=(0,1,2)) for i in (1,2,3)]
    tree=np.empty_like(A[0])
    tree[0,0,0]=ID
    for x in range(1,n):tree[x,0,0]=mul(tree[x-1,0,0],A[0][x-1,0,0])
    winding=mul(tree[-1,0,0],A[0][-1,0,0])
    for y in range(1,n):tree[:,y,0]=mul(tree[:,y-1,0],A[1][:,y-1,0])
    for z in range(1,n):tree[:,:,z]=mul(tree[:,:,z-1],A[2][:,:,z-1])
    colour=np.zeros((n,n,n,3))
    for i in (1,2):
        plaquette=mul(mul(A[0],np.roll(A[i],-1,axis=0)),dag(mul(A[i],np.roll(A[0],-1,axis=i))))
        colour+=q[i-1][...,None]*rotate(tree,plaquette[...,1:])
    colour*=np.sqrt(beta)
    root=ID
    for step in range(ell//2):
        root=mul(root,U[(0,(anchor[0]+step)%U.shape[1],*anchor[1:])])
    raw=float(np.sum(colour.sum(axis=(0,1,2))**2))
    out=[]
    for r,weights in trial.items():
        keep=np.r_[0:r+1,n-r:n]
        low=colour[:r+1,:r+1,:r+1].sum(axis=(0,1,2))
        high=rotate(dag(winding),colour[n-r:,:r+1,:r+1].sum(axis=(0,1,2)))
        y_group=colour[keep,n-r:,:r+1].sum(axis=(1,2))
        z_group=colour[keep][:,keep,n-r:].sum(axis=2)
        terms=[float(v.ravel()@v.ravel()) for v in (low,high,y_group,z_group)]
        vectors=np.stack([rotate(root,low),rotate(root,high)])
        projection=directions@(weights@vectors)
        weighted_score=float(np.mean(g_values*projection))
        test_norm=float(weights@weights)
        # Compute the residual independently from the vectors and every sampled insertion.
        centred=np.sum((vectors[None,:,:]-directions[:,None,:]*weights[None,:,None])**2,axis=(1,2))
        weighted_residual=float(np.mean(g_values*(centred+sum(terms[2:]))))
        np.testing.assert_allclose(weighted_residual,
            np.mean(g_values)*(sum(terms)+test_norm)-2*weighted_score,atol=3e-14)
        out.append(dict(radius=r,terms=terms,weighted_score=weighted_score,weighted_residual=weighted_residual))
    return raw,out


def replay(ell,start):
    data=json.loads((Path(__file__).resolve().parents[1]/"measurements.json").read_bytes())
    old,=[s for s in data["streams"] if s["ell"]==ell and s["start"]==start]
    n,nt,beta,seed=[old[k] for k in ("n","nt","beta","seed")]
    shape=(nt,n,n,n)
    rng=np.random.default_rng(seed)
    obs=np.random.default_rng(seed+10000)
    U=rng.normal(size=(4,*shape,4)) if start=="hot" else np.broadcast_to(ID,(4,*shape,4)).copy()
    U/=np.linalg.norm(U,axis=-1,keepdims=True)
    parity=np.indices(shape).sum(0)%2
    q=bands(ell,n)
    trial=response_weights(ell,n,nt,q,[ell,2*ell])
    results=[]
    for sweep in range(1,73):
        ym.sweep(U,beta,rng,[parity==0,parity==1],0)
        if sweep<=32 or sweep%4:continue
        before=old["readings"][len(results)]
        assert before["sweep"]==sweep
        anchors=obs.integers(shape,size=(16,4))
        dirs=obs.normal(size=(16,5,3))
        dirs/=np.linalg.norm(dirs,axis=-1,keepdims=True)
        dirs=np.concatenate((dirs,-dirs),axis=1)
        g=source(U,anchors,beta,dirs,ell)[1]
        origins=[]
        for i,previous in enumerate(before["origins"]):
            assert previous["anchor"]==anchors[i].tolist()
            raw,local=cut(U,anchors[i],ell,q,beta,dirs[i],g[i],trial)
            assert abs(g[i].mean()-previous["g"])<2e-14 and abs(raw-previous["raw"])<2e-14
            origins.append(dict(anchor=anchors[i].tolist(),raw=raw,g=float(g[i].mean()),local=local))
        results.append(dict(sweep=sweep,origins=origins))
    return dict(ell=ell,start=start,seed=seed,n=n,nt=nt,beta=beta,
                trial={str(r):v.tolist() for r,v in trial.items()},readings=results)


if __name__=="__main__":
    result=replay(int(sys.argv[1]),sys.argv[2])
    Path(sys.argv[3]).write_bytes((json.dumps(result,separators=(",",":"))+"\n").encode())
