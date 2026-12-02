"""Test the actual cut stencil, periodic seam, quaternion moments and conditional independence."""
from cut_average import *
from numpy.polynomial.legendre import leggauss


def check():
    rng=np.random.default_rng(40021)
    out=[]
    for ell,n,nt in [(2,14,4),(4,28,8)]:
        shape=(nt,n,n,n)
        U=rng.normal(size=(4,*shape,4));U/=np.linalg.norm(U,axis=-1,keepdims=True)
        anchor=np.array([nt-1,n-2,n-1,n-3])
        time=(anchor[0]+ell//2)%nt
        beta=3.4;q=bands(ell,n);st=ym.staple(U,1,range(4))
        dirs=rng.normal(size=(1,3,3));dirs/=np.linalg.norm(dirs,axis=-1,keepdims=True)
        original=source(U,anchor[None],beta,dirs,ell)
        for parity in (0,1):
            row,(idx,h,M,p)=cut_data(U,anchor,ell,q,beta,st,parity)
            v=cut_vector(U,anchor,ell//2,q)
            assert abs(beta*(v@v)-row["F"])<1e-13
            at=tuple((i+r)%n for i,r in zip(idx,anchor[1:]))
            V=U.copy()
            replace=rng.normal(size=(len(at[0]),4))
            replace/=np.linalg.norm(replace,axis=1,keepdims=True)
            V[(1,time,*at)]=replace
            predicted=h+np.einsum("ija,ia->j",M,replace)
            err=np.linalg.norm(predicted-cut_vector(V,anchor,ell//2,q))
            other=source(V,anchor[None],beta,dirs,ell)
            st2=ym.staple(V,1,range(4))
            outside=np.max(abs(st2[(time,*at)]-st[(time,*at)]))
            assert err<3e-14 and outside==0 and np.array_equal(other,original)
            repeated,_=cut_data(V,anchor,ell,q,beta,st2,parity)
            assert abs(row["mean2"]-repeated["mean2"])<2e-14
            gauge=rng.normal(size=(*shape,4));gauge/=np.linalg.norm(gauge,axis=-1,keepdims=True)
            rotated=np.stack([product3(gauge,U[i],dag(np.roll(gauge,-1,axis=i))) for i in range(4)])
            gr,_=cut_data(rotated,anchor,ell,q,beta,ym.staple(rotated,1,range(4)),parity)
            gauge_error=max(abs(row[name]-gr[name]) for name in row)
            assert gauge_error<3e-13
            # Independently build the reverse connector from the negative end of the circle.
            nroot=np.array(anchor[1:]);line=ID.copy();xmid=(n+ell)//2
            for x in range(n-1,xmid-1,-1):
                xyz=(nroot+np.array([x,0,0]))%n
                line=mul(line,dag(U[(1,time,*xyz)]))
            full=ID.copy();at_mid=None
            for x in range(n):
                if x==xmid:at_mid=full.copy()
                xyz=(nroot+np.array([x,0,0]))%n
                full=mul(full,U[(1,time,*xyz)])
            connector_error=float(np.linalg.norm(mul(full,line)-at_mid))
            assert connector_error<3e-14
            out.append(dict(ell=ell,parity=parity,sites=len(p),cut_error=float(err),
                            conditional_staple_change=float(outside),source_change=0.,
                            gauge_error=gauge_error,connector_error=connector_error))
    nodes,weights=leggauss(96);angle=np.pi*(1+nodes)/2
    param=np.array([0.,.01,1.,8.,21.])
    pole,m,a=rotation_moments(param[:,None]*ID[None,:],1.)
    for t,mean,perp in zip(param,m,a):
        weight=weights*np.sin(angle)**2*np.exp(t*np.cos(angle))
        assert abs(weight@np.cos(angle)/weight.sum()-mean)<3e-14
        assert abs(weight@(np.sin(angle)**2/3)/weight.sum()-perp)<3e-14
    return dict(stencil=out,bessel_quadrature_orders=[96],concentrations=param.tolist())


if __name__=="__main__":
    print(json.dumps(check(),indent=2))
