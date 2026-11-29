"""Rational checks of the cubic Green-function bound and the face projection."""
from fractions import Fraction
from math import comb


def partial_green():
    value = Fraction(0)
    for k in range(32):
        paths = comb(2*k, k) * sum(
            (comb(k, i) * comb(k-i, j))**2
            for i in range(k+1) for j in range(k-i+1)
        )
        value += Fraction(paths, 6**(2*k+1))
        if value > Fraction(2, 9):
            print(f'returns up to time {2*k}: v0 >= {value} > 2/9')
            return value
    raise AssertionError('finite Green sum failed')


if __name__ == '__main__':
    lower = partial_green()
    assert 3 - Fraction(2, 3)/lower > 0
    for n in (3, 4, 8):
        volume = n**3
        assert 1-Fraction(2*(volume-1), 3*volume) == Fraction(volume+2, 3*volume)
