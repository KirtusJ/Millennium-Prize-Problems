"""Cross-check the signed residual, the physical seam and the two-period bounds."""
import math
from fractions import Fraction
import numpy as np
import matched_ring as ring


def close(x, y, tol=3e-12):
    error = float(np.max(np.abs(x-y)))
    assert error < tol, error
    return error


def four_dimensional():
    rng = np.random.default_rng(20261128)
    errors = []
    for n in (5, 10):
        r, beta = n//5, ring.BETA[n]
        U, _ = ring.initialize(n, n, "hot", rng)
        g, up, um = ring.residual_branches(U, r, beta)
        q = rng.normal(size=U[0].shape)
        q /= np.linalg.norm(q, axis=-1, keepdims=True)
        Ug = np.stack([ring.mul(ring.mul(q,u), ring.dag(ring.sh(q,i,1))) for i,u in enumerate(U)])
        errors.append(close(np.stack(ring.residual_branches(Ug,r,beta)), np.stack([g,up,um])))
        # Time reflection at site zero, including the backward-oriented temporal link.
        ix = (-np.arange(n)) % n
        rev = np.take(U, ix, axis=4)
        rev[3] = ring.dag(ring.sh(rev[3], 3, 1))
        predicted = np.take(np.stack([g,um,up]), ix, axis=4)
        errors.append(close(np.stack(ring.residual_branches(rev,r,beta)), predicted))
        vec = ring.loop(U)
        vec[...,0] = 0
        norms = [np.sum(ring.pilot.average(U,vec,anchor,r)[...,1:]**2, axis=-1)
                 for anchor in [(0,0,0),(0,0,r)]]
        errors.append(close(g[0,0,0], norms[0]-norms[1]))
        if r == 1:
            zero = ring.residual_branches(U,r,0)
            errors.append(close(zero[0]+zero[1], 0))
        # Differentiate one direction in every x and y link on the product of spheres.
        h = ring.tangent(rng.normal(size=U.shape), U)
        speed = np.linalg.norm(h,axis=-1,keepdims=True)
        eps = 1e-6
        delta = eps*h*np.sinc(speed*eps/np.pi)
        center = np.cos(speed*eps)*U
        plus, minus = ring.fields(center+delta,r)[1], ring.fields(center-delta,r)[1]
        slope = ring.derivative(U,h,ring.loop(U)[...,0])
        close((plus-minus)/(2*eps), slope-ring.sh(slope,2,r), 4e-8)
    print("Gauge, reflection, path ordering and Haar cancellation max error", max(errors))


def bessel(order, beta):
    term = (beta/2)**order / math.factorial(order)
    value = term
    for k in range(1,50):
        term *= (beta/2)**2 / (k*(order+k))
        value += term
    return value


def rotor(beta, alpha, M):
    # Character sum, multiplicity one on class functions.
    j = np.arange(32)
    eig = np.array([bessel(int(i)+1,beta)/bessel(1,beta) for i in j])
    b = (1-alpha*(2*j+3)/3)**2 + (j>0)*(1+alpha*(2*j+1)/3)**2
    wt = eig**M
    wt /= wt.sum()
    purity, q = wt@wt, wt@b
    q2 = (wt**2)@b / purity
    l = max(purity, (1+math.sqrt(2*purity-1))/2) if purity>0.5 else purity
    lo = max(0., q2-(1-l)*q/purity)
    hi = min(q/l, purity*q2/l**2)
    assert lo-1e-12 <= (1-alpha)**2 <= hi+1e-12
    # Independent projected kernel quadrature. Gauss-Chebyshev (second kind) for Haar.
    nodes = 36
    theta = np.pi*np.arange(1,nodes+1)/(nodes+1)
    x, s = np.cos(theta), np.sin(theta)
    z = beta*np.outer(s,s)
    K = np.exp(beta*np.outer(x,x))*np.sinh(z)/z
    score = -beta*np.outer(s,x) + beta*np.outer(x,s)*(1/np.tanh(z)-1/z)
    R = (1-alpha)*2*x[:,None] - (4*alpha/3)*s[:,None]*score
    T = K*np.outer(s,s)*2/(nodes+1)
    T /= np.linalg.eigvalsh(T)[-1]
    B = R*T
    mass = np.trace(np.linalg.matrix_power(T,M))
    via_trace = np.trace(B @ np.linalg.matrix_power(T,M-2) @ B.T)/mass
    # Sum over four marked endpoints after cutting a bond in each independent ring.
    open_arc = np.linalg.matrix_power(T,M-1)
    swapped = np.einsum("ab,cd,ad,cb->",open_arc,open_arc,T,T,optimize=True)/mass**2
    errors = [close(q,via_trace),close(purity,swapped)]
    return q, q2, purity, lo, hi, max(errors)


def main():
    four_dimensional()
    biggest = 0.
    for beta in (0.5, *ring.BETA.values()):
        for alpha in (0., 0.5, 1., 2.):
            for M in (3,4,5,8,10):
                *_, err = rotor(beta,alpha,M)
                biggest = max(biggest,err)
    print("Rotor, 60 quadrature/replica comparisons; max error",biggest)
    print("Matched beta at N=5; rotor alpha=1 M=5; q, q2, purity, lower, upper, error",
          rotor(ring.BETA[5],1.,5))
    # Same pair of thermal moments, two different vacuum residuals.
    w = [Fraction(n,20) for n in (8,7,5)]
    p = sum(v*v for v in w)
    for moments in ([1,1,1], [0,Fraction(19,7),Fraction(1,5)]):
        assert sum(v*b for v,b in zip(w,moments)) == 1
        assert sum(v*v*b for v,b in zip(w,moments)) == p
    print("Exact plateau countercontrol passed")


if __name__ == "__main__":
    main()
