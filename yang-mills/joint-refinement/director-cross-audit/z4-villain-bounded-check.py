"""Bounded, independently written controls for Z4's finite-torus Villain claim.

Source pin: 31373a255e0e436d54ece84bdf55b96c0e13102f.
This is not a replay of villain3_v3.py. It uses only (i) the single advertised
gamma=2*pi,tau=2,N=96 example, and (ii) one 1x1x2 torus at beta=2/5.
No large-lattice charge enumeration is performed.
Run: python z4-villain-bounded-check.py
"""
import platform
import mpmath as mp

mp.mp.dps = 80
mp.iv.dps = 75


def sigma(c, cut=25):
    return 1 + 2 * mp.fsum(mp.exp(-c * k * k) for k in range(1, cut + 1))


def sigma_tail(c, cut=25):
    first = cut + 1
    return 2 * mp.exp(-c * first * first) / (1 - mp.exp(-c * (2 * first + 1)))


def shifted_theta(c, s, cut=25):
    # Exact periodicity is used before numerical truncation.
    s = s - mp.floor(s + mp.mpf('0.5'))
    return mp.fsum(mp.exp(-c * (k + s)**2) for k in range(-cut, cut + 1))


def iv_sigma(c, cut=25):
    iv = mp.iv
    finite = iv.mpf(1)
    for k in range(1, cut + 1):
        finite += 2 * iv.exp(-c * k * k)
    first = cut + 1
    tail = 2 * iv.exp(-c * first * first) / (1 - iv.exp(-c * (2 * first + 1)))
    # The tail is positive and bounded by this geometric majorant.
    return finite + iv.mpf([0, tail.b])


print('Source pin: 31373a255e0e436d54ece84bdf55b96c0e13102f')
print('Method: fresh same-family internal derivation and bounded computation')
print('Python:', platform.python_version(), 'mpmath:', mp.__version__)
print('Point precision:', mp.mp.dps, 'interval precision:', mp.iv.dps)
print('\nCONTROL A: gamma=2*pi, tau=2, N=96')
pi = mp.pi
gamma = 2 * pi
tau = mp.mpf(2)
N = mp.mpf(96)
c = 4 * mp.asinh(mp.sqrt(2)) / mp.sqrt(2)
q = mp.exp(-c * tau / mp.sqrt(2))
photon = 2 * (((1 + q) / (1 - q))**2 - 1) / (1 - mp.exp(-c * tau))
flux = sigma(tau * gamma / 2)**4 * sigma(2 * pi**2 * tau / gamma)**2 / (
    sigma(tau * gamma)**2 * sigma(4 * pi**2 * tau / gamma)
)
u = pi**2 * N / (6 * gamma)
monopole = 4 * tau * N**3 * mp.exp(-u) / (1 - mp.exp(-3 * u))
bound = mp.exp(photon) * flux * mp.exp(monopole)
R = bound - 1
gap = mp.log((1 + mp.sqrt(1 - R**2)) / R) / tau
for name, value in [
    ('c', c), ('q', q), ('photon_log_bound', photon), ('flux_F', flux),
    ('u', u), ('monopole_bound', monopole), ('bound_1_plus_R', bound),
    ('gap_bound_times_L', gap),
    ('bound_minus_published_1.1117', bound - mp.mpf('1.1117')),
    ('gap_minus_published_1.441', gap - mp.mpf('1.441')),
    ('largest_sigma_tail_bound', sigma_tail(2 * pi)),
]:
    print(name, mp.nstr(value, 65))

iv = mp.iv
iv_c = 4 * iv.ln(iv.sqrt(2) + iv.sqrt(3)) / iv.sqrt(2)
iv_q = iv.exp(-2 * iv_c / iv.sqrt(2))
iv_ph = 2 * (((1 + iv_q) / (1 - iv_q))**2 - 1) / (1 - iv.exp(-2 * iv_c))
iv_F = iv_sigma(2 * iv.pi)**6 / iv_sigma(4 * iv.pi)**3
iv_u = 8 * iv.pi
iv_M = 8 * 96**3 * iv.exp(-iv_u) / (1 - iv.exp(-3 * iv_u))
iv_bound = iv.exp(iv_ph) * iv_F * iv.exp(iv_M)
iv_R = iv_bound - 1
iv_gap = iv.ln((1 + iv.sqrt(1 - iv_R**2)) / iv_R) / 2
print('interval_bound_1_plus_R', iv_bound)
print('interval_gap_bound_times_L', iv_gap)
print('Outward choices 1.11171 and 1.4409 enclose:',
      bool(iv_bound.b < iv.mpf('1.11171')),
      bool(iv_gap.a > iv.mpf('1.4409')))
print('These are enclosures of the displayed majorant, not the true partition ratio or true gap.')

print('\nCONTROL B: 1x1x2 torus, beta=2/5')
beta = mp.mpf(2) / 5
# Direct cycle equations give four free integers: two plaquettes independently
# and two equal-value plaquette pairs. This does not invoke Z4's cycle generator.
Z_cycle = (2 * pi)**6 * (2 * pi * beta)**(-3) * sigma(1 / (2 * beta))**2 * sigma(1 / beta)**2
# Delta has nonzero eigenvalue 4; m=(k,-k) has Coulomb energy k^2/2.
G = (2 * pi)**5 / (2 * beta)
monopole_sum = mp.fsum(
    mp.exp(-pi**2 * beta * k * k) * shifted_theta(4 * pi**2 * beta, mp.mpf(k) / 2)
    for k in range(-20, 21)
)
Z_charge = G * sigma(pi**2 * beta)**2 * monopole_sum
Theta = sigma(pi**2 * beta)**2 * sigma(4 * pi**2 * beta)
E = sigma(pi**2 * beta / 6)**2 - 1
for name, value in [
    ('Z_from_direct_cycle_equations', Z_cycle), ('Z_from_shifted_charge_sum', Z_charge),
    ('relative_difference', Z_charge / Z_cycle - 1),
    ('Z_over_G_Theta', Z_cycle / (G * Theta)),
    ('one_plus_E', 1 + E),
    ('max_unshifted_sigma_tail_in_identity', sigma_tail(mp.mpf('1.25'))),
    ('sigma_tail_in_E_bound', sigma_tail(pi**2 * beta / 6)),
    ('outer_charge_tail_bound', sigma_tail(pi**2 * beta, 20) * sigma(4 * pi**2 * beta)),
]:
    print(name, mp.nstr(value, 65))
print('GTheta <= Z <= GTheta(1+E):', bool(1 <= Z_cycle / (G * Theta) <= 1 + E))
print('Gaussian tail majorant: sum_{k>K} exp(-c*k^2) <= exp(-c*(K+1)^2)/(1-exp(-c*(2*K+3))).')
print('The result is a fresh analytic/numeric control on shared definitions, not external replication.')
