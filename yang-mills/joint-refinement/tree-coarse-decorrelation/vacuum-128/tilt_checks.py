"""Check the tilted-link proof against angular quadrature at both matched couplings."""
import math
import numpy as np


def check():
    theta=np.arange(1,97)*np.pi/97
    t=np.cos(theta)
    wt=2/97*np.sin(theta)**2
    v,wv=np.polynomial.legendre.leggauss(8)
    maxerr=0.
    for k in (0.,1.,6*3.196581051,6*3.493705679,40.):
        raw=wt*np.exp(k*t)
        weights=np.outer(raw/raw.sum(),wv/2)
        mix=[1.]
        for j in range(1,121):
            mix.append(mix[-1]*(k*k/4)/(j*(j+1)))
        mix=np.array(mix)/sum(mix)
        j=np.arange(len(mix))
        for u in (0.,.01,.25,.5,.75,.99,1.):
            z=np.sqrt(u)*t[:,None]+np.sqrt(1-u)*np.sin(theta[:,None])*v
            z2=np.sum(weights*z**2)
            z4=np.sum(weights*z**4)
            second=mix@((1+2*j*u)/(2*j+4))
            fourth=mix@((3+12*j*u+4*j*(j-1)*u*u)/((2*j+4)*(2*j+6)))
            maxerr=max(maxerr,abs(second-z2),abs(fourth-z4))
            gamma=16*(z2-z4)
            H=64-160*z2+288*z4
            assert H<=(30+4*k)*gamma+2e-12
            assert gamma>=6/(3+k/2)-2e-12
    assert maxerr<2e-13
    print("35 conditional quadratures; largest second/fourth moment discrepancy",maxerr)


if __name__=="__main__":
    check()
