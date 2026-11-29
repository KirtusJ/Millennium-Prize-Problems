"""Signed spatial-transfer poles with and without the static lower estimate."""
import cmath
import json
import math
import numpy as np


def main():
    lower=0;err=0
    for N in (8,16,32,64):
        for b in (1,2,3):
            for r in (0,0.2,0.9,1-1/N**3,1):
                for m in range(N):
                    z=cmath.exp(2j*math.pi*m/N)
                    direct=sum(r**(j-b)*z**j for j in range(b,N-b+1))
                    R=(z**b-r**(N-2*b+1)*z**(1-b))/(1-r*z) if (m or r!=1) else N-2*b+1
                    err=max(err,abs(R-direct))
                    assert R.real>=-2*(2*b-1)-1e-10
                    lower=min(lower,R.real)
    assert err<1e-9
    rows=[]
    for N in (32,64,128,256):
        p=2*np.pi*np.arange(N)/N
        r=1-1/N
        peak=(1-r)**2/((1-r)**2+2*r*(1-np.cos(p)))
        odd=1-0.5*peak
        even=1+0.5*peak
        co=np.fft.ifft(odd).real
        ce=np.fft.ifft(even).real
        assert max(co[1:])<0 and min(ce[1:])>0
        assert abs(odd[0]-0.5)<1e-13 and abs(even[0]-1.5)<1e-13
        rows.append([N,float(co[0]),float(ce[0]),float(odd[0]),float(even[0])])
    print(json.dumps(dict(pole_error=err,smallest_real=lower,rest_defect_examples=rows)))
if __name__=='__main__':
    main()
