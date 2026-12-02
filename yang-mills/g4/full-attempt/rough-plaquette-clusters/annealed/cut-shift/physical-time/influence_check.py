"""Enumerate actual plaquette-incidence rows, evaluate the weighted threshold and staple test."""
from itertools import combinations,product
import json
import math
import numpy as np


def incidence(n=4):
    edges={(i,x):[] for x in product(range(n),repeat=4) for i in range(4)}
    def step(x,mu):
        y=list(x);y[mu]=(y[mu]+1)%n
        return tuple(y)
    for x in product(range(n),repeat=4):
        for i,j in combinations(range(4),2):
            pl=[(i,x),(j,step(x,i)),(i,step(x,j)),(j,x)]
            for e in pl:
                edges[e].extend(f for f in pl if f!=e)
    s=.73
    matrix=np.array([[12+2*math.cosh(s),4*math.cosh(s/2)],[12*math.cosh(s/2),6.]])
    error=0.
    for (i,x),row in edges.items():
        assert len(row)==18
        weighted=np.zeros(2)
        for j,y in row:
            dt=(y[0]+.5*(j==0)-x[0]-.5*(i==0)+n/2)%n-n/2
            weighted[int(j==0)]+=math.exp(s*dt)
        error=max(error,np.max(abs(weighted-matrix[int(i==0)])))
    assert error<1e-12
    return dict(edges=len(edges),test_tilt=s,row_error=float(error))


def tv(beta,order):
    t=np.pi*(np.arange(order)+1)/(order+1)
    weight=np.sin(t)**2*np.exp(beta*(np.cos(t)-1))
    return float(weight@np.sign(np.cos(t))/weight.sum())


def check():
    roots=np.exp(2j*np.pi*np.arange(5)/5)
    assert abs(roots.sum())<1e-14
    rows=[]
    for b in (.015,.04,.055):
        u=math.tanh(b)
        s=math.acosh((1-18*u+48*u*u)/(2*u*(1+6*u)))
        M=u*np.array([[12+2*math.cosh(s),4*math.cosh(s/2)],[12*math.cosh(s/2),6]])
        assert abs(np.max(np.linalg.eigvals(M))-1)<1e-12
        rows.append([b,s])
    assert rows[1][1]>1.95
    # Half-integer step in the sign integrand gives O(order^-2) quadrature error.
    reads=[[b,tv(b,1024),tv(b,2048)] for b in (.04,1,2.3,5,12)]
    assert max(abs(x-y) for _,x,y in reads)<3e-6 and reads[-1][-1]>.999
    return dict(incidence=incidence(),thresholds=rows,parallel_neighbour_tv=reads)


if __name__=="__main__":
    print(json.dumps(check(),indent=2))
