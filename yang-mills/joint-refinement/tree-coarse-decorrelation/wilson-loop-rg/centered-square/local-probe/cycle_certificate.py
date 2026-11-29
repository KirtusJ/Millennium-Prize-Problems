"""Outward interval certificate on the physical four-link SU(2) spatial cycle."""
import json
import sys
from fractions import Fraction as F
from math import factorial, isqrt
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from certify import bessel  # I_n(2b), lower and upper rational bounds

SCALE = 10**48
J = 10
PERIOD = 32


class Box:
    """Closed intervals with integer endpoints in units of 1/SCALE."""
    def __init__(self, lo, hi):
        assert lo <= hi
        self.lo, self.hi = lo, hi

    @classmethod
    def enclose(cls, lo, hi=None):
        lo = F(lo)
        hi = lo if hi is None else F(hi)
        return cls(lo*SCALE//1, -((-hi)*SCALE//1))

    def __neg__(self):
        return Box(-self.hi, -self.lo)

    def __add__(self, other):
        return Box(self.lo+other.lo, self.hi+other.hi)

    def __sub__(self, other):
        return self + (-other)

    def __mul__(self, other):
        corners = [a*b for a in (self.lo, self.hi) for b in (other.lo, other.hi)]
        return Box(min(corners)//SCALE, -((-max(corners))//SCALE))

    def __truediv__(self, other):
        assert other.lo > 0
        return self * Box.enclose(F(SCALE, other.hi), F(SCALE, other.lo))

    def pad(self, eps):
        upper = Box.enclose(eps).hi
        return Box(self.lo-upper, self.hi+upper)

    def report(self, digits=8):
        unit = SCALE//10**digits
        return [str(F(self.lo//unit, 10**digits)), str(F(-((-self.hi)//unit), 10**digits))]


ZERO, ONE = Box.enclose(0), Box.enclose(1)


def atan_bounds(x):
    partial = sum((-1)**k*x**(2*k+1)/(2*k+1) for k in range(60))
    return partial, partial+x**121/121


def character_polynomials():
    polys = [[1], [0,2]]
    for _ in range(2, J+1):
        p = [0] + [2*v for v in polys[-1]]
        for i,v in enumerate(polys[-2]):
            p[i] -= v
        polys.append(p)
    return polys


def haar_moments(beta):
    # Haar has density 2 sqrt(1-q²)/pi. enclose pi by Machin's formula.
    a,b = atan_bounds(F(1,5)), atan_bounds(F(1,239))
    pi_lo, pi_hi = 16*a[0]-4*b[1], 16*a[1]-4*b[0]
    abs_mom = [ONE, Box.enclose(4/(3*pi_hi), 4/(3*pi_lo))]
    highest = 2*J+2+100
    for k in range(highest+100):
        abs_mom.append(abs_mom[k] * Box.enclose(F(k+1,k+4)))
    terms = [Box.enclose(beta**k/factorial(k)) for k in range(101)]
    remainder = 2*beta**101/factorial(101)
    assert beta/102 < F(1,2)
    moments = {}
    for parity in (0,1):
        for h in range(highest+1):
            total = ZERO
            for k in range((parity-h)%2, 101, 2):
                total += terms[k]*abs_mom[h+k]
            moments[parity,h] = total.pad(remainder)
    return moments, Box.enclose(2/pi_hi, 2/pi_lo)


def electric_multipliers(beta):
    b = beta/2
    base_lo, base_hi = bessel(1,b)
    vals = []
    for n in range(J+1):
        lo, hi = bessel(n+1,b)
        vals.append(Box.enclose((lo/base_hi)**4,(hi/base_lo)**4))
    vals[0] = ONE
    n = J+1
    # I_(n+1)/I_1 <= exp(b^2/(n+2))*b^n/(n+1)!. Here exp(x) <= 1/(1-x).
    assert b*b/(n+2) < F(1,2) and 4*b**4/(n+2)**4 < F(1,2)
    tail = 2*(n+1)**2*(2*b**n/factorial(n+1))**4
    return vals, tail


def gram_matrix(polys, moments, parity, power, multipliers, normalization):
    mat = []
    for i, p in enumerate(polys):
        row = []
        for q in polys:
            entry = ZERO
            for h, x in enumerate(p):
                if x:
                    for k,y in enumerate(q):
                        if y:
                            entry += Box.enclose(x*y)*moments[parity,h+k+power]
            row.append(multipliers[i]*entry/normalization)
        mat.append(row)
    return mat


def product(a,b):
    cols = list(zip(*b))
    return [[sum((x*y for x,y in zip(row,col)), ZERO) for col in cols] for row in a]


def trace(mat):
    return sum((row[i] for i,row in enumerate(mat)), ZERO)


def cell_matrices(magnetic, pol, mom, vals, haar_prefactor, radius_sq):
    """Split sign cells at |q| = sqrt(vacuum E q²), enclosing the moving boundary."""
    lower = F(isqrt(radius_sq.lo*SCALE), SCALE)
    upper = F(isqrt(radius_sq.hi*SCALE)+1, SCALE)
    radius = (lower+upper)/2
    assert 0 < lower <= upper < F(9,10) and magnetic < 4
    displacement = (upper-lower)/2
    cuts = []
    # On each inner sign cell q = sign * radius * y with y in [0,1].
    binomial = []
    coeff = F(1)
    for k in range(181):
        binomial.append(Box.enclose(coeff))
        coeff *= radius**2*F(2*k-1,2*(k+1))
    # exp(magnetic) < 64 for 0 <= magnetic < 4 (e < 11/4).
    rem = 64*radius**362/(1-radius**2) + 2*(magnetic*radius)**101/factorial(101)
    for orientation in (-1,1):
        series = [ZERO for _ in range(461)]
        for k in range(101):
            exp_term = Box.enclose((orientation*magnetic*radius)**k/factorial(k))
            for j, weight in enumerate(binomial):
                series[k+2*j] += exp_term*weight
        inner, half = {}, {}
        for h in range(2*J+1):
            integral = sum((v/Box.enclose(h+i+1) for i,v in enumerate(series)), ZERO)
            inner[0,h] = haar_prefactor*Box.enclose(radius*(orientation*radius)**h)*integral.pad(rem)
            half[0,h] = (mom[0,h]+Box.enclose(orientation)*mom[1,h])/Box.enclose(2)
        inner_mat = gram_matrix(pol,inner,0,0,vals,mom[0,0])
        half_mat = gram_matrix(pol,half,0,0,vals,mom[0,0])
        for i in range(len(vals)):
            for j in range(len(vals)):
                # The density is <= 64 and |U_i U_j| <= (i+1)(j+1).
                delta = 64*(i+1)*(j+1)*displacement*F(vals[i].hi,SCALE)
                inner_mat[i][j] = inner_mat[i][j].pad(delta)
        outer_mat = [[a-b for a,b in zip(hrow,irow)] for hrow,irow in zip(half_mat,inner_mat)]
        cuts.extend([outer_mat,inner_mat])
    return cuts, [str(lower),str(upper)]


def tilt_matrix(polys, moments, multipliers, strength):
    """Insert exp(strength*q²). A common scalar in the normalized tilt cancels."""
    assert 0 < strength.lo <= strength.hi <= 3*SCALE
    weights = [ONE]
    for j in range(1,51):
        weights.append(weights[-1]*strength/Box.enclose(j))
    coeffs = {}
    # Moment measure is normalized below. Bound its unnormalized total by 64.
    remainder = 128*F(3)**51/factorial(51)
    for h in range(2*J+1):
        coeffs[0,h] = sum((w*moments[0,h+2*j] for j,w in enumerate(weights)), ZERO).pad(remainder)
    return gram_matrix(polys,coeffs,0,0,multipliers,moments[0,0])


def certify(beta, magnetic=None):
    magnetic = beta if magnetic is None else magnetic
    vals, tail = electric_multipliers(beta)
    pol = character_polynomials()
    mom, prefactor = haar_moments(magnetic)
    transfer, loop, sign, loop_sq = [gram_matrix(pol,mom,i,k,vals,mom[0,0])
                                    for i,k in [(0,0),(0,1),(1,0),(0,2)]]
    excit = F(trace(transfer).hi, SCALE)-1 + tail
    assert excit < F(3,10)
    # lambda1 >= 1, lambda2 <= .3, ||T||_1 < 1.3 in this normalization.
    trunc = 2*PERIOD*F(13,10)**(PERIOD-1)*tail
    def error(h):
        return trunc + F(13,10)*(F(3,10)**(PERIOD-h-1)+F(3,10)**(PERIOD-1))
    powers = [[[ONE if i==j else ZERO for j in range(J+1)] for i in range(J+1)]]
    for _ in range(PERIOD):
        powers.append(product(powers[-1],transfer))
    partition = trace(powers[-1])
    purity = {}
    def full_trace(h):
        return trace(powers[h]).pad(h*F(13,10)**(h-1)*tail)
    for h in (1,2):
        trace_h = full_trace(h)
        physical_purity = full_trace(2*h)/(trace_h*trace_h)
        assert physical_purity.lo > SCALE//2
        purity[str(h)] = physical_purity.report()
    def mean(mark, bound=1):
        return (trace(product(powers[PERIOD-1],mark))/partition).pad(bound*error(0))
    def pair(f,g,h, bound=1):
        early = product(powers[PERIOD-h-1], f)
        late = product(powers[h-1], g)
        return (trace(product(early,late))/partition).pad(bound*error(h))

    mu, nu = mean(loop), mean(sign)
    radius_sq = mean(loop_sq)
    cuts, threshold = cell_matrices(magnetic, pol, mom, vals, prefactor, radius_sq)
    k = ONE/(Box.enclose(2)*(ONE-radius_sq))
    tilt = tilt_matrix(pol,mom,vals,k)
    tilt_sq = tilt_matrix(pol,mom,vals,k+k)
    # k < 1.1 on these three graphs. exp(k) < 4, exp(2k) < 16.
    assert k.hi < F(11,10)*SCALE
    tilt_mass = mean(tilt,4)
    tilt_variance = mean(tilt_sq,16)-tilt_mass*tilt_mass
    probabilities = [mean(mark) for mark in cuts]
    total_probability = sum(probabilities,ZERO)
    assert total_probability.lo <= SCALE <= total_probability.hi
    rows = []
    for j in (1,2):
        mixed = pair(sign,loop,j)-mu*nu
        mirror = pair(loop,loop,2*j)-mu*mu
        projected = mixed*mixed/(ONE-nu*nu)
        fraction = projected/mirror
        assert mixed.lo > 0 and projected.lo > 0 and fraction.lo > 0 and fraction.hi < SCALE
        joint = ZERO
        for mark,prob in zip(cuts,probabilities):
            contrast = pair(mark,loop,j)-mu*prob
            assert prob.lo > 0 and contrast.lo*contrast.hi > 0
            joint += contrast*contrast/prob
        joint_fraction = joint/mirror
        assert fraction.hi < joint_fraction.lo and joint_fraction.hi < SCALE
        response = pair(tilt,loop,j,4)/tilt_mass - mu
        weighted = response*tilt_mass
        tilt_fraction = weighted*weighted/(tilt_variance*mirror)
        tilt_fraction = Box(max(0, tilt_fraction.lo), tilt_fraction.hi)
        if magnetic == 0:
            expected = Box.enclose(F(16,9))*prefactor*prefactor
            assert fraction.lo <= expected.lo <= expected.hi <= fraction.hi
            assert response.lo <= 0 <= response.hi
        else:
            assert response.lo > 0 and 0 < tilt_fraction.lo < tilt_fraction.hi < SCALE
        rows.append(dict(lag_from_seam=j, mixed=mixed.report(), mirror=mirror.report(),
                         sign_projection=projected.report(), fraction=fraction.report(),
                         four_cell_projection=joint.report(), four_cell_fraction=joint_fraction.report(),
                         normalized_tilt_shift=response.report(), squared_tilt_fraction=tilt_fraction.report()))
    return dict(electric=str(beta), magnetic=str(magnetic), character_cutoff=J, time_period=PERIOD,
                absolute_trace_cut=threshold, thermal_purity_by_period=purity,
                excited_ratio_bound=Box.enclose(excit).report(), rows=rows)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    coarse, fine = F("3.196581051"), F("3.493705679")
    print(json.dumps([certify(coarse, F(0)), certify(coarse), certify(fine)], indent=2))
