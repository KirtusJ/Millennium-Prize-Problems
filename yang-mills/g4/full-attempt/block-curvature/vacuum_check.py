"""Finite cochains and scalar checks for the spatial Wilson vacuum notes."""
from collections import defaultdict
from fractions import Fraction
from itertools import product
from math import exp, pi, sqrt


def shifted(point, axis, delta):
    return tuple(x + (delta if i == axis else 0) for i, x in enumerate(point))


def boundary(face):
    x, i, j = face
    return (((x, i), 1), ((shifted(x, i, 1), j), 1),
            ((shifted(x, j, 1), i), -1), ((x, j), -1))


def curl(links):
    faces = set()
    for x, i in links:
        for j in range(3):
            if i != j:
                for y in (x, shifted(x, j, -1)):
                    faces.add((y, min(i, j), max(i, j)))
    values = {face: sum(sign * links.get(link, 0) for link, sign in boundary(face))
              for face in faces}
    return {face: v for face, v in values.items() if v}


def adjoint(faces):
    links = defaultdict(int)
    for face, value in faces.items():
        for link, sign in boundary(face):
            links[link] += sign * value
    return {link: v for link, v in links.items() if v}


def combine(left, multiple, right):
    values = {s: multiple * left.get(s, 0) - right.get(s, 0) for s in left.keys() | right.keys()}
    return {s: v for s, v in values.items() if v}


def squared_norm(cochain):
    return sum(x * x for x in cochain.values())


def energy(links, rough):
    slopes = curl(links)
    incident = sum(slopes.get(p, 0) ** 2 for p in rough)
    numerator = squared_norm(slopes) - Fraction(4, 3) * incident + 2 * squared_norm(links)
    return numerator / squared_norm(links)


def check_direction():
    for direction in range(3):
        unit = {((0, 0, 0), direction): 1}
        rough = curl(unit)
        first = adjoint(rough)
        second = adjoint(curl(first))
        trial = combine(first, 17, second)
        assert adjoint(combine(rough, 17, curl(first))) == trial
        div = defaultdict(int)
        for (point, axis), value in trial.items():
            div[point] -= value
            div[shifted(point, axis, 1)] += value
        assert not any(div.values())
        slopes = curl(trial)
        assert (squared_norm(trial), squared_norm(slopes),
                sum(slopes[p] ** 2 for p in rough)) == (2536, 17256, 16900)
        assert energy(first, rough) >= 0
        assert energy(trial, rough) == Fraction(-77, 951) < Fraction(-1, 25)
    print("Three axes: squared norms 2536, 17256, incident part 16900; quotient -77/951.")


def check_staple_bounds():
    # Test the minimax dual at rational weights, including collinear opposite fields.
    fields = list(product((-1, 0, 1), repeat=2))
    norm = lambda a: sqrt(sum(x * x for x in a))
    for u, v in product(fields, repeat=2):
        distance = norm([x - y for x, y in zip(u, v)])
        for i in range(21):
            s = i / 20
            midpoint = [s * x + (1 - s) * y for x, y in zip(u, v)]
            loss = s * norm(u) + (1 - s) * norm(v) - norm(midpoint)
            assert loss <= 2 * s * (1 - s) * distance + 1e-12
    # Check the exact maximizer for a field shared by all hidden components.
    for H in (3.9, 4.0):
        R = 2.0
        loss = lambda u: sqrt(H * H + 2 * H * u + R * R) - H - u
        threshold = R * R / (2 * H)
        assert abs(loss(-threshold) - threshold) < 1e-12
        assert max(loss(-R + 2 * R * i / 100) for i in range(101)) <= threshold + 1e-12
    slope = 11 / (3 * pi ** 2)
    assert 257 * slope / 32 < 3 and 2 * slope < 1
    assert 2 * 5 * slope / 3.9 < 1 < 2 * 6 * slope / 3.9
    for t, a in product((0.1, 1, 10), (0.001, 0.1)):
        for E in (0, 0.01, 0.1, 1, 10, 100):
            assert (1 - exp(-2 * a * E)) * exp(-2 * t * E) <= a / (exp(1) * t) + 1e-14
    print("Pairwise and common-center staple bounds checked; slope test passes for five links and fails for six.")


def check_temporal_seam():
    # Q8 is a nonabelian subgroup of SU(2). The toy has one spatial
    # group variable per slice and a class potential, with three time slices.
    # Elements +/-1, +/-i, +/-j, +/-k are encoded as signed integers 1..4.
    group = (1, -1, 2, -2, 3, -3, 4, -4)
    table = ((1, 2, 3, 4), (2, -1, 4, -3), (3, -4, -1, 2), (4, 3, -2, -1))

    def multiply(x, y):
        sign = 1 if x * y > 0 else -1
        return sign * table[abs(x) - 1][abs(y) - 1]

    inverse = {x: next(y for y in group if multiply(x, y) == 1) for x in group}
    # Four times the Wilson weight at beta=log(2).
    weights = {x: 4 if x == 1 else 1 if x == -1 else 2 for x in group}
    electric = {}
    integrated = {}
    for u, v in product(group, repeat=2):
        for h in group:
            transported = multiply(multiply(h, inverse[v]), inverse[h])
            electric[u, v, h] = weights[multiply(u, transported)]
        integrated[u, v] = sum(electric[u, v, h] for h in group)
    full = seam = fixed = 0
    for u, v, w in product(group, repeat=3):
        potential = weights[u] * weights[v] * weights[w]
        full += potential * integrated[u, v] * integrated[v, w] * integrated[w, u]
        open_part = potential * electric[u, v, 1] * electric[v, w, 1]
        seam += open_part * integrated[w, u]
        fixed += open_part * electric[w, u, 1]
    raw = Fraction(full, 8 ** 6 * 4 ** 6)
    assert raw == Fraction(seam, 8 ** 4 * 4 ** 6)
    assert raw != Fraction(fixed, 8 ** 3 * 4 ** 6)
    assert raw <= Fraction(sum(weights.values()), 4 * 8) ** 2
    print(f"Q8 three-slice toy: integrated seam equals full trace {raw}; freezing the seam changes it.")


if __name__ == "__main__":
    check_direction()
    check_staple_bounds()
    check_temporal_seam()
