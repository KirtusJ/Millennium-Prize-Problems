"""Bounded numerical controls for the local Wilson representation estimates."""
from math import cosh, exp, expm1, lgamma, log, pi, sinh, sqrt
import json
import numpy as np


def rotated_links(rng, count):
    q = rng.normal(size=(count, 4))
    q /= np.linalg.norm(q, axis=1)[:, None]
    a,b,c,d = q.T
    out = np.empty((count, 2, 2), dtype=complex)
    out[:,0,0], out[:,0,1] = a+1j*b, c+1j*d
    out[:,1,0], out[:,1,1] = -c+1j*d, a-1j*b
    return out


def continued_plaquettes():
    rng = np.random.default_rng(290611)
    u = .41
    sample = 128
    raw = rotated_links(rng, 4*sample).reshape(4, sample, 2, 2)
    axes = rng.normal(size=(4, sample, 3))
    axes /= np.linalg.norm(axes, axis=-1)[:,:,None]
    b,c,d = axes.transpose(2,0,1)
    x = np.empty_like(raw)
    x[:,:,0,0], x[:,:,0,1] = 1j*b, c+1j*d
    x[:,:,1,0], x[:,:,1,1] = -c+1j*d, -1j*b
    continued = (np.eye(2)*cosh(u)+1j*x*sinh(u)) @ raw
    def trace(links):
        mat = links[0]@links[1]@np.linalg.inv(links[2])@np.linalg.inv(links[3])
        return np.trace(mat,axis1=-2,axis2=-1)/2
    baseline = trace(raw)
    rows = []
    for mask in range(1,16):
        active = np.array([bool(mask & (1<<j)) for j in range(4)])
        observed = trace(np.where(active[:,None,None,None],continued,raw))
        error = np.max(abs((observed-baseline).real))
        bound = cosh(int(sum(active))*u)-1
        assert error <= bound+1e-13
        rows.append(float(error/bound))
    # Inverse and Hermitian adjoint differ on the continued group.
    assert np.max(abs(np.linalg.inv(continued[0])-continued[0].conj().transpose(0,2,1)))>.1
    return dict(plaquettes=15*sample,largest_fraction=max(rows))


def multipliers():
    u = .5
    for n in (0,1,2,4,9,17,40):
        weights = np.arange(-n,n+1,2)
        direct = np.mean(np.exp(u*weights))
        formula = sinh((n+1)*u)/((n+1)*sinh(u))
        assert abs(direct/formula-1)<2e-15
        assert formula >= cosh(u*sqrt(n*(n+2)/3))-1e-12
    b = cosh(.5)-1+(cosh(2)-1)/2
    joint = exp(b)*sinh(.5)/.5*8/sinh(8)
    assert joint<.026 and 144*joint**2 < .1
    return dict(joint_uniform=joint,cluster_count_ratio=144*joint**2,
                general_group=exp(b)/cosh(8))


def poly(x, beta, m):
    s = beta/2
    term = np.ones_like(x)
    total = term.copy()
    for degree in range(1,m+1):
        term *= s*(1+x)/degree
        total += term
    return exp(-s)*total


def action_and_circle():
    x = np.linspace(-1,1,2001)
    rows = []
    for beta,m in ((2.3,5),(4.,9),(8.,14)):
        p = poly(x,beta,m)
        ratios = p/np.exp(.5*beta*x)
        tail = 1-sum(exp(-beta+j*log(beta)-lgamma(j+1)) for j in range(m+1))
        assert min(ratios)>=1-tail-2e-14 and max(ratios)<=1+1e-14
        # Exact character coefficients up to quadrature precision on a spatial circle.
        theta = pi*np.arange(1,161)/161
        h = 2*np.sin(theta)**2/161
        a = np.cos(theta)
        labels = np.arange(0,2*m+5)
        chars = np.sin(theta[:,None]*(labels+1))/np.sin(theta)[:,None]
        original = (h*np.exp(beta*a))@chars/(labels+1)
        finite = (h*poly(a,beta,m)**2)@chars/(labels+1)
        assert np.min(finite)>-1e-12 and max(abs(finite[2*m+1:]))<1e-12
        # Compare all scalar spin ratios. The spatial circle has three serial links.
        exact = (original/original[0])**3
        trunc = (finite/finite[0])**3
        tau = -expm1(6*np.log1p(-tail))
        assert max(abs(exact-trunc))<=2*tau/(1-tau)
        rows.append(dict(beta=beta,degree=m,relative_tail=tail,exact=exact[1],finite=trunc[1]))
    return rows


def matched_schedule():
    rows = []
    for n in (16,64,256,1024,4096,16384):
        # One illustrative matched trajectory with a fixed bare-coupling offset.
        beta = 2.3+11/(3*pi*pi)*log(n/16)
        m = int(np.ceil(9*log(n+2)))
        j = m+1
        log_tail = -j*log(j/beta)+j-beta
        log_error = log(12)+4*log(n)+log_tail
        assert log_error < -2*log(n)
        rows.append([n,beta,m,log_error])
    return rows


if __name__ == "__main__":
    print(json.dumps(dict(continuation=continued_plaquettes(),multipliers=multipliers(),
                          circle=action_and_circle(),matched=matched_schedule()),indent=2))
