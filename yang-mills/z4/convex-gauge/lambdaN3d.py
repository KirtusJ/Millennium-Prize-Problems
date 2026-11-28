"""lambda_N(|C|) in a contractible 3-d box of L^3 cubes with free boundary (the paper's spatial dimension), for the
plaquette field averaged over cells of side r (L = m r), per orientation (xy, xz, yz): three block values per cell.
  once : mean over the r^3 cell of the plaquettes of that orientation whose base point lies in the cell;
  twice: weights (box_r * box_r)/r^3 per axis... i.e. the product over the three axes of the tent t = box_r*box_r / r^2
         (normalised per axis by r^2 only in the averaged directions: weight prod t[u_i] / r^(3)), base points offset by
         floor((r-1)/2) - (r-1), truncated at the box edge. (Base points of a plaquette: its lowest corner; the base
         points range over L x L x (L+1) etc. according to orientation.)
lambda_N = min over unit n in N of <n, |C| n>, T = (im d)^perp, N = {n in T : B C n = 0}.
PREDICATES (fixed before the first run).
 L0 controls, L in {2, 4, 6}: dim T = #links - #sites + 1 (contractible: ker C = im d), and the smallest non-zero
    eigenvalue of C^T C equals that of C C^T to 1e-10.
 L1 report r * lambda_N for (m, r) in {(2,2),(2,3),(2,4),(2,5),(2,6),(3,2),(3,3),(3,4)} (L <= 12), both maps.
 Expectation (stipulated, either outcome kept): 'twice' r*lambda_N non-decreasing in r at m = 2 from r = 3 on, to
 within 2 per cent, and bounded below by 2 over the table; 'once' r*lambda_N lower than 'twice' at every r >= 3.
Usage: python3 lambdaN3d.py OUT"""
import sys, itertools, numpy as np
def complex3(L):
    V={v:i for i,v in enumerate(itertools.product(range(L+1),repeat=3))}
    E={}; 
    for v in V:
        for a in range(3):
            w=list(v); w[a]+=1; w=tuple(w)
            if w in V: E[(v,a)]=len(E)
    P=[]; rows=[]
    for v in V:
        for a,b in ((0,1),(0,2),(1,2)):
            va=list(v); va[a]+=1; vb=list(v); vb[b]+=1; vab=list(va); vab[b]+=1
            if tuple(vab) in V:
                P.append((v,(a,b))); rows.append({E[(v,a)]:1,E[(tuple(va),b)]:1,E[(tuple(vb),a)]:-1,E[(v,b)]:-1})
    C=np.zeros((len(P),len(E)))
    for i,rw in enumerate(rows):
        for j,s in rw.items(): C[i,j]=s
    return C,P,len(V),len(E)
def blockmap(L,r,P,kind):
    m=L//r; t=np.convolve(np.ones(r),np.ones(r))/r**2; sh=(r-1)//2-(r-1)
    cells=list(itertools.product(range(m),repeat=3)); ors=[(0,1),(0,2),(1,2)]
    B=np.zeros((len(cells)*3,len(P)))
    for pi,(v,o) in enumerate(P):
        oi=ors.index(o)
        for ci,c in enumerate(cells):
            if kind=='once':
                if all(c[k]*r<=v[k]<c[k]*r+r for k in range(3)): B[ci*3+oi,pi]+=1/r**3
            else:
                u=[v[k]-(c[k]*r+sh) for k in range(3)]
                if all(0<=u[k]<2*r-1 for k in range(3)): B[ci*3+oi,pi]+=t[u[0]]*t[u[1]]*t[u[2]]/r
    return B
def lamN(C,B):
    w,U=np.linalg.eigh(C.T@C); keep=w>1e-9; U=U[:,keep]; s=np.sqrt(w[keep])
    if B is None: return s.min(), U.shape[1], w[keep].min()
    M=B@C@U; _,sv,Vt=np.linalg.svd(M,full_matrices=True); rank=(sv>1e-10*sv[0]).sum(); Z=Vt[rank:].T
    return np.linalg.eigvalsh(Z.T@(s[:,None]*Z)).min()
out=[]; L0=True
def log(x): out.append(x); print(x,flush=True)
for L in (2,4,6):
    C,P,nv,ne=complex3(L); lam,dT,wmin=lamN(C,None); w2=np.linalg.eigvalsh(C@C.T); w2min=w2[w2>1e-9].min()
    ok=(dT==ne-nv+1) and abs(wmin-w2min)<1e-10; L0&=ok
    log("L0 L=%d: dim T %d (links %d - sites %d + 1 = %d), min nonzero eig C^TC %.12f, CC^T %.12f %s"%(L,dT,ne,nv,ne-nv+1,wmin,w2min,"MET" if ok else "FAILED"))
tab={}
for m,r in ((2,2),(2,3),(2,4),(2,5),(2,6),(3,2),(3,3),(3,4)):
    L=m*r; C,P,_,_=complex3(L)
    for kind in ('once','twice'):
        v=lamN(C,blockmap(L,r,P,kind)); tab[(kind,m,r)]=r*v
        log("m %d r %d L %2d %-5s: lambda_N %.6f  r*lambda_N %.6f"%(m,r,L,kind,v,r*v))
seq=[tab[('twice',2,r)] for r in (3,4,5,6)]
e1=all(seq[i+1]>=seq[i]*0.98 for i in range(3)) and min(v for (k,_,_),v in tab.items() if k=='twice')>=2
e2=all(tab[('once',m,r)]<tab[('twice',m,r)] for (k,m,r) in tab if k=='twice' and r>=3)
log("L0 %s ; expectation twice: %s ; expectation once < twice: %s"%("MET" if L0 else "FAILED","held" if e1 else "did NOT hold","held" if e2 else "did NOT hold"))
open(sys.argv[1],'x').write("\n".join(out)+"\n")
