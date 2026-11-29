"""VERSION 2. chain.py (result kept: K1 FAILED) compared with an absolute tolerance 1e-300, which has no basis: in
rank-one instances (Delta = 0, both sides zero) the computed a_1 is rounding, about 1e-17. All 4 failures inspected
were of that kind (Delta <= 2.2e-16, a_1 <= 1.5e-16). Here the absolute floor is 1e-12; basis: a_i are ratios of
eigenvalues of matrices of size at most 40 with entries of order one, accurate to about 40 * 2.2e-16 * condition of
the scaling (weights down to 1e-12 enter only through square roots). The sharpness ratios are taken where the
right side exceeds 1e-9.
Test of Lemma G.6 and of the unconditional part of Theorem G.7 (NOTE.md section 7) on finite chains.
K = symmetric matrix with positive entries on a finite space with weights q (operator f -> sum_y K(x,y) q(y) f(y)),
mu_0 its top eigenvalue, a_i = |mu_i| / mu_0, Delta = projective diameter of the kernel K,
tau = tanh(Delta/4), S_n = sum_{i>=1} a_i^n, R_n = (Tr K^n)^2 / Tr K^{2n} - 1 (n even).
PREDICATES (fixed before the first run).
 K0 control: two symmetric spins, K = [[e^J, e^-J],[e^-J, e^J]], q = (1/2,1/2): a_1 = tanh J, S_2 = tanh^2 J, and the
    bound (e^Delta - 1)(1 - e^-Delta) with Delta = 4J is larger; to 1e-12.
 K1 (theorems; a failure is an error): for 3000 random instances (sizes 2..40, Delta target in {0.2, 1, 3, 6}):
    a_1 <= tau;  S_2 <= (e^Delta - 1)(1 - e^-Delta);  S_n <= tau^(n-2) S_2 for n in {2,4,8,16};
    R_n <= (1 + s_n)^2 - 1 with s_n = tau^(n-2)(e^Delta - 1)(1 - e^-Delta), n even.  Tolerance 1e-10 relative plus 1e-12 absolute.
 Reported: the largest ratio (left side)/(right side) for each inequality (how sharp each is on these instances).
Usage: python3 chain_v2.py OUT"""
import sys, numpy as np
rng=np.random.default_rng(291126); out=[]
def analyse(K,q):
    sq=np.sqrt(q); M=sq[:,None]*K*sq[None,:]; ev=np.linalg.eigvalsh((M+M.T)/2); a=np.sort(np.abs(ev))[::-1]; a=a/a[0]
    lk=np.log(K); d=lk[:,None,:]-lk[None,:,:]; D=(d.max(2)-d.min(2)).max(); return a,D
J=0.7; a,D=analyse(np.array([[np.exp(J),np.exp(-J)],[np.exp(-J),np.exp(J)]]),np.array([.5,.5]))
K0=abs(a[1]-np.tanh(J))<1e-12 and abs(D-4*J)<1e-12 and np.tanh(J)**2<=(np.exp(D)-1)*(1-np.exp(-D))
out.append("K0 %s"%("MET" if K0 else "FAILED"))
K1=True; sharp=[0,0,0,0]
for t in range(3000):
    m=int(rng.integers(2,41)); w=(0.2,1,3,6)[t%4]/2
    W=rng.uniform(0,w,(m,m)) if t%8<4 else w*rng.integers(0,2,(m,m)).astype(float); W=(W+W.T)/2
    u=rng.normal(size=m)*rng.uniform(0,2); K=np.exp(-W+u[:,None]+u[None,:]); q=rng.dirichlet(np.ones(m)*rng.uniform(0.2,2))+1e-12; q/=q.sum()
    a,D=analyse(K,q); tau=np.tanh(D/4); S=lambda n:(a[1:]**n).sum(); B=(np.exp(D)-1)*(1-np.exp(-D))
    tests=[(a[1],tau),(S(2),B)]
    for n in (2,4,8,16):
        tests.append((S(n),tau**(n-2)*S(2))); sn=tau**(n-2)*B; R=np.expm1(2*np.log1p(S(n))-np.log1p(S(2*n))); tests.append((R,(1+sn)**2-1))
    for i,(l,r) in enumerate(tests):
        if l>r*(1+1e-10)+1e-12: K1=False
        if r>1e-9: j=0 if i==0 else 1 if i==1 else (2 if i%2==0 else 3); sharp[j]=max(sharp[j],l/r)
out.append("K1 %s ; largest left/right: a_1/tau %.6f ; S_2/bound %.4f ; S_n/(tau^(n-2) S_2) %.6f ; R_n/bound %.4f"%("MET" if K1 else "FAILED",*sharp))
print("\n".join(out)); open(sys.argv[1],'x').write("\n".join(out)+"\n")
