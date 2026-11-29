"""Numerical and rational checks for the good-rung comparison."""
from fractions import Fraction as F
from math import pi
import numpy as np


def log_kernel(beta, b, left, right, nodes=160):
    t, w = np.polynomial.legendre.leggauss(nodes)
    ang = pi*(1+t)/2
    k = beta*np.linalg.norm(b + left + right, axis=-1)
    factors = w*(np.sin(ang)**2)
    return k+np.log(np.exp(k[:,None]*(np.cos(ang)-1)) @ factors)


if __name__ == "__main__":
    import json
    rng = np.random.default_rng(4217)
    pts = rng.normal(size=(4, 64, 4))
    pts /= np.linalg.norm(pts,axis=-1,keepdims=True)
    left, left2, right, right2 = pts
    rows=[]
    for beta in (4, 16, 64):
        b=np.array([3.75,0,0,0])
        cross = (log_kernel(beta,b,left,right)+log_kernel(beta,b,left2,right2)
                 -log_kernel(beta,b,left2,right)-log_kernel(beta,b,left,right2))
        assert np.max(abs(cross)) < 4*beta/(3.75-2)
        rows.append([beta,float(np.max(abs(cross)))])
    for beta in range(20,201):
        K=F(10)
        cost=2*beta/(2-K/beta)
        assert cost <= beta+K
    assert 5 < 36/7 < 6*pi*pi/11 < 6
    print(json.dumps({"sampled_log_cross_ratios":rows,"matched_exponent_five":2-55/(3*pi*pi),
                      "matched_exponent_six":2-22/(pi*pi),"test_count_per_beta":64},indent=2))
