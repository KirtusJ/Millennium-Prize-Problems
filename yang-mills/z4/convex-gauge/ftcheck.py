"""Is the time-like weight of the capped-Wilson example positive definite?
k(s) = exp(-psi(s)), psi(s) = -beta cos s on |s| <= d, continued C^2 by beta sin(d) (|s|-d) + beta cos(d) (|s|-d)^2/2.
If its Fourier transform khat(w) = 2 int_0^inf k(s) cos(ws) ds is >= 0 for all w, then the transverse kernel (the
density of C Z, Fourier transform prod_l khat((C^T w)_l)) is positive definite, so A >= 0 and the energy statement of
NOTE.md holds for this example.
Method: khat on w in [0, W] by quadrature on s in [0, S] (S = d + 40/sqrt(beta c), tail below e^-400), Simpson with
2*10^5+1 nodes; W = 60 sqrt(beta) (khat is then below 1e-12 relative, checked and printed).
PREDICATES (fixed before the first run):
 F0 control: for d -> psi Gaussian (beta = 4, d = 1e-9 so psi = beta s^2/2 up to a constant): khat equals the exact
    sqrt(2 pi / beta) exp(beta) exp(-w^2/(2 beta)) * e^{-beta}-normalised, to relative 1e-8 at w in {0, 1, 3}.
 F1 report, for beta in {1, 4, 16, 64} and d in {pi/4, pi/3}: min over the grid of khat(w)/khat(0), and the w where
    it is attained. Expectation (stipulated, either outcome kept): positive everywhere (min > 0) in all eight cases.
    A value below -1e-10 counts as a sign change (quadrature error estimated from halving the step, printed).
Usage: python3 ftcheck.py OUT"""
import sys, numpy as np
def psi(s,beta,d):
    a=np.abs(s); out=-beta*np.cos(np.minimum(a,d)); e=a>d; t=a[e]-d
    out[e]+=beta*np.sin(d)*t+beta*np.cos(d)*t*t/2; return out
def khat(beta,d,ws,n=200001):
    c=np.cos(d); S=d+40/np.sqrt(beta*c); s=np.linspace(0,S,n); h=s[1]-s[0]
    k=np.exp(-(psi(s,beta,d)+beta)); wt=np.ones(n); wt[1:-1:2]=4; wt[2:-1:2]=2; wt*=h/3
    return np.array([2*np.sum(wt*k*np.cos(w*s)) for w in ws])
out=[]
beta=4.0; ws=np.array([0,1,3.]); kh=khat(beta,1e-9,ws); ex=np.sqrt(2*np.pi/beta)*np.exp(-ws**2/(2*beta))
F0=np.all(np.abs(kh/ex-1)<1e-8); out.append("F0 control: rel err %s : %s"%(np.abs(kh/ex-1),"MET" if F0 else "FAILED"))
allpos=True
for beta in (1.,4.,16.,64.):
    for dn,d in (("pi/4",np.pi/4),("pi/3",np.pi/3)):
        W=60*np.sqrt(beta); ws=np.linspace(0,W,6001); kh=khat(beta,d,ws); kh2=khat(beta,d,ws,n=100001)
        r=kh/kh[0]; i=np.argmin(r); err=np.max(np.abs(kh-kh2))/kh[0]
        neg=r[i]< -1e-10; allpos&=not neg
        out.append("beta %4.0f d %s: min khat/khat(0) = %.3e at w = %.3f ; |khat(W)|/khat(0) = %.1e ; quadrature err %.1e ; %s"%(beta,dn,r[i],ws[i],abs(r[-1]),err,"SIGN CHANGE" if neg else "positive on grid"))
out.append("F1 expectation (positive in all eight): %s"%("held" if allpos else "did NOT hold"))
print("\n".join(out)); open(sys.argv[1],'x').write("\n".join(out)+"\n")
