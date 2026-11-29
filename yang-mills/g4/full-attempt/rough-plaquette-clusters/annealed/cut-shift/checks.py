"""Independent geometry, spherical integration and time-dependent trace checks."""
import json
import math
from pathlib import Path
import sys
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parent.parent))
from controls import wave
from boundary_controls import Cube
from witness import band, reading
from wilson_pilot import ym


def bridge(ell,m):
    box=Cube(ell,m); k=m//2
    wall=np.zeros((len(box.edges),1))
    mid=wall.copy()
    for i,(pt,mu) in enumerate(box.edges):
        t,x,y,z=pt
        if mu==1 and t in (0,k):
            val=2/ell*math.sin(math.pi*y/ell)*math.sin(math.pi*z/ell)
            if t==0: wall[i,0]=val
            else: mid[i,0]=val
    bare=box.curl(wall)[:,0]
    q=box.curl(mid)[:,0]
    for i,(pt,mu,nu) in enumerate(box.faces):
        if pt[0]!=k or mu==0: q[i]=0
    Q,_=np.linalg.qr(box.D,mode="reduced")
    mean=bare-Q@(Q.T@bare)
    J0=mean@mean; b0=q@mean; v0=(Q.T@q)@(Q.T@q)
    lam=8*math.sin(math.pi/(2*ell))**2
    alpha=math.acosh(1+lam/2)
    J=ell*(1+lam-math.sinh((m-1)*alpha)/math.sinh(m*alpha))
    K=ell*math.sinh(alpha)/math.sinh(m*alpha)
    b=ell*lam*math.sinh((m-k)*alpha)/math.sinh(m*alpha)
    v=ell*lam**2*math.sinh(k*alpha)*math.sinh((m-k)*alpha)/(math.sinh(alpha)*math.sinh(m*alpha))
    np.testing.assert_allclose([J0,b0,v0,b0*b0/v0],[J,b,v,K],rtol=5e-13,atol=3e-15)
    angles,weights=np.polynomial.legendre.leggauss(64)
    def shift(a):
        tilted=weights*np.exp(-J*(1+2*a*angles)/2)
        delta=(tilted@(1+2*a*angles))/tilted.sum()
        return K*delta/math.sqrt(6+4*a*a*K)
    lo,hi=0.,1.
    assert shift(lo)>0>shift(hi)
    for _ in range(50):
        center=(lo+hi)/2
        if shift(center)>0: lo=center
        else: hi=center
    return dict(ell=ell,m=m,free_dimension=Q.shape[1],J=J0,b=b0,v=v0,
                standardized_at_zero=shift(0),standardized_at_one=shift(1),
                gaussian_screening_amplitude=(lo+hi)/2)


def band_control(ell,n):
    idx=band(ell,n); factors=wave(ell,n)
    filtered=[]
    for row in factors:
        hat=np.fft.fft(row)
        keep=np.zeros_like(hat);keep[idx]=hat[idx]
        filtered.append(np.fft.ifft(keep).real)
    rx,ry,rz=(ell-1)//2,ell,ell//2
    q=filtered[0][rx]*(filtered[1][ry]-filtered[1][ry+1])*filtered[2][rz]
    assert rz>0 and q>0
    return dict(ell=ell,n=n,retained=len(idx)**3,selected=[rx,ry,rz],ell_squared_q=ell*ell*q)


def oscillator(omega,dt):
    # omega has one row per constant segment and one column per real coordinate.
    x=omega*dt; th=np.tanh(x)
    def step(w,nu,tan):
        return nu*(w+nu*tan)/(nu+w*tan)
    w=omega[0].copy()
    for _ in range(12):
        last=w.copy()
        for nu,tan in zip(omega,th):
            w=step(w,nu,tan)
        if np.max(abs(w-last))<1e-12:break
    start=w.copy(); diff=np.zeros_like(w)
    for nu,tan,arg in zip(omega,th,x):
        diff+=np.log1p((w/nu-1)*(-np.expm1(-2*arg))/2)
        w=step(w,nu,tan)
    np.testing.assert_allclose(start,w,rtol=2e-13,atol=1e-12)
    integ=np.sum(x,axis=0)+diff
    return diff/2,np.exp(-integ)


def trace_controls():
    a,b,dt=1.2,2.8,2.
    loss,M=oscillator(np.array([[a],[b]]),dt)
    tr=float((np.exp(-loss)/(1-M))[0])
    q,r=math.exp(-dt*a),math.exp(-dt*b)
    mehler=2*math.sqrt(a*b)/math.sqrt((a+b)**2*(1-q*q)*(1-r*r)+4*a*b*(q-r)**2)
    assert abs(tr-mehler)<2e-14
    # Independently form the two transfer matrices for the classical ODE.
    mono=np.eye(2)
    for nu in (a,b):
        c,s=math.cosh(dt*nu),math.sinh(dt*nu)
        mono=np.array([[c,s/nu],[nu*s,c]])@mono
    floquet=math.acosh(np.trace(mono)/2)
    assert abs(M[0]-math.exp(-floquet))<1e-15
    # Constant projection onto neutral angular momentum in a two-real-mode orbit.
    twist=np.linspace(0,2*np.pi,2048,endpoint=False)
    u=.42
    assert abs(np.mean(1/(1-2*u*np.cos(twist)+u*u))-1/(1-u*u))<1e-14
    return dict(switched_trace=tr,mehler=mehler,monodromy_multiplier=float(M[0]),cartan_pair=1/(1-u*u))


def loss_run(N,T,kind,count):
    # Two charged branches give identical multisets at each time by reality;
    # count each coordinate from one branch four times (two real, two copies).
    grid=np.arange(-(N-1)//2+int(N%2==0),N//2+1)
    assert len(grid)==N
    n,k=np.meshgrid(grid,grid,indexing="ij"); keep=np.maximum(abs(n),abs(k))>=2
    n,k=n[keep],k[keep]
    t=(np.arange(count)+.5)/count
    if kind=="sine":
        path=.25+.24*np.cos(2*np.pi*t)
    else:
        path=.5*(t>.5)
    # Chunk the momenta to bound RAM at larger cutoffs.
    total=0.; logexc=0.
    for st in range(0,len(n),100):
        x=n[None,st:st+100]+path[:,None]; y=k[None,st:st+100]
        omega=2*N*np.sqrt(np.sin(np.pi*x/N)**2+np.sin(np.pi*y/N)**2)
        D,M=oscillator(omega,T/count)
        total+=4*D.sum(); logexc-=4*np.log1p(-M).sum()
    assert -1e-10<total
    if kind=="sine":
        bound=math.pi**2*(math.pi**2/6-1)*(.24*2*math.pi)**2/(2*T)
    else: bound=None
    return dict(N=N,T=T,path=kind,segments=count,hard_loss=total,
                charged_log_excitation=logexc,smooth_continuous_kinetic_bound=bound)


def linear_response(N,time_mode):
    t=12.; grid=np.arange(-N//2+1,N//2+1)
    x,y=np.meshgrid(grid+.25,grid,indexing="ij")
    keep=np.maximum(abs(x-.25),abs(y))>=2
    X,Y=np.pi*x[keep]/N,np.pi*y[keep]/N
    s=np.sqrt(np.sin(X)**2+np.sin(Y)**2)
    w=2*N*s;deriv=2*np.pi*np.sin(X)*np.cos(X)/s
    nu=2*np.pi*time_mode/t
    val=4*np.sum(t*deriv**2/(8*w)*nu**2/(4*w*w+nu**2))
    return dict(N=N,temporal_mode=time_mode,loss_per_amplitude_squared=val)


if __name__=="__main__":
    traces=[loss_run(n,t,kind,(32*n if kind=="sine" else 2))
            for n in (8,16,32,64) for t in (12.,24.) for kind in ("sine","jump")]
    doubled=loss_run(16,12.,"sine",1024)
    ref=next(r for r in traces if r["N"]==16 and r["T"]==12 and r["path"]=="sine")
    assert abs(doubled["hard_loss"]-ref["hard_loss"])<.002
    print(json.dumps(dict(bridge=[bridge(l,m) for l,m in ((2,2),(2,4),(3,6),(4,4))],
                          selected_band=[band_control(l,n) for l,n in ((2,16),(2,20),(4,56),(8,160),(16,512),(32,2048))],
                          periodic_reference=[reading(2,m,n,p) for n,p in ((16,8),(20,10)) for m in (2,4)],
                          matched_wave_reference=[reading(ell,ell,7*ell,2*ell) for ell in (2,4)],
                          mehler=trace_controls(),time_slices=traces,doubled_time_slices=doubled,
                          quadratic_sine_response=[linear_response(n,k) for n in (16,64,128) for k in (1,12,96)]),indent=2))
