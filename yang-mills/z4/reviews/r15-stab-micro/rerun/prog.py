"""
PREDICATES (stated before running):
 PA: for eps>=0, 0<=E1<=e^eps-1, E2>=0:  log((1+E1)^2/(1+E2)) <= 2*eps.
 PB: |d1|<=delta*n0, |d2|<=2*delta*n0, delta>=0, n0>=0, c real:
     2(c*n0+d1)-(2*c*n0+d2) <= 4*delta*n0, equality attainable.
 PC: PA fails if E2 may be in [-0.5,0).

PROOF A. Since E1>=0, 1+E1>0, and 1+E2>=1>0, so the log is defined and
 log((1+E1)^2/(1+E2)) = 2 log(1+E1) - log(1+E2).
 E1<=e^eps-1 => 1+E1<=e^eps => 2log(1+E1)<=2eps (log monotone).
 E2>=0 => 1+E2>=1 => log(1+E2)>=0. Subtract: value <= 2eps. QED. E2 unbounded is fine:
 larger E2 only lowers the value (no upper bound on E2 is used).
PROOF B. The c*n0 terms cancel: 2c*n0+2d1-2c*n0-d2 = 2*d1-d2 (c irrelevant).
 2*d1<=2*delta*n0 and -d2<=|d2|<=2*delta*n0, so 2d1-d2<=4*delta*n0. QED.
 Equality: d1=delta*n0, d2=-2*delta*n0 (both within bounds) gives exactly 4*delta*n0.
COUNTEREXAMPLE for negative E2: 1+E2=0.5 gives -log(0.5)=+log2>0, so with E1 at bound
 value = 2eps+log 2 > 2eps. E.g. eps=1,E1=e-1,E2=-0.5: 2.693147 > 2.
 (Also true for any E2<0, and for eps=0,E1=0: log 2 > 0.)
"""
import math, random
random.seed(12345)
tol = 1e-12
nA = nB = 0; badA = badB = 0
def chkA(eps, E1, E2):
    global nA, badA
    nA += 1
    v = 2*math.log1p(E1) - math.log1p(E2)
    if v > 2*eps + tol: badA += 1
for _ in range(200000):
    eps = random.choice([0.0, 1e-9, random.random(), random.uniform(0, 20)])
    b = math.expm1(eps)
    E1 = random.choice([0.0, b, random.uniform(0, b)])
    E2 = random.choice([0.0, 1e12, 1e300, random.uniform(0, 10), 10**random.uniform(-9, 15)])
    chkA(eps, E1, E2)
for eps in [0, 0.5, 1, 5]:
    for E1 in [0, math.expm1(eps)]:
        for E2 in [0, 1e15]:
            chkA(eps, E1, E2)
attB_eq = 0
def chkB(c, n0, delta, d1, d2):
    global nB, badB, attB_eq
    nB += 1
    lhs = 2*(c*n0+d1) - (2*c*n0+d2)
    ub = 4*delta*n0
    # c=1e9 loses precision in floats: tolerate rounding of order ulp(c*n0)
    t = 1e-6*max(1, abs(c*n0))*1e-9 + 1e-9*max(1,ub)
    if lhs > ub + max(t, 4*abs(c*n0)*2.3e-16): badB += 1
    if abs(lhs-ub) <= max(t, 4*abs(c*n0)*2.3e-16): attB_eq += 1
for _ in range(200000):
    n0 = random.choice([0.0, 1.0, random.uniform(0, 1000)])
    delta = random.choice([0.0, random.random(), random.uniform(0, 10)])
    c = random.choice([1e9, -1e9, 0.0, random.uniform(-100, 100)])
    d1 = random.choice([delta*n0, -delta*n0, random.uniform(-1, 1)*delta*n0])
    d2 = random.choice([2*delta*n0, -2*delta*n0, random.uniform(-2, 2)*delta*n0])
    chkB(c, n0, delta, d1, d2)
# exact equality case with exact arithmetic (small c) 
from fractions import Fraction as F
eq_exact = True
for c in [F(10**9), F(-10**9), F(0)]:
    for delta in [F(0), F(1, 3), F(7)]:
        n0 = F(5)
        d1, d2 = delta*n0, -2*delta*n0
        lhs = 2*(c*n0+d1) - (2*c*n0+d2)
        eq_exact &= (lhs == 4*delta*n0)
# negative E2
ce = 2*math.log1p(math.expm1(1)) - math.log1p(-0.5)
neg_viol = 0; neg_n = 0
for _ in range(10000):
    eps = random.uniform(0, 5); E1 = math.expm1(eps); E2 = random.uniform(-0.5, -1e-6)
    neg_n += 1
    if 2*math.log1p(E1) - math.log1p(E2) > 2*eps + 1e-12: neg_viol += 1
out = f"""Claim A cases tested: {nA}; violations: {badA}
Claim B cases tested: {nB}; violations: {badB}; near-equality hits: {attB_eq}
Claim B exact-rational equality cases (c=+-1e9,0; delta=0,1/3,7): all equal 4*delta*n0 = {eq_exact}
Negative-E2 test: {neg_n} cases with E2 in [-0.5,0), E1 at bound: {neg_viol} violate Claim A.
Counterexample: eps=1, E1=e-1, E2=-0.5 -> LHS={ce:.6f} > 2 (excess log2={math.log(2):.6f}). Claim A FAILS for negative E2.
"""
print(out)
with open("result_rerun.txt", "x") as f: f.write(out)
import sys; sys.exit(0 if badA == 0 and badB == 0 and eq_exact else 1)
