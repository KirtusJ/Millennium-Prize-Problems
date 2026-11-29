"""Exact thermal trace and inverse moment on the conjugacy classes of one Q8 cycle."""
from fractions import Fraction as F
from itertools import product

# Encode a sign and one of 1,i,j,k. Classes ±i, ±j, ±k have two elements.
GROUP = list(product((1,-1), range(4)))
CLASSES = [[(1,0)], [(-1,0)]] + [[(1,i),(-1,i)] for i in (1,2,3)]


def scalar(g):
    return g[0] if g[1] == 0 else 0


def difference(x, y):
    # Only Sc(x^-1 y) enters the central electric kernel.
    return x[0]*y[0] if x[1] == y[1] else 0


def mul(a, b):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]


def diagonal(x):
    return [[v if i == j else F(0) for j in range(len(x))] for i,v in enumerate(x)]


def trace(a):
    return sum(row[i] for i,row in enumerate(a))


def inverse(a):
    n = len(a)
    aug = [r+s for r,s in zip(a,diagonal([F(1)]*n))]
    for i in range(n):
        pivot = next(j for j in range(i,n) if aug[j][i])
        aug[i], aug[pivot] = aug[pivot], aug[i]
        aug[i] = [v/aug[i][i] for v in aug[i]]
        for j in range(n):
            if j != i:
                coeff = aug[j][i]
                aug[j] = [x-coeff*y for x,y in zip(aug[j],aug[i])]
    return [r[n:] for r in aug]


def null_limit_control():
    """A positive correlation ratio can survive even as its denominator vanishes."""
    def periodic(eigenvalue, lag, period):
        return (eigenvalue**lag + eigenvalue**(period-lag))/(1+eigenvalue**period)

    rows = []
    for m in (2, 4, 8, 16, 32):
        period = 8*m
        def connected(j):
            return periodic(F(1, 4), j, period)/16 + periodic(F(m, m+1), j, period)/(64*m*m)
        contact, near, far = (connected(j) for j in (0, m, 2*m))
        assert contact > F(1, 16) and 0 < far < near < contact
        assert near <= F(1, 8*4**m) + F(1, 32*m*m)
        rows.append(dict(fine_steps=m, near=round(float(near), 10),
                         far_over_near=round(float(far/near), 10)))
    return rows


def run():
    z = sum(F(4)**scalar(g) for g in GROUP)
    k = [[sum(F(4)**difference(xs[0],y) for y in ys)/z for ys in CLASSES]
         for xs in CLASSES]
    assert all(sum(row) == 1 for row in k)
    # Central convolution on each of the four links descends to K^4 on holonomy.
    half = diagonal([F(2)**scalar(xs[0]) for xs in CLASSES])
    kk = mul(k,k)
    transfer = mul(half,mul(mul(kk,kk),half))
    period = 8
    powers = [diagonal([F(1)]*len(k))]
    for _ in range(period+1):
        powers.append(mul(transfer,powers[-1]))
    inv = inverse(transfer)
    assert mul(inv,transfer) == powers[0]
    z = trace(powers[period])
    q = [F(scalar(xs[0])) for xs in CLASSES]
    mean = trace(mul(powers[period],diagonal(q)))/z
    mark = diagonal([v-mean for v in q])
    def covariance(j):
        step = inv if j == -1 else powers[j]
        return trace(mul(powers[period-j],mul(mark,mul(step,mark))))/z
    c = [covariance(j) for j in range(period+1)]
    neg = covariance(-1)
    assert all(v > 0 and v >= c[0]*(c[0]/neg)**j for j,v in enumerate(c))
    assert all(c[j] == c[period-j] for j in range(period+1))
    assert all(c[j] < c[j-1] for j in range(1,period//2+1))
    assert all(c[j]**2 <= c[j-1]*c[j+1] for j in range(1,period))
    assert neg*c[0] > c[0]**2
    for j in (1, 2):
        for h in (1, 2):
            first_drop = c[0]-c[h]
            seam_factor = F(period-2*j-h, period-h)
            assert c[j]-c[j+h] >= seam_factor*first_drop*(first_drop/neg)**j > 0
    # Omitting the return kernel gives a different moment.
    assert trace(mul(mark,mul(transfer,mark)))/trace(transfer) != c[1]
    half = period//2
    insertion = mul(transfer, mul(diagonal(q), powers[half-1]))
    weights = [F(0) for _ in k]
    moments = [F(0) for _ in k]
    seam_variance = F(0)
    for x,y in product(range(len(k)), repeat=2):
        weight = powers[half][x][y]*powers[half][y][x]/z
        prediction = insertion[x][y]/powers[half][x][y]
        weights[x] += weight
        moments[x] += weight*prediction
        seam_variance += weight*(prediction-mean)**2
    assert sum(weights)==1 and sum(moments)==mean and seam_variance==c[2]
    gap = moments[0]/weights[0]-moments[1]/weights[1]
    event_lower = weights[0]*weights[1]/(weights[0]+weights[1])*gap**2
    assert 0 < event_lower <= seam_variance
    return dict(period=period, mean=str(mean), inverse_moment=str(neg),
                lag_zero=str(c[0]), lag_two=str(c[2]), lag_four=str(c[4]),
                local_event_lower=str(event_lower),
                vanishing_norm_comparator=null_limit_control())


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    import json
    print(json.dumps(run(), indent=2))
