"""Finite group-path, magnetic-charge, and Coulomb-tail controls for the core notes."""
from itertools import product
from math import atan, cos, exp, pi, sin, sqrt, tan
import os

for setting in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[setting] = "1"

import numpy as np


def su2(a, b):
    return np.array([[a, -b.conjugate()], [b, a.conjugate()]])


def wilson_trace(matrices):
    p = np.eye(2, dtype=complex)
    for u in matrices:
        p = p @ u
    return p.trace().real / 2


def test_charged_paths():
    theta = np.array([0.57, -0.17, 0.18, -0.24])
    signs = [1, 1, -1, -1]
    z = np.array([0.4+0.6j, -0.2+0.5j, 0.13-0.8j, 0.72-0.18j])
    oriented = []
    flux = 0.0
    for angle, v, sign in zip(theta, z, signs):
        transported_angle = flux if sign == 1 else flux - angle
        oriented.append(sign * np.exp(-2j * transported_angle) * v)
        flux += sign * angle
    upper = np.triu(np.ones((4, 4), dtype=complex), 1)
    matrix = np.eye(4) * cos(flux) + np.exp(1j*flux)*upper + np.exp(-1j*flux)*upper.T
    expected = np.vdot(oriented, matrix @ oriented).real

    def action(t):
        matrices = []
        for angle, v, sign in zip(theta, z, signs):
            diagonal = su2(np.exp(1j*angle), 0j)
            u = su2(cos(t*abs(v)), v/abs(v)*sin(t*abs(v))) @ diagonal
            matrices.append(u if sign == 1 else u.conj().T)
        return 1-wilson_trace(matrices)

    h = 0.0002
    assert abs((action(h)+action(-h)-2*action(0))/h**2 - expected) < 5e-7
    for flux in (0.01, 0.24, pi/3, pi/3+0.02, 2.7):
        m = np.eye(4) * cos(flux) + np.exp(1j*flux)*upper + np.exp(-1j*flux)*upper.T
        eigen = sorted(sin(flux)/tan((flux+i*pi)/4) for i in range(4))
        assert np.allclose(np.linalg.eigvalsh(m), eigen, rtol=1e-11, atol=1e-12)
    y = [0.04, 0.22, 0.13, 0.01]
    traces = []
    for phases in product((1, -1), repeat=4):
        matrices = [su2(sqrt(1-t)*np.exp(1j*a), s*sqrt(t))
                    for t, a, s in zip(y, theta, phases)]
        traces.append(wilson_trace([u if sign == 1 else u.conj().T
                                    for u, sign in zip(matrices, signs)]))
    assert abs(np.mean(traces)-np.prod(np.sqrt(1-np.array(y)))*cos(np.dot(theta, signs))) < 1e-14
    print("SU(2) matrix path, all four charged eigenvalues, and phase-averaged matched plaquette passed.")


def face_flux(x, axis):
    """Flux, oriented in the positive axis direction, across a dual bond."""
    n = x[axis] + 0.5
    u, v = x[(axis+1) % 3], x[(axis+2) % 3]
    normal = np.abs(n)

    def corner(y, z):
        return np.arctan(y*z/(normal*np.sqrt(n*n+y*y+z*z)))

    return (np.sign(n) / 2 *
            (corner(u+0.5, v+0.5)-corner(u-0.5, v+0.5)
             -corner(u+0.5, v-0.5)+corner(u-0.5, v-0.5)))


def test_core():
    for point in product(range(-2, 3), repeat=3):
        charge = 0.0
        for axis in range(3):
            prev = list(point)
            prev[axis] -= 1
            charge += face_flux(point, axis)-face_flux(prev, axis)
        assert abs(charge - (2*pi if point == (0, 0, 0) else 0)) < 1e-13
    maximum = atan(3/sqrt(11)) - pi/6
    assert abs(face_flux((0, 1, 0), 0)-maximum) < 1e-14 and maximum < 2/9
    m = lambda f: sin(f)/tan((pi-f)/4)
    assert m(pi/3+1/50) < 8/5 and m(0.25) < 1/3
    assert 4-2*m(pi/3+1/50)-2*m(0.25) > 2/15
    print("Signed solid angles give exactly one charge within tolerance; local flux and mass budgets passed.")


def test_compact_columns():
    rng = np.random.default_rng(20261129)
    for n in (1, 2, 3, 5, 8):
        for width in (0.003, 0.2, 1.0):
            samples = rng.normal(size=(n, 4))*width
            samples[:, 0] += 1
            samples /= np.linalg.norm(samples, axis=1)[:, None]
            aa = samples[:, 0]+1j*samples[:, 1]
            bb = samples[:, 2]+1j*samples[:, 3]
            aa *= np.exp(0.7j)
            phase = np.angle(sum(aa))
            real_a = aa*np.exp(-1j*phase)
            assert abs(sum(real_a).imag) < 1e-13
            twist_b = np.r_[bb, -bb[0]]
            energy = (sum(abs(np.diff(np.r_[aa, aa[0]]))**2)
                      +sum(abs(np.diff(twist_b))**2))/2
            distance = sum(abs(real_a-1)**2+abs(bb)**2)
            assert distance <= n*n*energy + 1e-12
            if n == 1:
                assert abs(energy-2*abs(bb[0])**2) < 1e-12
            left, right = 0.11, -0.21
            omega_x = su2(left+1j*sqrt(1-left*left), 0j)
            omega_y = su2(right+1j*sqrt(1-right*right), 0j)
            pinned = su2(1j, 0j)
            base, seam = su2(aa[0], bb[0]), su2(aa[-1], bb[-1])
            old = pinned @ base @ pinned.conj().T
            new = omega_x @ base @ omega_y.conj().T
            old_cost = np.linalg.norm(seam-old)**2/4
            new_cost = np.linalg.norm(seam-new)**2/4
            shift = (pi/2)*(abs(left)+abs(right))
            assert abs(new_cost-old_cost) <= sqrt(2*energy)*shift + shift**2/2 + 1e-12
    print("Twisted-column energy, cancellation of the mean phase, and fluctuating seam checked at five circumferences.")


def test_winding_coefficients():
    points, weights = np.polynomial.legendre.leggauss(128)
    angles = (points+1)*pi/2
    for s in (0.5, 2.0, 12.0, 40.0):
        w = weights*np.sin(angles)**2*np.exp(s*(np.cos(angles)-1))
        coeff = [sum(w*np.sin(d*angles)/np.sin(angles))/(d*sum(w)) for d in range(1, 13)]
        r = coeff[1]
        assert 0 < r < 1 and abs(r - np.dot(w, np.cos(angles))/sum(w)) < 1e-13
        assert all(abs(cf) <= r**j+1e-12 for j, cf in enumerate(coeff))
        k = 40
        q = r**k
        # The identity maximizes the absolute Fourier majorant.
        discrepancy = sum((j+1)**2*abs(cf)**k for j, cf in enumerate(coeff[1:], start=1))
        assert discrepancy <= (1+q)/(1-q)**3-1 + 1e-13
    print("Wilson character normalization, geometric envelope, and forty-factor winding bound checked.")


def test_heat_component():
    # A reducible circle representation gives a conditional density with
    # competing first and second harmonics. Check the extracted heat component.
    angles = 2*pi*np.arange(512)/512
    differences = (angles[:, None]-angles[None, :]+pi) % (2*pi)-pi
    for beta in (1.0, 8.0, 24.0):
        log_weight = beta*(np.cos(2*angles)+np.sin(angles)/3)
        slope = beta*(-2*np.sin(2*angles)+np.cos(angles)/3)
        weight = np.exp(log_weight-log_weight.max())
        prob = weight/weight.sum()
        good = abs(slope) <= 5*sqrt(1+beta)
        assert prob[good].sum() >= 0.75
        small_time = 0.01/(1+beta)
        kernel = sum(np.exp(-(differences+2*pi*j)**2/(4*small_time)) for j in (-1, 0, 1))
        kernel /= kernel.sum(axis=0)
        extracted = kernel[:, good] @ (prob[good]/prob[good].sum())
        assert max(extracted/prob) < 5
    print("Competing-harmonic circle control retains a normalized heat component at three couplings.")


def potential(x):
    radius_sq = sum(v*v for v in x)
    return 0.5/np.sqrt(np.where(radius_sq == 0, 1, radius_sq))


def cosine_interaction(distance, padding):
    # Insert the discrete gradient analytically. Only the short-tail correction
    # is truncated; the sum of that gradient times the second flux is pi/D.
    y, z = np.ogrid[-padding:padding+1, -padding:padding+1]
    correction = 0.0
    for x in range(-padding, distance+padding+1):
        point = (x, y, z)
        other = (x-distance, y, z)
        for axis in range(3):
            first, second = face_flux(point, axis), face_flux(other, axis)
            end = list(point)
            end[axis] = end[axis] + 1
            gradient = potential(point)-potential(end)
            # Exact subtraction of cosine self energies, stable for tiny fluxes.
            cross = (-np.sin(first)*np.sin(second)
                     -4*np.sin(first/2)**2*np.sin(second/2)**2)
            correction += np.sum(cross + gradient*second)
    return -pi/distance + correction


if __name__ == "__main__":
    test_charged_paths()
    test_core()
    test_compact_columns()
    test_winding_coefficients()
    test_heat_component()
    for distance in (8, 16, 32):
        short = cosine_interaction(distance, 16)
        longer = cosine_interaction(distance, 28)
        assert abs(longer-short)*distance < 0.001
        assert abs(distance*longer+pi) < 0.02
        print(f"D={distance:2d}: D times the classical cosine interaction = {distance*longer:.7f}.")
