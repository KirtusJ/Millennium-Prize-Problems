"""Rational certificates for the one-link inverse estimate and the square flux."""
from fractions import Fraction as F
from math import factorial, isqrt
import json


def exp_upper(x):
    term = total = F(1)
    for j in range(1, 81):
        term *= x/j
        total += term
    ratio = x/81
    assert 0 <= ratio < 1
    return total + term * ratio/(1-ratio)


def bessel(n, b):
    # I_n(2b), with a geometric upper enclosure of the positive tail.
    term = total = b**n / factorial(n)
    for j in range(1, 41):
        term *= b*b / (j*(n+j))
        total += term
    ratio = b*b / (41*(n+41))
    assert 0 <= ratio < 1
    return total, total + term*ratio/(1-ratio)


def sqrt_up(x):
    scale = 10**14
    return F(isqrt(x.numerator*scale**2//x.denominator)+1, scale)


def decimal_bracket(x, places=6):
    scale = 10**places
    k = x.numerator*scale//x.denominator
    return [str(F(k, scale)), str(F(k+1, scale))]


def electric(beta, perimeter, lag):
    b, cutoff = beta/2, 32
    table = [bessel(n, b) for n in range(cutoff+2)]
    total = F(0)
    for n in range(cutoff):
        term_sq = (n+1)**2 * table[n+1][1]**2/(table[1][0]*table[n+2][0])
        total += sqrt_up(term_sq)
    # Envelope from the first terms of I_1 and I_(n+2) and the exponential
    # upper bound on I_(n+1). Consecutive envelopes shrink by at least 1/2.
    n = cutoff
    assert 4*b*(n+3) <= (n+1)**2
    tail = 2*exp_upper(b*b/(n+2))*sqrt_up(F((n+1)*(n+2),factorial(n))*b**(n-1))
    sup_s = total + tail
    inv_k_min = exp_upper(beta)*table[1][1]/b
    cap = 4*(sup_s**2*inv_k_min)**perimeter
    v = 1/(4*(1+3*beta)**2)
    lower = v*(v/cap)**lag
    exponent = 0
    while F(1,10**exponent) >= lower:
        exponent += 1
    # Haar vacuum of the physical electric transfer for a simple loop.
    r1_lower = table[2][0]/table[1][1]
    assert cap > 1/(4*r1_lower**perimeter)
    return dict(beta=str(beta), perimeter=perimeter, lag=lag,
                S_upper_below=decimal_bracket(sup_s, 3)[1],
                covariance_above="1e-"+str(exponent))


def flux_interval(t, panels=4096):
    # d(t)/R^0 with R=1. Enclose the monotone integrand using integer
    # rounding outwards on each subinterval. Classical bounds on pi suffice.
    scale = 10**15
    lo = hi = 0
    for j in range(panels+1):
        u = F(j, panels)
        term = 2*(1-u)/((t*t+u*u)*(t*t+1+u*u))
        round_down = term.numerator*scale//term.denominator
        if j:
            lo += round_down
        if j < panels:
            hi += round_down+1
    return F(lo,panels*scale)/F(355,113)**2, F(hi,panels*scale)/F(333,106)**2


def run():
    a,b = flux_interval(1),flux_interval(2)
    drop = (3*(a[0]**2-b[1]**2)/2,3*(a[1]**2-b[0]**2)/2)
    ratio = ((b[0]/a[1])**2,(b[1]/a[0])**2)
    assert drop[0] > F(258,100000) and drop[1] < F(261,100000)
    assert ratio[0] > F(127,10000) and ratio[1] < F(129,10000)
    return dict(
        electric=[electric(F("3.196581051"),4,2), electric(F("3.493705679"),8,4)],
        photon_drop_over_g4=[decimal_bracket(drop[0])[0],decimal_bracket(drop[1])[1]],
        photon_ratio=[decimal_bracket(ratio[0])[0],decimal_bracket(ratio[1])[1]],
    )


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    print(json.dumps(run(), indent=2))
