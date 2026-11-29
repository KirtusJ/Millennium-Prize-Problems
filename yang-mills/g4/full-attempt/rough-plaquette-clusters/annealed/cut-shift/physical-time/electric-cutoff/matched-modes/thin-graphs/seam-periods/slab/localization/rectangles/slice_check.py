"""Lattice quadrature and fixed-seed sampling of the Gaussian spectral law."""
import json
import math
import random


def lattice_bracket(a,k,m,steps):
    mass2=(m*a)**2
    s=mass2+4*math.sin(a*k/2)**2
    rate=8+mass2 if m else 6
    scale=math.sqrt(s/(s+4))
    def at(j):
        if j==steps:
            energy=s+4
        else:
            u=scale*math.tan(math.pi*j/(2*steps))
            energy=s+4*u*u/(1+u*u)
        return math.exp(-energy/(rate*a*a))
    # tan(p0/2)=scale*tan(theta) makes the normalized resolvent uniform in theta.
    interior=math.fsum(at(j) for j in range(1,steps))
    return [(interior+at(steps))/steps,(interior+at(0))/steps]


def main():
    rng=random.Random(29062026)
    samples=32768
    out=[]
    for m in [0,1]:
        for k in [0.25,1,3]:
            c=(m*m+k*k)/(8 if m else 6)
            limit=math.erfc(math.sqrt(c))
            val=math.fsum(math.exp(-c/(math.cos(rng.random()*math.pi/2)**2))
                          for _ in range(samples))/samples
            bracket=[lattice_bracket(a,k,m,16384) for a in [0.25,0.125,0.0625,0.03125]]
            assert all(0<=lo<=hi<=1 and hi-lo<=1/16384+1e-12 for lo,hi in bracket)
            assert max(abs(x-limit) for x in bracket[-1])<0.001
            width=math.sqrt(math.log(2*6/1e-6)/(2*samples))
            assert abs(val-limit)<width
            out.append(dict(m=m,k=k,limit=limit,lattice=bracket,sample=val))
    print(json.dumps(dict(seed=29062026,samples_per_row=samples,
        family_hoeffding_radius=width,quadrature='monotone endpoint sums in double precision',
        spacing=[0.25,0.125,0.0625,0.03125],rows=out)))
if __name__=='__main__':
    main()
