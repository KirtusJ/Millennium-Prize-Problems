"""Predicates (fixed before running):
P1: v(rho)=(2/pi)*int_0^rho sin^2 = (2/pi)(rho/2 - sin(2rho)/4) >= v_low for 20000-pt grid rho in (0,1].
P2: c=3/16 minimises f(c)=24c-4.5ln c: grid of c in [0.01,1] has argmin within 1e-3 of 3/16 and f(3/16)<=f(grid).
P3: smallest even N (and smallest any N) with 6*tau*N^3*b(4N/gamma,eta)<=0.01, log-space,
    for (gamma=1,tau=1,eta in .2,.1,.5) and (gamma=2,tau=1/2,eta=.2; box side N, n=N/2 reported).
    Search N=1..100000; also requires the inequality to hold for all larger N up to 100000 (monotone tail check). beta>=1 required.
P4: b <= C beta^4.5 exp(-beta eta/2), beta in [1,1000] 100000-pt grid, eta in {.1,.2,.5}; report max ratio; pass if max<=1.
"""
import math
c=3/16
def vlow(r): return (2/math.pi)*(r**3/3)*(1-r*r/5)
def logb(beta,eta):
    r2=c/beta; return -beta*eta/2+24*c-3*math.log(vlow(math.sqrt(r2)))
res=[]
bad=0;M=20000;mn=1e9
for i in range(1,M+1):
    r=i/M; ex=(2/math.pi)*(r/2-math.sin(2*r)/4); d=ex-vlow(r); mn=min(mn,d if r>.01 else mn)
    if d<-1e-15: bad+=1
print("P1 violations",bad,"of",M,"min diff (rho>.01)",mn); res.append(bad==0)
f=lambda x:24*x-4.5*math.log(x)
g=[0.01+i*0.0001 for i in range(9901)]; am=min(g,key=f)
print("P2 argmin",am,"f(3/16)",f(c),"min grid",f(am)); res.append(abs(am-c)<1e-3 and f(c)<=f(am)+1e-12)
def search(gam,tau,eta):
    ok=lambda N: 4*N/gam>=1 and math.log(6*tau*N**3)+logb(4*N/gam,eta)<=math.log(0.01)
    L=100000
    flags=[ok(N) for N in range(1,L+1)]
    first=next(N for N in range(1,L+1) if flags[N-1])
    tail=all(flags[first-1:]) 
    fe=next(N for N in range(2,L+1,2) if flags[N-1])
    return first,fe,tail
for gam,tau,eta in [(1,1,.2),(1,1,.1),(1,1,.5),(2,.5,.2)]:
    a,e,t=search(gam,tau,eta)
    print(f"P3 gamma={gam} tau={tau} eta={eta}: smallest any N={a} ({'odd' if a%2 else 'even'}), smallest even N={e} (n=N/2={e//2}), holds for all larger N<=1e5: {t}")
    res.append(t)
C=math.exp(4.5)*(3*math.pi/2)**3*c**-4.5*(1-3/80)**-3
mx=0;K=100000
for eta in (.1,.2,.5):
    for i in range(K+1):
        be=1+999*i/K
        rt=math.exp(logb(be,eta)-(math.log(C)+4.5*math.log(be)-be*eta/2)); mx=max(mx,rt)
print("P4 C=",C,"max ratio",mx); res.append(mx<=1)
print("PASS",sum(res),"FAIL",len(res)-sum(res))
