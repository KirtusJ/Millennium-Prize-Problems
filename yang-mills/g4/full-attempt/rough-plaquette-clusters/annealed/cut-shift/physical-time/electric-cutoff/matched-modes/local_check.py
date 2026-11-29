"""Finite-dimensional controls of the symmetric insertion and relative gap comparison."""
import json
import numpy as np


def slab():
    rng = np.random.default_rng(243)
    points = np.linspace(-1., 1., 8)
    t = np.exp(-3*(points[:, None]-points[None, :])**2)
    t *= np.exp(-(points[:, None]**2+points[None, :]**2)/4)
    eigen, vec = np.linalg.eigh(t)
    vacuum = abs(vec[:, -1])
    t /= eigen[-1]
    step = t*vacuum[None, :]/vacuum[:, None]
    nu = vacuum**2
    assert eigen.min() > 0 and np.allclose(step.sum(axis=1), 1)
    joint = np.einsum('a,ab,bc->abc', nu, step, step)
    edge = (points[:, None]-points[None, :])**2
    middle = 4*points**2
    marked = edge[:, :, None]+middle[None, :, None]+edge[None, :, :]
    half = np.exp(edge/8)*t
    kernel = (half*np.exp(middle/8)) @ half.T
    bound = np.linalg.eigvalsh(kernel)[-1]
    roots = []
    for n in (2, 8, 32):
        repeated = np.trace(np.linalg.matrix_power(kernel, n))
        baseline = np.trace(np.linalg.matrix_power(t, 2*n))
        roots.append(float((repeated/baseline)**(1/n)))
    assert abs(roots[-1]-bound) < 1e-6
    worst = 0.
    for k in (1, 2, 8, 32):
        g = rng.normal(size=8)+1j*rng.normal(size=8)
        g /= np.sqrt(np.dot(nu, abs(g)**2))
        f = np.linalg.matrix_power(step, k) @ g
        a, v, b = f[:, None, None], f[None, :, None], f[None, None, :]
        cost = abs(v-a)**2+abs(b-v)**2
        slack = 2*(a.conj()*b).real+cost-abs(v)**2
        assert np.allclose(slack, abs(a+b-v)**2)
        assert np.sum(joint*cost) <= 4/(2*k+1)
        for z in (1., 2., 4., 6.):
            event = joint*(marked > z)
            cross = abs(np.sum(event*a.conj()*b))
            assert cross <= np.exp(-z/8)*bound
            mass = np.sum(event*abs(v)**2)
            worst = max(worst, mass/(2*np.exp(-z/8)*bound+4/(2*k+1)))
    assert worst < 1
    return dict(symmetric_insertion_norm=bound, trace_roots=roots, maximum_event_ratio=worst)


def relative_gap():
    # Two excited directions, one almost conserved. The unit vacuum is an
    # independent third direction. Choose a rank-one score saturating its
    # form cost in the slow direction up to a fixed factor.
    rows = []
    for energy in (1e-13, 1e-8, 1e-4, .001):
        k = 32
        rates = np.array([energy, 1.2])
        form = -np.expm1(-rates)
        score = np.array([np.sqrt(1.5*form[0]), np.sqrt(1-1.5*form[0])])
        cost = np.sum(score**2/form)
        assert k >= 4*cost
        deficit = -np.expm1(-k*rates)
        retained = np.array([-score[1], score[0]])
        restricted = np.dot(retained**2, deficit)
        ratio = restricted/deficit[0]
        assert 1 <= ratio <= 1+4*cost/k
        rows.append(dict(energy=energy, form_cost=cost, relative_deficit=ratio))
    return rows


def semigroup():
    rng = np.random.default_rng(6801)
    # Work on the vacuum complement. An orthogonal unit vacuum can be adjoined.
    coarse, score, _ = np.split(np.linalg.qr(rng.normal(size=(8, 8)))[0], [3, 5], axis=1)
    u = np.array([.9999, .993, .96, .8, .65, .2, .04, .005])
    p = score @ score.T
    q = np.eye(8)-coarse @ coarse.T
    form_cost = np.linalg.eigvalsh(score.T @ (score/(1-u[:, None])))[-1]
    errors = []
    for k in (1, 4, 16, 64):
        s = (u**k)[:, None]*coarse
        d = coarse.T @ s
        d2 = s.T @ s
        via_score = s.T @ p @ s
        via_remaining = s.T @ (q-p) @ s
        err = np.linalg.norm(d2-d@d-via_score-via_remaining)
        assert err < 1e-12
        ceiling = form_cost*(np.eye(3)-d2)/(2*k)
        assert np.linalg.eigvalsh(ceiling-via_score).min() >= -1e-12
        assert np.linalg.eigvalsh(via_remaining).min() >= -1e-12
        errors.append(float(err))
    return dict(noncommuting_projector_residual=max(errors))


if __name__ == "__main__":
    print(json.dumps(dict(slab=slab(), rayleigh=relative_gap(), semigroup=semigroup()), indent=2))
