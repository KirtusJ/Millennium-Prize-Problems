"""A1-A3 challenger program. Predicates fixed BEFORE first run.
Setting: k n x n positive, q probability vector, K = k diag(q) (operator on L2(q)).
Delta = max log cross ratio. tau=tanh(Delta/4), B=(e^D-1)(1-e^-D).
Hypothesis (a "for all"): every instance has finite Delta (k>0) -> all instances qualify; report count with tau<0.99 (non-vacuous).
P1: max_{i>=1}|lam_i|/mu0 <= tau*(1+1e-9)   (a)
P2: sum_{i>=1}|lam_i/mu0|^2 <= B*(1+1e-9)     (b)
P3: for m=2..20: |Tr K^m/mu0^m - 1| <= tau^(m-2) B (1+1e-9) + 1e-12  (c)
P4 (algebraic simplicity): the 2nd largest |eig| < mu0*(1-1e-12) (i.e. mu0 simple numerically).
Tolerance 1e-9: double-precision eigenvalue error ~1e-13*cond, matrices size<=12, entries log-range<=~12.
Seed fixed 20261128. v2: absolute slack 1e-12 on |Tr-1| (implemented now), instances with Delta<1e-6 skipped in ratios. Result p1b.
Also: mpmath 40 digits recheck of the top candidates (extreme ratios) for P1.
"""
import numpy as np, sys, os, mpmath as mp
rng=np.random.default_rng(20261128)
def delta(L):
    n=L.shape[0]; best=0.0
    for i in range(n):
        d=L[i][None,:]-L   # rows i vs all
        best=max(best,(d.max(1)-d.min(1)).max())
    return best
def analyse(L,q):
    k=np.exp(L); K=k*q[None,:]
    ev=np.linalg.eigvals(K); idx=np.argsort(-np.abs(ev)); ev=ev[idx]
    mu=ev[0].real; D=delta(L); tau=np.tanh(D/4); B=(np.exp(D)-1)*(1-np.exp(-D))
    r=np.abs(ev[1:])/mu
    tau=max(tau,1e-300); out=dict(D=D,tau=tau,B=B,r1=(r.max()/tau if len(r) else 0),sumratio=(r**2).sum()/max(B,1e-300),simple=r.max()<1-1e-12 if len(r) else True)
    worst=0
    for m in range(2,21):
        tr=(ev**m).sum()/mu**m
        worst=max(worst,max(abs(tr-1)-1e-12,0)/(tau**(m-2)*B+1e-300))
    out['c']=worst; return out
def rand_inst(n):
    t=rng.integers(0,6)
    if t==0: L=rng.normal(size=(n,n))*rng.uniform(.1,3)
    elif t==1:  # near cyclic
        P=np.roll(np.eye(n),rng.integers(1,n),axis=1) if n>1 else np.eye(1)
        L=np.where(P>0,0,-rng.uniform(1,8))+rng.normal(size=(n,n))*0.05
    elif t==2:  # rotation-like: circulant with asymmetric weights
        c=rng.normal(size=n)*rng.uniform(.5,4); L=np.array([[c[(j-i)%n] for j in range(n)] for i in range(n)])
    elif t==3:  # jordan-ish: upper shift + diag
        L=-rng.uniform(0.5,6)*(1-np.eye(n)-np.eye(n,k=1))+rng.normal(size=(n,n))*0.01
    elif t==4:  # block
        L=-rng.uniform(1,8)*(rng.random((n,n))<.5)
    else: L=rng.uniform(-1,1,size=(n,n))*rng.uniform(.2,6)
    q=rng.dirichlet(np.ones(n)*rng.choice([.3,1,5])) if rng.random()<.6 else np.ones(n)/n
    return L,np.maximum(q,1e-6)/np.maximum(q,1e-6).sum()
def climb(n,obj,steps=1500):
    L,q=rand_inst(n); a=analyse(L,q)[obj]; sig=0.5
    for s in range(steps):
        L2=L+rng.normal(size=L.shape)*sig*(rng.random(L.shape)<.3); q2=q
        if rng.random()<.2:
            q2=np.maximum(q*np.exp(rng.normal(size=n)*.3),1e-6); q2/=q2.sum()
        try: b=analyse(L2,q2)[obj]
        except Exception: continue
        if b>a: L,q,a=L2,q2,b
        if s%300==299: sig*=.6
    return a,L,q
if os.path.exists('result_p1b.txt'): sys.exit('refuse overwrite')
res={}; cnt=0; nont=0; mx={'r1':0,'sumratio':0,'c':0}; viol=[]; nonsimple=0
for it in range(6000):
    n=int(rng.integers(2,13)); L,q=rand_inst(n); a=analyse(L,q); cnt+=1
    if a['tau']<0.99: nont+=1
    for key in mx: mx[key]=max(mx[key],a[key]) if a['D']>1e-6 else mx[key]
    if not a['simple']: nonsimple+=1
    if a['D']>1e-6 and (a['r1']>1+1e-9 or a['sumratio']>1+1e-9 or a['c']>1+1e-9): viol.append((n,a))
nc=0; best={}
for obj in ['r1','sumratio','c']:
    for n in [2,3,4,5,6,8,12]:
        for rep in range(3):
            v,L,q=climb(n,obj); nc+=1
            if v>best.get(obj,(0,))[0]: best[obj]=(v,n,L,q)
            if v>1+1e-9: viol.append((obj,n,v))
lines=[f"random instances {cnt}, nonvacuous(tau<.99) {nont}, nonsimple mu0 {nonsimple}",f"random max r1={mx['r1']:.12f} sumratio={mx['sumratio']:.12f} c={mx['c']:.12f}",f"climbs {nc}"]
for o in best: lines.append(f"climb best {o}: {best[o][0]:.12f} at n={best[o][1]}")
# mpmath recheck of best r1 candidate and of the 2x2 equality case
mp.mp.dps=40
def mpcheck(L,q):
    n=L.shape[0]; K=mp.matrix(n,n)
    for i in range(n):
        for j in range(n): K[i,j]=mp.e**mp.mpf(float(L[i,j]))*mp.mpf(float(q[j]))
    ev=mp.eig(K,left=False,right=False); ev=sorted(ev,key=lambda z:-abs(z))
    Lm=[[mp.mpf(float(L[i,j])) for j in range(n)] for i in range(n)]
    D=max(max(Lm[i][j]+Lm[a][b]-Lm[i][b]-Lm[a][j] for j in range(n) for b in range(n)) for i in range(n) for a in range(n))
    return abs(ev[1])/abs(ev[0])/mp.tanh(D/4)
for o in ['r1']:
    v,n,L,q=best[o]; lines.append(f"mpmath recheck best r1: {mp.nstr(mpcheck(L,q),20)} (double said {v:.15f})")
J=1;L2=np.array([[J,-J],[-J,J]],float); lines.append("2x2 J=1 equality, mp ratio r1 = "+mp.nstr(mpcheck(L2,np.array([.5,.5])),30))
lines.append("VIOLATIONS: "+str(len(viol))+" "+str(viol[:3]))
open('result_p1b.txt','w').write("\n".join(lines)+"\n"); print("\n".join(lines))
sys.exit(1 if viol else 0)
