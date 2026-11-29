"""C2 predicates (fixed BEFORE first run).
Chessboard: for f>=0 on the closed cube B (links with both endpoints in {0,1}^d, forward links with x_mu=0 in the cube's own coords),
  P2a: <f> <= <prod_t f^(t)>^(1/V) (+1e-12 relative) where t runs over all V cubes of the torus, f^(t)(U)=f(g_t U), g_t the unique
       site-reflection element B->t: coordinate k even: x->x+k ; k odd: x->k+1-x (inversion of links in that direction).
       Cases: 2D 4x2 Z_3 (16 links); 2D 2x2 Z_4 (8 links); 3D 2x2x2 Z_2 (24 links, V=8).
       f families: plaquette indicator of face p (x_last=0, first plane) ; 40 random f>=0 (lognormal, seed 2024) per (case,beta).
       beta in {0.3,1,3}.  Tolerance 1e-12 comes from float64 rounding of sums of <=4.3e7 terms.
  P2b: orbit of p (3D, torus dims 2x2x2 and 4x4x4, 4x4x6 combinatorial): number of distinct image plaquettes == V/2, each hit by exactly 2 cubes.
  P2c: (control, expected to fail) the same inequality with the WRONG exponent <f> <= <prod>^(1/(V/2)) is not a failure trivially; instead
       control = inequality <f> <= <prod_t f^(t)>^(1/V) with prod over only V/2 cubes (not a chessboard product) -> expect violations.
Result file r2_chessboard.txt never overwritten.
"""
import numpy as np, sys, os, itertools
from lat import Lat
out='r2_chessboard.txt'
if os.path.exists(out): sys.exit('result exists')
rng=np.random.default_rng(2024)
log=[]
def cube_links(L):
    B=[]
    for x in itertools.product(range(2),repeat=L.d):
        for mu in range(L.d):
            if x[mu]==0: B.append((x,mu))
    return B
def psi(L,B,t):
    """map B-link j -> (global link id, sign) for cube t (corner k per direction)."""
    res=[]
    for x,mu in B:
        y=[];
        for m in range(L.d):
            k=t[m]
            y.append(x[m]+k if k%2==0 else k+1-x[m])
        if t[mu]%2==0: res.append((L.lid(y,mu),1))
        else:
            y2=list(y); y2[mu]-=1; res.append((L.lid(y2,mu),-1))
    return res
def run(dims,n,betas,nrand,sub=None):
    L=Lat(dims,n); P=L.plaquettes(); B=cube_links(L); nb=len(B)
    cubes=list(itertools.product(*[range(l) for l in dims]))
    maps=[psi(L,B,t) for t in cubes]
    # plaquette indicator table on B links: plaquette at site 0, (0,1)
    def pidx(x,mu): return B.index((tuple(x),mu))
    pl=[(pidx((0,)*L.d,0),1),(pidx(tuple(1 if m==0 else 0 for m in range(L.d)),1),1),(pidx(tuple(1 if m==1 else 0 for m in range(L.d)),0),-1),(pidx((0,)*L.d,1),-1)]
    tabs=[]
    codes=np.arange(n**nb); dig=np.stack([(codes//n**j)%n for j in range(nb)],1)
    v=sum(sg*dig[:,j] for j,sg in pl)%n
    tabs.append(('plaq',(v!=0).astype(float)))
    for r in range(nrand): tabs.append((f'rand{r}',rng.lognormal(0,1.5,size=n**nb)))
    N=n**L.nl; chunk=2_000_000
    for beta in betas:
        Z=0; A=np.zeros(len(tabs)); Bp=np.zeros(len(tabs)); Bh=np.zeros(len(tabs))
        for st in range(0,N,chunk):
            ids=np.arange(st,min(N,st+chunk),dtype=np.int64)
            U=L.digits(ids,L.nl); pv=L.plaq_vals(U,P); w=np.exp(-beta*L.sp(pv).sum(1)); Z+=w.sum()
            fv=[]  # per cube codes
            for m in maps:
                c=np.zeros(len(ids),dtype=np.int64)
                for j,(l,sg) in enumerate(m): c+=((sg*U[:,l].astype(np.int64))%n)*n**j
                fv.append(c)
            for k,(nm,tab) in enumerate(tabs):
                vals=[tab[c] for c in fv]
                A[k]+=(w*vals[0]).sum()   # cube t=(0..0) is B itself
                prod=np.ones(len(ids))
                for q in vals: prod*=q
                Bp[k]+=(w*prod).sum()
                prodh=np.ones(len(ids))
                for q in vals[:len(vals)//2]: prodh*=q
                Bh[k]+=(w*prodh).sum()
        V=L.V; viol=0; violh=0; worst=0
        for k,(nm,tab) in enumerate(tabs):
            lhs=A[k]/Z; rhs=(Bp[k]/Z)**(1/V); rh=(Bh[k]/Z)**(1/V)
            if lhs>rhs*(1+1e-12): viol+=1; log.append(f'  VIOLATION {dims} Z_{n} beta={beta} {nm}: lhs={lhs:.6e} rhs={rhs:.6e}')
            if lhs>rh*(1+1e-12): violh+=1
            worst=max(worst,lhs/rhs)
        log.append(f'{dims} Z_{n} beta={beta}: {len(tabs)} f tested, chessboard violations={viol}, max lhs/rhs={worst:.6f}; plaq: lhs={A[0]/Z:.6e} rhs={(Bp[0]/Z)**(1/V):.6e}; control(V/2 cubes only) violations={violh}')
    return
for dims,n,nr in [((2,2),4,40),((4,2),3,40),((2,2,2),2,40)]:
    run(dims,n,[0.3,1.0,3.0],nr)
    open(out,'w').write('\n'.join(log)+'\n'); print(log[-1],flush=True)
# P2b orbit
for dims in [(2,2,2),(4,4,4),(4,4,6),(4,2,2)]:
    L=Lat(dims,2); B=cube_links(L); cubes=list(itertools.product(*[range(l) for l in dims]))
    from collections import Counter
    pl=[((0,0,0),0),((1,0,0),1),((0,1,0),0),((0,0,0),1)]
    cnt=Counter()
    for t in cubes:
        m=psi(L,B,t)
        key=frozenset(m[B.index(b)][0] for b in pl)   # set of link ids of the image plaquette
        cnt[key]+=1
    log.append(f'orbit {dims}: V={L.V} distinct image plaquettes={len(cnt)} (claim V/2={L.V//2}); multiplicities={sorted(set(cnt.values()))}')
open(out,'w').write('\n'.join(log)+'\n'); print('\n'.join(log[-4:]))
