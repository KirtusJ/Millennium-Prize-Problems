"""Polarization on random prescribed boundaries, a compact pilot and failure of annealed cancellation."""
import json
import math
import numpy as np
from gaussian_controls import Cube, weights
from boundary_controls import profile


def minimum(cube, fixed):
    x = fixed.copy()
    x[cube.free] = 0.
    x[cube.forest] = 0.
    c = cube.curl(x)
    A = cube.cholesky
    x[cube.free] = np.linalg.solve(A.T, np.linalg.solve(A, -(cube.D.T @ c)))
    return x


def polarization():
    rng = np.random.default_rng(612411)
    errors = []
    for ell, length in ((2, 2), (2, 4), (3, 3)):
        cube = Cube(ell, length)
        for _ in range(8):
            Y = rng.normal(scale=.19, size=(len(cube.edges), 3))
            Y[cube.forest] = 0.
            tau, sigma = rng.normal(size=(2, 3))
            with_bottom, k = profile(cube, tau, np.zeros(3))
            with_top, _ = profile(cube, np.zeros(3), sigma)
            values = []
            for S in (0., with_bottom, with_top, with_bottom+with_top):
                x = minimum(cube, Y+S)
                values.append(-.5*np.sum(cube.curl(x)**2))
            mixed = values[3]+values[0]-values[1]-values[2]
            errors.append(float(abs(mixed-k*(tau@sigma))))
    assert max(errors) < 5e-13
    return dict(prescribed_backgrounds=len(errors), max_polarization_error=max(errors))


def compact():
    cube = Cube(2)
    rng = np.random.default_rng(187531)
    count = 384
    q = len(cube.free)
    noise = rng.normal(size=(q, 3*count))
    normals = np.linalg.solve(cube.cholesky.T, noise).reshape(q, count, 3).transpose(1, 0, 2)
    Y = minimum(cube, rng.normal(scale=.14, size=(len(cube.edges), 3)))
    tau = np.array([1., 0., 0.])
    S, k = profile(cube, tau, np.zeros(3))
    rows = []
    for z in (-1., 0., 1.):
        sigma = np.array([z, math.sqrt(1-z*z), 0.])
        B, _ = profile(cube, np.zeros(3), sigma)
        for beta in (64, 512):
            log_corrections = [float(np.log(np.mean(weights(cube, normals, beta, (Y+X)/math.sqrt(beta)))))
                               for X in (0., S, B, S+B)]
            mixed = k*z+log_corrections[3]+log_corrections[0]-log_corrections[1]-log_corrections[2]
            rows.append(dict(beta=beta, colour_cosine=z, mixed_log_ratio=mixed, Maxwell=k*z))
    return dict(description="One prescribed synthetic background, all links in the exact finite Wilson likelihood, paired Gaussian proposals. No statistical coverage; this is not periodic exterior sampling.",
                seed=187531, samples=count, side=2, readings=rows)


def cancellation():
    k, a = .48, 1.1
    def weight(s, r):
        return math.exp(-a*(s*s+r*r)/2+k*s*r+k*(s-r)**2/2)
    errors = []
    for s in (-1.2, -.25, .9):
        for r in (-.4, .5, 1.25):
            errors.append(abs(weight(s,r)*weight(0,0)/(weight(s,0)*weight(0,r))-1))
    assert max(errors)<1e-14 and math.exp(k)>1.6
    return dict(after_averaging_max_error=max(errors), fixed_background_unit_ratio=math.exp(k))


if __name__ == "__main__":
    print(json.dumps(dict(geometry=polarization(), Wilson=compact(), gaussian_counterexample=cancellation()), indent=2))
