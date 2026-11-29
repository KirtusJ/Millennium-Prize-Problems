"""Moving-frame sector identities and the continuum normalized seam threshold."""
import itertools
import json
import math
import numpy as np


def orbit():
    p=(1,2,3)
    signs=list(itertools.product([-1,1],repeat=3))
    pts=np.array([np.array(p)*s for s in signs])
    j=np.array([np.prod(s) for s in signs])/np.sqrt(8)
    for g in signs:
        moved=pts*g
        perm=[np.where(np.all(pts==x,axis=1))[0][0] for x in moved]
        assert np.allclose(j[perm],np.prod(g)*j)
    return float(j@j)


def free(a,box,m):
    n=round(box/a);d=round(2/a);k=round(1/a)
    p=2*np.pi*np.arange(n//2+1)/n
    omega=2*np.arcsinh(np.sqrt((a*m)**2+4*np.sin(p/2)**2)/2)
    return float(np.max(np.exp(-k*omega)*abs(np.sin(d*p/2))))


def main():
    r0=math.exp(-math.pi/4)/math.sqrt(2)
    rows=[]
    for mass in [0,0.5,1]:
        vals=[free(a,box,mass) for a,box in [(1/4,32),(1/8,64),(1/16,128),(1/32,256)]]
        p=np.linspace(0,8,80001)
        bench=float(np.max(np.exp(-np.hypot(mass,p))*np.abs(np.sin(p))))
        assert abs(vals[-1]-bench)<0.00015
        if mass==0:
            assert abs(bench-r0)<1e-9
        else:
            assert vals[-1]<r0
        rows.append([mass,bench,vals])
    return dict(orbit_norm=orbit(),massless_threshold=r0,free_dispersion=rows,
        example_window_lower_mass=math.sqrt(1.6**2-(math.sqrt(3)-0.25)**2))
if __name__=='__main__':
    print(json.dumps(main()))
