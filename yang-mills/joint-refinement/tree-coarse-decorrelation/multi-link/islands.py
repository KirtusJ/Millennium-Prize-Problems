"""Exact signed two-link Wilson integrals for the side-ten shape at centre exteriors."""
import argparse
from fractions import Fraction as F
from functools import lru_cache
import json
from math import ceil, comb, floor, lcm
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/"shape-trial"))
from shape_trial import Shape

BETA = F("3.493705679")
ROOT = (0,0,0,0)
TOP = (0,0,0,4)
ZERO = (0,0,0,0)
BASIS = ((0,1,0,0),(0,0,1,0),(0,0,0,1))


def add(a,b):
    return tuple(x+y for x,y in zip(a,b))


def scale(n,a):
    return tuple(n*x for x in a)


def mul(a,b):
    s,x,y,z=a
    t,i,j,k=b
    return (s*t-x*i-y*j-z*k,s*i+x*t-y*k+z*j,
            s*j+y*t-z*i+x*k,s*k+z*t-x*j+y*i)


def linear(op,a,b,aa,bb):
    if op==2:
        return (a[0],-a[1],-a[2],-a[3])
    if op==3:
        return (0,*a[1:])
    return add(scale(aa,a),scale(bb,b))


def jets(shape, background, marked, cosine, sine):
    """Integer quaternion jet with one common denominator per expression node."""
    rows=[]
    for op,left,right,_,_ in shape.rows.tolist():
        if op==0:
            key=tuple(shape.keys[left])
            sign=background(key)
            if key==marked:
                denom=lcm(cosine.denominator,sine.denominator)
                v=(int(denom*cosine)*sign,int(denom*sine)*sign,0,0)
            else:
                denom,v=1,(sign,0,0,0)
            grad={(left,i):mul(v,b) for i,b in enumerate(BASIS)}
            rows.append((denom,v,scale(-3,v),grad))
            continue
        da,a,la,ga=rows[left]
        db,b,lb,gb=rows[right]
        if op==1:
            d=da*db
            v=mul(a,b)
            lap=add(mul(la,b),mul(a,lb))
            grad={k:mul(u,b) for k,u in ga.items()}
            for k,u in gb.items():
                grad[k]=add(grad.get(k,ZERO),mul(a,u))
                if k in ga:
                    lap=add(lap,scale(2,mul(ga[k],u)))
        elif op in (2,3):
            d=da
            v=linear(op,a,ZERO,1,0)
            lap=linear(op,la,ZERO,1,0)
            grad={k:linear(op,u,ZERO,1,0) for k,u in ga.items()}
        else:
            common=lcm(da,db)
            aa=common//da
            bb=(1 if op==4 else -1)*common//db
            d=2*common if op==4 else common
            v=linear(op,a,b,aa,bb)
            lap=linear(op,la,lb,aa,bb)
            grad={k:linear(op,ga.get(k,ZERO),gb.get(k,ZERO),aa,bb) for k in ga.keys()|gb.keys()}
        # Zero derivatives can be discarded before the next quaternion product.
        rows.append((d,v,lap,{k:u for k,u in grad.items() if any(u)}))
    den,v,lap,grad=rows[-1]
    assert all(i==0 or u[0]==0 for (_,i),u in grad.items())
    deriv={tuple(shape.keys[e]):F(u[0],den) for (e,i),u in grad.items() if i==0 and u[0]}
    return F(v[0],den),F(lap[0],den),deriv


def flat(key):
    return 1


def striped(key):
    axis,x,y,z=key
    # A single central time slice; temporal neighbours and temporal transports are identities.
    return -1 if axis==0 and z==0 and y%4 in (1,2) else 1


def step(x,i,k=1):
    return tuple((a+(k if j==i else 0))%10 for j,a in enumerate(x))


def face(i,j,x):
    return [((i,*x),1),((j,*step(x,i)),1),((i,*step(x,j)),-1),((j,*x),-1)]


def incident(key):
    axis,*site=key
    x=tuple(site)
    for other in range(3):
        if other==axis:
            continue
        i,j=sorted((axis,other))
        for y in (x,step(x,other,-1)):
            yield face(i,j,y)


def face_sign(word,background):
    v=1
    for key,_ in word:
        v*=background(key)
    return v


def force(background,marked,sine):
    """Full conditional drift in the Cartan frame, including both temporal faces."""
    result={marked:-2*background(marked)*sine}
    for word in incident(marked):
        sign=face_sign(word,background)
        orient=dict(word)[marked]
        for edge,inc in word:
            result[edge]=result.get(edge,F(0))-sign*orient*inc*sine
    return result


def kappa(background,marked):
    return BETA*(2*background(marked)+sum(face_sign(w,background) for w in incident(marked)))


def values(shape,background,marked,x,y):
    _,lap,grad=jets(shape,background,marked,x,y)
    score=force(background,marked,y)
    D=lap+BETA*sum(v*score.get(e,0) for e,v in grad.items())
    energy=sum((v*v for v in grad.values()),F(0))
    return D,energy


def interpolate(samples):
    # Newton divided differences, accumulated in the power basis.
    nodes=[x for x,_ in samples]
    diffs=[v for _,v in samples]
    poly=[F(0)]*len(diffs)
    basis=[F(1)]
    for j in range(len(nodes)):
        for i,v in enumerate(basis):
            poly[i]+=v*diffs[0]
        diffs=[(b-a)/(nodes[i+j+1]-nodes[i]) for i,(a,b) in enumerate(zip(diffs,diffs[1:]))]
        basis=[a-nodes[j]*b for a,b in zip([0,*basis],[*basis,0])]
    while len(poly)>1 and not poly[-1]:
        poly.pop()
    return poly


def square(p):
    out=[F(0)]*(2*len(p)-1)
    for i,a in enumerate(p):
        for j,b in enumerate(p):
            out[i+j]+=a*b
    return out


def rational_nodes():
    for u in (F(0),F(1),F(1,2),F(2),F(1,3),F(3),F(2,3),F(3,2),
              F(1,4),F(4),F(3,4),F(4,3),F(2,5),F(5,2)):
        yield (1-u*u)/(1+u*u),2*u/(1+u*u)


@lru_cache(None)
def moment_ratios(k,max_degree):
    """Common rational numerator sums for E[x^j exp(kx)] plus a rigorous absolute tail."""
    raw=[F(0)]*(max_degree+1)
    # On S3, Haar moment 2j is Catalan(j)/4^j.
    max_t=144
    even=[F(comb(2*j,j),(j+1)*4**j) for j in range((max_t+max_degree)//2+1)]
    coeff=F(1)
    for t in range(max_t+1):
        for j in range(t%2,max_degree+1,2):
            raw[j]+=coeff*even[(t+j)//2]
        coeff*=k/(t+1)
    assert abs(k)<max_t+2
    tail=abs(coeff)/(1-abs(k)/(max_t+2))
    return raw,tail


def expectation(p,raw,tail):
    assert raw[0] > tail and len(raw) >= len(p)
    mid=sum(a*b for a,b in zip(p,raw))
    error=sum(abs(a) for a in p)*tail
    vals=[n/d for n in (mid-error,mid+error) for d in (raw[0]-tail,raw[0]+tail)]
    return min(vals),max(vals)


def plus(x,y):
    return x[0]+y[0],x[1]+y[1]


def times(x,y):
    corners=[a*b for a in x for b in y]
    return min(corners),max(corners)


def compact(interval):
    scale=10**10
    return [floor(interval[0]*scale)/scale,ceil(interval[1]*scale)/scale]


def fibre(shape,background,key,D0):
    pts=list(rational_nodes())
    obs=[values(shape,background,key,x,y) for x,y in pts]
    # Each value of D is full-generator Dg with only that link perturbed.
    f=interpolate([(x,d-D0) for (x,_),(d,b) in zip(pts[:8],obs[:8])])
    H=interpolate([(x,b) for (x,_),(d,b) in zip(pts[:13],obs[:13])])
    assert all(sum(a*x**i for i,a in enumerate(f))==d-D0 and
               sum(a*x**i for i,a in enumerate(H))==b for (x,_),(d,b) in zip(pts,obs))
    k=kappa(background,key)
    raw,tail=moment_ratios(k,max(2*len(f)-2,len(H)-1))
    def enclosure(poly):
        low,high=expectation(poly,raw,tail)
        digits=10**18
        return F(floor(low*digits),digits),F(ceil(high*digits),digits)
    moments=(enclosure(f),enclosure(square(f)),enclosure(H))
    details=dict(link=list(map(int,key)),tilt=str(k),drift_increment=list(map(str,f)),
                 gradient_square=list(map(str,H)))
    return moments,details


def combine(D0,left,right):
    means,seconds,energies=zip(left,right)
    B=plus(*energies)
    second=plus(*seconds)
    second=plus(second,times((2*D0,2*D0),plus(*means)))
    second=plus(second,times((2,2),times(*means)))
    A=plus(second,(D0*D0,D0*D0))
    gain=plus(times((256,256),B),(-A[1],-A[0]))
    return B,A,gain


def certificate(shape,background):
    D0,B0=values(shape,background,ROOT,F(1),F(0))
    assert B0==0
    left,left_detail=fibre(shape,background,ROOT,D0)
    right,right_detail=fibre(shape,background,TOP,D0)
    B,A,gain=combine(D0,left,right)
    assert gain[0]*gain[1]>0
    return dict(central_drift=str(D0),fibres=[left_detail,right_detail],B=compact(B),A=compact(A),
                signed_defect=compact(gain),sign=int(gain[0]>0)*2-1)


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("library",type=Path)
    p.add_argument("output",type=Path)
    a=p.parse_args()
    if a.output.exists():
        p.error("Choose a fresh output")
    shape=Shape(2,a.library)
    result={bg.__name__:certificate(shape,bg) for bg in (flat,striped)}
    for name,data in result.items():
        print(name,data["signed_defect"],flush=True)
    with a.output.open("x",encoding="utf8") as f:
        json.dump(result,f,indent=2)
        f.write("\n")
