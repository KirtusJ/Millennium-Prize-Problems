"""Independent Brillouin grid checks of the spatial pole and its two-particle edge."""
import cmath
import itertools
import json
import math
import numpy as np


def dispersion(modes):
    chord=4*np.sin(modes/2)**2
    ell=np.sum(chord,axis=0)
    root=np.sqrt(ell*(ell+4))
    w=np.divide(chord[0]+chord[1],root,out=np.zeros_like(ell),where=root>0)
    return 2*np.arcsinh(np.sqrt(ell)/2),w


def main():
    error=0
    for N,b,r in itertools.product([8,16,32],[1,2],[0,0.2,0.9,0.999999,1]):
        for j in range(1,N):
            p=2*math.pi*j/N
            z=cmath.exp(1j*p)
            direct=sum(r**(v-b)*z**v for v in range(b,N-b+1))
            interp=(z**b-r**(N-2*b+1)*z**(1-b))/(1-r*z)
            error=max(error,abs(direct-interp))
    assert error<1e-12
    rows=[]
    for N in [24,48,72]:
        p=2*np.pi*np.indices((N,N,N))/N
        k=np.array([1,2,3])*(2*np.pi/12)
        q=k[:,None,None,None]-p
        w1,u=dispersion(p)
        w2,v=dispersion(q)
        edge=float(dispersion(k)[0])
        energy=w1+w2
        assert abs(energy.min()-edge)<1e-12
        for rectangle in [False,True]:
            w=u*v
            if rectangle:
                w=w*(2+2*np.cos(p[0]))*(2+2*np.cos(q[0]))
            moment=[float(np.sum(w*np.exp(-t*energy))/np.sum(w)) for t in range(5)]
            assert all(moment[i]**2<=moment[i-1]*moment[i+1]+1e-15 for i in range(1,4))
            rows.append(dict(N=N,rectangle=rectangle,edge=edge,contact=float(1.5*np.mean(w)),
                             near_edge_weight=float(np.sum(w[energy<edge+0.6])/np.sum(w)),
                             transfer_moments=moment))
    assert all(r['near_edge_weight']>0 for r in rows)
    assert max(abs(x-y) for a,b in zip(rows[-2:],rows[-4:-2]) for x,y in
               zip(a['transfer_moments'],b['transfer_moments']))<1e-4
    print(json.dumps(dict(grid_interpolation_error=error,rows=rows)))
if __name__=='__main__':
    main()
