"""Hypothesis Z for the free lattice gauge field in 3+1 dimensions (two transverse photons per non-zero momentum, zero
momentum excluded), in a periodic box of N^3 sites, time step = mesh: energies omega(m) = 2 arsinh(|s(m)|) in lattice
units, s_i = sin(pi m_i / N), m in (Z/N)^3 \ {0}. Thermal sum: log(1 + S_n) = -2 sum_m log(1 - exp(-n omega(m))),
n = tau N time steps (physical time t = tau L), and R_n = (1+S_n)^2/(1+S_2n) - 1.
Bound of NOTE.md section 9: n omega(m) >= c tau |m|_2 with c = 4 arsinh(sqrt3)/sqrt3
(from sin(pi m_i/N) >= 2|m_i|/N and arsinh(y) >= y arsinh(sqrt3)/sqrt3 on [0, sqrt3]) (m reduced to |m_i| <= N/2), so
log(1 + S_n) <= 2 [((1+q)/(1-q))^3 - 1] / (1 - exp(-c tau)), q = exp(-c tau / sqrt3).
PREDICATES (fixed before the first run).
 F0 control: c = 4 arsinh(sqrt 3)/sqrt 3 = 3.0414 to 1e-4 (hand: arsinh(1.7321) = 1.3170; 4*1.3170/1.7321 = 3.0414).
 F1 (hand value of the bound at tau = 3, before the run): c tau = 9.124, q = exp(-5.268) = 0.005156,
    ((1+q)/(1-q))^3 - 1 = 0.03142, bound on log(1+S) = 0.06285, so S <= 0.0649 and R <= 2S + S^2 <= 0.1340; to 2e-4.
 F2 (theorem; a failure is an error): for N in {2,3,4,6,8,12,16,24,32,48} with tau N an integer: the mode-by-mode
    inequality n omega(m) >= c tau |m|_2 holds for every m (to 1e-12), and exact log(1+S_n) <= bound.
 F3 (expectation, either outcome kept): exact R_n at tau = 3 changes by less than 1e-3 from N = 24 to N = 48.
Usage: python3 freeratio.py OUT"""
import sys, numpy as np
out=[]; tau=3.0; c=4*np.arcsinh(np.sqrt(3))/np.sqrt(3)
F0=abs(c-3.0414)<1e-4; q=np.exp(-c*tau/np.sqrt(3)); bnd=2*(((1+q)/(1-q))**3-1)/(1-np.exp(-c*tau)); Sb=np.expm1(bnd); Rb=2*Sb+Sb*Sb
F1=abs(c*tau-9.124)<2e-3 and abs(q-0.005156)<2e-6 and abs(bnd-0.06285)<2e-4 and abs(Sb-0.0649)<2e-4 and Rb<=0.1340+2e-4
out.append("F0 c = %.6f %s ; F1 q %.6f bound %.6f S <= %.6f R <= %.6f %s"%(c,"MET" if F0 else "FAILED",q,bnd,Sb,Rb,"MET" if F1 else "FAILED"))
F2=True; Rs={}
for N in (2,3,4,6,8,12,16,24,32,48):
    n=int(round(tau*N))
    if abs(n-tau*N)>1e-12: continue
    m=np.arange(N); m=np.where(m>N/2,m-N,m); M=np.stack(np.meshgrid(m,m,m,indexing='ij'),-1).reshape(-1,3).astype(float)
    M=M[np.abs(M).sum(1)>0]; s=np.sin(np.pi*M/N); om=2*np.arcsinh(np.sqrt((s*s).sum(1))); m2=np.sqrt((M*M).sum(1))
    ok1=bool(np.all(n*om>=c*tau*m2*(1-1e-12))); L1=-2*np.log1p(-np.exp(-n*om)).sum(); L2=-2*np.log1p(-np.exp(-2*n*om)).sum()
    R=np.expm1(2*L1-L2); ok=ok1 and L1<=bnd; F2&=ok; Rs[N]=R
    out.append("N %2d n %2d: min n*omega/(c tau |m|) %.4f ; log(1+S) %.6e <= %.6f ; R %.6e %s"%(N,n,(n*om/(c*tau*m2)).min(),L1,bnd,R,"ok" if ok else "FAILED"))
F3=abs(Rs[48]-Rs[24])<1e-3
out.append("F0 %s  F1 %s  F2 %s  F3 %s"%("MET" if F0 else "FAILED","MET" if F1 else "FAILED","MET" if F2 else "FAILED","held" if F3 else "did NOT hold"))
print("\n".join(out)); open(sys.argv[1],'x').write("\n".join(out)+"\n")
