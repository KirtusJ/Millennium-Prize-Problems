"""Finite periodic Maxwell control. No interacting Wilson data are generated."""
from itertools import product
from math import asinh, cos, exp, expm1, fsum, isclose, pi, sin, sinh, sqrt


def currents(n, m):
    p = [2*pi*i/n for i in range(n)]
    momentum2 = [4*sin(v/2)**2 for v in p]
    end2 = [4*sin(m*v/2)**2 for v in p]
    segment2 = [float(m*m) if i == 0 else (sin(m*v/2)/sin(v/2))**2
                for i,v in enumerate(p)]
    return momentum2, [[segment2[x]*end2[y] + segment2[y]*end2[x]
                        for y in range(n)] for x in range(n)]


def flux(n,m,j,direct=False):
    w, current = currents(n,m)
    def terms():
        for x,y,z in product(range(n),repeat=3):
            if current[x][y] == 0:
                continue
            omega2 = w[x]+w[y]+w[z]
            if direct:
                time = fsum(cos(2*pi*i*j/n)/(omega2+w[i]) for i in range(n))/n
            else:
                eta = 2*asinh(sqrt(omega2)/2)
                time = (exp(-j*eta)+exp(-(n-j)*eta))/(2*sinh(eta)*(-expm1(-n*eta)))
            yield current[x][y]*time
    return fsum(terms())/n**3


def run():
    rows = []
    for m,n in [(1,8),(2,16),(4,32),(2,32),(4,64),(8,64)]:
        d1,d2 = flux(n,m,m),flux(n,m,2*m)
        lower = exp(-sqrt(3)*pi)/(256*sqrt(3)*pi**3)
        assert d1 > lower and d1-d2 > lower*(1-exp(-0.5))*(1-exp(-2.5))
        if n <= 16:
            for j,value in ((m,d1),(2*m,d2)):
                assert isclose(flux(n,m,j,True),value,rel_tol=2e-12)
        rows.append(dict(m=m,n=n,near=round(d1,10),far=round(d2,10),
                         wick_drop=round(1.5*(d1*d1-d2*d2),10)))
    return rows


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    import json
    print(json.dumps(run(),indent=2))
