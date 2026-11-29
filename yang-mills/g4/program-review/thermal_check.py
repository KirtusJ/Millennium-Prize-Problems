"""Exact controls for the two orientations of the finite thermal trace."""
from fractions import Fraction as F


def check():
    eigen = [F(1), F(3, 4), F(1, 2)]
    # The two orientations have different weights. B carries no vacuum-to-excited term.
    B = [[0, 0, 0], [0, 1, 3], [0, 2, 0]]
    checks = 0
    for denominator in (1, 2, 5):
        for free_time in (3, 7, 12):
            period = free_time + 2  # two width-one slabs
            Z = sum(t**(period * denominator) for t in eigen)
            front, back = [], []
            for i, ti in enumerate(eigen):
                for j, tj in enumerate(eigen):
                    w = F(B[i][j]**2, 1) / Z
                    if ti <= tj:
                        front.append(((ti / tj)**denominator, w * tj**(denominator * free_time)))
                    else:
                        back.append(((tj / ti)**denominator, w * ti**(denominator * free_time)))
            def pairing(k):
                return sum(F(B[i][j]**2, 1) * eigen[i]**(k * denominator)
                           * eigen[j]**((free_time-k) * denominator)
                           for i in range(3) for j in range(3)) / Z
            assert sum(w for _, w in front) <= pairing(0)
            assert sum(w for _, w in back) <= pairing(free_time)
            for k in range(free_time):
                fk = sum(w*x**k for x, w in front)
                bk = sum(w*x**(free_time-k) for x, w in back)
                assert fk + bk == pairing(k)
                target = sum(w*x**k*(1-x) for x, w in front)
                error = target - (pairing(k)-pairing(k+1))
                assert error == sum(w*x**(free_time-k-1)*(1-x) for x, w in back)
                assert 0 <= error <= pairing(free_time) / (free_time-k)
                checks += 1
    print(f'{checks} exact lag checks on nine finite traces')


if __name__ == '__main__':
    check()
