"""Hypothesis Z (NOTE.md section 6) along a genuine refinement, in the one case where everything is explicit:
SU(2) Wilson lattice gauge theory in 1+1 dimensions on a torus (space a circle of length Lc, time period T).
Transfer eigenvalues on the physical space (class functions of the spatial holonomy): lambda_j = c_j(beta)^Ns,
c_j = I_{2j+1}(beta)/I_1(beta), j = 0, 1/2, 1, ... (multiplicity one), so  Z(Ns, Nt) = sum_j c_j^(Ns Nt).
Refinement: a = Lc/Ns, beta = 4/(g^2 a^2), Nt = T/a. Continuum (heat-kernel) values: E_j = g^2 Lc j(j+1)/2.
Units g^2 Lc = 1, so gap = 3/8 and the only parameter is tau = T (in units 1/(g^2 Lc)) with Nt = tau * Ns^2 * ... :
with Lc = 1, g = 1: a = 1/Ns, beta = 4 Ns^2, Nt = tau Ns (T = tau).
R(Ns) = Z(Ns,Nt)^2 / Z(Ns, 2Nt) - 1; certified gap = log((1+sqrt(1-R^2))/R) / T.
PREDICATES (fixed before the first run).
 Y0 control: c_j by scipy (ive) agrees with mpmath (30 digits) to relative 1e-10 for beta in {64, 4096, 262144} and
    2j+1 in {2, 5, 40}.
 Y1 control (known answer, computed by hand before the run): at tau = 4, S(4) = e^{-1.5} + e^{-4} + e^{-7.5} + ...
    = 0.24201, S(8) = e^{-3} + e^{-8} + ... = 0.05012, R_cont = 1.24201^2 / 1.05012 - 1 = 0.46896; each tested to 2e-5
    (the hand values are rounded to five figures).
 Y2 (expectation, either outcome kept): at tau = 4, R(Ns) < 1 for every Ns in {2,4,...,4096}, and |R(Ns) - R_cont|
    decreases from Ns = 8 on and is below 1e-4 at Ns = 4096.
 Y3 (theorem G.5; a failure is an error): certified gap <= true lattice gap in physical units, -Ns log c_{1/2}, for
    every Ns.
Usage: python3 twod.py OUT"""
import sys, numpy as np, scipy.special as sp, mpmath as mp
out=[]
def c(j2,beta):  # j2 = 2j
    return sp.ive(j2+1,beta)/sp.ive(1,beta)
Y0=True
for beta in (64.,4096.,262144.):
    for nu in (2,5,40):
        r=c(nu-1,beta); mp.mp.dps=30; ex=float(mp.besseli(nu,beta)/mp.besseli(1,beta)); ok=abs(r/ex-1)<1e-10; Y0&=ok
out.append("Y0 %s"%("MET" if Y0 else "FAILED"))
def Scont(t,J=40): return sum(np.exp(-t*(j2/2)*(j2/2+1)/2) for j2 in range(1,J+1))
tau=4.0; Rc=(1+Scont(tau))**2/(1+Scont(2*tau))-1
Y1=abs(Scont(tau)-0.24201)<2e-5 and abs(Scont(2*tau)-0.05012)<2e-5 and abs(Rc-0.46896)<2e-5
out.append("Y1 continuum: S(4) %.6f S(8) %.6f R %.6f %s"%(Scont(tau),Scont(2*tau),Rc,"MET" if Y1 else "FAILED"))
Y2=True; Y3=True; prev=None
for k in range(1,13):
    Ns=2**k; beta=4.0*Ns*Ns; Nt=int(round(tau*Ns)); J=min(4*Ns+60,400)
    lc=np.array([np.log(c(j2,beta)) for j2 in range(1,J+1)]); lc=lc[np.isfinite(lc)]
    S=np.exp(Ns*Nt*lc).sum(); S2=np.exp(2*Ns*Nt*lc).sum(); R=np.expm1(2*np.log1p(S)-np.log1p(S2))
    gap=-Ns*Ns*lc[0]       # physical units: -(1/a) * Ns log c_{1/2} with a = 1/Ns
    cert=np.log((1+np.sqrt(1-R*R))/R)/tau if R<1 else float('nan'); d=abs(R-Rc)
    if not R<1: Y2=False
    if k>=4 and prev is not None and d>prev*(1+1e-9): Y2=False
    if R<1 and cert>gap*(1+1e-10): Y3=False
    prev=d
    out.append("Ns %5d beta %.3e: R %.6f  |R - R_cont| %.2e  lattice gap %.6f (continuum 0.375)  certified from Z %.6f"%(Ns,beta,R,d,gap,cert))
if prev>=1e-4: Y2=False
out.append("Y0 %s  Y1 %s  Y2 %s  Y3 %s"%("MET" if Y0 else "FAILED","MET" if Y1 else "FAILED","held" if Y2 else "did NOT hold","MET" if Y3 else "FAILED"))
print("\n".join(out)); open(sys.argv[1],'x').write("\n".join(out)+"\n")
