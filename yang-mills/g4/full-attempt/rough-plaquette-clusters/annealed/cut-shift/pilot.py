"""One-face and middle-slice measurements on two finite, scale-calibrated Wilson tori."""
import os
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["OMP_NUM_THREADS"] = "1"
import json
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent))
from controls import wave
from witness import band
from wilson_pilot import np, ym, ID, UNIT, product3, mul, dag

CAL = {8: 3.399810242, 10: 3.493705679}


def z(t):
    """Normalized Haar integral of exp(t Re U); production t < 22."""
    term = np.ones_like(t)
    total = term.copy()
    for k in range(1, 61):
        term = term*(t*t/(4*k*(k+1)))
        total += term
    return total


def weights(U, anchors, beta, directions, order=22, source=1.):
    shape = np.array(U.shape[1:-1])
    def link(mu, offset):
        return U[(mu, *((anchors+offset) % shape).T)]
    paths = []
    line = ID
    for x in range(3):
        off = x*UNIT[1]
        paths.append(product3(line,link(2,off),link(3,off+UNIT[2])))
        line = mul(line,link(1,off))
    nodes, mass = np.polynomial.legendre.leggauss(order)
    r = (np.pi/2*(1+nodes))[None,None,:,None]
    v = nodes[None,None,None,:]
    sr,cr = np.sin(r), np.cos(r)
    measure = (mass[:,None]*mass[None,:]/2)*np.sin(r)**2
    s = source/np.sqrt(beta)
    rad = np.sqrt(r*r+2*r*s*v+s*s)
    sinc = np.sinc(rad/np.pi)
    raw = np.zeros(directions.shape[:2])
    integrated = np.ones_like(raw)
    left = np.ones_like(raw)
    for x in range(2):
        off=x*UNIT[1]+UNIT[2]+UNIT[3]
        old=product3(paths[x],link(1,off),dag(paths[x+1]))
        inside=np.zeros_like(old)
        for nu in (0,2,3):
            inside+=product3(link(nu,off+UNIT[1]),dag(link(1,off+UNIT[nu])),dag(link(nu,off)))
            q=off-UNIT[nu]
            back=product3(dag(link(nu,q+UNIT[1])),dag(link(1,q)),link(nu,q))
            if nu==0:
                outside=back
            else:
                inside+=back
        O,I=[product3(paths[x+1],st,dag(paths[x])) for st in (outside,inside)]
        size=np.linalg.norm(old[:,1:],axis=1,keepdims=True)
        Y=old[:,1:]*np.arctan2(size,old[:,:1])/np.where(size>0,size,1)
        moved=ym.qexp(Y[:,None,:]+s*directions)
        raw+=beta*mul(moved-old[:,None,:],I[:,None,:])[...,0]
        norm=z(beta*np.linalg.norm(I+O,axis=-1,keepdims=True))
        left*=z(beta*np.linalg.norm(I[:,None,:]+mul(O[:,None,:],ym.qexp(-s*directions)),axis=-1))/norm
        def scalar(w):
            return w[:,None,None,None]
        UO=np.sum(directions*O[:,None,1:],axis=-1)[:,:,None,None]
        UI=np.sum(directions*I[:,None,1:],axis=-1)[:,:,None,None]
        bp=-sr*UO-r*sinc*UI
        length2=(sr*sr*scalar(np.sum(O[:,1:]**2,axis=1))
                 +(r*sinc)**2*scalar(np.sum(I[:,1:]**2,axis=1))
                 +2*sr*r*sinc*scalar(np.sum(I[:,1:]*O[:,1:],axis=1)))
        intercept=cr*scalar(O[:,0])+np.cos(rad)*scalar(I[:,0])-s*sinc*UI
        transverse=np.sqrt(np.maximum(0.,(1-v*v)*(length2-bp*bp)))
        angular=np.exp(beta*(intercept+v*bp))*np.i0(beta*transverse)
        integrated*=np.sum(measure*angular,axis=(-1,-2))/norm
    return np.stack((np.exp(raw),integrated,left))


def coeffs(n):
    factors=wave(2,n)
    S=factors[0,:,None,None]*factors[1,None,:,None]*factors[2,None,None,:]
    si=np.fft.fftn(S)
    idx=band(2,n)
    cut=np.zeros_like(si)
    cut[np.ix_(idx,idx,idx)]=si[np.ix_(idx,idx,idx)]
    psi=np.fft.ifftn(cut).real
    return [psi-np.roll(psi,-1,axis=j) for j in (1,2)]


def cut_vector(U, anchor, lag, q):
    """Positive-coordinate tree rooted at the translated spatial source origin."""
    t,*space=anchor
    loc=[np.roll(U[mu,(t+lag)%U.shape[1]],tuple(-int(x) for x in space),axis=(0,1,2)) for mu in (1,2,3)]
    n=len(loc[0])
    g=np.zeros_like(loc[0]); g[0,0,0]=ID
    for i in range(1,n):
        g[i,0,0]=mul(g[i-1,0,0],loc[0][i-1,0,0])
    for j in range(1,n):
        g[:,j,0]=mul(g[:,j-1,0],loc[1][:,j-1,0])
    for k in range(1,n):
        g[:,:,k]=mul(g[:,:,k-1],loc[2][:,:,k-1])
    X=np.zeros(3)
    for j in (1,2):
        curl=mul(mul(loc[0],np.roll(loc[j],-1,axis=0)),
                 dag(mul(loc[j],np.roll(loc[0],-1,axis=j))))
        transported=product3(g,curl,dag(g))[...,1:]
        X+=np.sum(q[j-1][...,None]*transported,axis=(0,1,2))
    return X


def cut_observable(U, anchor, lag, q, beta):
    X=cut_vector(U,anchor,lag,q)
    return beta*float(X@X)


def run(ncal,start):
    n=2*ncal; shape=(ncal,n,n,n); beta=CAL[ncal]
    seed=294042+10*ncal+int(start=="hot")
    dynam,observ=np.random.default_rng(seed),np.random.default_rng(seed+20000)
    U=dynam.normal(size=(4,*shape,4)) if start=="hot" else np.broadcast_to(ID,(4,*shape,4)).copy()
    U/=np.linalg.norm(U,axis=-1,keepdims=True)
    parity=np.indices(shape).sum(0)%2
    q=coeffs(n); rows=[]
    for sweep in range(1,49):
        ym.sweep(U,beta,dynam,[parity==0,parity==1],0)
        if sweep<=24 or sweep%4: continue
        a=observ.integers(shape,size=(24,4))
        d=observ.normal(size=(len(a),6,3)); d/=np.linalg.norm(d,axis=-1,keepdims=True)
        d=np.concatenate((d,-d),axis=1)
        vals=weights(U,a,beta,d)
        comparison=None
        if sweep==28:
            check=weights(U,a[:3],beta,d[:3],order=36)
            comparison=float(np.max(abs(vals[1,:3]/check[1]-1)))
            assert comparison<2e-6, comparison
        G=vals.mean(axis=2)
        for lag in (1,2):
            F=np.array([cut_observable(U,anchor,lag,q,beta) for anchor in a])
            rows.append(dict(sweep=sweep,lag=lag,F=float(F.mean()),F2=float((F*F).mean()),
                             G=G.mean(axis=1).tolist(),GF=(G@F/len(F)).tolist(),
                             quadrature_crosscheck=comparison))
    return dict(seed=seed,start=start,spatial=n,temporal=ncal,beta=beta,ell=2,band_modes=len(band(2,n))**3,
                streams_per_coupling=2,anchors_per_reading=24,antipodal_pairs=6,burn=24,stride=4,
                labels=["direct additive","conditionally integrated additive","conditionally integrated left"],
                readings=rows)


def verify():
    rng=np.random.default_rng(298414)
    n=14; shape=(4,n,n,n)
    a=np.array([[0,0,1,2],[1,2,3,4],[3,n-1,n-1,n-1]])
    U=rng.normal(size=(4,*shape,4)); U/=np.linalg.norm(U,axis=-1,keepdims=True)
    d=rng.normal(size=(len(a),6,3)); d/=np.linalg.norm(d,axis=-1,keepdims=True)
    h=rng.normal(size=(*shape,4)); h/=np.linalg.norm(h,axis=-1,keepdims=True)
    V=np.stack([product3(h,U[i],dag(np.roll(h,-1,axis=i))) for i in range(4)])
    h0=h[tuple(a.T)][:,None,:]
    dd=product3(h0,np.concatenate((np.zeros_like(d[...,:1]),d),axis=-1),dag(h0))[...,1:]
    w=weights(U,a,3.4,d,order=32); wg=weights(V,a,3.4,dd,order=32)
    np.testing.assert_allclose(w,wg,rtol=3e-12,atol=0)
    zero=weights(U,a,3.4,d,order=32,source=0.)
    np.testing.assert_allclose(zero,1,rtol=1e-12,atol=0)
    q=coeffs(n)
    f=np.array([cut_observable(U,i,1,q,3.4) for i in a])
    fg=np.array([cut_observable(V,i,1,q,3.4) for i in a])
    np.testing.assert_allclose(f,fg,rtol=1e-12,atol=0)
    return dict(gauge_weights_error=float(np.max(abs(w/wg-1))),gauge_F_error=float(np.max(abs(f/fg-1))),
                zero_source_error=float(np.max(abs(zero-1))),positive_F=f.tolist())


if __name__=="__main__":
    obj=verify() if len(sys.argv)==1 else run(int(sys.argv[1]),sys.argv[2])
    print(json.dumps(obj,indent=2))
