"""Exact controls for the Wilson-loop RG comparison. Run with Python 3."""

from fractions import Fraction as F
from itertools import combinations_with_replacement, product


def check_gaussian_witness():
    # (signed multiplicity, enclosed unit tiles, number of loop components).
    diagrams = [
        (0, (0,), 1), (1, (1,), 1), (1, (2,), 1), (-1, (3,), 1),
        (-1, (0, 1), 1), (-2, (1, 2), 1), (2, (0, 1, 2), 1),
        (1, (1, 2, 3), 1), (-1, (0, 1, 2, 3), 1),
        (-1, (0, 2), 2), (1, (0, 3), 2),
    ]
    for i, j in combinations_with_replacement(range(4), 2):
        assert sum(w for w, tiles, _ in diagrams if i in tiles and j in tiles) == 0
    # Horizontal length is proportional to tile count. Both vertical length
    # and each of the four corner counts are proportional to component count.
    assert sum(w * len(tiles) for w, tiles, _ in diagrams) == 0
    assert sum(w * loops for w, _, loops in diagrams) == 0


def transition(x, y, eigenvalue):
    return (1 + eigenvalue * x * y) / 2


def check_vacuum(n):
    states = list(product((-1, 1), repeat=2))
    fast, slow = F(1, 2), 1 - F(1, n)
    coordinates = [[F(x), F(y, n)] for x, y in states]
    p = [[transition(x, u, fast) * transition(y, v, slow)
          for u, v in states] for x, y in states]
    assert all(sum(row) == 1 for row in p)
    product_matrix = [[sum(p[i][k] * p[k][j] for k in range(4))
                       for j in range(4)] for i in range(4)]
    for t, kernel in enumerate((p, product_matrix), start=1):
        c = [[sum(coordinates[i][a] * kernel[i][j] * coordinates[j][b] / 4
                  for i, j in product(range(4), repeat=2))
              for b in range(2)] for a in range(2)]
        assert c == [[fast**t, 0], [0, slow**t / n**2]]
    return max(fast, slow)


def check_time_circle():
    eigenvalue, period = F(1, 2), 6
    z, corr = 0, [0, 0]
    for path in product((-1, 1), repeat=period):
        weight = F(1)
        for i in range(period):
            weight *= transition(path[i], path[(i + 1) % period], eigenvalue)
        z += weight
        for k in (1, 2):
            corr[k-1] += weight * path[0] * path[k]
    assert z == 1 + eigenvalue**period
    assert [v / z for v in corr] == [F(34, 65), F(20, 65)]
    assert corr[1] / corr[0] == F(10, 17) != eigenvalue


def check_hankel():
    # In physical units h(t)=1/(1+t). A shifted monomial tests h(2d+2)/h(2d)
    # on the unit grid. Total two-step variation telescopes on either parity.
    def h(t):
        return 1 / (1 + F(t))

    for spacing in (F(1), F(1, 3), F(1, 9)):
        for r in range(60):
            t = r * spacing
            assert 0 <= h(t) - h(t + 2*spacing) <= F(1, r//2 + 1)
            if r:
                assert h(t)**2 <= h(t-spacing) * h(t+spacing)
            assert sum(h(t + 2*j*spacing) - h(t + (2*j+2)*spacing)
                       for j in range(20)) == h(t) - h(t+40*spacing)
        for d in (0, 1, 16, 128):
            ratio = h((2*d+2)*spacing) / h(2*d*spacing)
            assert ratio == (1 + 2*d*spacing) / (1 + (2*d+2)*spacing)
    assert h(258)/h(256) == F(257, 259)


def check_shifted_thermal_form():
    """Compare all entries of a shifted Gram matrix by two independent formulas."""
    states = list(product((-1, 1), repeat=2))
    fast, slow, period = F(1, 2), F(1, 3), 12
    spectrum = [F(1), fast, slow, fast*slow]
    z = sum(lam**period for lam in spectrum)
    marks = [[x + 2*y for x, y in states], [x*y - y for x, y in states]]
    characters = [[1, x, y, x*y] for x, y in states]
    coefficients = [[sum(F(v * chi[mask], 4) for v, chi in zip(mark, characters))
                     for mask in range(4)] for mark in marks]
    assert all(row[0] == 0 for row in coefficients)

    def kernel(left, right, k):
        return (transition(left[0], right[0], fast**k)
                * transition(left[1], right[1], slow**k))

    for i, j, a, b in product(range(3), range(3), range(2), range(2)):
        lag = 2 + i + j + 1
        direct = sum(kernel(x, y, period-lag) * kernel(y, x, lag)
                     * marks[a][u] * marks[b][v]
                     for u, x in enumerate(states) for v, y in enumerate(states)) / z
        gram = sum(lam**(period-2) * mu**2 / z * (mu/lam)**(i+j+1)
                   * coefficients[a][u ^ v] * coefficients[b][u ^ v]
                   for u, lam in enumerate(spectrum) for v, mu in enumerate(spectrum))
        assert direct == gram
    # A symmetric stochastic step can have a negative eigenvalue. Site Hankel
    # positivity alone allows this rank-one sequence; odd-shift positivity fails.
    assert F(-1, 2)**0 > 0 and F(-1, 2)**1 < 0


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("The checks require Python assertions.")
    check_gaussian_witness()
    check_time_circle()
    check_hankel()
    check_shifted_thermal_form()
    for n in (3, 8, 64, 1024):
        assert check_vacuum(n) == F(n - 1, n)
    print("Ten covariance coefficients, perimeter and corner counts verified.")
    print("Period-six ratio 10/17. Vacuum slow ratios 2/3, 7/8, 63/64, 1023/1024.")
    print("Three physical grids and both parities checked. Last unit-grid ratio 257/259.")
    print("All 36 entries of the odd-shift thermal Gram matrix reproduced.")
