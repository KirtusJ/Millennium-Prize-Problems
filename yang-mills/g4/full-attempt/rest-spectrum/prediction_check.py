"""Physical three-slice predictor and the projective-plane bridge counterexample."""
from itertools import product
import json
import numpy as np


def run(q):
    pts=[v for v in product(range(q),repeat=3) if next((i for i in v if i), 0) == 1]
    n=len(pts)
    a=(np.array(pts)@np.array(pts).T%q==0).astype(float)
    assert np.array_equal(a@a,q*np.eye(n)+np.ones((n,n)))
    P=(1-1/q)*(a+2*np.sqrt(q)*np.eye(n))/(q+1+2*np.sqrt(q))+np.ones((n,n))/(q*n)
    assert np.min(P)>0 and np.linalg.eigvalsh(P)[0]>0
    f=(np.arange(n)<n//2).astype(float)
    f=(f-f.mean())/f.std()
    p2=P@P
    g=np.linalg.solve(np.eye(n)+p2,P@f)
    mid=(P*f[None,:])@P/p2
    joint=float(1-np.sum(p2*mid*mid)/n)
    additive=float(1-np.dot(2*g,P@f)/n)
    measured=1-4*np.dot(P@f,g)/n+2*np.dot(g,(np.eye(n)+p2)@g)/n
    val,vec=np.linalg.eigh(P)
    direct=float(np.sum(((vec.T@f)**2/n)*(1-val**2)/(1+val**2)))
    assert abs(measured-additive)<1e-12 and abs(direct-additive)<1e-12
    assert 0<=joint<=additive<=1
    return dict(q=q,points=n,actual_additive=additive,actual_joint=joint,second_eigen=float(val[-2]))


if __name__=='__main__':
    print(json.dumps([run(q) for q in (3,5,7,11)]))
