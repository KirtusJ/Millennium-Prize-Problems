"""Reproduce the Wilson-ring quadrature and compare with the two deposited Z4 streams."""
import os
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["OMP_NUM_THREADS"] = "1"
import json
from math import exp
import numpy as np
from ring import bessel_scores, continuum, evaluate

# Stream means and binned errors in seamratio_v2_control_d2v2_result.txt at 91b9165d.
observed = [
    [(6.308287,.019382),(5.273966,.027252),(3.625062,.021894),(2.129121,.022897),
     (1.063523,.013334),(.280522,.011513),(-.373244,.008913),(-1.185212,.017654),
     (-2.260943,.030125),(-3.774992,.030603),(-5.302890,.029236),(-6.331392,.033043)],
    [(3.114504,.029651),(2.499621,.028976),(1.614836,.020058),(.892498,.012411),
     (.425158,.008923),(.090497,.009339),(-.221710,.006470),(-.588012,.014696),
     (-1.127655,.011434),(-1.857636,.017486),(-2.700051,.020180),(-3.172234,.018217)]]
cases = [(4,2),(2,2)]
abscissa, weights = np.polynomial.legendre.leggauss(12)
nodes = (1+abscissa)/2
beta = 8
cut = 12

def curve(cutoff,order):
    return np.asarray([evaluate(beta,a,cases,cutoff,order) for a in nodes])

def tail(length):
    # Bound min(i,j)+1 by j+1 if i exceeds cutoff and sum both exchanged regions.
    a = bessel_scores([beta],cut+1)[:,0]
    a /= a[0].copy()
    power = length
    ratio = (4/(cut+3))**power
    t = a[-1]**power/(1-ratio)
    weighted = sum((j+1)*x**power for j,x in enumerate(a[:-1]))
    weighted += t*(cut+2 + ratio/(1-ratio))
    return float(2*t*weighted)

def main():
    vals = curve(cut,60)
    comparison = curve(10,42)
    error = np.max(abs(vals-comparison),axis=0)
    endpoints = [evaluate(beta,a,cases,cut,60)[:,0] for a in [0.,1.]]
    loggamma = endpoints[1]-endpoints[0]
    quad_log = weights @ vals[:,:,1]
    midpoint = evaluate(beta,.5,cases,cut,60)[:,1]
    computed = -2*vals[:,:,1].T/beta
    rows = []
    for k,(length,_) in enumerate(cases):
        obs = np.asarray(observed[k])
        z = (obs[:,0]-computed[k])/obs[:,1]
        rows.append(dict(spatial_links=length, exact_kernel_log_ratio=float(loggamma[k]),
            twelve_node_log_ratio=float(quad_log[k]), quadrature_bias=float(quad_log[k]-loggamma[k]),
            representation_tail_bound=tail(length), midpoint_slope=float(midpoint[k]),
            maximum_absolute_standardized_difference=float(np.max(abs(z))),
            node_mean_D=computed[k].tolist(), standardized_differences=z.tolist()))
    need = np.array([1.424,2.087])
    assert np.max(abs(np.exp(loggamma)-need))<.002 and np.max(error)<3e-6
    # Finite difference uses log Z (includes vacuum seam mass).
    step = 2e-6
    mid_fd = (evaluate(beta,.5+step,cases,8,46)[:,0]-
              evaluate(beta,.5-step,cases,8,46)[:,0])/(4*step)
    assert np.max(abs(mid_fd-midpoint))<2e-8
    # Fixed physical length ell=g²=1, t=2, hence tau=1/4.
    scaling = []
    for L in [2,4,6,8]:
        b = 4.*L**2
        slope = evaluate(b,.5,[(L,2*L)],7,72)[0,1]
        scaling.append([L,float(b*slope/L)])
    limit = continuum(.25)
    assert abs(scaling[-1][1]-limit)<abs(scaling[0][1]-limit)
    return dict(cutoff=cut, angular_order=60, alternate_cutoff=10, alternate_order=42,
        max_logZ_and_slope_changes=error.tolist(), nodes=nodes.tolist(), control=rows,
        fixed_length_t2=scaling, fixed_length_t2_limit=limit,
        large_time_scaled_coefficient=exp(3*6.)*continuum(6.))
if __name__ == "__main__":
    print(json.dumps(main(),indent=2,allow_nan=False))
