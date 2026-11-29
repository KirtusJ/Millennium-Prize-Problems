"""Exact finite gauge twirl, Wilson staple switches and spatial incidence checks."""

from fractions import Fraction as F
from itertools import product

I = (1, 0, 0, 0)
basis = [I, (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)]
zero = (0, 0, 0, 0)


def mul(a, b):
    w, x, y, z = a
    v, i, j, k = b
    return (
        w * v - x * i - y * j - z * k,
        w * i + x * v + y * k - z * j,
        w * j + y * v + z * i - x * k,
        w * k + z * v + x * j - y * i,
    )


def neg(a):
    return tuple(-v for v in a)


def dag(a):
    return (a[0], -a[1], -a[2], -a[3])


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def word(rows):
    p = I
    for u in rows:
        p = mul(p, u)
    return p


def gauge_hessian():
    links = [
        tuple(F(v, 3) for v in q)
        for q in [(1, 2, 2, 0), (2, -1, 2, 0), (0, 2, -2, 1), (2, 2, 0, -1)]
    ]
    tangents = [(0, 1, 2, -1), (0, 3, -1, 1), (0, -2, 1, 3), (0, 1, 0, 2)]
    factors = [links[0], links[1], dag(links[2]), dag(links[3])]
    trace = word(factors)[0]
    assert trace != 0
    counts = [[F(0) for _ in range(4)] for _ in range(4)]
    # Vertices are lower left, lower right, upper right, upper left.
    for gauges in product(basis, repeat=4):
        rotated = [mul(mul(dag(gauges[h]), a), gauges[h]) for h, a in zip([1, 2, 2, 3], tangents)]
        marks = [
            mul(factors[i], rotated[i]) if i < 2 else neg(mul(rotated[i], factors[i]))
            for i in range(4)
        ]
        for i in range(4):
            counts[i][i] -= dot(tangents[i], tangents[i]) * trace
            for j in range(i):
                pair = factors.copy()
                pair[i], pair[j] = marks[i], marks[j]
                counts[i][j] += 2 * word(pair)[0]
    for i in range(4):
        for j in range(i + 1):
            target = -dot(tangents[i], tangents[i]) * trace if i == j else F(0)
            if (i, j) == (2, 1):
                target = 2 * dot(tangents[i], tangents[j]) * trace
            assert counts[i][j] == 4**4 * target, (i, j)
    return trace


def face(x, i, j, n):
    def step(axis):
        p = list(x)
        p[axis] = (p[axis] + 1) % n
        return tuple(p)

    return [((x, i), 1), ((step(i), j), 1), ((step(j), i), -1), ((x, j), -1)]


def geometry(n):
    allfaces = [
        face(x, i, j, n) for x in product(range(n), repeat=3) for j in range(3) for i in range(j)
    ]
    incidence = {}
    for p in allfaces:
        for e, _ in p:
            incidence.setdefault(e, []).append(p)
    for e, star in incidence.items():
        assert len(star) == 4
        assert len({f for p in star for f, _ in p if f != e}) == 12
    # Verify the conditional density on an actual seam edge, changing each
    # of the 12 neighbours in turn using a single exterior link.
    e = ((n - 1, 0, n - 1), 0)
    star = incidence[e]
    switches = 0
    for pidx, p in enumerate(star):
        for changed, _ in p:
            if changed == e:
                continue
            # Construct cancellation on the other three staples with I and
            # (-1 ± i ± j ± k)/2. Their imaginary parts cancel exactly.
            half = F(1, 2)
            other = iter([I, (-half, half, half, half), (-half, -half, -half, -half)])
            fixed = {}

            def prescribe(p, link, axis):
                orientation = dict(p)
                # The face's scalar is moving quaternion dotted with axis.
                fixed[link] = dag(axis) if orientation[e] == orientation[link] else axis

            for q in star:
                if q is not p:
                    prescribe(q, next(link for link, _ in q if link != e), next(other))
            for axis in (I, neg(I), basis[1]):
                prescribe(p, changed, axis)
                for u in (I, basis[1], basis[2], (half, -half, half, half)):
                    fixed[e] = u
                    terms = []
                    for q in star:
                        row = [
                            fixed.get(link, I) if a == 1 else dag(fixed.get(link, I))
                            for link, a in q
                        ]
                        terms.append(word(row)[0])
                    assert sum(terms) == dot(u, axis) and u[0] in [
                        v for i, v in enumerate(terms) if i != pidx
                    ]
            switches += 1
    assert len(allfaces) == len(incidence) == 3 * n**3 and switches == 12
    return len(incidence)


if __name__ == "__main__":
    print("Normalized plaquette trace in the exact Hessian test:", gauge_hessian())
    print("Spatial links tested:", [geometry(n) for n in (5, 6, 10)])
