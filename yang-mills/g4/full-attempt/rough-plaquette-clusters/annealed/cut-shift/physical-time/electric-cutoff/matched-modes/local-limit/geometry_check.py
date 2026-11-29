"""SU(2) checks of the reflected frame, the Wilson derivative and local linearization."""
import json
from pathlib import Path
import sys
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from subdivision import haar, inv, mul


def expq(v):
    norm = np.linalg.norm(v, axis=-1, keepdims=True)
    return np.concatenate((np.cos(norm), np.sinc(norm/np.pi)*v), axis=-1)


def conjugate(g, q):
    return mul(mul(g, q), inv(g))


def graph():
    rng = np.random.default_rng(1977)
    n = 8
    links = haar(rng, (4, n, n, n, n))
    root = (0, 0, 0, 0)
    def word(start, moves):
        q = np.array([1., 0., 0., 0.])
        x = list(start)
        for i, sign in moves:
            if sign < 0:
                x[i] = (x[i]-1) % n
            link = links[(i, *x)]
            q = mul(q, link if sign == 1 else inv(link))
            if sign > 0:
                x[i] = (x[i]+1) % n
        return q, tuple(x)

    error = 0.
    for i in range(4):
        for j in range(4):
            if i == j:
                continue
            for depth in (1, 2):
                # Reflect a positive face across the normal plane through the root.
                half = [(i, -1)]*depth
                mirror, end = word(root, half+[(i, -1), (j, 1), (i, 1), (j, -1)]
                                    +[(i, 1)]*depth)
                assert end == root
                frame, base = word(root, half+[(i, -1)])
                positive, end = word(base, [(i, 1), (j, 1), (i, -1), (j, -1)])
                assert end == base
                error = max(error, np.linalg.norm(mirror-conjugate(frame, inv(positive))))
    assert error < 1e-13
    return float(error)


def ward():
    # Conditional integration on one link, holding the six oriented staples fixed.
    # At a side >=4 each staple has its own edge, so these words are admissible.
    rng = np.random.default_rng(2611)
    left = haar(rng, (6,))
    right = haar(rng, (6,))
    axis = np.array([0., .6, 0., .8])
    theta = np.pi*(np.arange(80)+.5)/80
    z, wz = np.polynomial.legendre.leggauss(24)
    angle = 2*np.pi*np.arange(48)/48
    t, c, f = np.meshgrid(theta, z, angle, indexing='ij')
    unit = np.stack((np.sqrt(1-c*c)*np.cos(f), np.sqrt(1-c*c)*np.sin(f), c), axis=-1)
    q = np.concatenate((np.cos(t)[..., None], np.sin(t)[..., None]*unit), axis=-1)
    dq = mul(axis, q)
    re = []
    dre = []
    for i, (a, b) in enumerate(zip(left, right)):
        direct = (i % 2 == 0)
        h = mul(mul(a, q if direct else inv(q)), b)
        dh = mul(mul(a, dq if direct else inv(dq)), b)
        re.append(h[..., 0])
        dre.append(dh[..., 0])
    phi = re[0]**2*re[1]
    dphi = 2*re[0]*dre[0]*re[1]+re[0]**2*dre[1]
    total = np.sum(re, axis=0)
    dtotal = np.sum(dre, axis=0)
    rows = []
    for beta in (1., 4., 8.):
        weight = np.sin(t)**2*wz[None, :, None]*np.exp(beta*(total-total.max()))
        weight /= weight.sum()
        lhs = np.sum(weight*dphi)
        rhs = -beta*np.sum(weight*phi*dtotal)
        assert abs(lhs-rhs) < 1e-12 and abs(lhs) > 1e-4
        rows.append(dict(beta=beta, derivative=float(lhs), discrepancy=float(abs(lhs-rhs))))
    return rows


def closure():
    rng = np.random.default_rng(52)
    coeff = rng.normal(size=(3, 2, 2, 2, 3))
    rows = []
    def plaquette(links, o, i, j):
        x = list(o); y = list(o)
        x[i] += 1; y[j] += 1
        return mul(mul(links[(i,*o)], links[(j,*x)]),
                   inv(mul(links[(j,*o)], links[(i,*y)])))
    for beta in (1e3, 1e5, 1e7):
        links = expq(coeff/np.sqrt(beta))
        residual = np.zeros(3)
        for i, j, k in ((0,1,2), (1,2,0), (2,0,1)):
            at = tuple(int(p == i) for p in range(3))
            far = conjugate(links[(i,0,0,0)], plaquette(links, at, j, k))
            near = plaquette(links, (0,0,0), j, k)
            residual += (far-near)[1:]
        measured = np.linalg.norm(residual)*np.sqrt(beta)
        rows.append(dict(beta=beta, scaled_cube_defect=float(measured*np.sqrt(beta))))
    assert max(r['scaled_cube_defect'] for r in rows) < 100
    assert min(r['scaled_cube_defect'] for r in rows) > .01
    return rows


if __name__ == '__main__':
    print(json.dumps(dict(reflection_error=graph(), conditional_ward=ward(), cube=closure()),
                     indent=2))
