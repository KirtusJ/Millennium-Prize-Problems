"""Endpoint, gauge, independent-line and conditional-transfer controls."""
from integrate import *
from itertools import product


def finite_product():
    rng=np.random.default_rng(489435);n=5
    p=rng.normal(size=(n,4));p/=np.linalg.norm(p,axis=1,keepdims=True)
    h=np.linspace(.57,.91,n);r=(4*h*h-1)/3
    A=rng.normal(size=(n,3));M=rng.normal(size=(n,3,4))
    axis=np.concatenate((np.eye(3),-np.eye(3)))
    samples=np.stack([mul(pi,np.column_stack((np.full(6,c),math.sqrt(1-c*c)*axis))) for pi,c in zip(p,h)])
    v=A[:,None,:]+np.einsum('ija,ika->ikj',M,samples)
    mean=v.mean(1);left=rotate(dag(samples),v).mean(1);diag=(v*v).sum(2).mean(1)
    rows=np.array(list(product(range(6),repeat=n)))
    errors=[]
    for order in (np.arange(n),np.array([3,4,0,1,2])):
        prefix=np.broadcast_to(ID,(len(rows),4));vec=np.zeros((len(rows),3))
        for x in order:
            vec+=rotate(prefix,v[x,rows[:,x]])
            prefix=mul(prefix,samples[x,rows[:,x]])
        exact=float(np.sum(vec**2,axis=1).mean())
        error=abs(fold(order,mean,left,diag,p,r)-exact)
        assert error<2e-13
        errors.append(error)
    return dict(exact_assignments=int(len(rows)),product_errors=errors)


def check():
    rng=np.random.default_rng(403989)
    results=[]
    for ell,n in [(2,14),(4,28)]:
        nt=2*ell;shape=(nt,n,n,n);beta=3.4
        U=rng.normal(size=(4,*shape,4));U/=np.linalg.norm(U,axis=-1,keepdims=True)
        pt=np.array([nt-1,n-2,n-3,n-1]);time=(pt[0]+ell//2)%nt
        q=bands(ell,n);angles=rng.normal(size=(1,5,3));angles/=np.linalg.norm(angles,axis=-1,keepdims=True)
        base=observables(U,pt,ell,q,beta,ym.staple(U,1,range(4)))
        f0=source(U,pt[None],beta,angles,ell)
        V=U.copy();replacement=rng.normal(size=(n,4));replacement/=np.linalg.norm(replacement,axis=1,keepdims=True)
        V[1,time,:,pt[2],pt[3]]=replacement
        new=observables(V,pt,ell,q,beta,ym.staple(V,1,range(4)))
        keys=["low","high","cross","short_cross","full","winding_adjoint_product"]
        resamp=max(abs(base[k]-new[k]) for k in keys)
        assert np.array_equal(f0,source(V,pt[None],beta,angles,ell))
        g=rng.normal(size=(*shape,4));g/=np.linalg.norm(g,axis=-1,keepdims=True)
        V=np.stack([product3(g,U[i],dag(np.roll(g,-1,axis=i))) for i in range(4)])
        new=observables(V,pt,ell,q,beta,ym.staple(V,1,range(4)))
        gauge=max(abs(new[k]-base[k]) for k in base)
        assert resamp<2e-13 and gauge<2e-13
        results.append(dict(ell=ell,n=n,conditional_error=float(resamp),gauge_error=float(gauge)))
    n=6;st=np.broadcast_to(ID,(n,4))*np.array([0.,.02,2.,5.,13.,21.])[:,None]
    A=rng.normal(size=(n,3));M=rng.normal(size=(n,3,4))
    got=link_moments(st,1.,A,M);high=link_moments(st,1.,A,M,88)
    err=max(np.max(abs(a-b)) for a,b in zip(got,high))
    assert err<1e-12
    assert np.all(got[-1] >= -1e-13) and np.all(got[-1]<=st[:,0]/(4+st[:,0])+1e-13)
    return dict(endpoints=finite_product(),torus=results,angular_order_error=float(err))


if __name__=="__main__":
    print(json.dumps(check(),indent=2))
