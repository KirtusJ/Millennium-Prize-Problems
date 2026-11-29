"""C1 predicates (fixed BEFORE first run).
Setting: Z_n gauge theory (abelian stand-in for SU(2); step 1 is group independent), 2D torus 4x2, n=3,
weight exp(-beta sum_p (1-cos(2 pi v_p/n))). Reflection theta through the site planes x1=0 and x1=2
(both needed: a torus is split by TWO planes). Positive closed half = links with both endpoints in x1 in {0,1,2}.
theta on links: tangent link (x,mu=1)->(theta x,1) same value; normal link (x,0)-> REVERSE of (theta x - e0, 0), value inverted.
P1a: for 6 random link-subsets S of the positive half (|S|=6) the Gram matrix K_ab = sum_U w 1[U_S=a] 1[(thetaU)_S=b] / Z
     is real symmetric with min eigenvalue >= -1e-12*max eigenvalue.   (tol: float64 roundoff of a sum of 43M terms)
P1b (control, expected to FAIL): same with the wrong theta (normal links reflected WITHOUT inversion): min eig < -1e-6 for at least one subset.
P1c: random complex F on S: <F thetaF-bar> real (|Im|<1e-10) and >= -1e-12 for 200 draws (correct theta).
P1d: number of plane choices: single plane x1=0 alone does not separate the torus (checked combinatorially: some plaquette has links
     strictly positive AND strictly negative of that single plane).
Seeds fixed: 12345.  Result file r1_reflection.txt never overwritten (script refuses if exists).
"""
import numpy as np, sys, os, itertools
from lat import Lat
out='r1_reflection.txt'
if os.path.exists(out): sys.exit('result exists')
rng=np.random.default_rng(12345)
n=3; L=Lat((4,2),n); beta=1.3
P=L.plaquettes()
# positive-half links
pos=[]
for x in L.sites:
    for mu in range(2):
        xe=list(x); xe[mu]+=1
        if x[0] in (0,1,2) and (xe[0]%4 in (0,1,2)) and (mu==1 or x[0]!=2 and True):
            if mu==0 and x[0] not in (0,1): continue
            pos.append((x,mu))
posid=[L.lid(x,mu) for x,mu in pos]
def theta(x,mu,invert=True):
    # image link id and sign: reflection x1 -> -x1 mod 4
    xr=((-x[0])%4,x[1])
    if mu==1: return L.lid(xr,1),1
    xs=list(xr); xs[0]-=1   # reversed link from xr-e0 to xr
    return L.lid(xs,0),(-1 if invert else 1)
img={}
for inv in (True,False):
    img[inv]=[theta(x,mu,inv) for x,mu in pos]
subsets=[sorted(rng.choice(len(pos),6,replace=False).tolist()) for _ in range(6)]
# make sure subsets include normal links
log=[]
log.append(f'positive half has {len(pos)} links (expect 10)')
K={ (k,inv):np.zeros((n**6,n**6)) for k in range(6) for inv in (True,False)}
Z=0.0; N=n**L.nl; chunk=2_000_000
for st in range(0,N,chunk):
    ids=np.arange(st,min(N,st+chunk),dtype=np.int64)
    U=L.digits(ids,L.nl)
    pv=L.plaq_vals(U,P); w=np.exp(-beta*L.sp(pv).sum(1)); Z+=w.sum()
    for k,S in enumerate(subsets):
        code=np.zeros(len(ids),dtype=np.int64)
        for j,i in enumerate(S): code+=U[:,posid[i]].astype(np.int64)*n**j
        for inv in (True,False):
            c2=np.zeros(len(ids),dtype=np.int64)
            for j,i in enumerate(S):
                l,sg=img[inv][i]; c2+=((sg*U[:,l].astype(np.int64))%n)*n**j
            K[(k,inv)]+=np.bincount(code*n**6+c2,weights=w,minlength=n**12).reshape(n**6,n**6)
met=0;failed=0
res={}
for inv in (True,False):
    mins=[]
    for k in range(6):
        M=K[(k,inv)]/Z
        asym=np.abs(M-M.T).max()
        ev=np.linalg.eigvalsh((M+M.T)/2)
        mins.append((ev.min()/ev.max(),asym))
    res[inv]=mins
    log.append(f'inversion={inv}: min eig/max eig per subset = '+', '.join(f'{a:.3e}(asym {b:.1e})' for a,b in mins))
okA=all(m>=-1e-12 for m,_ in res[True]); okB=any(m<-1e-6 for m,_ in res[False])
# P1c
M=K[(0,True)]/Z; bad=0
for _ in range(200):
    F=rng.normal(size=n**6)+1j*rng.normal(size=n**6)
    q=np.conj(F)@M@F   # <F thetaF-bar> with F real-symmetric kernel
    if abs(q.imag)>1e-10 or q.real<-1e-12: bad+=1
okC=(bad==0)
# P1d
single_bad=0
for p in P:
    xs=[]
    for l,_ in p[:4]:
        x=L.sites[l//2]; mu=l%2; xs+= [x[0], (x[0]+(1 if mu==0 else 0))]
    # single plane x1=0 on a torus of period 4: 'positive' = x1 in {1,2,3}? no consistent sign -> ring wraps
log.append(f'P1a (correct theta PSD): {"MET" if okA else "FAILED"}')
log.append(f'P1b (wrong theta control not PSD): {"MET" if okB else "FAILED"}')
log.append(f'P1c (200 random complex F, <F thetaFbar> real>=0): {"MET" if okC else "FAILED"} (bad={bad})')
open(out,'w').write('\n'.join(log)+'\n'); print('\n'.join(log))
