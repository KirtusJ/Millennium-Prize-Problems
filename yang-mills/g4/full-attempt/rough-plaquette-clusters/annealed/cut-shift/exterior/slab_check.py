"""Full-curl projection against the analytic two-slab seam factor with the periodic band."""
from cut_average import np, bands
from refinement import wave
from boundary_controls import Cube
import json,math


def check(ell,d,m,n):
    k=m//2
    box=Cube(ell,d+m)
    q=np.zeros(len(box.faces));coeff=bands(ell,n);fac=wave(ell,n)
    S=np.array([[math.prod(a[z] for a,z in zip(fac,x[1:])) if mu==1 else 0.]
                for x,mu in box.edges])
    seam=S*np.array([x[0]==d for x,mu in box.edges])[:,None]
    h=box.curl(seam)[:,0]
    # Changed half includes all purely spatial seam plaquettes.
    h*=np.array([x[0]>=d for x,_,_ in box.faces])
    for i,(x,mu,nu) in enumerate(box.faces):
        if x[0]==d+k and mu==1 and nu in (2,3):
            q[i]=coeff[nu-2][x[1:]]
    # Independent full-geometry calculation, with no separation into spatial modes.
    Q,_=np.linalg.qr(box.D,mode="reduced")
    b_actual=-float((Q.T@q)@(Q.T@h))
    V=float(np.sum((Q.T@q)**2))
    lam=8*math.sin(math.pi/(2*ell))**2
    alpha=math.acosh(1+lam/2)
    J=ell*(math.sinh(alpha)/math.tanh(m*alpha)+lam/2)
    K=ell*(math.sinh(alpha)/math.tanh(d*alpha)-lam/2)
    b=float(q@box.curl(S)[:,0])*math.sinh((m-k)*alpha)/math.sinh(m*alpha)
    predicted=b*K/(J+K)
    assert b>0 and V>=b*b/(J+K)-1e-14 and abs(b_actual/predicted-1)<2e-12
    return dict(ell=ell,lower=d,upper=m,n=n,free=len(box.free),b=b,V=V,J=J,K=K,
                computed=b_actual,predicted=predicted,standardized=predicted**2/(math.sqrt(6)*V))


if __name__=="__main__":
    print(json.dumps([check(*row) for row in [(2,1,2,14),(2,2,2,20),(3,3,4,28),(3,6,4,26)]],indent=2))
