"""Fit f(r) = A r^-alpha exp(-delta r) to the envelope of C_k along the base,
on r in [8, rmax] with f above 1e-14 f(0) (clear of round-off), parity-averaged
by fitting even and odd r separately and reporting both."""
import json, numpy as np
def fit3(f, rmax):
    out=[]
    for par in (0,1):
        r=np.arange(len(f)); ok=(r>=8)&(r<=rmax)&(r%2==par)&(f>1e-14*f[0])
        rr=r[ok]; y=np.log(f[ok])
        X=np.vstack([np.ones_like(rr), -np.log(rr), -rr]).T
        c,*_=np.linalg.lstsq(X,y,rcond=None)
        out.append((c[1],c[2]))
    return out
for tag,rmax in [('base128',40),('base64',30),('base64_N32',30),('base64_N64',30)]:
    res=json.load(open(f't1_{tag}.json'))
    for N in sorted(set(r['N'] for r in res)):
        for k in sorted(set(r['k'] for r in res if r['N']==N)):
            rows=[r for r in res if r['N']==N and r['k']==k]
            f=np.max([r['prof'] for r in rows],axis=0)
            (a0,d0),(a1,d1)=fit3(f,rmax)
            print(f"{tag} N={N:3d} k={k} fibre {N//2**(k-1):3d}->{N//2**k:3d}: delta(even r)={d0:.3f} alpha={a0:.2f} | delta(odd r)={d1:.3f} alpha={a1:.2f}")
