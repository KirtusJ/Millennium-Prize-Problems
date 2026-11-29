"""Exact rational outward bounds for the numerical example in Proposition F.9."""
from fractions import Fraction as Q
import json


def exp_bounds(a, degree=48):
    """Bound exp(a) by its positive Taylor sum and a geometric tail."""
    assert 0 <= a < degree + 2
    term = total = Q(1)
    for k in range(1, degree + 1):
        term *= a / k
        total += term
    first_omitted = term * a / (degree+1)
    return total, total + first_omitted / (1-a/(degree+2))


def atan_inverse_bounds(n, terms=16):
    """Alternating expansion for arctan(1/n)."""
    assert n > 1 and terms % 2 == 0
    total = sum(Q((-1)**k, (2*k+1)*n**(2*k+1)) for k in range(terms))
    return total, total + Q(1, (2*terms+1)*n**(2*terms+1))


def certify():
    # Machin's identity pi = 16 atan(1/5) - 4 atan(1/239).
    pi_low = 16*atan_inverse_bounds(5)[0] - 4*atan_inverse_bounds(239)[1]
    assert pi_low > Q(314,100)
    root2_low, root3_low = Q(14142,10000), Q(17320,10000)
    assert root2_low**2 < 2 and root3_low**2 < 3
    # gamma=2*pi, tau=2: c*tau = 4 sqrt(2) log(sqrt(2)+sqrt(3)).
    log_low = Q(1146,1000)
    assert exp_bounds(log_low)[1] < root2_low + root3_low
    assert exp_bounds(4*root2_low*log_low)[0] > 640
    assert exp_bounds(2*Q(314,100))[0] > 530

    x, t = Q(1,640), Q(1,530)   # Upper bounds for exp(-c*tau), exp(-2*pi)
    photon = 16*x/(1-x)**3     # At most 8k sites on shell k.
    flux = (1+2*t/(1-t**3))**6  # sigma(4*pi)^3 in the denominator is at least 1.
    monopole = 8*96**3*t**4/(1-t**12)
    assert monopole < Q(1,10000)
    assert 3 < 96*pi_low/12     # monotonicity starts by N=96, c_m=pi/12.
    bound = exp_bounds(photon+monopole)[1]*flux
    assert bound < Q(21,20)
    # The gap lower bound is acosh(1/R)/(2L); cosh(3.68)<20.
    y = Q(368,100)
    low, high = exp_bounds(y)
    assert (high+1/low)/2 < 20
    return dict(exp_minus_c_tau_upper="1/640", exp_minus_2pi_upper="1/530",
                uniform_one_plus_R_upper="21/20", uniform_gap_times_L_lower="46/25",
                rational_upper_rounded_up_1e6=(bound.numerator*10**6+bound.denominator-1)//bound.denominator)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    print(json.dumps(certify(), indent=2))
