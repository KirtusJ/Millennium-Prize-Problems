"""Exploratory follow-up to stripcurv_v2.py: is the growth of sup <n, H_Lam n> with the strip length n caused by
configurations in which MANY increments sit at the cap (a global constraint along the chain of shared rungs)?
Same model, hard cap, delta = pi/4. Points w (snapped to the grid):
  'bulk-k': k coordinates at +-2 delta (signs and positions random), the others uniform in [-3s, 3s], s = beta^-1/2,
            for k = 0, 1, 2; 150 seeded random points per (beta, n, k).
Reported: max over the points of sup_{n in N} <n, H_x n> / beta. Machinery imported from stripcurv_v2.py (same dir).
PREDICATES (fixed before the first run).
 B0 control: free kernel beta = 4, n = 4, k = 0: value 1.000000 to 1e-4 (H = beta on T).
 Expectation (stipulated, either outcome kept): at beta = 16 and k <= 2 the value grows by less than 25 per cent
 from n = 2 to n = 8; at beta = 1, k <= 2, by less than a factor 1.5.
Usage: python3 stripbulk.py OUT   (run in a directory containing stripcurv_v2.py)"""
import sys, numpy as np
OUT=sys.argv[1]; sys.argv=['x','/dev/null']
src=open('stripcurv_v2.py').read().split("rng=np.random.default_rng")[0]; exec(src)
rng=np.random.default_rng(1128); out=[]
def log(x): out.append(x); print(x,flush=True)
def val(kind,beta,d,n,k,npts):
    L=Lam(kind,beta,d); CT,Z,Mn=setup(n,beta,L.c); eps=4*L.h; s=1/np.sqrt(beta); best=0
    for _ in range(npts):
        w=rng.uniform(-3*s,3*s,n) if kind!='free' else rng.uniform(-1,1,n)
        if k: idx=rng.choice(n,k,replace=False); w[idx]=rng.choice([-1,1],k)*2*d*0.999
        if kind=='hard': w=np.clip(w,-2*d*0.999,2*d*0.999)
        w=np.round(w/L.h)*L.h; H=CT.T@L.HF(w,eps)@CT; best=max(best,np.linalg.eigvalsh(Z.T@H@Z).max())
    return best/beta
b0=val('free',4.0,0,4,0,5); ok=abs(b0-1)<1e-4; log("B0 free beta 4 n 4: %.6f %s"%(b0,"MET" if ok else "FAILED"))
res={}
for beta in (16.,1.):
    for k in (0,1,2):
        for n in (2,4,6,8):
            v=val('hard',beta,np.pi/4,n,k,150); res[(beta,k,n)]=v
            log("hard beta %4.0f k %d n %d: max sup_N <n,H n>/beta %.4f"%(beta,k,n,v))
e16=all(res[(16.,k,8)]<1.25*res[(16.,k,2)] for k in (0,1,2)); e1=all(res[(1.,k,8)]<1.5*res[(1.,k,2)] for k in (0,1,2))
log("B0 %s ; expectation beta 16: %s ; expectation beta 1: %s"%("MET" if ok else "FAILED","held" if e16 else "did NOT hold","held" if e1 else "did NOT hold"))
open(OUT,'x').write("\n".join(out)+"\n")
