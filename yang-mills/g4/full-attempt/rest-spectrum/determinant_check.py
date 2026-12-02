"""Check determinant doubling against exact closed paths on two compatible covers."""
import json
import math
import numpy as np


def matrix(period):
    sites = np.arange(period)
    a = np.diag(2.5 + 0.15*(-1.)**sites)
    w = -0.45 + 0.05*(-1.)**sites
    a[sites,(sites+1)%period] = w
    a[(sites+1)%period,sites] = w
    return a


def check(period):
    a,b = matrix(period),matrix(2*period)
    lo,hi=1.2,3.8
    c=(lo+hi)/2
    q=(hi-lo)/(hi+lo)
    for op in (a,b):
        e=np.linalg.eigvalsh(op)
        assert lo<e.min() and e.max()<hi
    x,y=np.eye(period)-a/c,np.eye(2*period)-b/c
    for h in range(1,period):
        assert abs(2*np.trace(np.linalg.matrix_power(x,h))-np.trace(np.linalg.matrix_power(y,h)))<1e-12
    logdet=lambda m: np.linalg.slogdet(m)[1]
    defect=abs(2*logdet(a)-logdet(b))
    upper=4*period*q**period/(period*(1-q))
    assert defect<upper and defect>1e-12
    return [period,defect,upper]


def periodized(period, r=0.45):
    def covariance(n):
        length=np.abs(np.arange(n)[:,None]-np.arange(n)[None,:])
        return (r**length + r**(n-length))/(1-r**n)
    a,b=covariance(period),covariance(2*period)
    defect=2*np.linalg.slogdet(a)[1]-np.linalg.slogdet(b)[1]
    odd_windings=4*math.atanh(r**period)
    assert abs(defect-odd_windings)<1e-13 and a[0,0]>b[0,0]
    return [period,float(defect),odd_windings]


if __name__=='__main__':
    periods=(4,6,8,12)
    print(json.dumps(dict(finite_range=[check(p) for p in periods],
                          almost_local=[periodized(p) for p in periods])))
