"""VERSION 3. History, all results kept: zratio.py (Z1 FAILED); zratio_v2.py (stable formula for R; Z1 still FAILED and
its diagnosis predicate Z1d FAILED: the diagnosis "only rounding of tiny S" was incomplete). The remaining failure
was one two-level spectrum with a = 0.99996, where the bound is attained exactly and R = 1 - 8e-10: there
sqrt(1 - R^2) amplifies rounding (relative error of the bound 1.6e-12 against a tolerance 1e-12). The tolerance had no
basis for an attained bound. Here the conclusion is tested in the equivalent polynomial form, which is well
conditioned:  S < 1  and  2S - R(1 + S^2) <= 1e-13 * max(2S, R)   (k = 2);   S(k - 1 - R) - R <= 1e-13 * max(S k, R)
(k >= 2). The basis of 1e-13: both sides are computed from sums of at most 400 positive terms in double precision.
Test of Proposition G.5 of NOTE.md: a gap from a ratio of partition functions.
T = self-adjoint trace-class operator, Z_n = Tr T^n (n even, or T >= 0), a_i = |lambda_i| / lambda_0 in decreasing
order, S_n = sum_{i>=1} a_i^n, R_n^(k) = Z_n^k / Z_{kn} - 1.
Statement: (k = 2) if R_n < 1 then S_n <= R_n / (1 + sqrt(1 - R_n^2)), hence a_1^n <= that; always R_n <= 2 S_n + S_n^2.
           (k >= 2) if R^(k) < (k-1)/2 then S_n <= R^(k) / (k - 1 - R^(k)).
PREDICATES (fixed before the first run).
 Z0 control (known answer): spectrum (1, a) with a = 1/2, n = 1, k = 2: R = (1+a)^2/(1+a^2) - 1 = 4/5 exactly and
    the bound returns a = 1/2 exactly (to 1e-14): the bound is attained by a two-level system.
 Z1 (theorem; a failure is an error): on 4000 random spectra (sizes 2..400; decays geometric, power-law, clustered
    near 1, exactly degenerate tops) and n in {1,2,4,8,16,64}, k in {2,3,5}: whenever the hypothesis holds the
    conclusion holds (tolerance 1e-12 relative); with a degenerate top the hypothesis never holds; R_n <= 2S+S^2.
 Z1d (count only, no verdict): violations of the version-1 form of the test, split into S < 1e-15 and the rest.
 Z2 (SU(2) ladder of Supplement S14, cut-off J = 2, full spectrum of the transfer operator by dense diagonalisation,
    beta in {1, 2, 3}): report the first n with R_n < 1, the certified lower bound for the gap from Z_n and Z_{2n}
    alone, and the true gap; control: certified <= true.
 Reported: the ratio certified/true at n = 2 n_first.
Usage: python3 zratio_v3.py OUT S14_DIR"""
import sys, numpy as np
OUT=sys.argv[1]; rng=np.random.default_rng(1129); out=[]
def stats(a,n,k):
    S=(a[1:]**n).sum(); Skn=(a[1:]**(k*n)).sum(); R=np.expm1(k*np.log1p(S)-np.log1p(Skn)); return S,R
S,R=stats(np.array([1,.5]),1,2); b=R/(1+np.sqrt(1-R*R)); Z0=abs(R-0.8)<1e-14 and abs(b-0.5)<1e-14
out.append("Z0: R %.15f bound %.15f %s"%(R,b,"MET" if Z0 else "FAILED"))
Z1=True; Z1d=True; nv1=0; nv1b=0; nh=0; nd=0
for t in range(4000):
    m=int(rng.integers(2,401)); kind=t%4
    if kind==0: a=rng.uniform(0.2,0.99)**np.arange(m)
    elif kind==1: a=1/(1+np.arange(m))**rng.uniform(0.3,3)
    elif kind==2: a=np.sort(np.concatenate([[1],1-10**rng.uniform(-6,-1,m-1)]))[::-1]
    else: a=np.sort(np.concatenate([[1,1],rng.uniform(0,1,m-1)]))[::-1]; nd+=1
    for n in (1,2,4,8,16,64):
        for k in (2,3,5):
            S,R=stats(a,n,k); Skn=(a[1:]**(k*n)).sum(); R1=(1+S)**k/(1+Skn)-1
            if k==2 and R1<1 and S>R1/(1+np.sqrt(1-R1*R1))*(1+1e-12)+1e-300:
                nv1+=1; nv1b+=(S>=1e-15)
            if k==2:
                if R>2*S+S*S+1e-12*(1+S*S): Z1=False
                if R<1:
                    nh+=1
                    if (not S<1) or 2*S-R*(1+S*S)>1e-13*max(2*S,R) or kind==3: Z1=False
            if R<(k-1)/2:
                nh+=1
                if S*(k-1-R)-R>1e-13*max(S*k,R) or kind==3: Z1=False
out.append("Z1: 4000 spectra (%d with a degenerate top), hypothesis held in %d cases: %s"%(nd,nh,"MET" if Z1 else "FAILED"))
out.append("Z1d: version-1 formula violations (k=2): %d, of which %d with S >= 1e-15"%(nv1,nv1b))
sys.path.insert(0,sys.argv[2]); sys.argv=[sys.argv[0]]
from su2ladder import *
Z2=True
N=Net(2.0); mats={k:N.assemble(k) for k in ('W0','W1','C','AB','ABC')}
for beta in (1.0,2.0,3.0):
    m=Model(2.0,beta,Dg=0,net=N,mats=mats); A=m.A.toarray(); A=(A+A.conj().T)/2; w,U=np.linalg.eigh(A); M=(U*np.exp(w))@U.conj().T
    T=(M*m.K)@M.conj().T; T=(T+T.conj().T)/2; ev=np.sort(np.abs(np.linalg.eigvalsh(T)))[::-1]; a=ev/ev[0]; gap=-np.log(a[1])
    first=None
    for n in range(1,200001):
        S,R=stats(a,n,2)
        if R<1: first=n; break
    line="Z2 beta %.0f: states %d, true gap %.6f, first n with R_n < 1: %s"%(beta,len(a),gap,first)
    for n in (first,2*first,8*first):
        S,R=stats(a,n,2); cert=np.log((1+np.sqrt(1-R*R))/R)/n; ok=cert<=gap*(1+1e-10); Z2&=ok
        line+=" | n=%d R %.4f certified gap %.6f (%.3f of true)%s"%(n,R,cert,cert/gap,"" if ok else " FAILED")
    out.append(line)
out.append("Z0 %s  Z1 %s  Z2 %s"%tuple("MET" if v else "FAILED" for v in (Z0,Z1,Z2)))
print("\n".join(out)); open(OUT,'x').write("\n".join(out)+"\n")
