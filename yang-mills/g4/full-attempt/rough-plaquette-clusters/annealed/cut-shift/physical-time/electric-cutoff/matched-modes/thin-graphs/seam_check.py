"""Rational enclosures at beta=8 for the two sensitive SU(2) seam controls."""
import json
import math
from fractions import Fraction as F
from itertools import product
from math import factorial

import numpy as np
from numpy.polynomial.legendre import leggauss


def enclose(x, y, scale):
    return F(math.floor(x * scale), scale), F(math.ceil(y * scale), scale)


def bessel(n):
    # I_n(8), nonnegative power series. After 32 terms the ratios decrease.
    term = F(4**n, factorial(n))
    partial = term
    for k in range(1, 33):
        term *= F(16, k * (k + n))
        partial += term
    ratio = F(16, 33 * (n + 33))
    return enclose(partial, partial + term * ratio / (1 - ratio), 10**30)


def characters(area, last=28):
    b = {n: bessel(n) for n in range(1, last + 2)}
    den_low = den_high = num_low = num_high = 0
    for n in range(1, last + 1):
        lo, hi = b[n]
        next_lo, next_hi = b[n + 1]
        den_low += lo**area
        den_high += hi**area
        # d log(I_n(beta)/beta)/d beta = I_(n+1)/I_n + (n-1)/beta
        num_low += lo**(area - 1) * next_lo + F(n - 1, 8) * lo**area
        num_high += hi**(area - 1) * next_hi + F(n - 1, 8) * hi**area
    theta = F(4, last + 1)
    r = theta**area
    last_power = b[last][1]**area
    den_high += last_power * r / (1 - r)
    num_high += last_power * ((theta + F(last - 1, 8)) * r / (1 - r)
                              + r / (8 * (1 - r)**2))
    return (den_low, den_high), (num_low / den_high, num_high / den_low)


def decimal_interval(lo, hi, digits=9):
    scale = 10**digits
    lower = math.floor(lo * scale)
    upper = math.ceil(hi * scale)
    assert upper - lower <= 2
    def show(z):
        return f'{"-" if z < 0 else ""}{abs(z)//scale}.{abs(z)%scale:0{digits}d}'
    return [show(lower), show(upper)]


def quaternion_group_control():
    # One spatial link (only for the replica kernel), uniform Haar on Q8.
    # In this geometry the unmatched-endpoint Ward test does not apply.
    group = np.concatenate([np.eye(4), -np.eye(4)])
    products = np.array([np.r_[x[0]*y[0]-x[1:]@y[1:],
                               x[0]*y[1:]+y[0]*x[1:]+np.cross(x[1:],y[1:])]
                         for x in group for y in group]).reshape(8,8,4)
    table = (products @ group.T).argmax(axis=-1)
    inverses = (table == 0).argmax(axis=1)
    conjugates = table[table[inverses, :], np.arange(8)[:, None]]
    beta = 1.75
    temporal = np.exp(beta*(group @ group.T))
    transfer = temporal[conjugates].mean(axis=0) / 8
    strip = np.kron(transfer, transfer)  # n=2; no spatial plaquette in one dimension
    x, y = np.indices((8, 8)).reshape(2, -1)
    sym = (group[x]+group[y])/np.sqrt(2)
    anti = (group[x]-group[y])/np.sqrt(2)
    dot = beta * (anti @ anti.T)
    base = np.exp(beta*(sym @ sym.T)) / 64
    coeffs = [float(np.sum(strip.T * base * dot**k / float(factorial(k)))) for k in range(30)]
    assert min(coeffs) > -1e-15
    # Direct gauge average with the same outgoing temporal variable for both closures.
    pair_conj = (8*conjugates[:,None,x]+conjugates[None,:,y]).reshape(64,64)
    values = {}
    for z in (-1., -.3, 0., .3, 1.):
        kernel = base * np.exp(z*dot)
        projected = np.mean(kernel[pair_conj],axis=0)
        value = float(np.sum(strip.T * projected))
        assert abs(value-np.sum(strip.T*kernel)) < 1e-13
        assert abs(value-sum(c*z**k for k,c in enumerate(coeffs))) < 1e-12
        values[z] = value
    twice = transfer @ transfer
    assert abs(values[1.]-np.trace(twice)**2) < 1e-12
    assert abs(values[-1.]-np.trace(twice@twice)) < 1e-12
    assert values[.3] > values[-.3] and np.sum(coeffs[1::2]) > 0
    # Resolve each physical pair in the positive transfer, including the first excited multiplet.
    eigen, vectors = np.linalg.eigh(transfer)
    phys = np.where(eigen > 1e-12)[0][::-1]
    e = eigen[phys] / eigen[phys[0]]
    weights = []
    for i, col in enumerate(phys):
        for j, row in enumerate(phys[i:], i):
            xy = np.kron(vectors[:,col], vectors[:,row])
            yx = np.kron(vectors[:,row], vectors[:,col])
            plus = (xy+yx) / (2 if i == j else np.sqrt(2))
            minus = (xy-yx) / np.sqrt(2)
            k0 = float(plus @ base @ plus)
            k1 = float(minus @ (dot*base) @ minus)
            assert k0 > 1e-10 and (i == j or k1 > 1e-10)
            weights.append((e[i]*e[j],k0,k1))
    def signal(n):
        return (sum(r**(n-1)*w1 for r,_,w1 in weights)
                / sum(r**(n-1)*w0 for r,w0,_ in weights))
    gap = -math.log(e[1])
    slope = -math.log(signal(96)/signal(48))/48
    assert abs(slope-gap) < 1e-6
    # n=3, one transfer step from each middle slice to its own seam.
    # Integrate the positive conditional-square formula independently over four Gaussians.
    nodes, quadrature = np.polynomial.hermite.hermgauss(18)
    nodes, quadrature = np.sqrt(2)*nodes, quadrature / np.sqrt(np.pi)
    den = num = 0.
    offsets = np.array(list(product(range(len(nodes)), repeat=3)))
    for i in range(len(nodes)):
        indices = np.column_stack([np.full(len(offsets),i),offsets])
        z = nodes[indices]
        measure = np.prod(quadrature[indices],axis=1)
        phi = np.exp(np.sqrt(beta)*(z@sym.T)-beta/2*(sym**2).sum(axis=1))
        total = phi @ strip.T
        den += measure @ np.mean(total**2,axis=1)
        for coord in anti.T:
            numerator = (phi * coord) @ strip.T
            num += measure @ np.mean(numerator**2,axis=1)
    conditional_square = beta*num/den
    assert abs(conditional_square-signal(3)) < 3e-7
    return dict(gamma=values[1.]/values[-1.], even=sum(coeffs[::2]), odd=sum(coeffs[1::2]),
                midpoint_n3=signal(3), gaussian_conditional_square=conditional_square,
                transfer_gap=gap, midpoint_large_n_rate=slope,
                least_odd_pair_weight=min(w1 for _,_,w1 in weights if w1>1e-10))


def control(length, means, errors):
    area = 2 * length
    m = 2 * length
    (Alo, Ahi), (plo, phi) = characters(area)
    (Blo, Bhi), (qlo, qhi) = characters(2 * area)
    gamma = (Alo**2 / Bhi, Ahi**2 / Blo)
    assert (gamma[1] < 2 if length == 4 else gamma[0] > 2)
    nodes, weights = leggauss(len(means))
    a = np.r_[0, (1 + nodes) / 2, 1]
    d = np.r_[float(m * qhi), means, -float(m * phi)]
    assert np.all(np.diff(d) < 0)
    # Illustrative left/right sums only: the interior slopes are Monte Carlo means.
    lower = -8 * np.dot(np.diff(a), d[:-1])
    upper = -8 * np.dot(np.diff(a), d[1:])
    log_est = -4 * np.dot(weights, means)
    sigma = 4 * np.linalg.norm(weights * errors)
    exact_log = math.log(float(sum(gamma) / 2))
    assert lower < exact_log < upper
    lo1,hi1=bessel(1)
    lo2,hi2=bessel(2)
    ratio_low,ratio_high=(lo2/hi1)**length,(hi2/lo1)**length
    return dict(L=length, gamma=decimal_interval(*gamma),
                first_transfer_ratio=decimal_interval(ratio_low,ratio_high),
                predicted_midpoint_decay_per_lattice_step=-math.log(float((ratio_low+ratio_high)/2)),
                mean_D_at_zero=decimal_interval(m*qlo, m*qhi),
                mean_D_at_one=decimal_interval(-m*phi, -m*plo),
                exact_log_display=exact_log, replay_log=float(log_est), replay_SE=float(sigma),
                discrepancy_over_SE=abs(log_est-exact_log)/sigma,
                point_mean_monotone_sums=[float(lower),float(upper)])


if __name__ == '__main__':
    # Node means and binned standard errors transcribed from Z4 commit 91b9165d.
    rows = [
        control(4, [6.308287,5.273966,3.625062,2.129121,1.063523,.280522,-.373244,
                    -1.185212,-2.260943,-3.774992,-5.302890,-6.331392],
                   [.019382,.027252,.021894,.022897,.013334,.011513,.008913,.017654,
                    .030125,.030603,.029236,.033043]),
        control(2, [3.114504,2.499621,1.614836,.892498,.425158,.090497,-.221710,
                    -.588012,-1.127655,-1.857636,-2.700051,-3.172234],
                   [.029651,.028976,.020058,.012411,.008923,.009339,.006470,.014696,
                    .011434,.017486,.020180,.018217])]
    assert [round(row['discrepancy_over_SE'],2) for row in rows] == [1.44,0.28]
    # Uncertified finite-run replay, at Z4 8cef1eab. Errors are on the log scale.
    _, weights = leggauss(10)
    means = [113.768709,92.358687,53.886568,22.162879,6.080185,-6.473638,
             -22.463263,-54.303550,-92.508253,-113.791091]
    errors = [.144861,.188346,.153052,.100550,.068955,.072591,.116218,
              .158807,.151690,.168191]
    log_est = -3 * np.dot(weights, means)
    log_se = 3 * np.linalg.norm(weights * errors)
    assert abs(log_est - .93708) < 6e-6 and abs(log_se - .24090) < 6e-6
    print(json.dumps(dict(sensitive_SU2_controls=rows,
                          finite_Q8_replica_check=quaternion_group_control(),
                          Z4_2plus1_L6_n6=dict(log_gamma=log_est, reported_log_SE_replay=log_se,
                              gamma=math.exp(log_est), delta_method_SE=math.exp(log_est)*log_se,
                              exp_log_est_plus_minus_SE=[math.exp(log_est-log_se), math.exp(log_est+log_se)])),
                     indent=2))
