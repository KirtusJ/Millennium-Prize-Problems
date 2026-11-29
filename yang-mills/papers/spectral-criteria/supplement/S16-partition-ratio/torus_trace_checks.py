"""Check the raw Wilson trace in F.7 and the outward constants in F.7 and F.8."""
from fractions import Fraction as Q
from math import comb, factorial

from villain3_bounds import exp_bounds


def commutator_moment(m):
    """Haar moment of (1/2)Tr(U V U^-1 V^-1) for independent SU(2) links."""
    # Half the trace is 1 - 2 sin²(theta) sin²(phi) (1-x²), with
    # class-angle density (2/pi) sin²(theta) and uniform axis cosine x.
    moment = Q(0)
    for k in range(m + 1):
        sine_moment = Q(2 * comb(2*k + 2, k + 1), 4**(k + 1))
        axis_moment = Q(4**k * factorial(k)**2, factorial(2*k + 1))
        moment += comb(m, k) * (-2)**k * sine_moment**2 * axis_moment
    return moment


def raw_trace_check():
    # On the one-plaquette torus the character trace equals
    # (exp(beta)-I_0(beta))/beta, by the Bessel generating function.
    degree = 16
    for m in range(degree + 1):
        n = m + 1
        bessel_term = Q(comb(n, n//2), 2**n) if n % 2 == 0 else Q(0)
        assert commutator_moment(m) == (1 - bessel_term) / n

    # beta=1: bound both the raw trace and the normalized trace by
    # disjoint intervals. |half trace| <= 1 bounds the Taylor remainder.
    partial = sum(commutator_moment(m)/factorial(m) for m in range(degree + 1))
    error = Q(3, factorial(degree + 1))  # e < 3
    raw_low, raw_high = partial - error, partial + error
    ground_low = 1 + Q(1, 8)  # first two positive terms of 2 I_1(1)
    assert 1 < raw_low and raw_high / ground_low < raw_low


def wilson_gap_constants():
    energy = Q(0)
    # First three terms of the majorant on the spin sum at beta=16.
    for k, ceiling in enumerate([Q("0.25375"), Q("0.02921"), Q("0.00166")], 1):
        shift = k + Q(1, 2)
        energy += 16*shift/(16 + shift)
        assert 1/exp_bounds(energy)[0] < ceiling
    fourth_increment = Q(144, 41)
    ratio = 1/exp_bounds(fourth_increment)[0]
    tail = ratio / (exp_bounds(energy)[0] * (1 - ratio))
    assert tail < Q("0.000051")
    bound = Q("0.2847")
    assert Q("0.25375") + Q("0.02921") + Q("0.00166") + tail < bound
    excess = 2*bound + bound**2
    low, high = exp_bounds(4*Q("0.2487"))
    assert excess < Q("0.651") and (high + 1/low)/2 < 1/excess


def photon_trace_constants():
    # tau=3: q=(2+sqrt(3))^-4 and c*tau=4 sqrt(3) log(2+sqrt(3)).
    root_low, log_low = Q("1.73205"), Q("1.31695")
    assert root_low**2 < 3 and exp_bounds(log_low)[1] < 2 + root_low
    assert exp_bounds(4*root_low*log_low)[0] > 9000
    q = (2 + root_low)**-4
    log_upper = 2*(((1 + q)/(1 - q))**3 - 1)/(1 - Q(1, 9000))
    excited_upper = exp_bounds(log_upper)[1] - 1
    assert log_upper < Q("0.06284") and excited_upper < Q("0.0649")
    assert 2*excited_upper + excited_upper**2 < Q("0.134")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    raw_trace_check()
    wilson_gap_constants()
    photon_trace_constants()
    print("F.7 Haar moments through degree 16 and trace normalization verified.")
    print("F.7 gap and F.8 photon bounds verified by rational enclosures.")
