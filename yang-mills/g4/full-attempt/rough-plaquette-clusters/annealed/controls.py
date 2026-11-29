"""Periodic exact-curl projection, reflected transfer trace, colour law, and Gauss sectors."""
from fractions import Fraction
from itertools import combinations, product
import json
import math
import os
from pathlib import Path
import sys

os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["OMP_NUM_THREADS"] = "1"
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from boundary_controls import Cube, profile

PLANES = tuple(combinations(range(4), 2))
TRIPLES = tuple(combinations(range(4), 3))


def wave(ell, n):
    factors = np.zeros((3, n))
    factors[0, :ell] = 2 / ell
    factors[1:, :ell] = np.sin(np.pi * np.arange(ell) / ell)
    return factors


def spatial_formula(ell, m, n, period, separation=None):
    d = m + 1 if separation is None else separation
    amplitudes = abs(np.fft.fft(wave(ell, n))) ** 2
    lam = 4 * np.sin(np.pi * np.arange(n) / n) ** 2
    transverse = lam[:, None] + lam[None, :]
    harmonic = np.prod(amplitudes[:, 0]) / (n**3 * period)
    transverse_power = amplitudes[1, :, None] * amplitudes[2, None, :] * transverse
    total = 0.
    for p, amplitude in enumerate(amplitudes[0]):
        omega = 2 * np.arcsinh(np.sqrt(lam[p] + transverse) / 2)
        if p == 0:
            omega[0, 0] = 1.  # its transverse source is identically zero
        green = (np.exp(-omega*d) + np.exp(-omega*(period-d))) / (
            2 * np.sinh(omega) * -np.expm1(-omega*period))
        total += amplitude * np.sum(transverse_power * green)
    return float(harmonic + total / n**3), float(harmonic)


def direct_hodge(ell, m, n, period):
    shape = (period, n, n, n)
    volume = math.prod(shape)
    cube = Cube(ell, m)
    axis = np.array([1., 0., 0.])
    curls = []
    for u, v in ((axis, 0*axis), (0*axis, axis)):
        links, _ = profile(cube, u, v)
        curl = cube.curl(links)[:, 0]
        arrays = {ij: np.zeros(shape) for ij in PLANES}
        for value, (x, i, j) in zip(curl, cube.faces):
            arrays[i, j][x] = value
        curls.append(arrays)
    sheets = []
    for arrays in curls:
        terms = {}
        for i, j, k in TRIPLES:
            def diff(pair, mu):
                return np.roll(arrays[pair], -1, axis=mu) - arrays[pair]
            terms[i, j, k] = diff((j, k), i) - diff((i, k), j) + diff((i, j), k)
        sheets.append(terms)
    # Compare the measured three-form to the independently differentiated face wave.
    f1, f2, f3 = wave(ell, n)
    face = f1[:, None, None]*f2[None, :, None]*f3[None, None, :]
    for terms, time, sign in zip(sheets, (-1, m), (1, -1)):
        for ijk, array in terms.items():
            expected = np.zeros(shape)
            if ijk[:2] == (0, 1):
                expected[time] = -sign*(np.roll(face, -1, axis=ijk[2]-1)-face)
            np.testing.assert_allclose(array, expected, atol=2e-14, rtol=0)
    freq = [np.expm1(2j*np.pi*x/s) for x, s in zip(np.ogrid[tuple(slice(0, s) for s in shape)], shape)]
    lap = sum(abs(w)**2 for w in freq)
    lap[(0,)*4] = np.inf
    reduced = []
    for arrays in curls:
        # Direct projection Pi_ex = d (1/lambda) d*, with the zero mode removed.
        terms = {ij: np.fft.fftn(val) for ij, val in arrays.items()}
        adj = [np.zeros(shape, dtype=complex) for _ in shape]
        for (i, j), val in terms.items():
            adj[i] -= freq[j].conj()*val
            adj[j] += freq[i].conj()*val
        reduced.append(adj)
    raw = sum(np.vdot(curls[0][ij], curls[1][ij]).real for ij in PLANES)
    proj = sum(np.sum(a.conj()*b/lap).real for a, b in zip(*reduced)) / volume
    observed = float(proj - raw)
    harmonic = -sum(curls[0][ij].sum()*curls[1][ij].sum() for ij in PLANES) / volume
    value, formula_harm = spatial_formula(ell, m, n, period)
    wrong, _ = spatial_formula(ell, m, n, period, m)
    assert abs(value-observed) < 2e-13 and abs(harmonic-formula_harm) < 2e-14
    assert abs(wrong-observed) > 1e-6 and value > 0
    # Flipping one wave reverses both the exact and harmonic pairings.
    reverse = -proj + raw
    assert abs(reverse + value) < 2e-13
    return dict(ell=ell, m=m, n=n, period=period, exact_projection=observed,
                spatial_formula=value, harmonic=harmonic, wrong_separation=wrong)


def gram_control():
    # Non-symmetric insertion, symmetric positive transfer; exact arithmetic.
    t = np.array([[3, 1], [1, 2]], dtype=object)
    k = np.array([[2, 3], [1, 1]], dtype=object)
    power = np.linalg.matrix_power
    rows = []
    for p, m in ((6, 2), (8, 3), (10, 4)):
        z = int(np.trace(power(t, p)))
        c = Fraction(int(np.trace(k@power(t, p-1))), z)
        d = k - c*t
        raw = np.trace(k@power(t, m-2)@k.T@power(t, p-m))
        excess = Fraction(int(raw), z) / c**2 - 1
        gram = np.trace(d@power(t, m-2)@d.T@power(t, p-m)) / (z*c*c)
        wrong = np.trace(k@power(t, m-2)@k@power(t, p-m))
        assert gram == excess and gram > 0 and wrong != raw
        rows.append(dict(period=p, m=m, excess=str(excess), without_adjoint=str(wrong)))
    return rows


def gauss_control():
    def theta(u, f):
        k = 8
        tail = 2*math.exp(-u*(k+1-abs(f))**2) / -math.expm1(-u*(2*(k+1-abs(f))+1))
        return sum(math.exp(-u*(n+f)**2) for n in range(-k,k+1)), tail
    def z(u, t_mass, f):
        emp, e1 = theta(u, 0)
        pair, e2 = theta(u, f)
        w = math.exp(-2*t_mass-u*f*(1-f))
        return emp + w*pair, e1+w*e2
    tests = 0
    for length, r in ((3, 1), (3, 2), (4, 2)):
        for mult in (1, 2):
            u = mult*4
            constrained = 0.
            # Directly enumerate each charge occupation and all link fluxes
            # up to 4; a missing state costs at least the energy of a flux 4.
            for flux in product(range(-4, 5), repeat=length):
                for plus, minus in product((0, 1), repeat=2):
                    charges = tuple(plus*(i==0) - minus*(i==r) for i in range(length))
                    if all(flux[i]-flux[i-1] == charges[i] for i in range(length)):
                        constrained += math.exp(-mult*(plus+minus) - u/length*sum(x*x for x in flux))
            exact, tail = z(u, mult, r/length)
            assert abs(constrained-exact) < 3e-15 and tail < 1e-96
            assert abs(exact-z(u, mult, 1-r/length)[0]) < 5e-16
            tests += 1
    values = [z(4*t, t, .5) for t in (1,2)]
    ratio = values[0][0]**2 / values[1][0]
    frozen = (1+math.exp(-4))**2 / (1+math.exp(-8))
    assert abs(ratio-frozen) > .05
    return dict(gauss_enumerations=tests, periods=values, occupied_fraction=.5,
                t_hL=4, t_mass=1, physical_ratio=ratio, reference_flux_zero_ratio=frozen)


def directors_control():
    gamma = 1/(3+2*math.sqrt(6+2*math.sqrt(2)))
    lower = Fraction(202720491987892042500,1812834868814681199881)
    assert float(lower) < gamma < .1118252
    rows = []
    for a in (Fraction(1,4), Fraction(1,16), Fraction(1,64)):
        eps = 2*a
        for j in (1,2,4):
            def trace_rep(k):
                return ((1-a)**(2*k)+a**(4*k))/(1+a**(2*k))
            ratio = trace_rep(j)**2/trace_rep(2*j)
            assert (1-eps)**(4*j) <= ratio <= 1/(1-eps)**(4*j)
            assert a**(2*j)+(a-a**2)**(2*j) <= eps**(2*j)*(1+a**(2*j))
        rows.append(dict(a=str(a), relative_form_on_second_state=str(a*a)))
    rot = np.array([[Fraction(3,5),-Fraction(4,5)],[Fraction(4,5),Fraction(3,5)]],dtype=object)
    kernels = (np.diag([3,4]).astype(object), rot@np.diag([7,24])@rot.T)
    norms = [5,25]
    path = ((0,0,Fraction(2,5)),(0,1,Fraction(1,5)),(1,0,Fraction(1,10)),(1,1,Fraction(3,10)))
    weight = sum(p*norms[x]*norms[y] for x,y,p in path)
    relative = sum(p*np.trace(kernels[x]@kernels[y]) for x,y,p in path)/weight
    distance = Fraction(0)
    for x,y,p in path:
        diff = kernels[x]*Fraction(1,norms[x])-kernels[y]*Fraction(1,norms[y])
        distance += p*norms[x]*norms[y]*np.trace(diff.T@diff)/weight
    assert relative == 1-distance/2 and 0 < relative < 1
    return dict(B4_optimal_window=gamma, form_examples=rows, replica_checks=9,
                averaged_affinity=str(relative), weighted_squared_distance=str(distance))


def colour_control():
    # Uniform cube rotations have the exact spherical first and second moments.
    from itertools import permutations
    group = []
    for perm in permutations(range(3)):
        for signs in product((-1, 1), repeat=3):
            rot = np.eye(3, dtype=int)[:, perm]*signs
            if np.linalg.det(rot) > 0:
                group.append(rot)
    a = np.array([1, 0, 0])
    pairs = [(h.T@a, h.T@g@a) for h, g in product(group, repeat=2)]
    moment = sum(int((u@v)**2) for u, v in pairs)
    assert len(group) == 24 and Fraction(moment, len(pairs)) == Fraction(1,3)
    assert all((h.T@a)@(h.T@a) == 1 for h in group)
    return dict(rotations=24, independent_relative_second_moment="1/3", common_only="1")


if __name__ == "__main__":
    rows = [direct_hodge(*args) for args in ((2,2,6,8),(2,4,6,10),(3,3,8,10))]
    growth = []
    for j in (1, 2):
        for ell in (2,4,8,16):
            n = 8*ell
            c, h = spatial_formula(ell, j*ell, n, 2*n)
            growth.append(dict(ell=ell, j=j, n=n, period=2*n, coefficient=c,
                               harmonic=h, colour_excess=math.sinh(c)/c-1))
    print(json.dumps(dict(direct_hodge=rows, fixed_aspect_readings=growth,
                          transfer=gram_control(), global_electric=gauss_control(),
                          colour=colour_control(), directors=directors_control()), indent=2))
