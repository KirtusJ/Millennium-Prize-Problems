"""Open-box tree Hessian, SU(2) Taylor remainder, and periodic Villain insertions."""
from itertools import combinations, product
import json
import math
import os
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["OMP_NUM_THREADS"] = "1"
import numpy as np


def step(x, i):
    return tuple(v + (j == i) for j, v in enumerate(x))


def multiply(a, b):
    return np.r_[a[0]*b[0]-a[1:]@b[1:], a[0]*b[1:]+b[0]*a[1:]+np.cross(a[1:], b[1:])]


def unit_quaternion(v):
    r = np.linalg.norm(v)
    return np.r_[math.cos(r), np.sinc(r/np.pi)*v]


def box(side):
    sites = list(product(range(side), repeat=4))
    links = [(x,i) for x in sites for i in range(4) if x[i]+1 < side]
    index = {e:j for j,e in enumerate(links)}
    faces = [(x,i,j) for x in sites for i,j in combinations(range(4),2)
             if max(x[i],x[j])+1 < side]
    d = np.zeros((len(faces),len(links)))
    words = []
    for row,(x,i,j) in enumerate(faces):
        word = [(index[x,i],1),(index[step(x,i),j],1),(index[step(x,j),i],-1),(index[x,j],-1)]
        for edge,s in word:
            d[row,edge] = s
        words.append(word)
    # Canonical paths move in coordinate order. The last nonzero coordinate is the parent edge.
    tree = set()
    for v in sites[1:]:
        i = max(j for j,c in enumerate(v) if c)
        x = list(v)
        x[i] -= 1
        tree.add(index[tuple(x),i])
    free = sorted(set(range(len(links))) - tree)
    a = d[:,free]
    assert np.linalg.matrix_rank(a) == len(free) == len(links)-len(sites)+1
    proj = a @ np.linalg.solve(a.T@a, a.T)
    # The incidence matrix has exact gradient null modes. Separate those from
    # its nonzero singular values before forming the independent full projector.
    singular = np.linalg.svd(d, compute_uv=False)
    assert singular[len(free)-1] > 0.1 and singular[len(free)] < 1e-12
    err = np.max(abs(proj - d@np.linalg.pinv(d,rcond=1e-12)))
    assert err < 1e-11 and np.max(abs(proj@proj-proj))<1e-11
    rng = np.random.default_rng(301+side)
    X = np.zeros((len(links),3))
    z = rng.normal(size=(len(faces),3))
    X[free] = np.linalg.lstsq(a,z,rcond=None)[0]
    f = d@X
    quadratic = np.sum(f*f)/2
    observations = []
    for beta in [1e3,1e5,1e7]:
        rot = [unit_quaternion(x/math.sqrt(beta)) for x in X]
        action = 0.0
        error = 0.0
        for row,word in enumerate(words):
            g = np.array([1.,0.,0.,0.])
            for edge,sign in word:
                u = rot[edge]
                g = multiply(g, np.r_[u[0],sign*u[1:]])
            # 1-g0 = |g-1|^2/2, stable at large beta.
            action += beta*((g[0]-1)**2+g[1:]@g[1:])/2
            error = max(error,np.linalg.norm(math.sqrt(beta)*g[1:]-f[row]))
        observations.append([beta,abs(action-quadratic),error])
    assert all(b[2]<0.2*a[2] for a,b in zip(observations,observations[1:]))
    assert observations[-1][1] < 0.002*quadratic
    return dict(side=side,vertices=len(sites),links=len(links),faces=len(faces),rank=len(free),
                projector_error=float(err),su2_action_and_curvature_errors=observations)


def flux():
    lengths=np.array([1.,1.,2.])
    volume=np.prod(lengths)
    e2=2*math.pi
    t=0.037
    sectors=np.arange(-28,29)
    b=2*math.pi*sectors/(lengths[0]*lengths[1])
    weights=np.exp(-volume*b*b/(2*e2))
    phi=np.sum(weights*np.cos(t*volume*b))/np.sum(weights)
    rows=[]
    # In 3D identify two-forms with axial vectors. The exact Fourier range is transverse.
    p=np.array([2*np.pi,4*np.pi,np.pi])
    h=np.array([0.2+0.1j,0.4j,-1.])
    def transverse(v):
        # d wedge A in pseudovector form obeys v dot F=0.
        return np.eye(3)-np.outer(v.conj(),v)/(v.conj()@v)
    target=(h.conj()@transverse(1j*p)@h).real
    for n in (16,32,64,128):
        a=1/n
        v=np.expm1(1j*a*p)
        var=(h.conj()@transverse(v)@h).real
        beta=1/(a*e2)
        ns=np.rint(lengths/a).astype(int)
        harmonic=2*np.pi*sectors/(ns[0]*ns[1])
        assert np.max(abs(harmonic-a*a*b))<1e-12
        assert np.allclose(beta*np.prod(ns)*harmonic**2/2,volume*b*b/(2*e2))
        rows.append([n,var,abs(var-target)])
    assert rows[-1][2]<rows[0][2]/5 and 0<phi<1
    return dict(flux_characteristic=float(phi),projected_continuum_variance=float(target),
                lattice_variances=rows)


if __name__=='__main__':
    print(json.dumps(dict(open_boxes=[box(2),box(3)],villain=flux())))
