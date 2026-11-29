"""Integer coefficient certificate and deterministic radial/quadrature control."""
from cube_check import boundary, coefficients, cross, face
from itertools import combinations, product
import json
import math
import numpy as np


def main():
    faces=[face(i,s) for i,s in product(range(3),range(2))]
    labels=[(i,) for i in range(6)]+[(i,j) for i,j in combinations(range(6),2) if i//2!=j//2]
    words=[boundary([faces[i] for i in ids]) for ids in labels]
    links=sorted({(a,b) for w in words for a,b,_ in w})
    nulls=np.array([[(int(2*i in ids)-int(2*i+1 in ids))*(-2 if len(ids)==1 else 1)
                    for ids in labels] for i in range(3)])
    count=0
    for triple in combinations(links,3):
        field={e:[int(e==u) for u in triple] for e in links}
        actual=nulls@np.array([coefficients(w,field)[1] for w in words])
        F=np.array([np.sum([np.array(field[a,b])*sg for a,b,sg in w],axis=0) for w in words[:6]])
        twice_A=F[1::2]-F[::2]
        D=F[1::2]+F[::2]
        assert np.all(D.sum(axis=0)==0)
        for i in range(3):
            value=int(np.dot(D[i],cross(twice_A[(i+1)%3],twice_A[(i+2)%3])))
            assert value==2*actual[i]
            count+=1
    # Product Gauss-Legendre in spherical coordinates on all rays in the Brillouin cube.
    node,w=np.polynomial.legendre.leggauss(40)
    nz=node[:,None,None]
    phi=math.pi*(node[None,:,None]+1)
    n=np.array(np.broadcast_arrays(np.sqrt(1-nz*nz)*np.cos(phi),
               np.sqrt(1-nz*nz)*np.sin(phi),nz))
    radius_max=math.pi/np.max(np.abs(n),axis=0)
    r=radius_max*(node[None,None,:]+1)/2
    p=n*r
    weights=w[:,None,None]*w[None,:,None]*math.pi*w[None,None,:]*radius_max/2*r*r/(2*math.pi)**3
    ell_i=4*np.sin(p/2)**2
    ell=np.sum(ell_i,axis=0)
    base=weights*(ell-ell_i[0])/np.sqrt(ell*(ell+4))
    rows=[]
    for lag in [4,8,16,32]:
        pole=np.exp(-lag*2*np.arcsinh(np.sqrt(ell)/2))
        M=float(np.sum(base*(1-ell_i[0]/4)*pole))
        J=float(np.sum(base*ell_i[0]*pole))
        rows.append([lag,M*math.pi**2*lag**4,J*math.pi**2*lag**6/4])
    assert max(abs(v-1) for v in rows[-1][1:])<0.02
    print(json.dumps(dict(exact_coefficients=count,normalized_large_lag_factors=rows,
                     SU2_unnormalized_lag_constant=96/math.pi**6)))
if __name__=='__main__':
    main()
