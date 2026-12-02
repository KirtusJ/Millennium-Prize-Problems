"""Transverse alias compression and positive rational vacuum-precision controls."""
from itertools import product
from math import ceil, cosh, exp, floor, log, pi, sqrt
import json
import numpy as np


def alias(p):
    terms, lam = [], []
    for shift in product((0,1), repeat=3):
        angle = np.asarray(p)+pi*np.array(shift)
        d = np.exp(1j*angle)-1
        _,_,vh = np.linalg.svd(d.conj()[None,:],full_matrices=True)
        transverse = vh.conj().T[:,1:]
        assert max(abs(d.conj()@transverse))<1e-14
        terms.append((1+np.exp(1j*angle))[:,None]*transverse)
        lam.extend([float(np.vdot(d,d).real)]*2)
    block = np.column_stack(terms)
    _,sv,vh = np.linalg.svd(block,full_matrices=True)
    rank = int(np.count_nonzero(sv>1e-12))
    kernel = vh.conj().T[:,rank:]
    lam = np.asarray(lam)
    mag = kernel.conj().T@(lam[:,None]*kernel)
    vac = kernel.conj().T@(np.sqrt(lam*(lam+4))[:,None]*kernel)
    d,e = np.linalg.eigh(mag)
    inv = (e/np.sqrt(d))@e.conj().T
    eig = np.linalg.eigvalsh(inv@vac@inv)
    high,low = sqrt(1+4/(4+3/16)),sqrt(1+4/(8-3/16))
    assert np.count_nonzero(eig>=high-1e-12)>=3 and np.count_nonzero(eig<=low+1e-12)>=3
    return [rank,float(eig[2]),float(eig[-3])]


def rational(n):
    lam_min = 4*np.sin(pi/n)**2
    smallest = lam_min*(lam_min+4)
    largest = 192
    h = min(1., pi*pi/(6*log(n+2)))
    radius = 6*log(n+2)
    first = floor((.5*log(smallest)-radius)/h)
    last = ceil((.5*log(largest)+radius)/h)
    grid = h*np.arange(first,last+1)
    x = np.geomspace(smallest,largest,401)
    precision = (2*h/pi)*np.sum(x[:,None]*np.exp(grid)/(x[:,None]+np.exp(2*grid)),axis=1)
    err = float(np.max(abs(precision/np.sqrt(x)-1)))
    bound = 4*exp(-pi*pi/h)/(1-exp(-pi*pi/h))+4*h*exp(-radius)/(pi*(1-exp(-h)))
    assert err<=bound+2e-15
    return [n,len(grid),err,bound]


if __name__=="__main__":
    blocks=[alias(p) for p in ((.125,.19,.245),(.2,.2,.2),(.25,.125,.25))]
    grids=[rational(n) for n in (16,64,256,1024)]
    print(json.dumps(dict(alias_rows=blocks,rational_rows=grids),indent=2))
