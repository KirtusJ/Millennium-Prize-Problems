"""Double the wave and all periods at the matched 5/10 bare couplings. One transverse parity is integrated."""
from pilot import np, ym, ID, UNIT, product3, mul, dag, z, cut_vector, weights
from controls import wave
from witness import band
import math
import json
import sys


def angular(O,I,u,s,beta,order):
    """Azimuth-integrated numerator. I may depend on the common direction."""
    nodes,mass=np.polynomial.legendre.leggauss(order)
    r=(np.pi/2*(1+nodes))[None,None,:,None]
    v=nodes[None,None,None,:]
    sr=np.sin(r)
    R=np.sqrt(r*r+2*r*s*v+s*s); sinc=np.sinc(R/np.pi)
    op=np.sum(O[...,1:]*u,axis=-1)[...,None,None]
    ip=np.sum(I[...,1:]*u,axis=-1)[...,None,None]
    Bdot=-sr*op-r*sinc*ip
    def norm2(a):return np.sum(a*a,axis=-1)[...,None,None]
    o,i=O[...,1:],I[...,1:]
    B2=sr**2*norm2(o)+(r*sinc)**2*norm2(i)+2*sr*r*sinc*np.sum(o*i,axis=-1)[...,None,None]
    C=np.cos(r)*O[...,0,None,None]+np.cos(R)*I[...,0,None,None]-s*sinc*ip
    mass2=(mass[:,None]*mass[None,:]/2)*sr**2
    return np.sum(mass2*np.exp(beta*(C+v*Bdot))*np.i0(beta*np.sqrt(np.maximum(0.,(1-v*v)*(B2-Bdot**2)))),axis=(-1,-2))


def source(U,anchors,beta,u,ell,order=22,parity=0):
    dims=np.array(U.shape[1:-1])
    def link(mu,p):
        return U[(mu,*((anchors+p)%dims).T)][:,None,:]
    tree={(0,0,0):np.broadcast_to(ID,(len(anchors),1,4))}
    def gauge(x,y,z_):
        key=(x,y,z_)
        if key not in tree:
            mu=3 if z_ else 2 if y else 1
            prev=list(key);prev[mu-1]-=1
            tree[key]=mul(gauge(*prev),link(mu,np.array((0,*prev))))
        return tree[key]
    sites=[(x,y,z_) for x in range(ell) for y in range(1,ell) for z_ in range(1,ell)]
    shifted={}
    for x,y,z_ in sites:
        g,h=gauge(x,y,z_),gauge(x+1,y,z_)
        p=np.array([0,x,y,z_])
        old=product3(g,link(1,p),dag(h))
        v=old[...,1:]; length=np.linalg.norm(v,axis=-1,keepdims=True)
        Y=v*np.arctan2(length,old[...,:1])/np.where(length>0,length,1)
        s=2*math.sin(math.pi*y/ell)*math.sin(math.pi*z_/ell)/(ell*math.sqrt(beta))
        moved=product3(dag(g),ym.qexp(Y+s*u),h)
        shifted[tuple(p)]=(moved,s,(y+z_)%2==parity)
    raw=np.zeros(u.shape[:2]);logavg=np.zeros_like(raw)
    for x,y,z_ in sites:
        p=np.array([0,x,y,z_])
        old=link(1,p)
        moved,s,integrate=shifted[tuple(p)]
        inside=product3(link(0,p+UNIT[1]),dag(link(1,p+UNIT[0])),dag(link(0,p)))
        changed=inside.copy()
        q=p-UNIT[0]
        outside=product3(dag(link(0,q+UNIT[1])),dag(link(1,q)),link(0,q))
        for nu in (2,3):
            for sign in (-1,1):
                q=p+sign*UNIT[nu]
                neighbor=shifted.get(tuple(q))
                if not integrate and neighbor is not None:
                    continue  # the updated plaquette belongs to the integrated neighbor
                if sign==1:
                    l,r=link(nu,p+UNIT[1]),dag(link(nu,p))
                else:
                    l,r=dag(link(nu,q+UNIT[1])),link(nu,q)
                staple=product3(l,dag(link(1,q)),r)
                inside=inside+staple
                changed=changed+(product3(l,dag(neighbor[0]),r) if neighbor is not None else staple)
        delta=beta*(mul(moved,changed)[...,0]-mul(old,inside)[...,0])
        raw+=delta
        if integrate:
            g,h=gauge(x,y,z_),gauge(x+1,y,z_)
            O,I=[product3(h,mat,dag(g)) for mat in (outside,changed)]
            integ=angular(O,I,u,s,beta,order)
            normal=z(beta*np.linalg.norm(outside+inside,axis=-1))
            logavg+=np.log(integ/normal)
        else:
            logavg+=delta
    return np.stack([np.exp(raw),np.exp(logavg)])


def bands(ell,n):
    fac=wave(ell,n); idx=band(ell,n); parts=[]
    for row in fac:
        hat=np.fft.fft(row); kept=np.zeros_like(hat);kept[idx]=hat[idx]
        parts.append(np.fft.ifft(kept).real)
    psi=parts[0][:,None,None]*parts[1][None,:,None]*parts[2][None,None,:]
    return [psi-np.roll(psi,-1,axis=j) for j in (1,2)]


def run(ell,start):
    nt,n=2*ell,7*ell
    beta={2:3.196581051,4:3.493705679}[ell]
    shape=(nt,n,n,n);seed=494074+ell*10+int(start=="hot")
    rng,obs=np.random.default_rng(seed),np.random.default_rng(seed+10000)
    U=rng.normal(size=(4,*shape,4)) if start=="hot" else np.broadcast_to(ID,(4,*shape,4)).copy()
    U/=np.linalg.norm(U,axis=-1,keepdims=True)
    parity=np.indices(shape).sum(0)%2
    q=bands(ell,n);rows=[]
    for sweep in range(1,45):
        ym.sweep(U,beta,rng,[parity==0,parity==1],0)
        if sweep<=20 or sweep%4:continue
        anchors=obs.integers(shape,size=(12,4))
        dirs=obs.normal(size=(len(anchors),5,3));dirs/=np.linalg.norm(dirs,axis=-1,keepdims=True)
        dirs=np.concatenate((dirs,-dirs),axis=1)
        gs=source(U,anchors,beta,dirs,ell)
        checks={}
        if sweep==24:
            other=source(U,anchors[:2],beta,dirs[:2],ell,order=36,parity=1)
            high=source(U,anchors[:2],beta,dirs[:2],ell,order=36)
            np.testing.assert_allclose(other[0],high[0],rtol=2e-12,atol=0)
            checks["parity_direct_error"]=float(np.max(abs(other[0]/high[0]-1)))
            checks["quadrature_error"]=float(np.max(abs(gs[1,:2]/high[1]-1)))
            assert checks["quadrature_error"]<2e-6
            if ell==2:
                small=weights(U,anchors[:2],beta,dirs[:2],order=36)
                np.testing.assert_allclose(high,small[:2],rtol=2e-12,atol=0)
        G=gs.mean(axis=2)
        X=np.array([cut_vector(U,a,ell//2,q) for a in anchors])
        F=beta*np.einsum("ij,ij->i",X,X)
        time_line=np.broadcast_to(ID,(len(anchors),4))
        for step in range(ell//2):
            at=(anchors+step*UNIT[0])%np.array(shape)
            time_line=mul(time_line,U[(0,*at.T)])
        root_vec=product3(time_line,np.column_stack((np.zeros(len(X)),X)),dag(time_line))[:,1:]
        proj=math.sqrt(beta)*np.sum(dirs*root_vec[:,None,:],axis=-1)
        rows.append(dict(sweep=sweep,F=float(F.mean()),F2=float(np.mean(F*F)),
                         G=G.mean(axis=1).tolist(),GF=(G@F/len(F)).tolist(),
                         Gparallel=(gs*proj).mean(axis=(1,2)).tolist(),
                         Gparallel2=(gs*proj**2).mean(axis=(1,2)).tolist(),checks=checks))
    return dict(ell=ell,temporal=nt,spatial=n,start=start,seed=seed,beta=beta,m=ell,
                calibration_side=5*ell//2,burn=20,stride=4,anchors=12,antipodal_pairs=5,
                quadrature_order=22,band_modes=len(band(ell,n))**3,readings=rows)


if __name__=="__main__":
    print(json.dumps(run(int(sys.argv[1]),sys.argv[2]),indent=2))
