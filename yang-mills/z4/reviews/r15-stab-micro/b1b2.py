"""Micro-review of Proposition G.17 (B1) and its instance claim G.13 (B2).
PREDICATES fixed before the first run (seed 20260528 fixed; mpmath 60 digits; tol 1e-40 on exact-arithmetic
quantities, because mpmath at 60 digits carries rounding ~1e-58; tol is the working precision, nothing else):
 P1 (algebra, for all): for random positive Z0(n0),Z0(2n0), random c (incl. +-1e6), delta>=0 (incl. 0), random
    d_n in [-delta n, delta n] (incl. both boundary signs), L(n)=logZ0+cn+d_n: 2L(n0)-L(2n0) <= 2logZ0(n0)-logZ0(2n0)+4 delta n0 + tol.
 P1b tightness: d_n0=+delta n0, d_2n0=-2 delta n0 gives equality within tol (factor 4 cannot be lowered).
 P1c c-invariance: LHS-of-conclusion independent of c within tol.
 P2 (spectral): random positive spectra (dim 1..6) for Z and Z0, Z(n)=sum lam^n; delta_needed(c)=max(|d_n0|/n0,|d_2n0|/2n0)
    for random c incl. extreme; conclusion holds with delta=delta_needed; also R>=0 for both (not used by the proof; measured).
    Hypothesis count: qualifying cases / total reported (all qualify by construction since delta is the minimal one; also
    count cases where a smaller-than-needed delta (0.5*needed) is used: conclusion is then expected to FAIL sometimes - measured only).
 P3 one-sided: E_n0 in [0,e^eps-1] incl. 0 and boundary; E_2n0 >=0 arbitrary incl. 0 and huge: log(1+R)<=log(1+R0)+2eps+tol.
    P3b counter-check: if E_2n0 could be <0 (down to -0.5) the bound can fail (shows lower bound at 2n0 is used) - measured only.
 P4 criterion: (1+r0)e^{4 delta n0}<2 and R0<=r0 => R<1.
 P5 (B2 instance): sign check by random GTheta,M: Z=GTheta*M, 1<=M_n<=1+E_n => 1+R <= (1+R0)(1+E_n0)^2 and
    >= (1+R0)/(1+E_2n0); and 2 log(1+E_n)=2 tau N^3 log theta(u,0) <= 4 tau N^3 e^-u/(1-e^-3u) on a grid
    (N,gamma,tau), u=pi^2 N/(6 gamma), theta(u,0)=1+2 sum_{k>=1} e^{-u k^2}.
"""
import random, sys
from mpmath import mp, mpf, log, exp, pi
mp.dps = 60
random.seed(20260528)
TOL = mpf(10)**-40
res = []
def rnd(a, b): return mpf(random.uniform(a, b))
def logsum(lams, n): return log(sum(l**n for l in lams))
def lhs(Lf, n0): return 2*Lf(n0) - Lf(2*n0)

# P1
bad = 0; N1 = 20000
for i in range(N1):
    n0 = random.choice([2,4,6,8,10,100]); 
    a0 = rnd(-30, 30); b0 = rnd(-60, 60)           # log Z0(n0), log Z0(2n0), unconstrained
    c = random.choice([mpf(0), rnd(-5,5), mpf(10)**6, -mpf(10)**6, mpf(10)**12])
    delta = random.choice([mpf(0), rnd(0,1e-6), rnd(0,1), rnd(0,50)])
    mode = random.choice(['rand','b1','b2','b3','b4'])
    def d(n):
        if mode=='rand': return rnd(-1,1)*delta*n
        s = {'b1':(1,1),'b2':(-1,-1),'b3':(1,-1),'b4':(-1,1)}[mode]
        return s[0 if n==n0 else 1]*delta*n
    LZ0 = {n0:a0, 2*n0:b0}
    Lf = lambda n: LZ0[n] + c*n + d(n)
    base = 2*a0 - b0
    if not (lhs(Lf,n0) <= base + 4*delta*n0 + TOL): bad += 1
res.append(("P1", N1-bad, bad, 0))
# P1b
bad=0
for i in range(2000):
    n0=random.choice([2,4,8]); delta=rnd(0,3); c=rnd(-1e6,1e6); a0=rnd(-9,9); b0=rnd(-9,9)
    Lf = lambda n: (a0 if n==n0 else b0) + c*n + (delta*n0 if n==n0 else -delta*2*n0)
    if abs((lhs(Lf,n0)-(2*a0-b0)) - 4*delta*n0) > TOL*(1+abs(c)*n0): bad+=1
res.append(("P1b tightness", 2000-bad, bad, 0))
# P1c
bad=0
for i in range(2000):
    n0=4; a0=rnd(-9,9); b0=rnd(-9,9); d1=rnd(-1,1); d2=rnd(-2,2)
    v=[2*(a0+c*n0+d1)-(b0+2*c*n0+d2) for c in (mpf(0), mpf(10)**9, -mpf(10)**9)]
    if max(v)-min(v) > TOL*10: bad+=1
res.append(("P1c c-invariance", 2000-bad, bad, 0))
# P2
met=bad=0; Rneg=0; shortfail=0; tot=0
for i in range(5000):
    n0=random.choice([2,4,6,10])
    lam=[rnd(0.05,3) for _ in range(random.randint(1,6))]; mu=[rnd(0.05,3) for _ in range(random.randint(1,6))]
    c=random.choice([mpf(0), rnd(-3,3), mpf(10)**5, -mpf(10)**5])
    D=lambda n: logsum(lam,n)-logsum(mu,n)-c*n
    dn=max(abs(D(n0))/n0, abs(D(2*n0))/(2*n0))
    Lf=lambda n: logsum(lam,n)
    L0=lambda n: logsum(mu,n)
    base=lhs(L0,n0)
    tot+=1
    if lhs(Lf,n0) <= base+4*dn*n0+TOL: met+=1
    else: bad+=1
    if lhs(Lf,n0)<-TOL or base<-TOL: Rneg+=1
    if dn>0 and lhs(Lf,n0) > base+4*(dn/2)*n0 + TOL: shortfail+=1
res.append(("P2 spectral", met, bad, 0)); 
res.append(("P2 R>=0 violations (measured)", 0, 0, Rneg))
res.append(("P2 half-delta exceeded (measured: delta not improvable by 2 in general)", 0, 0, shortfail))
# P3
bad=0; N3=20000
for i in range(N3):
    n0=random.choice([2,4,6]); R0l=rnd(-5,5); b0=rnd(-5,5)  # log Z0 at n0, 2n0
    eps=random.choice([mpf(0), rnd(0,1e-8), rnd(0,1), rnd(0,10)])
    En=random.choice([mpf(0), exp(eps)-1, rnd(0,1)*(exp(eps)-1)])
    E2=random.choice([mpf(0), rnd(0,1), mpf(10)**6])
    Zn=exp(R0l)*(1+En); Z2=exp(b0)*(1+E2)
    LHS=2*log(Zn)-log(Z2); base=2*R0l-b0
    if not (LHS <= base+2*eps+TOL): bad+=1
res.append(("P3 one-sided", N3-bad, bad, 0))
cf=0
for i in range(5000):
    eps=rnd(0,1); En=exp(eps)-1; E2=-rnd(0,0.5)
    if 2*log(1+En)-log(1+E2) > 2*eps+TOL: cf+=1
res.append(("P3b E_2n0<0 breaks bound (measured count of breaks of 5000)", 0, 0, cf))
# P4
bad=0; q=0
for i in range(5000):
    n0=4; lam=[rnd(0.05,3) for _ in range(random.randint(1,4))]; mu=[rnd(0.05,3) for _ in range(random.randint(1,4))]
    c=rnd(-2,2)
    D=lambda n: logsum(lam,n)-logsum(mu,n)-c*n
    dn=max(abs(D(n0))/n0, abs(D(2*n0))/(2*n0))
    R0=exp(2*logsum(mu,n0)-logsum(mu,2*n0))-1; R=exp(2*logsum(lam,n0)-logsum(lam,2*n0))-1
    if (1+R0)*exp(4*dn*n0)<2:
        q+=1
        if not R<1: bad+=1
res.append(("P4 criterion (qualifying cases %d of 5000)"%q, q-bad, bad, 5000-q))
# P5 instance
bad=0
for i in range(20000):
    GT0=rnd(-5,5); GT1=rnd(-5,5)   # log G Theta at n, 2n
    E1=exp(rnd(-8,3)); E2=exp(rnd(-8,3))
    M1=1+rnd(0,1)*E1; M2=1+rnd(0,1)*E2
    if random.random()<.1: M1=mpf(1)
    if random.random()<.1: M1=1+E1
    if random.random()<.1: M2=mpf(1)
    if random.random()<.1: M2=1+E2
    onepR0=exp(2*GT0-GT1); onepR=exp(2*(GT0+log(M1))-(GT1+log(M2)))
    if not (onepR <= onepR0*(1+E1)**2*(1+mpf(10)**-50) and onepR >= onepR0/(1+E2)*(1-mpf(10)**-50)): bad+=1
res.append(("P5a sandwich from 1<=M<=1+E", 20000-bad, bad, 0))
bad=0; cnt=0
for N in [4,8,16,24,50,96,200,1000]:
    for g in [mpf('0.1'),mpf(1),2*pi,20,80]:
        for tau in [mpf(1),mpf(2),mpf(6),mpf(10)]:
            u=pi**2*N/(6*g)
            th=1+2*sum(exp(-u*k*k) for k in range(1,400))
            lhs2=2*tau*N**3*log(th)
            rhs=4*tau*N**3*exp(-u)/(1-exp(-3*u))
            cnt+=1
            if lhs2>rhs*(1+mpf(10)**-45): bad+=1
res.append(("P5b monopole term <= quoted (grid %d)"%cnt, cnt-bad, bad, 0))
out=open("b1b2_result.txt","x")
for r in res:
    out.write("%s | met=%d failed=%d measured_only=%d\n"%r); print("%s | met=%d failed=%d measured_only=%d"%r)
out.close()
