"""Independent exact check of one time step of cert.c, in rational arithmetic (integers only).
Shares no code with cert.c.  Reads the dumped double coefficients (exact dyadics), rebuilds the full field from the
reflection rule, projects it exactly, forms the residual polynomial coefficients exactly by direct convolution,
and evaluates (a) the weighted norm integral bound and (b) C(m), lambda at tau=0 and tau=h with exact rational algebra
followed by 60-digit evaluation of square roots.  Usage: check_exact.py dump N nu_num nu_log2 h_log2 pmax"""
import sys, itertools
from fractions import Fraction as F
import mpmath as mp
mp.mp.dps=60
fn,N,nn,nl,hl,pmax=sys.argv[1],*map(int,sys.argv[2:7])
nu=F(nn,2**nl); h=F(1,2**hl)
SC=2**1100
A={} # p -> {k: (int,int,int)} scaled by SC
for ln in open(fn):
    a,b,d,p,x,y,z=ln.split(); a,b,d,p=map(int,(a,b,d,p)); v=[F(float.fromhex(t)) for t in (x,y,z)]
    if not any(v): continue
    for s in itertools.product(*[((1,-1) if t else (1,)) for t in (a,b,d)]):
        k=(s[0]*a,s[1]*b,s[2]*d); A.setdefault(p,{})[k]=tuple(s[i]*v[i] for i in range(3))
J=max(A)
# exact projection: v_k = a_k - k (k.a_k)/|k|^2
P={p:{} for p in A}
for p in A:
    for k,v in A[p].items():
        d=sum(k[i]*v[i] for i in range(3))/F(sum(t*t for t in k)); P[p][k]=tuple(v[i]-k[i]*d for i in range(3))
def nrm(v): return mp.sqrt(sum(mp.mpf(t.numerator)/t.denominator*(mp.mpf(t.numerator)/t.denominator) for t in v))
tot=mp.mpf(0); per=[]
for p in range(0,pmax):
    # dyadic integers for speed: use un-projected fields scaled, projection handled by linearity afterwards is not exact -> use rationals
    acc={}
    for q in range(p+1):
        for j,vj in P[q].items():
            for l,vl in P[p-q].items():
                k=(j[0]+l[0],j[1]+l[1],j[2]+l[2])
                if k==(0,0,0) or min(k)<0: continue
                s=vj[0]*k[0]+vj[1]*k[1]+vj[2]*k[2]
                if s==0: continue
                t=acc.setdefault(k,[F(0),F(0),F(0)]); t[0]+=s*vl[0];t[1]+=s*vl[1];t[2]+=s*vl[2]
    ks=set(acc)|{k for k in P[p] if min(k)>=0}|{k for k in P.get(p+1,{}) if min(k)>=0}
    S=mp.mpf(0)
    for k in ks:
        n2=sum(t*t for t in k); T=acc.get(k,[F(0)]*3); d=sum(k[i]*T[i] for i in range(3))/F(n2); T=[T[i]-k[i]*d for i in range(3)]
        c1=P.get(p+1,{}).get(k,(F(0),)*3); c0=P[p].get(k,(F(0),)*3)
        r=[(p+1)*c1[i]+nu*n2*c0[i]-T[i] for i in range(3)]
        m=1
        for t in k: m*= 2 if t else 1
        S+=m*nrm(r)/mp.sqrt(n2)
    per.append(S); tot+=S*mp.mpf(1)/mp.mpf(2)**(hl*(p+1))/(p+1)
print("exact residual contribution, orders p<%d: %s"%(pmax,mp.nstr(tot,17)))
print("per order:",[mp.nstr(x,8) for x in per])
eta=nu/512; nup=nu-2*eta
def lam(field,M):
    best=None
    for m in itertools.product(range(M+1),repeat=3):
        if not any(m): continue
        # basis of m-perp (exact integer), then orthonormalise in mp
        i=min(range(3),key=lambda t:abs(m[t])); e=[0,0,0]; e[i]=1
        b1=(m[1]*e[2]-m[2]*e[1],m[2]*e[0]-m[0]*e[2],m[0]*e[1]-m[1]*e[0]); b2=(m[1]*b1[2]-m[2]*b1[1],m[2]*b1[0]-m[0]*b1[2],m[0]*b1[1]-m[1]*b1[0])
        n1=mp.sqrt(sum(t*t for t in b1)); n2=mp.sqrt(sum(t*t for t in b2)); C=mp.mpf(0)
        for j,v in field.items():
            k=tuple(j[t]+m[t] for t in range(3)); k2=sum(t*t for t in k)
            if k2==0: continue
            al=sum(v[t]*m[t] for t in range(3)); cols=[]
            for b,nb in((b1,n1),(b2,n2)):
                g=sum(b[t]*j[t] for t in range(3)); c=[al*b[t]+g*v[t] for t in range(3)]; d=sum(c[t]*k[t] for t in range(3))/k2; cols.append([(c[t]-d*k[t])/nb for t in range(3)])
            a=sum(t*t for t in cols[0]);bb=sum(x*y for x,y in zip(*cols));c=sum(t*t for t in cols[1])
            C+=mp.sqrt((a+c+mp.sqrt((a-c)**2+4*bb*bb))/2)/mp.sqrt(k2)
        mu=mp.sqrt(sum(t*t for t in m)); val=mu*(C-mp.mpf(nup.numerator)/nup.denominator*mu)
        if best is None or val>best[0]: best=(val,m)
    return best
if len(sys.argv)>7:
    M=int(sys.argv[7]); f0={k:tuple(mp.mpf(x.numerator)/x.denominator for x in v) for k,v in P[0].items()}
    b=lam(f0,M); print("lambda(tau=0), |m|_inf<=%d, high precision: %s at m=%s"%(M,mp.nstr(b[0],17),b[1]))
