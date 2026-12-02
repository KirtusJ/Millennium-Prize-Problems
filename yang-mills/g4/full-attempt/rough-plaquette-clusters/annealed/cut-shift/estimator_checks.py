"""Independent direct plaquette differences and full Haar quadrature for the conditional estimator."""
from refinement import np,ym,source,angular,ID,mul,dag,product3,bands,cut_vector
import math,json
from itertools import combinations,product


def integral():
    rng=np.random.default_rng(668023)
    O,I=rng.normal(size=(2,4));u=np.array([0.,0.,1.]);s=.51;beta=2.1
    value=angular(O[None,None],I[None,None],u[None,None],s,beta,36).item()
    nodes,weights=np.polynomial.legendre.leggauss(42)
    r=(1+nodes)*np.pi/2
    phi=2*np.pi*np.arange(96)/96
    v=nodes[:,None];side=np.sqrt(1-v*v)
    direction=np.stack(np.broadcast_arrays(side*np.cos(phi),side*np.sin(phi),v),axis=-1)
    x=r[:,None,None,None]*direction[None,:,:,:]
    old=ym.qexp(x);new=ym.qexp(x+s*u)
    integrand=np.exp(beta*(mul(old,O)[...,0]+mul(new,I)[...,0]))
    independent=np.sum((weights*np.sin(r)**2)[:,None]*weights[None,:]*integrand.mean(axis=2))/2
    assert abs(value/independent-1)<4e-13
    return dict(azimuth_integrated=value,full_three_angle=independent)


def block(ell):
    n=ell+3;rng=np.random.default_rng(508114+ell)
    U=rng.normal(size=(4,n,n,n,n,4));U/=np.linalg.norm(U,axis=-1,keepdims=True)
    a=np.array([n-1,1,n-2,0]);u=np.array([1.,-2.,3.])/math.sqrt(14)
    beta=2.7;time=2
    def idx(mu,p):return (mu,*((a+p)%n))
    V=U.copy()
    for x,y,z in product(range(ell),range(1,ell),range(1,ell)):
        def path(end):
            h=ID;at=np.zeros(4,dtype=int)
            for nu,target in zip((1,2,3),end):
                for _ in range(target):
                    h=mul(h,U[idx(nu,at)]);at[nu]+=1
            return h
        g1,g2=path((x,y,z)),path((x+1,y,z));i=idx(1,np.array([0,x,y,z]))
        val=product3(g1,U[i],dag(g2));l=np.linalg.norm(val[1:])
        Y=val[1:]*(math.atan2(l,val[0])/l if l else 0.)
        s=2*math.sin(math.pi*y/ell)*math.sin(math.pi*z/ell)/(ell*math.sqrt(beta))
        V[i]=product3(dag(g1),ym.qexp(Y+s*u),g2)
    accum=0.
    for i,j in combinations(range(4),2):
        dims=np.array([time,ell,ell,ell])+1; dims[[i,j]]-=1
        sl=tuple((a[k]+np.arange(d))%n for k,d in enumerate(dims))
        w=np.ix_(*sl)
        accum+=np.sum(ym.plaq_field(V,i,j)[w][...,0]-ym.plaq_field(U,i,j)[w][...,0])
    values=[source(U,a[None],beta,u[None,None],ell,order=32,parity=k) for k in (0,1)]
    for val in values:assert abs(math.log(val[0,0,0])-beta*accum)<1e-12
    h=rng.normal(size=U[0].shape);h/=np.linalg.norm(h,axis=-1,keepdims=True)
    W=np.stack([product3(h,U[mu],dag(np.roll(h,-1,axis=mu))) for mu in range(4)])
    root=h[tuple(a)];rot=product3(root,np.r_[0.,u],dag(root))[1:]
    gauge=source(W,a[None],beta,rot[None,None],ell,order=32)
    assert np.max(abs(gauge/values[0]-1))<1e-12
    return dict(ell=ell,raw_log_ratio=beta*accum,raw_log_errors=[float(np.log(v[0,0,0])-beta*accum) for v in values],
                gauge_relative_error=float(np.max(abs(gauge/values[0]-1))))


def relative_colour():
    n=14; rng=np.random.default_rng(59049); a=np.array([3,4,n-1,0])
    U=rng.normal(size=(4,4,n,n,n,4));U/=np.linalg.norm(U,axis=-1,keepdims=True)
    h=rng.normal(size=U[0].shape);h/=np.linalg.norm(h,axis=-1,keepdims=True)
    V=np.stack([product3(h,U[i],dag(np.roll(h,-1,axis=i))) for i in range(4)])
    q=bands(2,n); u=np.array([1.,-2.,3.])/math.sqrt(14)
    root=h[tuple(a)]; urot=product3(root,np.r_[0.,u],dag(root))[1:]
    projections=[]
    for links,direction in ((U,u),(V,urot)):
        at=a.copy(); line=ID
        for _ in range(2):
            line=mul(line,links[(0,*at)])
            at[0]=(at[0]+1)%4
        vec=cut_vector(links,a,2,q)
        moved=product3(line,np.r_[0.,vec],dag(line))[1:]
        projections.append([float(direction@moved),float(direction@vec)])
    assert abs(projections[0][0]-projections[1][0])<1e-12
    assert abs(projections[0][1]-projections[1][1])>1e-4
    return dict(temporal_line=[x[0] for x in projections],untransported=[x[1] for x in projections])


if __name__=="__main__":
    print(json.dumps(dict(three_angles=integral(),direct_plaquettes=[block(n) for n in (2,3,4)],
                          relative_colour=relative_colour()),indent=2))
