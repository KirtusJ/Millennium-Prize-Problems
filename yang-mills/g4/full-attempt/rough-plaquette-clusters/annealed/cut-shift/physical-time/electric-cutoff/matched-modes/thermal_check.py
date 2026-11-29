"""Finite Markov-kernel overlap, two-period trace loss, and free Maxwell thermality."""
import json
import numpy as np


def rare_state():
    rows = []
    for u in (.1, .002, 1e-5, 1e-7):
        nu = np.array([u, 1-u])
        phi = np.array([1-u, -u])/np.sqrt(u*(1-u))
        r = 1-u  # transfer eigenvalue at lag s
        kernel = 1+r*r*np.outer(phi, phi)
        h = np.diag(kernel)
        bounded = kernel/np.sqrt(np.outer(h, h))
        weight = (nu*phi) @ bounded @ (nu*phi)
        z = np.dot(nu, h)
        sigma = nu*h/z
        entropy = np.dot(sigma, np.log(sigma/nu))
        assert np.max(abs(bounded)) <= 1+1e-14
        assert 0 <= weight <= 4*u*(1-u) and np.isclose(z, 1+r*r)
        rows.append(dict(rare_mass=u, weight=weight, inverse_purity=(1+r)**2/z,
                         thermal_rare_mass=sigma[0], forward_entropy=entropy))
    return rows


def trace_loss():
    rng = np.random.default_rng(36)
    eigen = np.array([1., .999, .96, .7, .5, .1, .02])
    frame, _ = np.linalg.qr(rng.normal(size=(6, 6)))
    frame = np.pad(frame, ((1, 0), (0, 0)))
    score = frame[:, :2]
    p = score @ score.T
    rem = np.column_stack((np.eye(7)[:, 0], frame[:, 2:]))
    cost = np.linalg.eigvalsh(score[1:].T @ (score[1:]/(1-eigen[1:, None])))[-1]
    err = 0.
    for k in (2, 8, 32, 128):
        m = k//2
        t = eigen**k
        v = rem.T @ (t[:, None]*rem)
        z, z2 = sum(t), np.dot(t, t)
        l1, l2 = z-np.trace(v), z2-np.sum(v*v)
        assert 0 <= l1 <= cost*(sum(eigen**(k-m))-z)/m+1e-12
        assert 0 <= l2 <= 2*cost*(sum(eigen**(2*k-m))-z2)/m+1e-12
        expected = 2*np.dot(np.diag(p), t*t)-np.sum((score.T @ (t[:, None]*score))**2)
        err = max(err, abs(expected-l2))
    assert err < 1e-12
    return float(err)


def photon():
    t_over_l = .25
    rows = []
    for n in (8, 16, 32, 64):
        v = 4*np.sin(np.pi*np.fft.fftfreq(n))**2
        lam = (v[:, None, None]+v[None, :, None]+v[None, None, :]).ravel()[1:]
        w = 2*np.arcsinh(np.sqrt(lam)/2)
        r = np.exp(-2*t_over_l*n*w)
        # Two real transverse modes per momentum, averaged over reality pairs.
        log_trace = -2*np.log1p(-r).sum()
        b_minus_one = 2*r/(1-r)
        entropy = (b_minus_one-np.log1p(b_minus_one)).sum()
        assert 0 < entropy < 2 and 0 < log_trace < 3
        rows.append(dict(n=n, log_trace=log_trace, forward_entropy=entropy))
    # One real coordinate, independent Gaussian quadrature for the diagonal law.
    nodes, weights = np.polynomial.hermite.hermgauss(80)
    x = np.sqrt(2)*nodes
    weights /= np.sqrt(np.pi)
    r = .45
    h = np.exp(r*x*x/(1+r))/np.sqrt(1-r*r)
    z = np.dot(weights, h)
    assert abs(z-1/(1-r)) < 1e-12
    assert abs(np.dot(weights, h*x*x)/z-(1+r)/(1-r)) < 1e-11
    return rows


if __name__ == "__main__":
    print(json.dumps(dict(rare=rare_state(), trace_loss_error=trace_loss(), maxwell=photon()),
                     indent=2))
