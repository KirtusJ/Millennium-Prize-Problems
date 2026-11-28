"""Rational enclosures for the SU(2) floor and a finite gauge-theory seam control."""
from fractions import Fraction
import itertools
import math
import numpy as np


def haar_interval(b):
    # a(b)=2 I_1(b)/b. Enclose the positive tail by its first term and a geometric sum.
    term = total = Fraction(1)
    t = b*b/4
    for j in range(1,65):
        term *= t/(j*(j+1))
        total += term
    ratio = t/(65*66)
    assert ratio < 1
    high = total+term*ratio/(1-ratio)
    scale = 10**12
    return Fraction(math.floor(total*scale),scale), Fraction(math.ceil(high*scale),scale)


def tree_floor(n,beta):
    v = n**3
    d = 3*v
    pi = Fraction(v-1,d)
    al,au = haar_interval(beta)
    bl,bu = haar_interval(beta/pi)
    log10 = d*math.log10(float(al))-(v-1)*math.log10(float(bu))
    exponent = math.ceil(-log10)
    # Prove both successive powers of ten bracket the *bound*, using integer arithmetic.
    assert 10**exponent * al**d >= bu**(v-1)
    assert 10**(exponent-1) * au**d < bl**(v-1)
    return log10,exponent


def finite_group(beta=0.7,period=3):
    # Z2 gauge fields on K4. Fix the three root bonds by a spanning-tree gauge.
    edges = list(itertools.combinations(range(4),2))
    states = np.array([(1,1,1,*bits) for bits in itertools.product((-1,1),repeat=3)])
    rotations = np.array([(1,*bits) for bits in itertools.product((-1,1),repeat=3)])
    twists = np.stack([rotations[:,i]*rotations[:,j] for i,j in edges],axis=-1)
    scores = np.einsum("ie,je,he->ijh",states,states,twists)
    def electric(b):
        weights = np.exp(b*scores)
        j = weights.mean(axis=2)
        return j,(weights*scores).mean(axis=2)/j
    # Nonconstant positive magnetic multiplier on physical orbits.
    W = np.exp(0.31*(states[:,3]+states[:,4]*states[:,5]))
    num = len(states)
    weights = np.outer(W,W)
    T = electric(beta)[0]*weights/num
    eig = np.linalg.eigvalsh(T)
    Z = sum(eig**period)
    purity = sum(eig**(2*period))/Z**2
    w0 = max(eig)**period/Z
    floor = math.cosh(beta)**6/math.cosh(2*beta)**3
    assert 0 < floor <= max(eig)/sum(eig) <= w0
    # For each half-arc, the W factors at the two open ends restore the cut bond.
    arc = np.linalg.matrix_power(T,period-1)*weights/num
    def bridge(s):
        diag,sd = electric((1-s)*beta)
        cross,sc = electric(s*beta)
        u = arc*diag
        path = np.einsum("ab,cd,ad,cb->abcd",u,u,cross,cross)
        deriv = beta*(sc[:,None,None,:]+sc.T[None,:,:,None]
                      -sd[:,:,None,None]-sd[None,None,:,:])
        return math.log(path.sum()),np.sum(path*deriv)/path.sum()
    assert abs(bridge(0)[0]-2*math.log(Z))<2e-14
    assert abs(bridge(1)[0]-bridge(0)[0]-math.log(purity))<2e-14
    for k in (4,16,64):
        slope = np.array([bridge(i/k)[1] for i in range(k+1)])
        assert min(np.diff(slope)) >= -1e-12
        lower,upper = slope[:-1].mean(),slope[1:].mean()
        assert lower <= math.log(purity) <= upper
        print("bridge grid",k,"log-purity bracket",lower,upper)
    print("Z2 graph: analytic occupation floor, exact w0, purity",floor,w0,purity)


if __name__=="__main__":
    for n, value in ((5,"3.196581051"),(10,"3.493705679")):
        print("SU2 N",n,"log10 lower estimate; certified power",tree_floor(n,Fraction(value)))
    finite_group()
