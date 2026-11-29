"""Reproduce the finite-band constants and test a mixed model with a vacuum atom."""
from fractions import Fraction
import json
import math


def gamma_tail(x):
    return math.exp(-x)*sum(x**k/math.factorial(k) for k in range(8))


def main():
    band=gamma_tail(4)-gamma_tail(12)
    assert 0.85936<band<0.85937
    selected=Fraction(1,2**8)-Fraction(1,3**8)
    rows=[]
    # The model is a Gamma energy law mixed with an atom at E=0.
    for phase_weight in [0.01,0.2,1.0]:
        h=phase_weight*float(selected)
        lower,upper=-math.log1p(-h/2),-math.log(h/2)
        mass=phase_weight*(gamma_tail(lower)-gamma_tail(upper))
        bound=(h/2)/(0.25-h/2)
        assert 0<bound<=mass<1 and lower>0
        rows.append(dict(phase_weight=phase_weight,contrast=h,band=[lower,upper],
                         actual_probability=mass,lower_bound=bound))
    return dict(gamma_band=band,selected_uv_contrast=str(selected),mixed_controls=rows)


if __name__=='__main__':
    print(json.dumps(main()))
