"""Check the full-block face count, rational truncation bound and aligned temporal marks."""
from fractions import Fraction as F
from math import factorial
from pathlib import Path
import sys

import numpy as np
from islands import BETA, Shape, incident
from shape_trial import branches, ring


def face_count(keys):
    # Each canonical face is identified by its oriented boundary in fixed order.
    spatial = {tuple(word) for key in keys for word in incident(key)}
    return len(spatial), 2 * len(keys)


def truncation(terms):
    # e^-x sum_{j>32} x^j/j! increases on [0,7].
    assert sum(F(7**j, factorial(j)) for j in range(12)) > 1000
    per_face = F(7**33, factorial(33)) * F(34, 27) / 1000
    assert per_face < F(2,10**12)
    return 1 - terms * per_face


def unit(data):
    return data / np.linalg.norm(data, axis=-1, keepdims=True)


def main(dll):
    shape = Shape(2, dll)
    keys = [tuple(map(int,k)) for k in shape.keys]
    p, q = face_count(keys)
    r = truncation(p+q)
    print("Spatial faces, temporal faces, total:", p, q, p+q)
    print("Upper bound on relative loss of truncated weight:", float(1-r))
    origin = np.zeros((1,4), dtype=int)
    rng = np.random.default_rng(72834)
    U = np.zeros((4,10,10,10,3,4))
    U[...,0] = 1
    idx = shape.indices(U, origin)
    U[idx] = unit(rng.normal(size=(1,len(keys),4)))
    links = U[idx]
    grad = shape.jets(links)[2]
    tangent = ring.mul(links,np.concatenate((np.zeros_like(grad[:,:,:1]),grad),axis=2))[0]
    errors = []
    for radius in (0.,.3,.8,1.):
        axes = unit(rng.normal(size=(len(keys),4)))
        s = radius * axes
        reference = None
        for _ in range(3):
            t = rng.normal(size=s.shape)
            t = unit(t - np.sum(t*axes,axis=1,keepdims=True)*axes) * np.sqrt(1-radius**2)
            for time, other in [(1,s+t),(2,s-t)]:
                U[(*idx[:-1],time)] = other
            _, dp, dm, energy = branches(U,origin,shape,float(BETA))
            H = 2*float(BETA)*np.sum(t*tangent)
            M = (dp[0]+dm[0])/2
            if reference is None:
                reference = M
            errors.extend([abs((dp[0]-dm[0])/2-H),abs(M-reference),
                           abs(np.sum(tangent*tangent)-energy[0])])
            if radius == .3:
                # A different gauge at every spacetime site exercises both
                # temporal holonomies in the actual branch evaluator.
                gauge = unit(rng.normal(size=U.shape[1:]))
                transformed = np.stack([ring.mul(ring.mul(gauge,U[mu]),
                    ring.dag(np.roll(gauge,-1,axis=mu))) for mu in range(4)])
                _, gp, gm, ge = branches(transformed,origin,shape,float(BETA))
                errors.extend([abs(gp[0]-dp[0]),abs(gm[0]-dm[0]),abs(ge[0]-energy[0])])
                for e,(mu,x,y,z) in enumerate(keys):
                    site = (x,y,z)
                    end = list(site)
                    end[mu] = (end[mu]+1)%10
                    end = tuple(end)
                    central = transformed[mu,*site,0]
                    def trace_loop(a,b,c,d):
                        return ring.mul(ring.mul(a,b),ring.mul(ring.dag(c),ring.dag(d)))[0]
                    forward = trace_loop(central,transformed[3,*end,0],
                                         transformed[mu,*site,1],transformed[3,*site,0])
                    back = trace_loop(transformed[mu,*site,2],transformed[3,*end,2],
                                      central,transformed[3,*site,2])
                    errors.append(abs(forward+back-2*np.dot(links[0,e],s[e])))
    # Uniform over four coordinate axes and one Walsh sign row. The columns
    # for distinct links are orthogonal. Each row gives physical antipodal marks.
    signs = np.array([[(-1)**((i & j).bit_count()) for j in range(len(keys))]
                      for i in range(256)])
    assert np.array_equal(signs.T @ signs, 256*np.eye(len(keys),dtype=int))
    gain = np.mean((2*float(BETA)*(signs @ tangent))**2)
    errors.append(abs(gain-float(BETA)**2*np.sum(tangent*tangent)))
    assert max(errors) < 1e-10
    print("Twelve endpoint splits and 1024 antipodal marks; max discrepancy:",max(errors))


if __name__ == "__main__":
    main(Path(sys.argv[1]))
