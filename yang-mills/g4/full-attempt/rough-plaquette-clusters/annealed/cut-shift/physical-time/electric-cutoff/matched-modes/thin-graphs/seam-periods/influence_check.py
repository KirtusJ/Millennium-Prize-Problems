"""Four-dimensional incidence, conditional TV and collective quadratic checks."""
from collections import defaultdict, deque
from itertools import product
from math import atan, cos, erf, exp, log, pi, sin, sqrt, tan, tanh
import json
import numpy as np

def incidence(side=4, h=3):
    periods=(side,side,side,2*h)
    def step(x,i):
        return tuple((v+int(j==i))%periods[j] for j,v in enumerate(x))
    neighbors=defaultdict(set)
    for x in product(*(range(s) for s in periods)):
        for i in range(4):
            for j in range(i):
                face={(x,i),(step(x,i),j),(step(x,j),i),(x,j)}
                for edge in face:
                    neighbors[edge].update(face-{edge})
    assert all(len(other)==18 for other in neighbors.values())
    target={e for e in neighbors if e[0][3]==h and e[1]!=3}
    distance={e:0 for e in target}
    queue=deque(target)
    while queue:
        e=queue.popleft()
        for v in neighbors[e]:
            if v not in distance:
                distance[v]=distance[e]+1
                queue.append(v)
    source=((0,0,0,0),0)
    near=min(distance[e] for e in neighbors[source])
    assert distance[source]==h and near==h-1
    return dict(periods=periods,degree=18,distance=distance[source],staple_distance=near)

def sphere_tv(kappa,b):
    # Equal concentrations and center separation d. The exact separating plane
    # cuts a uniform S² direction whose first coordinate is uniform in [-1,1].
    d=b/sqrt(kappa)
    out=0.
    mass=0.
    nodes,w=np.polynomial.legendre.leggauss(80)
    for left,right in [(0,d/2),(d/2,pi-d/2),(pi-d/2,pi)]:
        theta=left+(1+nodes)*(right-left)/2
        prob=w*(right-left)/2*np.sin(theta)**2*np.exp(kappa*(np.cos(theta)-1))
        out += np.dot(prob,np.clip(tan(d/2)/np.tan(theta),-1,1))
        mass += prob.sum()
    return float(out/mass)

def main():
    c=1/(6*sqrt(2))
    avg=2/pi*(atan(c)+c/(1+c*c))
    # Independent radial integral against the standard three-dimensional Maxwell law.
    z,w=np.polynomial.legendre.leggauss(64)
    rr=(z+1)*6
    mass=w*6*sqrt(2/pi)*rr**2*np.exp(-rr**2/2)
    tv=np.array([erf(r/12) for r in rr])
    assert abs(float(mass@tv)-avg)<2e-13
    assert 18*(mass@(tv*tv))<3/(2*pi)<.5
    sequence=[(k,sphere_tv(k,1.)) for k in [16,64,256,1024]]
    limit=erf(1/(2*sqrt(2)))
    assert abs(sequence[-1][1]-limit)<.001
    strong_rate=-log(18*tanh(.04))
    assert strong_rate>.328
    return dict(geometry=[incidence(3),incidence(4)],regulator_gap_at_beta_004=strong_rate,
        weak_limit_row_mean=18*avg,weak_limit_row_square=float(18*mass@(tv*tv)),
        unit_displacement_sphere_tv=sequence,unit_displacement_gaussian_tv=limit,
        transverse_mean_update=[(n,1-4*sin(pi/n)**2/6) for n in [8,16,32,64,128]])
if __name__=="__main__":
    print(json.dumps(main(),indent=2,allow_nan=False))
