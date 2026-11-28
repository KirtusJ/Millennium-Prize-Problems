"""VERSION 2. Version 1 (stripcurv.py, killed after its control S1 FAILED: 5.33 for 4) took finite-difference steps
(1e-2, 1e-3) smaller than the grid spacing of the linearly interpolated p2, which corrupts second differences. Here
eps = 4 h and every evaluation point is snapped to the grid of multiples of h, so all shifts are exact grid shifts.
Volume dependence of the refined constant of NOTE.md section 7 on 1 x n strips (n plaquettes in a row, free boundary).
Plaquette i: F_i = b_i - t_i + m_i - m_{i-1} with i.i.d. links of density k = e^{-psi}; rungs m_0..m_n, so
Lambda(F) = int prod_i p2(F_i - m_i + m_{i-1}) prod_j p(m_j) dm (p2 = k*k), by a transfer chain over m on a grid.
Upper bound for z' without the vacuum: E[<n, H_Lam(Y-x) n>] <= sup over the increments that can occur. With all
plaquettes capped at delta the increment w = F(y) - F(x) has |w_i| <= 2 delta; z'' = ||M|| * sup_{|w_i|<=2delta}
sup_{n in N} <n, H_x(w) n>, H_x = C_T^T H_F C_T, H_F = -Hess log Lambda by central differences (step eps).
The sup over the cube is estimated on its 2^n corners, its centre and 200 random points (seeded): an estimate, not a
certificate. Block map: sums over blocks of 2 plaquettes (n even). M = (2 wt_N)^-1, wt from c1 = beta c,
K = beta c C^T C (as in NOTE.md).
PREDICATES (fixed before the first run).
 S1 control (free, psi = beta s^2/2): H_x = beta on T, i.e. the sup equals beta to relative 1e-4, n = 2 and 4.
 S2 consistency: at n = 2 the value at w = 0 agrees with gaugestep2.py's tables (H_F at w = 0, wil beta 4, pi/4) to 1e-3
    relative (recomputed here by its method).
 Expectation (stipulated, either outcome kept): for hard caps at beta = 16, z''/(beta ||M||) stays below 1.2 for
 n = 2, 4, 6, 8; at beta = 1 it grows by less than a factor 2 from n = 2 to n = 8.
Usage: python3 stripcurv_v2.py OUT"""
import sys, numpy as np
def curlstrip(n):
    # links: b_1..b_n, t_1..t_n, m_0..m_n
    E=3*n+1; C=np.zeros((n,E))
    for i in range(n): C[i,i]=1; C[i,n+i]=-1; C[i,2*n+i+1]=1; C[i,2*n+i]=-1
    return C
def sqrtm(S): w,U=np.linalg.eigh((S+S.T)/2); return (U*np.sqrt(np.clip(w,0,None)))@U.T
def kern(kind,beta,d):
    c=np.cos(d) if kind!='free' else 1.0
    if kind=='free': return (lambda z: np.exp(-beta*z*z/2)), 1.0, 10/np.sqrt(beta)
    if kind=='wil':
        def k(z):
            a=np.abs(z); o=-beta*np.cos(np.minimum(a,d)); e=a>d; s=a[e]-d; o[e]+=beta*np.sin(d)*s+beta*c*s*s/2; return np.exp(-(o+beta))
        return k, c, d+10/np.sqrt(beta*c)
    def k(z): o=np.zeros(z.shape); i=np.abs(z)<=d; o[i]=np.exp(beta*np.cos(z[i])-beta); return o
    return k, c, d
class Lam:
    def __init__(s,kind,beta,d,G=801):
        k,s.c,R=kern(kind,beta,d); s.g=np.linspace(-R,R,G); s.h=s.g[1]-s.g[0]; s.p=k(s.g)
        s.p2=np.convolve(s.p,s.p)*s.h; s.g2=np.linspace(-2*R,2*R,len(s.p2))
    def logL(s,F):
        g=s.g; v=s.p.copy(); lsc=0.0                       # density of m_0
        for Fi in F:
            M=np.interp(Fi-g[None,:]+g[:,None],s.g2,s.p2,left=0,right=0)   # rows: m_{i-1}, cols: m_i ; arg F_i - m_i + m_{i-1}
            v=(v@M)*s.h*s.p; t=v.max(); v/=t; lsc+=np.log(t)
        return np.log(v.sum()*s.h)+lsc
    def HF(s,F,eps):
        n=len(F); H=np.zeros((n,n)); f0=s.logL(F); E=np.eye(n)*eps
        for i in range(n):
            H[i,i]=-(s.logL(F+E[i])-2*f0+s.logL(F-E[i]))/eps**2
            for j in range(i):
                H[i,j]=H[j,i]=-(s.logL(F+E[i]+E[j])-s.logL(F+E[i]-E[j])-s.logL(F-E[i]+E[j])+s.logL(F-E[i]-E[j]))/(4*eps*eps)
        return H
def setup(n,beta,c):
    C=curlstrip(n); U=np.linalg.svd(C)[2][:n].T; CT=C@U
    Bm=np.zeros((n//2,n)); 
    for b in range(n//2): Bm[b,2*b:2*b+2]=1
    Z=np.linalg.svd(Bm@CT)[2][n//2:].T                      # orthonormal basis of N in T coords
    K=beta*c*(CT.T@CT); wt=sqrtm(beta*c*K+K@K/4); Mn=1/(2*np.linalg.eigvalsh(Z.T@wt@Z).min())
    return CT,Z,Mn
def zsup(kind,beta,d,n,rng):
    L=Lam(kind,beta,d); CT,Z,Mn=setup(n,beta,L.c); eps=4*L.h
    W=2*d if kind!='free' else 2/np.sqrt(beta)
    pts=[np.zeros(n)]+[np.array(s)*W*0.999 for s in np.ndindex(*(2,)*n)]
    pts=[pts[0]]+[np.where(np.array(q)>0,W*0.999,-W*0.999) for q in np.ndindex(*(2,)*n)]+[rng.uniform(-W,W,n)*0.999 for _ in range(200)]
    best=0; at0=None
    for w in pts:
        w=np.round(w/L.h)*L.h; H=CT.T@L.HF(w,eps)@CT; val=np.linalg.eigvalsh(Z.T@H@Z).max(); best=max(best,val)
        if at0 is None: at0=val
    return best,Mn,at0,L
rng=np.random.default_rng(20261128); out=[]
def log(x): out.append(x); print(x,flush=True)
S1=True
for n in (2,4):
    b,Mn,a0,_=zsup('free',4.0,0,n,rng); ok=abs(b/4-1)<1e-4 and abs(a0/4-1)<1e-4; S1&=ok
    log("S1 free beta 4 n %d: sup %.6f at0 %.6f %s"%(n,b,a0,"MET" if ok else "FAILED"))
L2=Lam('wil',4.0,np.pi/4); H0=L2.HF(np.zeros(2),4*L2.h); log("S2 wil beta 4 pi/4 n=2: H_F(0) = %s (compare with gaugestep2 tables; recorded, checked by hand)"%np.round(H0,5).tolist())
res={}
for kind in ('hard','wil'):
    for beta in (1.,16.):
        for n in (2,4,6,8):
            b,Mn,a0,_=zsup(kind,beta,np.pi/4,n,rng); res[(kind,beta,n)]=b/beta
            log("%-4s beta %4.0f d pi/4 n %d: sup_w sup_N <n,H n>/beta %.4f  (at w=0: %.4f)  ||M|| %.5f  z'' %.4f"%(kind,beta,n,b/beta,a0/beta,Mn,Mn*b))
e1=all(res[('hard',16.,n)]<1.2 for n in (2,4,6,8)); e2=res[('hard',1.,8)]<2*res[('hard',1.,2)]
log("S1 %s ; expectation beta 16 below 1.2: %s ; expectation beta 1 growth < 2: %s"%("MET" if S1 else "FAILED","held" if e1 else "did NOT hold","held" if e2 else "did NOT hold"))
open(sys.argv[1],'x').write("\n".join(out)+"\n")
