"""shared lattice helpers: abelian Z_n gauge theory on a periodic d-torus (links = forward links (site,mu))."""
import numpy as np, itertools
class Lat:
    def __init__(s, dims, n):
        s.dims=tuple(dims); s.d=len(dims); s.n=n
        s.V=int(np.prod(dims)); s.nl=s.V*s.d
        s.sites=list(itertools.product(*[range(L) for L in dims]))
    def sid(s,x): return int(np.ravel_multi_index(tuple(c%L for c,L in zip(x,s.dims)),s.dims))
    def lid(s,x,mu): return s.sid(x)*s.d+mu
    def plaquettes(s):
        P=[]
        for x in s.sites:
            for mu in range(s.d):
                for nu in range(mu+1,s.d):
                    xm=list(x);xm[mu]+=1; xn=list(x);xn[nu]+=1
                    P.append(((s.lid(x,mu),1),(s.lid(xm,nu),1),(s.lid(xn,mu),-1),(s.lid(x,nu),-1),(x,mu,nu)))
        return P
    def digits(s,ids,nl):
        out=np.empty((len(ids),nl),dtype=np.int8); r=ids.copy()
        for j in range(nl): out[:,j]=r%s.n; r//=s.n
        return out
    def plaq_vals(s,U,P):
        n=s.n
        return np.stack([(sum(sg*U[:,l].astype(np.int16) for l,sg in p[:4]))%n for p in P],axis=1)
    def sp(s,pv):  # s_p = 1-cos(2 pi v/n)
        return 1-np.cos(2*np.pi*pv/s.n)
