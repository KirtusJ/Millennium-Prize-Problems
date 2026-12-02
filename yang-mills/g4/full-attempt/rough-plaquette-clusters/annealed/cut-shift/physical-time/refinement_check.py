"""Finite positive-transfer checks for a one-period spectral test and its blocking defect."""
import json
import numpy as np
from singlet_checks import bessel


def normalize(matrix):
    return matrix / np.linalg.norm(matrix, ord="fro")


def circle():
    # The class quadrature basis includes sqrt Haar weights on both endpoints.
    n = 72
    theta = np.pi*np.arange(1, n+1)/(n+1)
    haar = 2*np.sin(theta)**2/(n+1)
    modes = np.arange(1, 25)
    basis = np.sqrt(haar[:, None])*np.sin(theta[:, None]*modes)/np.sin(theta)[:, None]
    assert np.max(abs(basis.T @ basis-np.eye(len(modes)))) < 2e-14
    ratios = np.array([(bessel(int(d),4)/bessel(1,4))**3 for d in modes])
    rows = []
    for k in (2,3,4):
        slab = (basis*(ratios**k)) @ basis.T
        assert np.min(slab) > 0
        law = slab**2/np.sum(slab**2)
        s = np.linalg.svd(np.sqrt(law),compute_uv=False)
        assert abs(s[1]/s[0]-ratios[1]**k) < 5e-15
        assert abs(np.sum(s**4)-np.sum(ratios**(4*k))/np.sum(ratios**(2*k))**2) < 2e-14
        rows.append([k, float(s[1]/s[0]), float(ratios[1]**k)])
    return rows


def fibres():
    coarse = np.array([[.39,.13],[.13,.35]])
    w = np.array([[.8,.2],[.3,.7]])
    lifted_law = coarse[:,None,:,None]*w[:,:,None,None]*w[None,None,:,:]
    j = np.zeros((4,2))
    j[:2,0],j[2:,1] = np.sqrt(w[0]),np.sqrt(w[1])
    assert np.max(abs(np.sqrt(lifted_law.reshape(4,4))-j@np.sqrt(coarse)@j.T)) < 1e-15
    a = np.array([[.43,.18,.16,.13],[.18,.37,.14,.16],[.16,.14,.42,.13],[.13,.16,.13,.52]])
    law = normalize(a)**2
    joint = law.reshape(2,2,2,2)
    pair = joint.sum(axis=(1,3))
    h2 = lambda x,y: float(np.sum((np.sqrt(x)-np.sqrt(y))**2))
    defect = h2(law,lifted_law.reshape(4,4))
    split = h2(pair,coarse)
    for i in range(2):
        for l in range(2):
            split += np.sqrt(pair[i,l]*coarse[i,l])*h2(joint[i,:,l,:]/pair[i,l],np.outer(w[i],w[l]))
    assert abs(defect-split) < 1e-15
    return float(defect)


def spectator():
    v = .2
    spectator = np.array([[1+v,1-v],[1-v,1+v]])/2
    ground = np.full((2,2),.5)
    rows = []
    for m in (1,2,4,6):
        actual = independent = np.ones((1,1))
        for _ in range(m):
            actual = np.kron(actual,spectator)
            independent = np.kron(independent,ground)
        h2 = np.linalg.norm(normalize(actual)-independent,ord="fro")**2
        op = np.linalg.norm(actual-independent,ord=2)
        assert abs(h2-2*(1-(1+v*v)**(-m/2))) < 2e-14 and abs(op-v) < 3e-15
        rows.append([m,float(h2),float(op)])
    return rows


if __name__ == "__main__":
    print(json.dumps(dict(circle=circle(),fibre_defect=fibres(),spectators=spectator()),indent=2))
