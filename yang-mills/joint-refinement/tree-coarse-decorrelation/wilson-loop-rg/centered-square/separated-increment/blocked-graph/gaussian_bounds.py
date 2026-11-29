"""Outward rational enclosures for the signed continuum square and its separated Gram form."""
from fractions import Fraction as Q
from pathlib import Path
import json
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from certify import flux_interval

SCALE = 10**17
GRID = 8192


def ceiling(top, bottom):
    return -(-top // bottom)


class NegativeExp:
    """Integer enclosures for exp(-p/q), including the large positive argument tail."""
    def __init__(self):
        self.lower, self.upper = [SCALE], [SCALE]
        for _ in range(32*GRID):
            self.lower.append(self.lower[-1]*(GRID-1)//GRID)
            self.upper.append(ceiling(self.upper[-1]*GRID, GRID+1))

    def interval(self, p, q):
        assert p >= 0 and q > 0
        lower_index = p*GRID//q
        if lower_index >= len(self.upper)-1:
            return 0, self.upper[-1]
        return self.lower[ceiling(p*GRID,q)], self.upper[lower_index]


def flowed_integrals(inverse_time, ex, panels_y=2048, panels_x=256):
    """inverse_time means R²/s. The integration variables y,x run from zero to one."""
    k = inverse_time // 4
    assert inverse_time == 4*k
    n, m = panels_y, panels_x
    y_data = []
    for i in range(n+1):
        z_top, z_bottom = k*(n*n-i*i), n*n
        ez_lo, ez_hi = ex.interval(z_top,z_bottom)
        heat = []
        for lag in (0,1,2):
            if lag == 0:
                heat.append((SCALE,SCALE))
            elif i == 0:
                heat.append((0,0))
            else:
                heat.append(ex.interval(lag*lag*z_top, i*i))
        # Integrate 2(1-x) exactly on each interval. Bound its exponential at both ends.
        values = [ex.interval(z_top*j*j,z_bottom*m*m) for j in range(m+1)]
        j_lo = sum((2*m-2*j-1)*values[j+1][0] for j in range(m)) // (m*m)
        j_hi = ceiling(sum((2*m-2*j-1)*values[j][1] for j in range(m)),m*m)
        y_data.append((heat, SCALE-ez_hi, SCALE-ez_lo, j_lo,j_hi))
    results = []
    for lag in (0,1,2):
        lo = hi = 0
        for left,right in zip(y_data,y_data[1:]):
            # Heat and J increase with y; the opposite-side subtraction decreases.
            lo += left[0][lag][0]*right[1]*left[3]
            hi += right[0][lag][1]*left[2]*right[4]
        den = 2*n*SCALE**3
        results.append((Q(inverse_time*lo,den)/Q(355,113)**2,
                        Q(inverse_time*hi,den)/Q(333,106)**2))
    return results


def fourth(near, far):
    return (3*(near[0]**2-far[1]**2)/2, 3*(near[1]**2-far[0]**2)/2)


def outward(pair, denominator=10**7):
    lo,hi = pair
    return [(lo.numerator*denominator)//lo.denominator,
            ceiling(hi.numerator*denominator,hi.denominator)]


def certify():
    ex = NegativeExp()
    thin = fourth(flux_interval(1),flux_interval(2))
    one = flowed_integrals(16,ex)
    two = flowed_integrals(8,ex)
    mixed = fourth(one[1],one[2])
    flowed = fourth(two[1],two[2])
    assert min(thin[0],mixed[0],flowed[0])>0
    cosine_sq = (mixed[0]**2/(thin[1]*flowed[1]),mixed[1]**2/(thin[0]*flowed[0]))
    c = Q(5,2)
    res = (thin[0]-2*c*mixed[1]+c*c*flowed[0],thin[1]-2*c*mixed[0]+c*c*flowed[1])
    relative = (res[0]/(c*c*flowed[1]),res[1]/(c*c*flowed[0]))
    assert cosine_sq[0]>Q(3,4) and 0<relative[0]<relative[1]<Q(1,3)
    return dict(enclosure_denominator=10**7, exponent_grid=GRID, panels_y=2048, panels_x=256,
                thin=outward(thin),mixed=outward(mixed),flowed=outward(flowed),
                squared_gram_cosine=outward(cosine_sq),residual_relative_to_c_squared_flow=outward(relative),
                single_color_flowed_variance=outward(two[0]),
                single_flow_at_R=outward(one[1]),single_flow_at_2R=outward(one[2]))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    print(json.dumps(certify(),indent=2))
