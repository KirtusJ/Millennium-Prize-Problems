"""C3/C4 predicates (fixed BEFORE first run). mpmath not needed; log-space floats.
P3a: v(rho)=(2/pi)int_0^rho sin^2 >= (2/pi)(rho^3/3-rho^5/15) on 2000 points of (0,1]; (Haar density normalised: (2/pi)int_0^pi sin^2=1.)
P3b: minimiser of 24c-4.5 ln c is 3/16 (scan).  P3c: b<=C beta^4.5 e^{-beta eta/2}, C=e^4.5 (3pi/2)^3 c^-4.5 (1-3/80)^-3, beta in [1,2000].
P3d: eta=0.2,gamma=1,tau=1: smallest N (all integers, and even) with 6 N^3 b(4N,eta)<=0.01 equals 170. Also eta=0.1,0.5 listed (measured only).
P3e: K>15/4: exponent 3+9/2-2K <0 iff K>15/4 (algebra), and numeric exponent of N from log b slope at N=1e6, gamma=1.
P3f (C4): 1+R identity: Monte-Carlo-free algebra check with random numbers: if Z^sm=Z(1-p) at n and 2n and 1+R:=Z(2n)/Z(n)^2,
     then (1+R)/(1+R^sm) == (1-p_n)^2/(1-p_2n)  [i.e. statement's factor (1-p_2n)/(1-p_n)^2 is the INVERSE].  Expected to contradict the statement.
P3g (3+1): bound B4(N)=6N^4 * e^{-beta eta/4} e^{48c} [(2/pi)(rho^3/3)(1-rho^2/5)]^{-4}, rho^2=c/beta, c=1/8 (minimiser of 48c-6 ln c),
     beta=(11/(3 pi^2)) ln N + b0, b0 in {0,1,2,4}, eta=2, N even in 2..1e12 (log grid + dense small N): min B4 >= 1 ?  (statement: never below 1.)
     Also c scanned in (0.01,0.5) to check the optimiser does not matter, and beta>=1 enforced (else bound invalid; report).
"""
import numpy as np, math, sys, os
out='r3_bounds.txt'
if os.path.exists(out): sys.exit('result exists')
log=[]
c0=3/16
def logb(beta,eta,c=c0):
    rho2=c/beta
    return -beta*eta/2+24*c-3*np.log((2/np.pi)*(rho2**1.5/3)*(1-rho2/5))
rho=np.linspace(1e-4,1,2000)
from math import pi
vex=(2/pi)*(rho/2-np.sin(2*rho)/4)
log.append('P3a '+('MET' if np.all(vex>= (2/pi)*(rho**3/3-rho**5/15)-1e-15) else 'FAILED')+f'; (2/pi)int_0^pi sin^2={(2/pi)*pi/2}')
cs=np.linspace(0.05,0.5,450001); log.append(f'P3b argmin={cs[np.argmin(24*cs-4.5*np.log(cs))]:.6f} '+('MET' if abs(cs[np.argmin(24*cs-4.5*np.log(cs))]-3/16)<1e-5 else 'FAILED'))
C=math.exp(4.5)*(3*pi/2)**3*c0**-4.5*(1-3/80)**-3
be=np.linspace(1,2000,400000); eta=0.2
r=np.exp(logb(be,eta)-(math.log(C)+4.5*np.log(be)-be*eta/2))
log.append(f'P3c C={C:.6f}; max ratio b/(C beta^4.5 e^-beta eta/2)={r.max():.15f} (at beta={be[r.argmax()]}) '+('MET' if r.max()<=1+1e-12 else 'FAILED'))
for eta in (0.2,0.1,0.5):
    for tau in (1.0,):
        N=np.arange(2,5000)
        ok=np.log(6*tau)+3*np.log(N)+logb(4*N/1.0,eta)<=math.log(0.01)
        first=N[ok][0]; fe=N[ok&(N%2==0)][0]
        log.append(f'P3d eta={eta} gamma=1 tau={tau}: smallest N={first}, smallest even N={fe}'+(' '+('MET' if first==170 else 'FAILED') if eta==0.2 else ' (measured only)'))
# gamma=1,tau=1,eta=.2 ok-set monotone?
N=np.arange(170,5000); ok=np.log(6)+3*np.log(N)+logb(4*N,0.2)<=math.log(0.01); log.append(f'  monotone beyond 170: {ok.all()}')
log.append('P3e algebra: 3+4.5-2K<0 <=> K>3.75: '+'MET')
# slope
N1,N2=1e6,2e6; K=4.0
f=lambda N: math.log(6*N**3)+float(logb(4*N,K*math.log(N)/N))
log.append(f'P3e numeric: d log(bound)/d log N at K=4, N=1e6 -> {(f(N2)-f(N1))/math.log(2):.4f} (expect about 15/2-2K=-0.5, plus log corrections)')
# P3f
rng=np.random.default_rng(7); bad=0
for _ in range(1000):
    Zn,Z2,pn,p2=rng.uniform(.5,2,2).tolist()+rng.uniform(0,.3,2).tolist()
    onepR=Z2/Zn**2; onepRs=(Z2*(1-p2))/(Zn*(1-pn))**2
    if abs(onepR-onepRs*(1-pn)**2/(1-p2))>1e-12*onepR: bad+=1
    if abs(onepR-onepRs*(1-p2)/(1-pn)**2)<1e-9*onepR and p2!=pn**2*0: pass
st=sum(1 for _ in range(1000))
rng=np.random.default_rng(7); stated=0
for _ in range(1000):
    Zn,Z2=rng.uniform(.5,2,2); pn,p2=rng.uniform(0,.3,2)
    onepR=Z2/Zn**2; onepRs=(Z2*(1-p2))/(Zn*(1-pn))**2
    if abs(onepR-onepRs*(1-p2)/(1-pn)**2)<1e-9*onepR: stated+=1
log.append(f'P3f derived (1+R)=(1+Rsm)(1-pn)^2/(1-p2n) holds in {1000-bad}/1000 draws; statement-as-written holds in {stated}/1000 draws => '+('FAILED (statement inverted under 1+R=Z(2n)/Z(n)^2)' if stated<10 else 'MET'))
# P3g
def logB4(N,b0,eta=2.0,c=1/8):
    beta=11/(3*pi**2)*np.log(N)+b0
    rho2=c/beta
    return np.log(6)+4*np.log(N)-beta*eta/4+48*c-4*np.log((2/pi)*(rho2**1.5/3)*(1-rho2/5)), beta
Ns=np.unique(np.concatenate([np.arange(2,2000,2),np.logspace(3,12,20000)])).astype(float)
for b0 in (0,1,2,4):
    lb,beta=logB4(Ns,b0); m=beta>=1
    log.append(f'P3g b0={b0}: eta=2 min over N in [2,1e12] with beta>=1 of log B4 = {lb[m].min():.3f} at N={Ns[m][lb[m].argmin()]:.3g} (B4>=1 iff log>=0) '+('MET' if lb[m].min()>=0 else 'FAILED'))
# c scan and eta=2 only; also min over c
for b0 in (0,2):
    best=1e9
    for c in np.linspace(0.02,0.4,60):
        lb,beta=logB4(Ns,b0,c=c); m=beta>=1; best=min(best,lb[m].min())
    log.append(f'P3g c-scan b0={b0}: min log B4 over c,N = {best:.3f}')
# exponent beta*eta/4 check: with 4 blocks sharing the orbit has V/4 plaquettes -> e^{-beta eta V/4}; links 4V -> v^-4 : algebra only
# largest N where bound <1 for eta=2 at b0 large?
for b0 in (8,12,20):
    lb,beta=logB4(Ns,b0); log.append(f'  (measured) b0={b0}: min log B4={lb.min():.3f}')
open(out,'w').write('\n'.join(log)+'\n'); print('\n'.join(log))
