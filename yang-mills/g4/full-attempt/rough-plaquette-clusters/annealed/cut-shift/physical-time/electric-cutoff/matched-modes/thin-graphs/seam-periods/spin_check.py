"""Character normalization, missing-spin example and four-dimensional tail budget."""
import os
os.environ["OPENBLAS_NUM_THREADS"] = "1"
import json
from math import ceil,e,exp,log
import numpy as np
from ring import bessel_scores

def hidden(beta,spin):
    # The staple direction is drawn with Haar density 1 +/- eps chi_spin/dim;
    # the observed link is then drawn from the exact translated heat-bath kernel.
    # This test exercises the mixture step without representing a Wilson exterior.
    th,w=np.polynomial.legendre.leggauss(100)
    angle=(th+1)*np.pi/2
    mass=w*np.sin(angle)**2
    chars=np.array([np.sin((l+1)*angle)/np.sin(angle) for l in range(spin+3)])
    a=bessel_scores([beta],spin)[:,0]
    amp=.7*a[-1]/a[0]/(spin+1)
    f=1+amp*chars[spin]
    coeff=chars @ (mass*(f-1))
    assert np.max(abs(coeff[:spin]))<1e-13 and abs(coeff[spin]-amp)<1e-13
    squared=np.dot(mass,(f-1)**2)
    assert abs(squared-amp**2)<1e-13
    other=2-f
    info=(np.dot(mass,f*np.log(f))+np.dot(mass,other*np.log(other)))/2
    assert 0<info<squared
    return dict(staple_concentration=beta,first_visible_doubled_spin=spin,
                total_squared_response=float(squared),information=float(info))

def budget(beta,edges,eps):
    k=max(1,ceil(6*e*beta))
    def logerr(k):
        return 12*beta+log(12*edges)+2*log(k+2)-(k+1)*log(4)
    while logerr(k)>log(eps):
        k+=1
    # Check the elementary closed tail multiplier by summing terms relative to the first one.
    ratio=sum(((k+2+j)/(k+2))**2*4.**(-j) for j in range(60))
    assert ratio<3
    return dict(beta=beta,edges=edges,maximum_doubled_spin=k,
                omitted_information_upper_bound=exp(logerr(k)))
if __name__=="__main__":
    print(json.dumps(dict(hidden=[hidden(8.,j) for j in [2,4,8]],
        tail_examples=[budget(b,3*64**3,1e-4) for b in [2.,4.,8.]]),indent=2))
