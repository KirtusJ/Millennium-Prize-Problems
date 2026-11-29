"""Exact examples for the comparison of thermal purity and bulk minorisation."""
from fractions import Fraction as F
from itertools import product
import json


def run():
    # Largest algebraic eigenvalue is one, yet the spectral radius is two.
    z2, z4 = 5, 17
    r = F(z2*z2,z4)-1
    assert r==F(8,17) and (1-r*r)==F(15,17)**2 and r/(1+F(15,17))==F(1,4)
    multiplicity = []
    a = F(1,3)
    for n in (8,64,512,4096):
        mean = (1+(n-1)*a)**2/(1+(n-1)*a*a)
        assert mean > F(n,2)
        multiplicity.append(dict(states=n, doeblin="2/3", ring_mean=str(mean)))
    rare = []
    for n in (4,32,256,4096):
        mu = [F(1,n),1-F(1,n)]
        h = [[1-a + (a/mu[i] if i==j else 0) for j in range(2)] for i in range(2)]
        ring_mass = off = excess = parallel = F(0)
        for i,j in product(range(2),repeat=2):
            law = mu[i]*mu[j]*h[i][j]**2/(1+a*a)
            ratio = h[i][i]*h[j][j]/h[i][j]**2
            ring_mass += law
            excess += law*(ratio-1)
            parallel += mu[i]*h[i][i]*mu[j]*h[j][j]/(1+a)**2/ratio
            if i!=j:
                off += law
        assert ring_mass==1 and excess==F(3,5) and parallel==F(5,8)
        assert off*(h[0][0]*h[1][1]/h[0][1]**2-1)==excess
        rare.append(dict(rare_mass=str(mu[0]), ring_offdiagonal_mass=str(off),
                         cross_ratio=str(1+excess/off), excess=str(excess)))
    # Check the coarse-feature lower envelope on a finite PSD Markov density.
    mu = [F(1,8),F(3,8),F(1,4),F(1,4)]
    labels = [0,0,1,2]
    masses = [sum(v for v,l in zip(mu,labels) if l==k) for k in range(3)]
    a = F(1,12)
    coarse = [[1-a+(a/masses[i] if i==j else 0) for j in range(3)] for i in range(3)]
    energy = [coarse[i][i]-1 for i in range(3)]
    assert sum(p*e for p,e in zip(masses,energy))<=3*a
    for i,j in product(range(3),repeat=2):
        direct = sum(mu[x]*mu[y]*(1-a+(a/mu[x] if x==y else 0))
                     for x,y in product(range(4),repeat=2) if (labels[x],labels[y])==(i,j))
        assert direct==masses[i]*masses[j]*coarse[i][j]
        assert (coarse[i][j]-1)**2<=energy[i]*energy[j]
    return dict(abstract_even_power_R=str(r), false_modulus_bound="1/4", actual_modulus_squared=4,
                increasing_multiplicity=multiplicity, rare_pairs=rare, coarse_feature_check=True)


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    print(json.dumps(run(),indent=2))
