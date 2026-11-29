"""Enumerate the oriented 4D Wilson faces, then test the nonabelian logarithmic observation.

The incidence counts use exact fractions. The quaternion calculation is a
finite-difference regression, not a proof of the neighborhood or probability bound.
"""
from fractions import Fraction as F
from itertools import product
import numpy as np

D = 4
MU = 0
ROOT = (0,) * D
ID = np.array([1., 0., 0., 0.])
X = np.array([1., 0., 0.])


def shift(x, i, amount=1):
    return tuple(n + (amount if k == i else 0) for k, n in enumerate(x))


def path(x, steps):
    out = []
    for signed in steps:
        i = abs(signed)-1
        if signed < 0:
            x = shift(x, i, -1)
        out.append(((x, i), 1 if signed > 0 else -1))
        if signed > 0:
            x = shift(x, i)
    return out


sites = list(product(range(2), repeat=D))
face = [(s, MU) for s in sites if s[MU] == 1]
reference = path(ROOT, [1, 1])
exception = ((1, 1, 0, 0), MU)
pivot = ((1, 0, 1, 0), MU)
speed = {edge: F(1) if edge == exception else F(-1, 7) for edge in face}
assert sum(speed.values()) == 0
paths = []
for s in sites:
    tree = [i+1 for i in reversed(range(D)) if s[i]]
    paths.append(path(ROOT, tree+[1, 1]+[-i for i in reversed(tree)]))

# Canonical bases of all plaquettes meeting a varied link.
bases = {(b, nu) for (x, _mu) in face for nu in range(1, D)
         for b in (x, shift(x, nu, -1))}
plaquettes = [path(b, [1, nu+1, -1, -(nu+1)]) for b, nu in sorted(bases)]


def exact_incidence():
    special, regular = F(), F()
    count = 0
    for square in plaquettes:
        value = sum(sign * speed.get(edge, 0) for edge, sign in square)
        if any(edge == exception for edge, _ in square):
            special += value**2
            count += 1
        else:
            regular += value**2
    assert count == 6 and (special, regular) == (F(339, 49), F(21, 49))
    hessian = -special/4 + regular
    ratio = hessian/sum(q*q for q in speed.values())
    assert (hessian, ratio) == (F(-255, 196), F(-255, 224))
    assert count*(1+F(1, 4)) == F(15, 2)
    print(f'{count} incident plaquettes, Hessian {hessian}, Rayleigh quotient {ratio}')


def mul(a, b):
    w, x, y, z = a
    v, s, t, u = b
    return np.array([w*v-x*s-y*t-z*u, w*s+x*v+y*u-z*t,
                     w*t-x*u+y*v+z*s, w*u+x*t-y*s+z*v])


def inverse(a):
    return a * np.array([1., -1., -1., -1.])


def exp(v):
    angle = np.linalg.norm(v)
    return np.r_[np.cos(angle), np.sinc(angle/np.pi)*v]


def log(a):
    length = np.linalg.norm(a[1:])
    if length < 1e-14:
        assert a[0] > 0
        return a[1:].copy()
    return (np.arctan2(length, a[0])/length)*a[1:]


def walk(field, steps):
    result = ID
    for e, sign in steps:
        u = field[e]
        result = mul(result, u if sign > 0 else inverse(u))
    return result


def observe(field):
    ref = walk(field, reference)
    avg = np.mean([log(mul(walk(field, p), inverse(ref))) for p in paths], axis=0)
    return mul(exp(avg), ref)


def action(field):
    return sum(1-walk(field, p)[0] for p in plaquettes)


def check_background(noise):
    edges = sorted({e for p in paths+plaquettes+[reference] for e, _ in p})
    rng = np.random.default_rng(419)
    u = {e: exp(noise*rng.normal(size=3)) for e in edges}
    u[exception] = mul(exp(np.arccos(-.25)*X), u[exception])
    target = observe(u)

    def level_curve(t):
        v = u.copy()
        for e in face:
            v[e] = mul(exp(t*float(speed[e])*X), u[e])
        w = t*float(speed[pivot])*X

        def error(coord):
            v[pivot] = mul(exp(coord), u[pivot])
            return log(mul(observe(v), inverse(target)))
        for _ in range(5):
            diff = error(w)
            if np.linalg.norm(diff) < 1e-13:
                break
            step = 1e-6
            jac = np.column_stack([(error(w+step*b)-error(w-step*b))/(2*step)
                                   for b in np.eye(3)])
            w -= np.linalg.solve(jac, diff)
        assert np.linalg.norm(error(w)) < 2e-12
        return v, w

    step = 3e-4
    hi, vhi = level_curve(step)
    lo, vlo = level_curve(-step)
    tangent = {e: float(q)*X for e, q in speed.items()}
    tangent[pivot] = (vhi-vlo)/(2*step)
    square_speed = sum(np.dot(v, v) for v in tangent.values())
    center = action(u)
    coord = (action(hi)+action(lo)-2*center)/step**2
    def geodesic(t):
        v = u.copy()
        for e, w in tangent.items():
            v[e] = mul(exp(t*w), u[e])
        return action(v)
    ambient = (geodesic(step)+geodesic(-step)-2*center)/step**2
    assert max(coord, ambient)/square_speed < -0.5
    if noise == 0:
        assert max(abs(coord+255/196), abs(ambient+255/196)) < 2e-6
    print(f'noise={noise:g}: chart {coord/square_speed:.6f}, ambient {ambient/square_speed:.6f}')


if __name__ == '__main__':
    exact_incidence()
    for amplitude in (0, .002, .01):
        check_background(amplitude)
