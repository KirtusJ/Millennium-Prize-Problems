"""Periodic cut precision, a direct real-space pseudoinverse, and physical-scale limits."""
import os
os.environ["OPENBLAS_NUM_THREADS"]="1"
os.environ["OMP_NUM_THREADS"]="1"
import json
import math
import numpy as np


def wave(ell,n):
    u=np.zeros(n);u[:ell]=2/ell
    v=np.zeros(n);v[:ell]=np.sin(np.pi*np.arange(ell)/ell)
    return u,v,v


def cost(ell,n,k,period,cap=None):
    labels=np.rint(np.fft.fftfreq(n)*n).astype(int)
    idx=np.arange(n) if cap is None else np.flatnonzero(abs(labels)<=cap)
    power=[abs(np.fft.fft(a)[idx])**2 for a in wave(ell,n)]
    lam=4*np.sin(np.pi*labels[idx]/n)**2
    perp=lam[:,None]+lam[None,:]
    yz=power[1][:,None]*power[2][None,:]
    h=0.
    for amp,lx in zip(power[0],lam):
        total=lx+perp
        valid=total>0
        w=2*np.arcsinh(np.sqrt(total[valid])/2)
        factor=(-np.expm1(-w))**2/(2*np.sinh(w))
        time=np.exp(-k*w)*(-np.expm1(-(period-2*k-1)*w))
        h+=amp*np.sum(yz[valid]*perp[valid]/total[valid]*factor*time**2/(-np.expm1(-2*period*w)))
    return float(h/n**3)


def cycle(n):
    eye=np.eye(n)
    return 2*eye-np.roll(eye,-1,axis=0)-np.roll(eye,1,axis=0)


def direct():
    ell,n,k,p=2,4,2,8;v=n**3
    eye=np.eye(v).reshape((n,n,n,v))
    dif=[(np.roll(eye,-1,axis=i)-eye).reshape((v,v)) for i in range(3)]
    D=np.zeros((3*v,3*v))
    for row,(i,j) in enumerate(((0,1),(0,2),(1,2))):
        D[row*v:(row+1)*v,i*v:(i+1)*v]=-dif[j]
        D[row*v:(row+1)*v,j*v:(j+1)*v]=dif[i]
    L=sum(d.T@d for d in dif)
    G=np.linalg.pinv(np.kron(cycle(p),np.eye(v))+np.kron(np.eye(p),L),hermitian=True).reshape(p,v,p,v)
    u,f,_=wave(ell,n)
    sheet=(u[:,None,None]*f[None,:,None]*f[None,None,:]).ravel()
    m=D@np.r_[(G[k,:,0,:]-G[k,:,-1,:])@sheet,np.zeros(2*v)]
    C=D@np.kron(np.eye(3),G[k,:,k,:])@D.T
    h=m@np.linalg.pinv(C,hermitian=True)@m
    exact=cost(ell,n,k,p)
    assert abs(h-exact)<1e-14 and h>0
    assert np.max(abs(C@np.linalg.pinv(C,hermitian=True)@m-m))<1e-12
    return dict(real_space=float(h),fourier=exact,rank=int(np.linalg.matrix_rank(C)))


def box(s,p,cap):
    g=np.arange(-cap,cap+1)
    x,y,z=np.meshgrid(g,g,g,indexing="ij");q=2*np.pi*np.sqrt(x*x+y*y+z*z)
    keep=q>0
    q=q[keep];x=x[keep]
    return float(np.sum((1-(2*np.pi*x/q)**2)*q/2*np.exp(-2*s*q)*(-np.expm1(-(p-2*s)*q))**2/(-np.expm1(-2*p*q))))


def far_field(ratio):
    # h divided by (4/pi^6)(rho/t)^4 in the whole-space continuum.
    u,wu=np.polynomial.legendre.leggauss(68);u=(u+1)*16;wu=wu*16
    c,wc=np.polynomial.legendre.leggauss(28)
    phi=np.arange(48)*2*np.pi/48
    angle=np.stack(np.broadcast_arrays(c[:,None],np.sqrt(1-c*c)[:,None]*np.cos(phi),
                                       np.sqrt(1-c*c)[:,None]*np.sin(phi)),axis=-1)
    p=ratio*u[:,None,None,None]*angle
    def uniform(k):return np.sinc(k/(2*np.pi))
    def sine(k):return np.pi/4*(uniform(k-np.pi)+uniform(k+np.pi))
    form=uniform(p[...,0])*sine(p[...,1])*sine(p[...,2])
    angular=np.sum(wc[:,None]*(1-c*c)[:,None]*form**2,axis=(1,2))*3/(4*len(phi))
    return float(np.sum(wu*(8/3)*u**3*np.exp(-2*u)*angular))


if __name__=="__main__":
    limit=box(1/8,1,26)
    assert abs(limit/box(1/8,1,32)-1)<1e-12
    rows=[]
    for n in (32,64,128,256,512,1024):
        ell=4;A=2/math.tan(np.pi/(2*ell))**2
        h=cost(ell,n,n//8,n,cap=32)
        rows.append([n,h*n**4/A**2])
    assert abs(rows[-1][1]/limit-1)<.04 and abs(rows[-1][1]-limit)<abs(rows[0][1]-limit)
    ratios=[(r,far_field(r)) for r in (1,.5,.125)]
    assert all(1-5*r*r/12-1e-12<=v<=1+1e-12 for r,v in ratios)
    print(json.dumps(dict(direct=direct(),fixed_box_limit=limit,normalized_cutoff_rows=rows,far_field=ratios),indent=2))
