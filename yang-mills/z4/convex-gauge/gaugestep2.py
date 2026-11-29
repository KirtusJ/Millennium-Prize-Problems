"""Test of the refined step (c) of NOTE.md section 7: with Lambda the density on T of the gauge-projected time-like
increment (Lambda(w) = int_{im d} prod_l k((w+u)_l) du, k = e^{-psi}) and H_Lam = -Hess log Lambda on T,
    I - A^2 >= (1 + z')^-1 (I - P),   z' = ||M|| * ess sup_x  sup_{n in N, |n|=1} E[ <n, H_Lam(Y - x) n> | X = x ],
M = (2 wt_N)^-1 as in NOTE.md (wt built from c1 = beta cos(delta) and K = beta cos(delta) C^T C).
This needs only that -log Lambda is convex and C^2 on the relevant set, not sup psi'' < infinity, so the HARD
time-like cap (psi = +infinity outside [-delta, delta]) is inside its hypothesis.
Model, grid and cases as gaugestep.py (1 x 2 strip; Lambda in F coordinates is the density of C Z with Z i.i.d. ~ k).
Derivatives of Lambda: Lambda(w1,w2) = sum_m p3(w1-m) p3(w2+m) p(m) h; first and second derivatives through
np.gradient of p3 on its fine grid (central differences, step 6R/len); H_Lam in x coordinates = C_T^T H_F C_T.
PREDICATES (fixed before the first run).
 G1 control, free(beta) for beta in {1, 4}: z' equals c1 ||M|| (Lambda Gaussian, H_Lam = c1 on T) to relative 1e-3.
 G2 hypothesis check per case: min over the grid of the smallest eigenvalue of H_Lam (F coordinates) >= -1e-6 beta
    on the differences that occur (log-concavity of Lambda; Prekopa says it holds; a failure is a numerical warning).
 G3 the refined statement: gamma_opt >= (1 + z')^-1 (1 - 2e-3) for wil(beta, d) and hard(beta, d), beta in {1,4,16},
    d in {pi/4, pi/3}; tested on the cases passing G2.
 Reported: z', z'/(c2 ||M||) for the wil cases (refinement factor; theory says <= 1), the Omega^2-weighted mean of the
    inner expectation against its ess sup.
Usage: python3 gaugestep2.py OUT"""
import sys, numpy as np
sys.argv_save=list(sys.argv); OUT=sys.argv[1]
C=np.zeros((2,7)); C[0,[0,1]]=1; C[0,[2,3]]=-1; C[1,[4,5]]=1; C[1,[6,1]]=-1
def sqrtm(S): w,U=np.linalg.eigh((S+S.T)/2); return (U*np.sqrt(np.clip(w,0,None)))@U.T
Ub=np.linalg.svd(C)[2][:2].T; CT=C@Ub                         # F = CT y, y = coordinates of x in T (orthonormal)
nT=np.linalg.svd(np.array([[1.,1.]])@CT)[2][1]                 # unit vector of N in T coordinates
def Mnorm(beta,c):
    K=beta*c*(CT.T@CT); c1=beta*c; wt=sqrtm(c1*K+K@K/4); return 1/(2*(nT@wt@nT))
def make_psi(kind,beta,d):
    c=np.cos(d)
    if kind=='free': return (lambda z: beta*z*z/2), 1.0, 12/np.sqrt(beta)
    if kind=='wil':
        def psi(z):
            z=np.asarray(z,float); a=np.abs(z); out=-beta*np.cos(np.minimum(a,d)); e=a>d; s=a[e]-d
            out[e]+=beta*np.sin(d)*s+beta*c*s*s/2; return out
        return psi, c, d+12/np.sqrt(beta*c)
    def psi(z):
        z=np.asarray(z,float); out=np.full(z.shape,np.inf); i=np.abs(z)<=d; out[i]=-beta*np.cos(z[i]); return out
    return psi, c, d
def lam_tables(psi,R,w1,w2,m=6001):
    s=np.linspace(-R,R,m); h=s[1]-s[0]; ps=psi(s); p=np.exp(-(ps-np.nanmin(ps[np.isfinite(ps)]))); p[~np.isfinite(ps)]=0
    p3=np.convolve(np.convolve(p,p),p)*h*h; s3=np.linspace(-3*R,3*R,len(p3)); h3=s3[1]-s3[0]
    d1=np.gradient(p3,h3); d2=np.gradient(d1,h3)
    I=lambda f,x: np.interp(x,s3,f,left=0,right=0)
    out=[]
    for j in range(0,len(w1),1500):
        a=w1[j:j+1500,None]-s[None,:]; b=w2[j:j+1500,None]+s[None,:]; P=p[None,:]*h
        A0,A1,A2=I(p3,a),I(d1,a),I(d2,a); B0,B1,B2=I(p3,b),I(d1,b),I(d2,b)
        L=(A0*B0*P).sum(1); L1=(A1*B0*P).sum(1); L2=(A0*B1*P).sum(1)
        L11=(A2*B0*P).sum(1); L22=(A0*B2*P).sum(1); L12=(A1*B1*P).sum(1)
        out.append(np.stack([L,L1,L2,L11,L22,L12],1))
    return np.concatenate(out)
def run(kind,beta,d,n=61):
    psi,c,R=make_psi(kind,beta,d)
    if kind=='free': Lb=8/np.sqrt(beta); Wf=lambda F1,F2: beta*(F1**2+F2**2)/2
    else:
        Lb=np.sqrt(2)*d
        def Wf(F1,F2):
            ok=(np.abs(F1)<=d)&(np.abs(F2)<=d); o=np.full(F1.shape,np.inf); o[ok]=-beta*(np.cos(F1[ok])+np.cos(F2[ok])); return o
    g=np.linspace(-Lb,Lb,n); hh=g[1]-g[0]; U,V=np.meshgrid(g,g,indexing='ij'); F1=(U+V)/np.sqrt(2); F2=(U-V)/np.sqrt(2)
    W=Wf(F1,F2); keep=np.isfinite(W); idx=np.argwhere(keep)
    di=np.arange(-(n-1),n); DU,DV=np.meshgrid(di,di,indexing='ij'); w1=((DU+DV)*hh/np.sqrt(2)).ravel(); w2=((DU-DV)*hh/np.sqrt(2)).ravel()
    tb=lam_tables(psi,R,w1,w2); L=tb[:,0]; pos=L>1e-300*L.max()
    HF=np.zeros((len(L),2,2)); Lp=np.where(pos,L,1)
    g1=tb[:,1]/Lp; g2=tb[:,2]/Lp
    HF[:,0,0]=-(tb[:,3]/Lp-g1*g1); HF[:,1,1]=-(tb[:,4]/Lp-g2*g2); HF[:,0,1]=HF[:,1,0]=-(tb[:,5]/Lp-g1*g2)
    HF[~pos]=0
    nF=CT@nT                                                   # <n, H_x n> = <CT n, H_F CT n>
    hn=np.einsum('i,kij,j->k',nF,HF,nF).reshape(DU.shape)
    mineig=np.linalg.eigvalsh(HF[pos]).min()
    a_=idx[:,0]; b_=idx[:,1]; DA=(a_[None,:]-a_[:,None])+n-1; DB=(b_[None,:]-b_[:,None])+n-1
    Kmat=L.reshape(DU.shape)[DA,DB]*hh*hh
    Dg=np.exp(-0.5*(W[keep]-W[keep].min())); T=(Dg[:,None]*Kmat)*Dg[None,:]; T=(T+T.T)/2
    ev,Vv=np.linalg.eigh(T); ev=ev[::-1]; Vv=Vv[:,::-1]; Om=np.abs(Vv[:,0])
    lam=np.clip(ev[1:]/ev[0],0,None); Vr=Vv[:,1:]
    Pc=T*Om[None,:]; Pc=Pc/Pc.sum(1,keepdims=True)              # p(y | x) on the grid
    inner=(Pc*hn[DA,DB]).sum(1)
    groups=[np.nonzero(a_==i)[0] for i in range(n)]
    def P(X):
        Y=np.zeros_like(X)
        for gi in groups:
            if len(gi)==0: continue
            f=Om[gi]; nf=np.sqrt(f@f)
            if nf==0: continue
            f=f/nf; Y[gi]=np.outer(f,f@X[gi])
        return Y
    Wd=Vr*(1-lam**2)**-0.5; QW=Wd-P(Wd); QW-=np.outer(Om,Om@QW); s=np.linalg.svd(QW,compute_uv=False)[0]
    Mn=Mnorm(beta,c); zp=Mn*inner.max()
    return 1/s**2, zp, Mn, inner.max(), (Om**2*inner).sum()/(Om**2).sum(), mineig
out=[]; G1=G3=True
def log(x): out.append(x); print(x,flush=True)
for beta in (1.,4.):
    go,zp,Mn,sup,mean,me=run('free',beta,0); ok=abs(zp/(beta*Mn)-1)<1e-3; G1&=ok
    log("free beta %.0f: z' %.6f  c1||M|| %.6f  E-sup %.5f (c1 = %.1f)  G1 %s"%(beta,zp,beta*Mn,sup,beta,"MET" if ok else "FAILED"))
for beta in (1.,4.,16.):
    for dn,d in (("pi/4",np.pi/4),("pi/3",np.pi/3)):
        for kind in ('wil','hard'):
            go,zp,Mn,sup,mean,me=run(kind,beta,d); G2=me>=-1e-6*beta; ok=go>=(1-2e-3)/(1+zp)
            if G2: G3&=ok
            log("%-4s beta %4.0f d %s: gamma_opt %.6f  (1+z')^-1 %.6f  ratio %.4f | sup_x E<n,H n> / beta %.4f  Omega^2-mean / beta %.4f  z'/(beta||M||) %.4f | min eig H_F %.2e G2 %s G3 %s"
                %(kind,beta,dn,go,1/(1+zp),go*(1+zp),sup/beta,mean/beta,zp/(beta*Mn),me,"pass" if G2 else "FAIL",("MET" if ok else "FAILED") if G2 else "not tested"))
log("G1 %s  G3 %s"%("MET" if G1 else "FAILED","MET" if G3 else "FAILED"))
open(OUT,'x').write("\n".join(out)+"\n")
