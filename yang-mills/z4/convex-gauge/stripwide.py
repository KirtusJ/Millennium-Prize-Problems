"""Does a wider time-like cap remove the corner growth of stripcurv_v2.py? Spatial plaquettes capped at delta_s, time-like
at delta_t = 2 delta_s, so the reachable increments |w_i| <= 2 delta_s = delta_t are far from the degenerate corners
of the gauge fibre (|w_i| -> 4 delta_t). Lift condition of NOTE.md section 2 on spacetime cubes: 2 delta_s + 4 delta_t <
2 pi; here delta_s = pi/8, delta_t = pi/4: 2 pi/8 + pi = 1.25 pi < 2 pi.
Points: centre and all 2^n corners of the reachable cube (no random points). Machinery of stripcurv_v2.py (same dir),
kernel 'hard' with cap delta_t. Each line is appended to OUT as soon as it is computed (OUT must not exist).
PREDICATES (fixed before the first run).
 W0 control: free beta 4 n 2: 1.000000 to 1e-4.
 Expectation (stipulated, either outcome kept): sup/beta grows by less than 10 per cent from n = 2 to n = 8 at beta = 16,
 and by less than 25 per cent at beta = 4.
Usage: python3 stripwide.py OUT"""
import sys, os, numpy as np
OUT=sys.argv[1]; sys.argv=['x','/dev/null']
src=open('stripcurv_v2.py').read().split("rng=np.random.default_rng")[0]; exec(src)
f=os.fdopen(os.open(OUT,os.O_CREAT|os.O_EXCL|os.O_WRONLY),'w')
def log(x): f.write(x+"\n"); f.flush(); print(x,flush=True)
def run(kind,beta,dt,ds,n):
    L=Lam(kind,beta,dt); CT,Z,Mn=setup(n,beta,np.cos(dt) if kind!='free' else 1.0); eps=4*L.h; W=2*ds*0.999
    pts=[np.zeros(n)]+[np.where(np.array(q)>0,W,-W) for q in np.ndindex(*(2,)*n)]
    best=0; a0=None
    for w in pts:
        w=np.round(w/L.h)*L.h; H=CT.T@L.HF(w,eps)@CT; v=np.linalg.eigvalsh(Z.T@H@Z).max(); best=max(best,v); a0=v if a0 is None else a0
    return best/beta,a0/beta
v,_=run('free',4.0,1.0,0.5,2); ok=abs(v-1)<1e-4; log("W0 free beta 4 n 2: %.6f %s"%(v,"MET" if ok else "FAILED"))
res={}
for beta in (16.,4.):
    for n in (2,4,6,8):
        v,a0=run('hard',beta,np.pi/4,np.pi/8,n); res[(beta,n)]=v
        log("hard delta_t pi/4, delta_s pi/8, beta %4.0f n %d: sup over centre+corners /beta %.4f (centre %.4f)"%(beta,n,v,a0))
log("W0 %s ; expectation beta 16 (<10%%): %s ; beta 4 (<25%%): %s"%("MET" if ok else "FAILED","held" if res[(16.,8)]<1.1*res[(16.,2)] else "did NOT hold","held" if res[(4.,8)]<1.25*res[(4.,2)] else "did NOT hold"))
f.close()
