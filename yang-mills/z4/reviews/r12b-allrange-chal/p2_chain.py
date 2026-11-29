"""A4 challenger program. Predicates fixed BEFORE first run.
Model: spins in S={0..s-1} (uniform q), periodic Z_M, weight exp(-sum_x sum_J Phi_J(sigma_{x+J})), J subset of {0..D} containing 0,
Phi_J random real tables. Xi(M) computed EXACTLY two independent ways: brute force over s^M configs, and transfer matrix on D-windows (M>=D+1).
Hypothesis check first: only instances with s_{2m}<1 (s_j=tau^(j-2)B, tau=tanh(C/2), B=(e^2C-1)(1-e^-2C)) qualify for the final inequality; report how many.
T0: brute == transfer (rel 1e-9) wherever both computable.
T1: |logXi(M)-logXi_r(M)| <= M*W_r (+1e-9)  for M in {n,2n} and also small wrapped M (M in 3..8), W_r=sum_{diam J>=r} sup|Phi_J|.
T2: for every shape J (diam d<r) the number of anchors a in 0..r-1 with a<=r-1<a+d  [crossing the cut after site r-1] equals d (programmatic count).
T3: Delta(K) <= 2*osc(V) <= 2C, K the block kernel on S^r, Delta computed from entries; C=sum_J diam(J)*osc(Phi_J) over shapes with diam<r (truncated) -- and also with all shapes (C_full >= C_trunc).
T4: Xi_r(j r)=Tr K^j  (j>=2) matches the exact truncated chain (rel 1e-9).
T5: |Tr K^j/mu0^j - 1| <= s_j  for j=2..12 (+1e-12 absolute slack, double roundoff).
T6: if s_{2m}<1: log(Xi(n)^2/Xi(2n)) <= 4nW_r+2log(1+s_m)-log(1-s_{2m}) (+1e-9).
Tolerances: 1e-9 relative = double roundoff of exp/trace sums of size <= 1e6 terms with magnitudes e^{+-30}.
Seed 20261128. Result file result_p2.txt, never overwritten.
"""
import numpy as np, itertools, sys, os, math
rng=np.random.default_rng(20261128)
if os.path.exists('result_p2.txt'): sys.exit('refuse overwrite')
class Chain:
    def __init__(s_,s,D,shapes,tables): s_.s=s;s_.D=D;s_.shapes=shapes;s_.tab=tables
    def diam(s_,J): return max(J)
def make(s,D,scale,kappa,nshapes):
    allJ=[(0,)+c for k in range(0,D+1) for c in itertools.combinations(range(1,D+1),k)]
    idx=rng.choice(len(allJ),size=min(nshapes,len(allJ)),replace=False)
    shapes=[allJ[i] for i in idx]; tabs=[]
    for J in shapes:
        tabs.append(rng.normal(size=(s,)*len(J))*scale*math.exp(-kappa*max(J)))
    return Chain(s,D,shapes,tabs)
def trunc(ch,r):
    sel=[i for i,J in enumerate(ch.shapes) if max(J)<r]
    return Chain(ch.s,ch.D,[ch.shapes[i] for i in sel],[ch.tab[i] for i in sel])
def brute_logXi(ch,M):
    s=ch.s; sig=np.indices((s,)*M).reshape(M,-1); E=np.zeros(sig.shape[1])
    for J,t in zip(ch.shapes,ch.tab):
        for x in range(M):
            E+=t[tuple(sig[(x+j)%M] for j in J)]
    m=(-E).max(); return m+math.log(np.exp(-E-m).sum())
def tm_logXi(ch,M):
    s,D=ch.s,ch.D; N=s**D
    sig=np.indices((s,)*(D+1)).reshape(D+1,-1); E=np.zeros(sig.shape[1])
    for J,t in zip(ch.shapes,ch.tab): E+=t[tuple(sig[j] for j in J)]
    w=np.exp(-E).reshape((s,)*(D+1))   # w[s0..sD]
    T=np.zeros((N,N))
    for c in itertools.product(range(s),repeat=D+1):
        a=np.ravel_multi_index(c[:D],(s,)*D); b=np.ravel_multi_index(c[1:],(s,)*D); T[a,b]+=w[c]
    ev=np.linalg.eigvals(np.linalg.matrix_power(T/np.abs(np.linalg.eigvals(T)).max(),1))
    ev=np.linalg.eigvals(T); mu=np.abs(ev).max()
    return M*math.log(mu)+math.log(((ev/mu)**M).sum().real)
def logXi(ch,M,force=None):
    if force=='b' or (force is None and ch.s**M<=1<<18): return brute_logXi(ch,M)
    return tm_logXi(ch,M)
def block_K(ch,r):
    s=ch.s; N=s**r; K=np.zeros((N,N)); V=np.zeros((N,N))
    xs=list(itertools.product(range(s),repeat=r))
    for i,x in enumerate(xs):
        for j,y in enumerate(xs):
            sg=x+y; U=0.0;Vv=0.0
            for a in range(r):
                for J,t in zip(ch.shapes,ch.tab):
                    val=t[tuple(sg[a+k] for k in J)]
                    if a+max(J)>=r: Vv+=val
                    else: U+=val
            K[i,j]=math.exp(-U-Vv); V[i,j]=Vv
    return K,V
def Delta(K):
    L=np.log(K); b=0
    for i in range(len(L)):
        d=L[i][None,:]-L; b=max(b,(d.max(1)-d.min(1)).max())
    return b
osc=lambda t: t.max()-t.min()
Wr=lambda ch,r: sum(np.abs(t).max() for J,t in zip(ch.shapes,ch.tab) if max(J)>=r)
fails={k:0 for k in ['T0','T1','T2','T3','T4','T5','T6']}; met={k:0 for k in fails}
qual=0; total=0; worstslack=-1e9; log=[]
def chk(k,ok,msg=''):
    if ok: met[k]+=1
    else: fails[k]+=1; log.append(f"FAIL {k} {msg}")
for it in range(60):
    s=int(rng.choice([2,2,3])); D=int(rng.integers(2,6)); r=int(rng.integers(2,max(3,min(D+1,5)))); 
    if s==3 and r>3: r=3
    m=int(rng.choice([2,3,4])); n=r*m
    ch=make(s,D,rng.uniform(0.02,0.6),rng.uniform(0.0,1.2),int(rng.integers(3,12)))
    total+=1
    # T2
    for J in ch.shapes:
        d=max(J)
        if d<r: chk('T2',sum(1 for a in range(r) if a<=r-1<a+d)==d,str(J))
    # T1 (several M incl wrapped)
    chr_=trunc(ch,r); W=Wr(ch,r)
    for M in [3,4,5,6,8,n,2*n]:
        if s**M<=1<<18 or M>=D+1:
            if s**M>1<<18 and M<D+1: continue
            lf=logXi(ch,M); lt=logXi(chr_,M)
            chk('T1',abs(lf-lt)<=M*W+1e-9,f"M={M} diff={lf-lt} bound={M*W}")
    # T0
    for M in [D+1,D+2,6]:
        if M>=D+1 and s**M<=1<<18:
            chk('T0',abs(brute_logXi(ch,M)-tm_logXi(ch,M))<1e-9*max(1,M),f"M={M}")
    # T3..T6
    K,V=block_K(chr_,r); Dl=Delta(K); C=sum(max(J)*osc(t) for J,t in zip(chr_.shapes,chr_.tab))
    Cfull=sum(max(J)*osc(t) for J,t in zip(ch.shapes,ch.tab))
    chk('T3',Dl<=2*osc(V)+1e-9 and 2*osc(V)<=2*C+1e-9,f"D={Dl} oscV={osc(V)} C={C}")
    ev=np.linalg.eigvals(K); ev=ev[np.argsort(-np.abs(ev))]; mu=ev[0].real
    tau=math.tanh(C/2); B=(math.exp(2*C)-1)*(1-math.exp(-2*C)); sj=lambda j: tau**(j-2)*B
    for j in range(2,13):
        tr=((ev/mu)**j).sum().real
        chk('T5',abs(tr-1)<=sj(j)+1e-12,f"j={j} tr-1={tr-1} s={sj(j)}")
    for j in [m,2*m]:
        lt=logXi(chr_,j*r) ; chk('T4',abs(lt-(j*math.log(mu)+math.log(((ev/mu)**j).sum().real)))<1e-9*max(1,j),f"j={j}")
    if sj(2*m)<1:
        qual+=1
        lhs=2*logXi(ch,n)-logXi(ch,2*n); rhs=4*n*W+2*math.log(1+sj(m))-math.log(1-sj(2*m))
        worstslack=max(worstslack,lhs-rhs); chk('T6',lhs<=rhs+1e-9,f"lhs={lhs} rhs={rhs} (s={s},D={D},r={r},m={m},C={C:.3f})")
lines=[f"instances {total}; qualify for T6 (s_2m<1): {qual}"]+[f"{k}: met {met[k]} failed {fails[k]}" for k in fails]+[f"max(lhs-rhs) over qualifying = {worstslack:.6g} (negative = inequality holds with room)"]+log[:20]
open('result_p2.txt','w').write("\n".join(lines)+"\n"); print("\n".join(lines))
sys.exit(1 if any(fails.values()) else 0)
