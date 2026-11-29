"""Use the unmodified periodic band on a pinned open cavity, and test variational comparisons."""
from refinement import np, bands, ym, cut_vector, ID
from boundary_controls import Cube
from controls import wave
from witness import band, reading
import math,json


def run(n,p,ell,H,k):
    cube=Cube(H,H);v0=1; axis=np.arange(n)
    fac=wave(ell,n)
    def spatial(pt):
        return math.prod(row[(x-v0)%n] for row,x in zip(fac,pt[1:]))
    lower=np.zeros((len(cube.edges),1)); free_trial=lower.copy(); wall_trial=lower.copy()
    for i,(x,mu) in enumerate(cube.edges):
        if mu!=1:continue
        val=spatial(x);t=x[0]
        lower[i,0]=val*(t==0)
        free_trial[i,0]=val*max(0.,1-abs(t-k)/k)
        wall_trial[i,0]=val*max(0.,1-t/k)
    Q,_=np.linalg.qr(cube.D,mode="reduced")
    raw=cube.curl(lower)[:,0]; harmonic=raw-Q@(Q.T@raw)
    q=np.zeros(len(cube.faces)); coef=bands(ell,n)
    for i,(x,mu,nu) in enumerate(cube.faces):
        if x[0]==k and mu==1 and nu in (2,3):
            q[i]=coef[nu-2][tuple((z-v0)%n for z in x[1:])]
    v=float(np.sum((Q.T@q)**2));J=float(harmonic@harmonic);b=float(q@harmonic)
    free=cube.curl(free_trial)[:,0];wall=cube.curl(wall_trial)[:,0]
    vmin=float((q@free)**2/(free@free));Jmax=float(wall@wall)
    vmax=reading(ell,2*k,n,p)["v"]
    idx=band(ell,n)
    modes=np.fft.fft(fac);power=np.abs(modes[0,idx][:,None,None]*modes[1,idx][None,:,None]*modes[2,idx][None,None,:])**2
    lam=4*np.sin(np.pi*axis[idx]/n)**2
    trans=lam[None,:,None]+lam[None,None,:];tot=lam[:,None,None]+trans
    omega=2*np.arcsinh(np.sqrt(tot)/2)
    Jmin=float(np.sum(power*trans/tot*(tot/2+np.sinh(omega)/np.tanh(H*omega)))/n**3)
    assert 0<vmin<=v<=vmax and 0<Jmin<=J<=Jmax and b*b<=v*Jmax
    assert abs(q@wall)<2e-14
    def langevin(x):return 1/math.tanh(x)-1/x
    lo,hi=.0001,10.
    for _ in range(55):
        a=(lo+hi)/2
        if 2*a*langevin(J*a)>1:hi=a
        else:lo=a
    a=(lo+hi)/2;z,weights=np.polynomial.legendre.leggauss(64)
    tilt=weights*np.exp(-a*J*z)
    delta=b*b*(tilt@(1+2*a*z))/tilt.sum()
    normalized=delta/math.sqrt(6*v*v+4*a*a*b*b*v)
    assert abs(normalized)<1e-13
    return dict(n=n,p=p,ell=ell,cavity_side=H,cut=k,source_offset=v0,J=J,b=b,v=v,
                min_J=Jmin,max_J=Jmax,min_v=vmin,max_v=vmax,screening_amplitude=a,at_screening=normalized)


def wrap():
    n,p,H,ell=14,8,4,2
    cube=Cube(H,H); shape=np.array([p,n,n,n]); base=np.array([p-2,n-2,n-2,n-2])
    root=(base+np.array([0,1,1,1]))%shape; rng=np.random.default_rng(591117)
    A=np.zeros((len(cube.edges),3)); A[cube.free]=rng.normal(size=(len(cube.free),3))
    disp=np.zeros_like(A)
    for i,(x,mu) in enumerate(cube.edges):
        if mu==1 and x[0]==0 and 1<=x[1]<=2 and x[2:]==(2,2):
            A[i]=[.4,0,0];disp[i]=[0,1,0]
    def embedded(array,scale):
        U=np.broadcast_to(ID,(4,p,n,n,n,4)).copy()
        for (x,mu),val in zip(cube.edges,ym.qexp(scale*array)):
            U[(mu,*((base+x)%shape))]=val
        return U
    step=.25
    U=embedded(A,step); V=embedded(A+disp,step)
    from itertools import combinations
    diff=[ym.plaq_field(V,i,j)[...,0]-ym.plaq_field(U,i,j)[...,0] for i,j in combinations(range(4),2)]
    global_delta=sum(z.sum() for z in diff)
    outward=sum(z[(root[0]-1)%p].sum() for z in diff[:3])
    inside=(cube.products(ym.qexp(step*(A+disp)))[:,0]-cube.products(ym.qexp(step*A))[:,0]).sum()
    assert abs(global_delta-outward-inside)<2e-13 and abs(outward)>1e-4
    k=1; q=bands(ell,n);cur=cube.curl(A); baseline=np.zeros(3)
    for i,(x,mu,nu) in enumerate(cube.faces):
        if x[0]==k and mu==1 and nu in (2,3):
            baseline+=q[nu-2][tuple((v-1)%n for v in x[1:])]*cur[i]
    eps=1e-5
    actual=cut_vector(embedded(A,eps),root,k,q)/eps
    # Symmetric derivative removes the first nonlinear correction.
    reverse=cut_vector(embedded(A,-eps),root,k,q)/(-eps)
    err=np.linalg.norm((actual+reverse)/2-baseline)
    assert err<2e-10 and np.linalg.norm(baseline)>1e-4
    return dict(periodic_action_difference=float(global_delta),outward_temporal=float(outward),
                cube_action_difference=float(inside),middle_tree_derivative_error=float(err))


if __name__=="__main__":
    print(json.dumps(dict(projectors=[run(n,8,2,4,k) for n in (14,20) for k in (1,2)],
                          wrapped_cavity=wrap()),indent=2))
