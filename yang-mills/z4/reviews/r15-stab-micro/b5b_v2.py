"""P5b rerun (v2) after b1b2.py failed P5b by my own precision defect (1+2S rounded at 60 digits when u~131).
Predicate unchanged: for N in {4,8,16,24,50,96,200,1000}, gamma in {0.1,1,2pi,20,80}, tau in {1,2,6,10}:
 2 tau N^3 log theta(u,0) <= 4 tau N^3 e^-u/(1-e^-3u), u=pi^2 N/(6 gamma). Uses log1p(2S); mp.dps=60; relative slack 1e-45.
"""
from mpmath import mp, mpf, exp, log1p, pi
mp.dps=60
bad=cnt=0
for N in [4,8,16,24,50,96,200,1000]:
  for g in [mpf('0.1'),mpf(1),2*pi,20,80]:
    for tau in [1,2,6,10]:
      u=pi**2*N/(6*g); S=sum(exp(-u*k*k) for k in range(1,400))
      l=2*tau*N**3*log1p(2*S); r=4*tau*N**3*exp(-u)/(1-exp(-3*u)); cnt+=1
      if l>r*(1+mpf(10)**-45): bad+=1
s="P5b v2 | met=%d failed=%d measured_only=0\n"%(cnt-bad,bad)
open("b5b_v2_result.txt","x").write(s); print(s)
