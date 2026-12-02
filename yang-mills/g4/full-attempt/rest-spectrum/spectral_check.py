"""Independent tensor, time-difference, cutoff and small-energy checks."""
import json
import math
import numpy as np


def angular_check():
    rng=np.random.default_rng(60321)
    err=0.
    for _ in range(128):
        p=rng.uniform(-np.pi,np.pi,3)
        u=rng.normal(size=3)
        d=2*np.sin(p/2)
        c=np.cos(p/2)
        m=np.diag([c[(i+1)%3]*c[(i+2)%3] for i in range(3)])
        ell=d@d
        proj=np.eye(3)-np.outer(d,d)/ell
        propagator=np.sqrt(ell/(ell+4))*proj
        a=m@(1j*np.cross(np.eye(3),u*np.sin(p)))@m
        direct=(2*np.trace(propagator@a@propagator@a)).real
        formula=4*np.prod(c*c)*(u@(np.sin(p)**2))**2/(ell+4)
        err=max(err,abs(direct-formula))
    assert err<1e-12
    return err


def grid(n):
    p=2*np.pi*np.indices((n,n,n))/n
    c=np.prod(np.cos(p/2)**2,axis=0)
    ell=np.sum(4*np.sin(p/2)**2,axis=0)
    om=2*np.arcsinh(np.sqrt(ell)/2)
    r=np.exp(-2*om)
    deriv=np.sin(p)**2
    w=4*c*np.sum(deriv,axis=0)**2/(ell+4)
    gram=np.array([[np.mean(4*c*di*dj/(ell+4)) for di in deriv] for dj in deriv])
    # Remove harmonic potential. It gives zero to both curvature probes.
    k=2*c/(ell+4)
    k[0,0,0]=0
    def half(j):
        return float(np.mean(k*(np.exp(-2*abs(j)*om)+np.exp(-(abs(j-1)+abs(j+1))*om))))
    def charge(j):
        return (2*half(j)-half(j-1)-half(j+1))/4
    for j in range(2,7):
        assert abs(charge(j)+np.mean(c*ell*r**j))<1e-12
    inv=np.divide(c*ell*r*r,1-r,out=np.zeros_like(ell),where=ell>0)
    assert abs(charge(0)+2*charge(1)-2*np.mean(inv))<1e-12
    return dict(n=n,magnetic_contact=float(w.mean()),magnetic_gram=np.linalg.eigvalsh(gram).tolist(),
                charge_contacts=[charge(0),charge(1)],charge_state_norm=-charge(2),
                inverse_moment=float(np.mean(inv)))


def soft(h):
    # Small sublevel set is star-shaped. Solve 2 omega(radius*direction)=h on each ray.
    node,weight=np.polynomial.legendre.leggauss(24)
    z=node[:,None]
    phi=np.pi*(1+node[None,:])
    dirs=np.array(np.broadcast_arrays(np.sqrt(1-z*z)*np.cos(phi),
                  np.sqrt(1-z*z)*np.sin(phi),z))
    lo=np.zeros(z.shape[:1]+phi.shape[1:]); hi=np.ones_like(lo)*h
    for _ in range(50):
        mid=(lo+hi)/2
        ell=np.sum(4*np.sin(dirs*mid/2)**2,axis=0)
        inside=4*np.arcsinh(np.sqrt(ell)/2)<h
        lo=np.where(inside,mid,lo)
        hi=np.where(inside,hi,mid)
    radius=lo[:,:,None]*(1+node)/2
    p=dirs[:,:,:,None]*radius
    ell=np.sum(4*np.sin(p/2)**2,axis=0)
    c=np.prod(np.cos(p/2)**2,axis=0)
    omega=2*np.arcsinh(np.sqrt(ell)/2)
    dm=radius**2*lo[:,:,None]*weight/2*weight[:,None,None]*weight[None,:,None]*np.pi/(2*np.pi)**3
    W=4*c*np.sum(np.sin(p)**2,axis=0)**2/(ell+4)
    return [h,float(np.sum(W*dm)*1792*np.pi**2/h**7),
            float(np.sum(c*ell*np.exp(-4*omega)*dm)*320*np.pi**2/h**5)]


if __name__=='__main__':
    rows=[soft(h) for h in (0.4,0.1,0.025,0.00625)]
    assert abs(rows[-1][1]-1)<0.001 and abs(rows[-1][2]-1)<0.015
    print(json.dumps(dict(wick_error=angular_check(),grids=[grid(n) for n in (12,24,48)],
                          soft_ratios=rows)))
