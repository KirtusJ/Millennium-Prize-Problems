"""Check certified bin enclosures on finite matrices and a compact-group quadrature."""
import json
import numpy as np
from singlet_checks import bessel


def singular(matrix):
    return np.linalg.svd(matrix, compute_uv=False)


def bins(a, mass, labels):
    # a is the normalized amplitude in the orthonormal counting basis.
    unweighted = a/np.sqrt(mass[:, None]*mass[None, :])
    count = int(max(labels))+1
    p = np.zeros((count, count))
    width = 0.
    for i in range(count):
        for j in range(count):
            cell = np.ix_(labels==i,labels==j)
            values = unweighted[cell]
            p[i,j] = np.sum(a[cell]**2)
            width = max(width, float(np.log(np.max(values)/np.min(values))))
    g = np.sqrt(p)
    sg = singular(g)
    q = float(sg[1]/sg[0])
    eta = float(np.tanh(width))
    bounds = [max(0.,(q-eta)/(1+eta)),min(1.,(q+eta)/(1-eta))]
    true = float(singular(a)[1]/singular(a)[0])
    assert bounds[0]-1e-13 <= true <= bounds[1]+1e-13
    # Positive mass interval error can be combined with discretization.
    eps = 1e-3
    estimate = g*(1+eps*np.cos(np.arange(g.size).reshape(g.shape)))
    error = np.maximum(abs(estimate-(1-eps)*g), abs((1+eps)*g-estimate))
    se = singular(estimate)
    radius = singular(error)[0]
    assert (se[1]-radius)/(se[0]+radius) <= q <= (se[1]+radius)/(se[0]-radius)
    return dict(cells=count,width=width,ratio=q,enclosure=bounds,true=true)


def check():
    n = 96
    theta = np.pi*np.arange(1,n+1)/(n+1)
    haar = 2*np.sin(theta)**2/(n+1)
    d = np.arange(1,25)
    characters = np.sqrt(haar[:,None])*np.sin(theta[:,None]*d)/np.sin(theta)[:,None]
    r = np.array([(bessel(int(i),4)/bessel(1,4))**3 for i in d])
    a = (characters*(r**2)) @ characters.T
    a /= np.linalg.norm(a,ord="fro")
    assert np.min(a)>0
    circle = [bins(a,haar,np.arange(n)//size) for size in (12,6,3,1)]
    assert circle[0]["enclosure"][1]<1 and abs(circle[-1]["ratio"]-r[1]**2)<1e-13
    # Exact finite-group transfer on Z2 x Z2, dropping the second sign in the bins.
    transfer = lambda r: np.array([[1+r,1-r],[1-r,1+r]])/2
    product = np.kron(transfer(.4),transfer(.11))
    product /= np.linalg.norm(product,ord="fro")
    finite = bins(product,np.full(4,.25),np.array([0,0,1,1]))
    assert abs(finite["ratio"]-.4)<1e-14
    return dict(circle_quadrature=circle,finite_group=finite)


if __name__ == "__main__":
    print(json.dumps(check(),indent=2))
