"""Reproduce the second research audit's F.9 enclosure using exact rationals."""
from fractions import Fraction as Q
from villain3_bounds import atan_inverse_bounds, certify, exp_bounds


def neutral_charge_certificate():
    # The earlier certificate establishes exp(-2c) < 1/640.
    assert certify()["exp_minus_c_tau_upper"] == "1/640"
    lo5, hi5 = atan_inverse_bounds(5)
    lo239, hi239 = atan_inverse_bounds(239)
    pi_low, pi_high = 16 * lo5 - 4 * hi239, 16 * hi5 - 4 * lo239
    assert pi_high / 96 < Q(1, 30)
    assert 4 * pi_low * (1 - Q(1, 5400)) ** 2 > 12
    assert exp_bounds(Q(12))[0] > 160000
    assert exp_bounds(2 * pi_low)[0] > 535

    x, v = Q(1, 640), Q(1, 535)
    photon_log = Q(16, 159999) + 16 * x**2 * (2 - x) / (1 - x)**3
    # N^3 exp(-pi N/12) decreases from N=96 onward.
    assert 96 * pi_low / 12 > 3
    occupied = 4 * 96**3 * v**4 / (1 - v**12)
    assert 0 < occupied < 1
    charge_log = occupied**2 / (1 - occupied)
    assert photon_log + charge_log < 1
    flux = (1 + 2 * v / (1 - v**3)) ** 6
    excess = flux / (1 - photon_log - charge_log) - 1
    assert 0 < excess < Q(228231, 10**7)

    exp_low, exp_high = exp_bounds(Q(4472, 1000))
    assert excess * (exp_high + 1 / exp_low) / 2 < 1
    return "For N >= 96, gamma = 2*pi and t = 2L: R < 0.0228231, gap*L > 2.236."


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    print(neutral_charge_certificate())
