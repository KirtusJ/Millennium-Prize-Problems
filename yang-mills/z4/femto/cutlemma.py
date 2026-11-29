"""Test of the cut lemma of NOTE.md (section 2). Finite spaces. A joint law p(x,y) = a(x) b(y) exp(-W(x,y)) / Z with
osc(W) = max W - min W <= w. rho = maximal correlation of X and Y = second singular value of
D_x^{-1/2} p D_y^{-1/2} (D = marginals). Delta = projective (Hilbert) diameter of the kernel k = exp(-W):
Delta = max over x,x',y,y' of log( k(x,y) k(x',y') / (k(x,y') k(x',y)) ) <= 2 w.
PREDICATES (fixed before the first run).
 C0 control (known answer, derived twice: by diagonalising the 2x2 symmetric kernel, and from E[XY] of the
    two-spin Ising pair): a = b = (1/2,1/2), W = [[-J, J],[J, -J]]: rho = tanh(J) = tanh(w/2), to 1e-12, J in {0.1,1,3}.
 C1 (the lemma proved in NOTE.md; a failure is an error of the program or of the proof): rho^2 <= 1 - exp(-2w)
    in every instance.
 C2 (cited, Birkhoff 1957 / Hopf 1963, not reread; stipulated expectation, either outcome kept): rho <= tanh(Delta/4)
    in every instance (tolerance 1e-10).
 Instances (seed 20261129): sizes (nx, ny) in {2,3,5,12,30}^2; w in {0.1, 0.5, 1, 2, 4, 8};
  family R: W uniform in [0,w], a, b Dirichlet(1);  family S (skewed): W in {0, w} with random signs, a, b
  Dirichlet(0.2);  family A (adversarial search for C2): 200 steps of random local search on a sign matrix and the
  weights, maximising rho - tanh(Delta/4), at sizes up to 5.
Usage: python3 cutlemma.py OUT"""
import sys, numpy as np
rng=np.random.default_rng(20261129)
def rho_delta(a,b,W):
    k=np.exp(-(W-W.min())); p=a[:,None]*k*b[None,:]; p/=p.sum(); px=p.sum(1); py=p.sum(0)
    M=p/np.sqrt(px[:,None]*py[None,:]); s=np.linalg.svd(M,compute_uv=False); rho=s[1] if len(s)>1 else 0.0
    lk=-W; # Delta = max_{x,x'} [ max_y (lk[x,y]-lk[x',y]) - min_y (lk[x,y]-lk[x',y]) ]
    d=lk[:,None,:]-lk[None,:,:]; Delta=(d.max(2)-d.min(2)).max()
    return rho,Delta
out=[]; C0=C1=C2=True; worst1=-1; worst2=-9; n=0
for J in (0.1,1.0,3.0):
    r,D=rho_delta(np.array([.5,.5]),np.array([.5,.5]),np.array([[-J,J],[J,-J]])); ok=abs(r-np.tanh(J))<1e-12 and abs(D-4*J)<1e-12; C0&=ok
    out.append("C0 J=%.1f: rho %.12f tanh J %.12f Delta %.6f %s"%(J,r,np.tanh(J),D,"MET" if ok else "FAILED"))
def check(a,b,W,w):
    global C1,C2,worst1,worst2,n
    r,D=rho_delta(a,b,W); n+=1
    m1=r*r-(1-np.exp(-2*w)); m2=r-np.tanh(D/4); worst1=max(worst1,m1); worst2=max(worst2,m2)
    if m1>1e-12: C1=False
    if m2>1e-10: C2=False
    return m2
for nx in (2,3,5,12,30):
    for ny in (2,3,5,12,30):
        for w in (0.1,0.5,1,2,4,8):
            for rep in range(20):
                check(rng.dirichlet(np.ones(nx)),rng.dirichlet(np.ones(ny)),rng.uniform(0,w,(nx,ny)),w)
                check(rng.dirichlet(0.2*np.ones(nx))+1e-12,rng.dirichlet(0.2*np.ones(ny))+1e-12,w*rng.integers(0,2,(nx,ny)).astype(float),w)
out.append("families R and S: %d instances; max of rho^2 - (1 - e^{-2w}) = %.3e ; max of rho - tanh(Delta/4) = %.3e"%(n,worst1,worst2))
best=-9
for nx in (2,3,4,5):
    for w in (0.5,2,4):
        for start in range(10):
            S=rng.integers(0,2,(nx,nx)).astype(float); la=rng.normal(size=nx); lb=rng.normal(size=nx)
            f=lambda S,la,lb: check(np.exp(la)/np.exp(la).sum(),np.exp(lb)/np.exp(lb).sum(),w*S,w)
            cur=f(S,la,lb)
            for it in range(200):
                S2=S.copy(); la2=la.copy(); lb2=lb.copy(); t=rng.integers(0,3)
                if t==0: i,j=rng.integers(0,nx,2); S2[i,j]=1-S2[i,j]
                elif t==1: la2+=0.5*rng.normal(size=nx)
                else: lb2+=0.5*rng.normal(size=nx)
                v=f(S2,la2,lb2)
                if v>cur: S,la,lb,cur=S2,la2,lb2,v
            best=max(best,cur)
out.append("family A (search): best rho - tanh(Delta/4) found = %.3e ; total instances %d"%(best,n))
out.append("C0 %s  C1 %s  C2 %s"%(*("MET" if v else "FAILED" for v in (C0,C1)),"held" if C2 else "did NOT hold"))
print("\n".join(out)); open(sys.argv[1],'x').write("\n".join(out)+"\n")
