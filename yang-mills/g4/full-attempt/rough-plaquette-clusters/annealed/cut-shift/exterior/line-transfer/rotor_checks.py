"""Bounded scalar, coupled-Galerkin, and frozen oscillator product controls."""
from pathlib import Path
import os
os.environ["OPENBLAS_NUM_THREADS"]="1"
os.environ["OMP_NUM_THREADS"]="1"
import numpy as np
import math,json


def scalar_and_fibre(points=85):
    theta=2*np.pi*np.arange(points)/points
    modes=np.fft.fftfreq(points)*points
    kin=np.fft.ifft(modes**2*np.fft.fft(np.eye(points),axis=0).T,axis=1).real
    np.testing.assert_allclose(kin,kin.T,atol=2e-12)
    # One actual equal-frequency charged pair, projected to occupations total <=2.
    # The imposed scalar well amplitude is tunable in this separate control.
    N=16;states=[(x,y) for x in range(3) for y in range(3-x)]
    dim=len(states);ref=2*N*math.sin(2*np.pi/N)
    charge=np.zeros((dim,dim),dtype=complex)
    for j,(x,y) in enumerate(states):
        if x:charge[states.index((x-1,y+1)),j]=1j*math.sqrt(x*(y+1))
        if y:charge[states.index((x+1,y-1)),j]=-1j*math.sqrt(y*(x+1))
    eig,vec=np.linalg.eigh(charge)
    neutral=vec[:,abs(eig)<1e-10]
    def pair(f):
        w=2*N*math.sin(np.pi*(2-f)/N)
        H=np.diag([(.5*(ref+w*w/ref))*(x+y+1)-w for x,y in states])
        for j,(x,y) in enumerate(states):
            for k,m in [((x+2,y),x),((x,y+2),y)]:
                if k in states:
                    i=states.index(k);H[i,j]=H[j,i]=(w*w/ref-ref)*math.sqrt((m+1)*(m+2))/4
        assert np.linalg.norm(H@charge-charge@H)<1e-12
        return H
    def values(H):
        return np.linalg.eigvalsh(H)
    def trace(E,t):return np.exp(-t*E).sum()
    def project(H,sector):return neutral.conj().T@H@neutral if sector else H
    output=[]
    for sector in (False,True):
        blocks=[project(pair((1+math.sin(th))/4),sector) for th in theta]
        t=.35
        limiting=[sum(trace(values(project(pair(f),sector)),s) for f in (0.,.5)) for s in (t,2*t)]
        errors=[]
        for v in (16.,256.,4096.):
            S=kin+np.diag(v*np.cos(theta)**2)
            e=values(S);D=len(blocks[0])
            H=np.kron(S,np.eye(D)).astype(complex)
            for i,h in enumerate(blocks):
                at=slice(D*i,D*(i+1));H[at,at]+=h
            levels=values(H)-e[0]
            Z=[float(trace(levels,s)) for s in (t,2*t)]
            errors.append(max(abs(Z[k]/limiting[k]-1) for k in (0,1)))
            output.append(dict(v=v,sector="neutral" if sector else "all",normalized=Z,
                               frozen_limit=limiting,relative_error=errors[-1],
                               scalar_doublet=float(e[1]-e[0]),inverse_purity=Z[0]**2/Z[1]))
        assert errors[-1]<.025 and errors[-1]<errors[0]
    return output


def frozen(alpha,t,radius,angles):
    axis=np.arange(-radius,radius+1)
    x,y=np.meshgrid(axis,axis,indexing='ij');keep=np.maximum(abs(x),abs(y))>=2
    x,y=x[keep],y[keep]
    neutral=np.exp(-2*np.pi*t*np.hypot(x,y))
    loc=np.exp(-2*np.pi*t*np.hypot(x+alpha,y))
    log_neutral=-2*np.log1p(-neutral).sum()
    cos=np.cos(2*np.pi*np.arange(angles)/angles)
    log_twist=log_neutral-2*np.sum(np.log1p(loc[:,None]**2-2*loc[:,None]*cos),axis=0)
    return np.array([np.exp(log_twist[0]),np.exp(log_twist).mean()])


def product_comparison():
    rows=[]
    for t in (.25,.5,1.):
        def z(s,r,p):return sum(frozen(alpha,s,r,p) for alpha in (0.,.5))
        def gamma(r,p):return z(t,r,p)**2/z(2*t,r,p)
        a,b=gamma(16,64),gamma(24,128)
        assert np.all(b>2) and np.max(abs(a/b-1))<3e-8
        rows.append(dict(T_over_L=t,unrestricted=float(b[0]),charge_zero=float(b[1]),
                         mesh_check=float(np.max(abs(a/b-1)))))
    return rows


def metric():
    out=[]
    for N in (16,32,64,128,256):
        k=np.arange(-N//2,N//2);x,y=np.meshgrid(k,k);s=np.maximum(abs(x),abs(y))>=2
        def B(alpha):
            # Both spatial copies and the minus branch by conjugacy; centered Nyquist uses periodicity.
            a=np.pi*(x[s]+alpha)/N;b=np.pi*y[s]/N
            return float(4*np.sum(((np.pi/N)*np.sin(a)*np.cos(a)/(np.sin(a)**2+np.sin(b)**2))**2))
        out.append((N,B(0.),B(.5)))
    assert all(b[1]>a[1] for a,b in zip(out,out[1:]))
    return out


if __name__=='__main__':
    print(json.dumps(dict(metric=metric(),coupled_control=scalar_and_fibre(),
                          limiting_products=product_comparison()),indent=2))
