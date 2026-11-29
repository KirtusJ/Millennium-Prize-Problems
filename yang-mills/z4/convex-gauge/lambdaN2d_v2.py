"""VERSION 2. The first version (lambdaN2d.py, result kept) placed the tents with round() on half-integers for even r,
which rounds to even and shifts alternate tents: its "twice" rows for even r are a different, non-uniform block map.
Here every tent is box_r * box_r with the first box starting at the cell origin shifted by floor((r-1)/2) - (r-1).
lambda_N for the abelian field in a contractible 2-d box with free boundary (L x L plaquettes): the constant that
makes NOTE.md uniform (z <= 1/(2 cos(delta) lambda_N(|C|))) and, by Proposition E.7's free case, the inverse of the
free continuous-time constant of statement (i) for the same block map.
lambda_N = min over unit n in N of <n, |C| n>, |C| = (C^T C)^{1/2} on T = (im d)^perp, N = {n in T : B C n = 0}.
Block maps on plaquette fields F (L = m r, m coarse cells per side):
  once : B_k F = r^-2 sum of F over the r x r cell k;
  twice: B_k F = sum_p w(p - c_k) F_p, w = (box_r * box_r) / r^4 (tent, support 2r-1 per axis), centred at the
         centre of cell k, truncated at the box edge (not renormalised).
PREDICATES (fixed before the first run).
 L0 control (no block map, N = T): lambda = sqrt(8) sin(pi / (2(L+1))) to 1e-10 for L in {4, 8, 16}.
 L1 report r * lambda_N for m in {2, 4} and r in {2, 3, 4, 5, 6, 8} (L = m r <= 32), both block maps.
 Expectation (stipulated after the diagnosis of version 1, either outcome kept): for 'twice' r*lambda_N >= 2.5 over the
 table and |r*lambda_N(m=4) / r*lambda_N(m=2) - 1| < 0.2 at r = 4 and 8 (no box-size mode); 'once' is reported only.
Usage: python3 lambdaN2d_v2.py OUT"""
import sys, numpy as np
def curl(L):
    nv=(L+1)**2; vid=lambda i,j:i*(L+1)+j; links=[]
    for i in range(L+1):
        for j in range(L):
            links.append((vid(i,j),vid(i,j+1)))      # horizontal (i fixed, j -> j+1)
    for i in range(L):
        for j in range(L+1):
            links.append((vid(i,j),vid(i+1,j)))      # vertical
    lid={l:k for k,l in enumerate(links)}; C=np.zeros((L*L,len(links)))
    for i in range(L):
        for j in range(L):
            p=i*L+j
            C[p,lid[(vid(i,j),vid(i,j+1))]]+=1; C[p,lid[(vid(i,j+1),vid(i+1,j+1))]]+=1
            C[p,lid[(vid(i+1,j),vid(i+1,j+1))]]-=1; C[p,lid[(vid(i,j),vid(i+1,j))]]-=1
    return C
def absC_on_T(C):
    w,U=np.linalg.eigh(C.T@C); keep=w>1e-9; return U[:,keep], np.sqrt(w[keep])   # T basis, eigenvalues of |C|
def blockmap(L,r,kind):
    m=L//r; B=np.zeros((m*m,L*L))
    for a in range(m):
        for b in range(m):
            k=a*m+b
            if kind=='once':
                for i in range(a*r,a*r+r):
                    for j in range(b*r,b*r+r): B[k,i*L+j]=1/r**2
            else:
                t=np.convolve(np.ones(r),np.ones(r))/r**2; sh=(r-1)//2-(r-1)
                for u in range(2*r-1):
                    for v in range(2*r-1):
                        i=a*r+sh+u; j=b*r+sh+v
                        if 0<=i<L and 0<=j<L: B[k,i*L+j]+=t[u]*t[v]
    return B
def lamN(C,B):
    U,s=absC_on_T(C)                    # n = U y, <n,|C|n> = sum s y^2
    if B is None: return s.min()
    M=B@C@U                             # constraint M y = 0
    _,sv,Vt=np.linalg.svd(M); rank=(sv>1e-10*sv[0]).sum(); Z=Vt[rank:].T
    return np.linalg.eigvalsh(Z.T@(s[:,None]*Z)).min()
out=[]; L0=True
for L in (4,8,16):
    v=lamN(curl(L),None); ex=np.sqrt(8)*np.sin(np.pi/(2*(L+1))); ok=abs(v-ex)<1e-10; L0&=ok
    out.append("L0 L=%d: %.12f exact %.12f %s"%(L,v,ex,"MET" if ok else "FAILED")); print(out[-1],flush=True)
tab={}
for m in (2,4):
    for r in (2,3,4,5,6,8):
        L=m*r
        if L>32: continue
        C=curl(L)
        for kind in ('once','twice'):
            v=lamN(C,blockmap(L,r,kind)); tab[(kind,m,r)]=r*v
            out.append("m %d r %d L %2d %-5s: lambda_N %.6f  r*lambda_N %.6f"%(m,r,L,kind,v,r*v)); print(out[-1],flush=True)
tw=[v for (k,m,r),v in tab.items() if k=='twice']
e1=min(tw)>=2.5 and all(abs(tab[('twice',4,r)]/tab[('twice',2,r)]-1)<0.2 for r in (4,8))
e2=True
out.append("L0 %s ; expectation twice: %s ; expectation once decreasing: %s"%("MET" if L0 else "FAILED","held" if e1 else "did NOT hold","(not tested in version 2)"))
print(out[-1]); open(sys.argv[1],'x').write("\n".join(out)+"\n")
