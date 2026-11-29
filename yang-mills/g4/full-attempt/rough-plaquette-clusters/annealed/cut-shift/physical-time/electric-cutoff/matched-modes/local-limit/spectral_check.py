"""Independent finite Fourier and continuum quadratures for the SU(2) ultraviolet comparison."""
import json
from math import pi
import numpy as np


def finite_torus(n):
    v = 4*np.sin(np.pi*np.fft.fftfreq(n))**2
    sp = v[:, None, None]+v[None, :, None]+v[None, None, :]
    num = v[:, None, None]+v[None, :, None]
    full = sp[..., None]+v
    multiplier = np.divide(num[..., None], full, out=np.zeros_like(full), where=full>0)
    cov = np.fft.ifftn(multiplier).real
    assert abs(cov[0,0,0,0]-.5*(1-n**-4)) < 1e-14
    assert max(cov[i,0,0,0] for i in range(1,n//2)) < 0
    freq = 2*np.arcsinh(np.sqrt(sp)/2)
    weight = np.divide(num, np.sqrt(sp*(4+sp)), out=np.zeros_like(sp), where=sp>0)
    error = 0.
    for lag in (0, 1, 2, n//2):
        repeated = np.exp(-lag*freq)+np.exp(-(n-lag)*freq)
        spectral = np.divide(weight*repeated, -np.expm1(-n*freq),
                             out=np.zeros_like(sp), where=sp>0).mean()
        error = max(error, abs(spectral-cov[0,0,0,lag]))
    assert error < 1e-14
    return dict(n=n, contact=float(cov[0,0,0,0]), normal_reflection=float(cov[1,0,0,0]),
                time_sum_error=float(error))


def quadrature(count, upper):
    nodes, weights = np.polynomial.legendre.leggauss(count)
    return (nodes+1)*upper/2, weights*upper/2


def energy_density(e, count=16):
    # Change variables 2 sin(p_i/2) = 2 sinh(e/2) u_i, valid below the first zone edge.
    z, wz = np.polynomial.legendre.leggauss(count)
    a, wa = quadrature(count*2, 2*pi)
    ux2 = (1-z[:, None]**2)*np.cos(a)**2
    uy2 = (1-z[:, None]**2)*np.sin(a)**2
    uz2 = np.broadcast_to(z[:, None]**2, ux2.shape)
    r = 2*np.sinh(e[..., None, None]/2)
    jac = np.sqrt((1-r*r*ux2/4)*(1-r*r*uy2/4)*(1-r*r*uz2/4))
    return np.sum((wz[:, None]*wa)*(ux2+uy2)/jac, axis=(-2,-1))*(2*np.sinh(e/2))**3/(2*(2*pi)**3)


def spectral_edge():
    results = []
    x, w = quadrature(22, 1)
    for h in (.5, .2, .05, .01):
        first = x*h
        second = (h-first[:, None])*x
        mass = 4*np.sum((h*w)*energy_density(first)*(h-first)*(energy_density(second) @ w))
        ratio = mass/(h**8/(10080*pi**4))
        assert abs(ratio-1) < .12
        results.append(dict(h=h, mass=float(mass), relative_to_edge=float(ratio)))
    assert abs(results[-1]['relative_to_edge']-1) < 2e-5
    return results


def score_response(count=160, cutoff=32.):
    # phi is radial, exp[-1/(1-(r/3)^2)] in r<3 and zero elsewhere.
    r, wr = quadrature(count, 3)
    p, wp = quadrature(count, cutoff)
    profile = np.exp(-1/(1-(r/3)**2))
    transform = 4*pi*np.sinc(p[:, None]*r[None, :]/pi) @ (wr*r*r*profile)
    density = wp*transform**2*p**3/(6*pi*pi)
    v = density.sum()
    def centered(x):
        if x < .15:
            return x*x*(1/6+x*x*(1/120+x*x*(1/5040+x*x/362880)))
        return np.sinh(x)/x-1
    rows = []
    for lag in np.linspace(0, 3, 13):
        c = np.dot(density, np.exp(-lag*p))/v
        rows.append([float(lag), float(centered(c)/centered(1.))])
    assert all(a[1] > b[1] for a,b in zip(rows,rows[1:]))
    return float(v), rows


if __name__ == '__main__':
    v, rows = score_response()
    other_v, other_rows = score_response(256, 48.)
    trunc = np.max(abs(np.array(rows)-other_rows))
    assert abs(v/other_v-1) < 1e-5 and trunc < 1e-5
    print(json.dumps(dict(fourier=[finite_torus(n) for n in (8,16)],
                          spectral_edge=spectral_edge(), bump_variance=other_v,
                          response=other_rows, difference_at_one_and_two=other_rows[4][1]-other_rows[8][1],
                          quadrature_change=float(trunc)), indent=2))
