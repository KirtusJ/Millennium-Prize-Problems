"""Finite exact controls for the signed mixed fourth-cumulant reduction."""
from fractions import Fraction as F
from itertools import product


def calculate(radii,lag,twirl=False):
    axes = [tuple(sign if k == i else 0 for k in range(3))
            for i in range(3) for sign in (-1,1)]
    states = list(product(range(len(radii)),range(len(axes))))
    mass = F(1,len(states))
    rho,lam = F(2,3)**lag,F(3,5)**lag if not twirl else F(0)
    mean2 = sum(v*v for v in radii)/len(radii)
    tensor = [[F(0) for _ in range(3)] for _ in range(3)]
    products = [[F(0) for _ in range(3)] for _ in range(3)]
    cov = F(0)
    for (i,a),(j,b) in product(states, repeat=2):
        prob = mass*(rho*(i==j)+(1-rho)/len(radii))*(lam*(a==b)+(1-lam)/6)
        x = [radii[i]*v for v in axes[a]]
        y = [radii[j]*v for v in axes[b]]
        cov += prob*(mean2-radii[i]**2)*(mean2-radii[j]**2)/4
        for h,k in product(range(3), repeat=2):
            tensor[h][k] += prob*x[h]*y[k]
            products[h][k] += prob*x[h]**2*y[k]**2
    b = tensor[0][0]
    assert tensor == [[b if i==j else 0 for j in range(3)] for i in range(3)]
    cumulant = sum(products[i][j]-(mean2/3)**2-2*tensor[i][j]**2
                   for i,j in product(range(3),repeat=2))
    assert 4*cov == 6*b*b+cumulant
    return cov,b,cumulant


def run():
    out = {}
    for name,radii in [('constant',[F(1)]),('variable',[F(1),F(3,2)])]:
        a,b = (calculate(radii,t) for t in (1,2))
        twisted = calculate(radii,1,twirl=True)
        assert a[1]>b[1]>0 and twisted[1]==0 and twisted[0]==a[0]
        drop=a[0]-b[0]
        assert (drop==0) == (name=='constant')
        out[name]=dict(drop=str(drop),tensor_drop=str(6*(a[1]**2-b[1]**2)),
                       cumulant_drop=str(a[2]-b[2]),twirled_covariance=str(twisted[0]))
    return out


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    import json
    print(json.dumps(run(),indent=2))
