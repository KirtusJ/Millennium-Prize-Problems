"""Finite group-matrix tests of the cubic Wilson expansion and the odd colour coordinate."""
import json
import numpy as np
from cube_check import boundary, face
from itertools import combinations,product


def exp_lie(x):
    eig,vec=np.linalg.eigh(-1j*x)
    return (vec*np.exp(1j*eig))@vec.conj().T


def main():
    rng=np.random.default_rng(18951)
    faces=[face(i,s) for i,s in product(range(3),range(2))]
    source=[(i,) for i in range(6)]+[(i,j) for i,j in combinations(range(6),2) if i//2!=j//2]
    words=[boundary([faces[i] for i in ids]) for ids in source]
    links=sorted({(a,b) for w in words for a,b,_ in w})
    c=np.array([[((2*i in ids)-(2*i+1 in ids))*(-2 if len(ids)==1 else 1)
                 for ids in source] for i in range(3)])
    rows=[]
    for n in [2,3]:
        def axis():
            r=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
            v=(r-r.conj().T)/2
            return (v-np.trace(v)/n*np.eye(n))/3
        field={e:axis() for e in links}
        cubic=[]
        for w in words:
            s,d=np.zeros((n,n),complex),np.zeros((n,n),complex)
            for a,b,sg in w:
                v=sg*field[a,b]
                d+=(s@v-v@s)/2
                s+=v
            cubic.append(-np.trace(s@d).real/n)
        target=c@cubic
        errs=[]
        for h in [0.08,0.04,0.02,0.01]:
            us={e:exp_lie(h*v) for e,v in field.items()}
            raw=[]
            for w in words:
                g=np.eye(n,dtype=complex)
                for a,b,sg in w:
                    u=us[a,b]
                    g=g@(u if sg==1 else u.conj().T)
                # Unitary chord norm avoids cancellation in 1-ReTr(g)/n.
                raw.append(np.linalg.norm(g-np.eye(n))**2/(2*n*h**3))
            errs.append(float(np.linalg.norm(c@raw-target)))
        assert np.linalg.norm(target)>0.001 and errs[-1]<0.16*errs[0]
        v=axis()
        u=exp_lie(axis())
        score=lambda z: -np.trace(v@z).real/n
        assert abs(score(u)+score(u.conj().T))<1e-13
        rows.append(dict(group='SU('+str(n)+')',target=target.tolist(),errors=errs))
    print(json.dumps(dict(seed=18951,h=[0.08,0.04,0.02,0.01],rows=rows)))
if __name__=='__main__':
    main()
