"""Exact weighted-cube coefficients, incidence and bounded matrix checks."""
import os
os.environ["OPENBLAS_NUM_THREADS"]="1"
from fractions import Fraction as F
from itertools import product
from math import tanh
import json
import numpy as np

def weights(R):
    sides=range(R,0,-2)
    step=F(2,R+1)
    W1=step*sum(n**4 for n in sides)
    W2=step**2*sum((2*j+1)*n**4 for j,n in enumerate(sides))
    D1=step**2*sum(n**3 for n in sides)
    D2=step**2*sum(n**4-n**2*(n-1)**2 for n in sides)
    return W1,W2,D1,D2

def brute(R):
    def w(x):
        return F(2,R+1)*max(0,min(min(i,R+1-i) for i in x))
    dom=list(product(range(R+2),repeat=4))
    val=[w(x) for x in dom]
    out=[sum(val),sum(v*v for v in val)]
    for s in [1,2]:
        out.append(sum((v-w(tuple(i+int(k<s) for k,i in enumerate(x))))**2
                       for v,x in zip(val,dom))/2)
    assert tuple(out)==weights(R)

def angle_check():
    # Time-circle bridge on signs with r=.52, periodic time grid n=6.
    n=6
    x=np.asarray(list(product([-1,1],repeat=n)))
    r=.52
    p=np.prod(1+r*x*np.roll(x,-1,axis=1),axis=1)
    p=p/p.sum()
    Q=[]
    for i in range(n):
        P=np.zeros((len(x),len(x)))
        for row in range(len(x)):
            ids=[row,row^(1<<(n-1-i))]
            P[row,ids]=p[ids]/p[ids].sum()
        Q.append(np.eye(len(x))-np.sqrt(p[:,None]/p[None,:])*P)
    eig=np.linalg.eigvalsh(sum(Q))
    prediction=1-2*r/(1+r*r)
    assert abs(eig[1]-prediction)<2e-13
    return dict(n=n,observed=eig[1],exact=prediction)

if __name__=="__main__":
    brute(3)
    brute(4)
    points=[]
    for R in [8,16,32,64,128,256,1024]:
        W1,W2,d1,d2=weights(R)
        loss=12*d1+3*d2
        gamma=2/(R+1)*(1-18*tanh(.04))
        points.append(dict(R=R,scaled_threshold=float(loss*R**2/W1),
            strong_beta_004_global_lower=(gamma*float(W1)-float(loss))/float(W2),
            conservative_scaled_threshold=float(18*d2*R**2/W1)))
    assert points[4]['strong_beta_004_global_lower']>0
    print(json.dumps(dict(cube=points,angle=angle_check()),indent=2))
