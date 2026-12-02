"""Independent continuum draws and deterministic integration of one actual Wilson update."""
import os
os.environ["OPENBLAS_NUM_THREADS"]="1"
from math import exp, expm1, pi, sqrt
import json
import numpy as np

def response(s,tau):
    A=1+s/6
    x=tau*tau/(4*A)
    factor=1 if x==0 else 2*(-expm1(-x)-x*exp(-x))/x**2
    rho=factor/A**2
    joint=(4-rho*rho)**(-1.5)
    return rho,joint,(joint-1/8)/(3**(-1.5)-1/8)

def draws():
    rng=np.random.default_rng(29371)
    normal=rng.normal(size=(2,40000,3))
    rows=[]
    for s,tau in [(0.,0.),(3.,0.),(0.,2.),(6.,4.)]:
        rho,joint,_=response(s,tau)
        z2=rho*normal[0]+sqrt(max(0.,1-rho*rho))*normal[1]
        pairs=np.exp(-.5*(np.sum(normal[0]**2,axis=1)+np.sum(z2**2,axis=1)))
        se=float(pairs.std(ddof=1)/sqrt(len(pairs)))
        mean=float(pairs.mean())
        assert abs(mean-joint)<5*se
        rows.append(dict(s=s,tau=tau,empirical_joint=mean,analytic_joint=joint,
                         independent_pair_standard_error=se))
    return rows

def conditional(beta,order):
    # Six distinct signed face logarithms aligned here in a fixed plane, U_old=1.
    vectors=np.array([[1.,.4,0.],[-.2,.3,.2],[.8,-.6,0.],[.3,.6,.9],
                      [-.2,.3,.5],[.4,-.3,-.1]])
    radii=np.linalg.norm(vectors,axis=1)/sqrt(beta)
    face_vec=vectors*np.sinc(radii[:,None]/pi)/sqrt(beta)
    target_sum=np.r_[np.cos(radii).sum(),-face_vec.sum(axis=0)]
    kappa=beta*np.linalg.norm(target_sum)
    scalar=target_sum[0]/np.linalg.norm(target_sum)
    sine=np.linalg.norm(target_sum[1:])/np.linalg.norm(target_sum)
    # Use the mode's axis as coordinate 3. Old score has opposite sign here.
    desired=sqrt(beta)*np.linalg.norm(face_vec.sum(axis=0))/6
    t,wt=np.polynomial.legendre.leggauss(order)
    end=min(16.,pi*sqrt(kappa))
    theta=(1+t)*end/(2*sqrt(kappa))
    mass=wt*np.sin(theta)**2*np.exp(-2*kappa*np.sin(theta/2)**2)
    mass/=mass.sum()
    z,wz=t,wt/2
    ct,st=np.cos(theta)[:,None],np.sin(theta)[:,None]
    real=ct*scalar-st*z[None,:]*sine
    axial=ct*sine+st*z[None,:]*scalar
    plane2=st**2*(1-z[None,:]**2)
    norm=np.sqrt(axial**2+plane2)
    amp=sqrt(beta)*np.arctan2(norm,real)/norm
    def integ(a):
        return float(mass@a@wz)
    mean=integ(amp*axial)
    parallel=integ((amp*axial)**2)-mean**2
    transverse=integ(amp**2*plane2)/2
    return [beta,mean,desired,parallel,transverse]

if __name__=="__main__":
    table=[conditional(b,60) for b in [4.,16.,64.,256.,1024.]]
    last=table[-1]
    assert max(abs(last[1]-last[2]),abs(last[3]-1/6),abs(last[4]-1/6))<.0002
    assert np.max(abs(np.array(conditional(64.,80))-table[2]))<1e-11
    curves=[dict(tau=tau,points=[[s,response(s,tau)[-1]] for s in range(0,25)])
            for tau in [0.,2.,4.]]
    print(json.dumps(dict(seed=29371,independent_pairs_per_setting=40000,
        continuum_control=draws(),wilson_conditional_drift=table,curves=curves),indent=2))
