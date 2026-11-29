"""VERSION 2. twod_bound.py (result kept: A0 FAILED) tested as an upper bound the expression
x/(nu + 1/2 + sqrt(x^2 + (nu + 3/2)^2)), which I had recalled wrongly: it is Amos's LOWER bound (the ratio exceeded it by
up to 4.7 per cent). The upper bound is x/(nu + 1/2 + sqrt(x^2 + (nu + 1/2)^2)). Steps (b)-(d) use only
r_nu <= x/(x + nu + 1/2), which follows from the correct upper bound in the same way, so A1 and A2 were unaffected.
Here A0 tests both sides: lower <= r_nu <= upper.
Check of Proposition G.10 of NOTE.md (section 8): Hypothesis Z holds for SU(2) Wilson theory in 1+1 dimensions.
Ingredients: (a) Amos's bound for ratios of modified Bessel functions (D. E. Amos, Math. Comp. 28 (1974) 239-251,
cited, not reread):  r_nu(x) := I_{nu+1}(x)/I_nu(x) <= x / (nu + 1/2 + sqrt(x^2 + (nu + 1/2)^2))  for nu >= 0, x > 0;
(b) hence r_nu <= x/(x + nu + 1/2) and  log c_j = sum_{nu=1}^{2j} log r_nu <= - sum_{nu=1}^{2j} (nu + 1/2)/(x + nu + 1/2);
(c) with n = Ns*Nt >= x = beta:  c_j^n <= exp(-E_k(x)),  E_k(x) = sum_{nu=1}^{k} (nu + 1/2) x/(x + nu + 1/2), k = 2j,
    and E_k is increasing in x;  (d) S <= B(x) := sum_{k>=1} exp(-E_k(x)), R <= 2B + B^2.
PREDICATES (fixed before the first run).
 A0 (the cited inequalities, tested): lower (1 - 1e-12) <= r_nu(x) <= upper (1 + 1e-12) for nu in {0,...,300}, x on 400 log-spaced points
    in [1e-2, 1e8] (scipy ive); and at 30 random (nu, x) by mpmath with 40 digits, strictly.
 A1 (hand values, computed before the run): at x = 16: exp(-E_1) = 0.2538, exp(-E_2) = 0.02920, exp(-E_3) = 0.001652,
    B(16) <= 0.2847; each to 1e-4. Tail beyond k = 60 bounded by exp(-E_60)/(1 - exp(-3.5)) (increments >= 3.5 from k = 3).
 A2 (theorem; a failure is an error): for x in {16, 64, 1e3, 1e5, 1e8}: B(x) <= B(16), and the exact S (from the Bessel
    ratios, n = ceil(x)) is <= B(x).
 Reported: R bound 2B + B^2 at x = 16 and the certified gap (1/4) log((1+sqrt(1-R^2))/R) in units g^2 L at tau = 4.
Usage: python3 twod_bound_v2.py OUT"""
import sys, numpy as np, scipy.special as sp, mpmath as mp
out=[]; rng=np.random.default_rng(7)
A0=True; worst=0
xs=np.logspace(-2,8,400)
for nu in range(0,301):
    a=sp.ive(nu+1,xs); b=sp.ive(nu,xs); ok=(b>1e-290)&(a>1e-290); r=a[ok]/b[ok]; bd=xs[ok]/(nu+0.5+np.sqrt(xs[ok]**2+(nu+0.5)**2)); lo=xs[ok]/(nu+0.5+np.sqrt(xs[ok]**2+(nu+1.5)**2))
    if len(r): worst=max(worst,(r/bd).max()); A0&=bool(np.all(r<=bd*(1+1e-12))) and bool(np.all(r>=lo*(1-1e-12)))
mp.mp.dps=40; nm=0
for _ in range(30):
    nu=int(rng.integers(0,200)); x=mp.mpf(10)**mp.mpf(float(rng.uniform(-1,6)))
    r=mp.besseli(nu+1,x)/mp.besseli(nu,x); bd=x/(nu+mp.mpf(1)/2+mp.sqrt(x*x+(nu+mp.mpf(1)/2)**2)); lo=x/(nu+mp.mpf(1)/2+mp.sqrt(x*x+(nu+mp.mpf(3)/2)**2)); A0&=bool(lo<r<bd); nm+=1
out.append("A0 %s (largest ratio/bound on the grid %.12f; %d mpmath points)"%("MET" if A0 else "FAILED",worst,nm))
def E(k,x): nu=np.arange(1,k+1); return ((nu+0.5)*x/(x+nu+0.5)).sum()
def B(x): return sum(np.exp(-E(k,x)) for k in range(1,61))+np.exp(-E(60,x))/(1-np.exp(-3.5))
e=[np.exp(-E(k,16.)) for k in (1,2,3)]; A1=abs(e[0]-0.2538)<1e-4 and abs(e[1]-0.02920)<1e-4 and abs(e[2]-0.001652)<1e-4 and B(16.)<=0.2847+1e-4
out.append("A1 exp(-E_k(16)) = %.5f %.5f %.6f ; B(16) = %.6f %s"%(e[0],e[1],e[2],B(16.),"MET" if A1 else "FAILED"))
A2=True
for x in (16.,64.,1e3,1e5,1e8):
    n=int(np.ceil(x)); lc=np.cumsum([np.log(sp.ive(nu+1,x)/sp.ive(nu,x)) for nu in range(1,200)]); S=np.exp(n*lc).sum()
    ok=B(x)<=B(16.)+1e-15 and S<=B(x); A2&=ok
    out.append("x %.0e: exact S (n = ceil x) %.6f <= B(x) %.6f <= B(16) %.6f %s"%(x,S,B(x),B(16.),"ok" if ok else "FAILED"))
b=B(16.); R=2*b+b*b; out.append("R bound %.4f ; certified gap %.4f g^2 L (true 0.375)"%(R,np.log((1+np.sqrt(1-R*R))/R)/4))
out.append("A0 %s  A1 %s  A2 %s"%tuple("MET" if v else "FAILED" for v in (A0,A1,A2)))
print("\n".join(out)); open(sys.argv[1],'x').write("\n".join(out)+"\n")
