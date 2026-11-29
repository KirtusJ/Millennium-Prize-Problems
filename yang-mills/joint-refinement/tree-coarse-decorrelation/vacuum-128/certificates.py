"""Exact rational checks for the flat fibre and Wilson purity floor; diagnostic Gram thresholds."""
from fractions import Fraction as F
from pathlib import Path
import itertools
import json
import math
import sys
import numpy as np

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/"shape-trial"))
from occupation import haar_interval


def incidence(p):
    x,y,z=p
    return {(0,x,y,z):1,(1,x+1,y,z):1,(0,x,y+1,z):-1,(1,x,y,z):-1}


def average_incidence(offset):
    result={}
    for x,y,z in itertools.product(range(3),repeat=3):
        w=F(2**sum(i==1 for i in (x,y,z)),64)
        for key,value in incidence((x,y,z+offset)).items():
            result[key]=result.get(key,0)+w*value
    return result


def flat_fibre():
    a,b,d=average_incidence(0),average_incidence(2),incidence((0,0,0))
    def dot(x,y):
        return sum(v*y.get(k,0) for k,v in x.items())
    aa,bb,ab,dd=dot(a,a),dot(b,b),dot(a,b),dot(d,d)
    assert (aa,bb,ab,dd,dot(a,d),dot(b,d))==(F(9,128),F(9,128),F(3,256),4,0,0)
    alpha=F(1,64)
    ratio=(bb-ab**2/aa)**2/(alpha**2*(aa+4*alpha**2*dd))
    assert ratio>256
    print("Flat exterior Hessian/gradient lower coefficient",ratio,float(ratio))


def certified_floor(n,beta):
    V=n**3
    d=3*V
    k=n*n*(n//2)
    a_lower,a_upper=haar_interval(beta)
    pi=F(V-1,d)
    _,tree_upper=haar_interval(beta/pi)
    # Lower bound for rho=a'/a and log(a), using positive series.
    term=F(1)
    deriv=F(0)
    for j in range(1,25):
        term*=beta**2/(4*j*(j+1))
        deriv+=2*j*term/beta
    z=(a_lower-1)/(a_lower+1)
    log_lower=2*sum(z**j/j for j in range(1,24,2))
    def down(x):
        return F(math.floor(10**6*x),10**6)
    rho,u=down(deriv/a_upper),down(log_lower/(3*beta))
    # log(1+x)>=x-x²/(2(1-2s)²) for |x|<=2s, log(1+y)<=y for y>=0.
    s=F(1,64)
    h=down(4*s*u-(4/(1-2*s)**2+1/rho**4)*s**2)
    assert h>0
    gain=(1+h)**k
    lower=a_lower**d*gain/tree_upper**(V-1)
    logl=d*math.log10(float(a_lower))-(V-1)*math.log10(float(tree_upper))+k*math.log10(1+float(h))
    print("N, packing, occupation multiplicative gain, log10 occupation floor",n,k,float(gain),logl)
    for m in (n,2*n):
        exponent=math.ceil(-2*m/(2*m-1)*logl)
        # Fast exact rational enclosure: first round the occupation lower bound down to
        # six significant decimal digits, then verify the claimed power by integer arithmetic.
        scale=10**(math.ceil(-logl)+6)
        l=F(math.floor(lower*scale),scale)
        assert l>0 and 10**(exponent*(2*m-1))*l**(2*m)>1
        print("M, certified purity >10^(-k)",m,exponent)


def signed_thresholds():
    data=json.loads((HERE.parent/"shape-trial/results.json").read_bytes())
    c=1/128
    def moments(run):
        q,s,a,*_=np.mean(run["batches"],axis=0)
        d=c*s+c*c*a
        det=c*c*(q*a-(s/2)**2)
        assert det>=0
        return d,(math.sqrt(d*d+4*det)-d)/2
    for selected,fresh in zip(data["selection"],data["confirmation"]):
        runs=selected["runs"]
        fmax=max(moments(r)[1] for r in runs[:2])
        gain=min(-moments(r)[0] for r in [*runs[2:],fresh["run"]])
        # For p>1/2, s/p=(1-sqrt(2p-1))/(2p).
        lo,hi=0.5,1.
        for _ in range(52):
            mid=(lo+hi)/2
            if mid*gain>(1-math.sqrt(2*mid-1))/2*fmax:
                hi=mid
            else:
                lo=mid
        print("N, worst raw gain/F, descriptive purity threshold",runs[0]["N"],gain/fmax,hi)
    # Direct spectral tests include singular G and differences with either sign.
    rng=np.random.default_rng(28549)
    H=np.array([[0.,1.],[1.,1.]])
    for i in range(1000):
        w=np.sort(rng.random(5))[::-1]
        w/=sum(w)
        v=rng.normal(size=(len(w),2))
        if i%5==0:
            v[:,1]=2*v[:,0]
        parts=v[:,:,None]*v[:,None,:]
        G=np.einsum("i,ijk->jk",w,parts)
        p=w@w
        double=np.einsum("i,ijk->jk",w*w,parts)/p
        d=float(np.trace(H@G))
        neg=(math.sqrt(max(0,d*d+4*np.linalg.det(G)))-d)/2
        assert w[0]**2*np.trace(H@parts[0])<=p*np.trace(H@double)+w[1]*neg+1e-12
    print("1000 signed spectral controls passed")


def paired_slice_control():
    # A positive half-period kernel on four states, with two nontrivial cells.
    # Counting measure is used for both slices and for the normalized step vectors.
    block=np.repeat(np.repeat(np.array([[3.,1.],[1.,1.]]),2,axis=0),2,axis=1)
    v=np.array([1.002,.998,1.003,.997])
    K=block*np.outer(v,v)+.002*np.eye(4)
    K/=np.linalg.norm(K,"fro")
    masses=(K*K).reshape(2,2,2,2).sum(axis=(1,3))
    small=np.sqrt(masses)
    step=np.repeat(np.repeat(small/2,2,axis=0),2,axis=1)
    delta=np.max(abs(np.log(K/step)))
    # Includes zero off-cell-space eigenvalues, as in the Hilbert-space formula.
    a,u=np.linalg.eigh(step)
    h=np.array([-2.,-1.,2.,3.])
    true_eig,true_vec=np.linalg.eigh(K)
    true=h@(true_vec[:,-1]**2)
    stepmean=h@(u[:,-1]**2)
    # Form a product with 32 independent spectator half-transfers of ratio .45.
    # Full spectator cells are singletons, so the relative kernel error is unchanged.
    gap=1-max(a[-2]/a[-1],.45)
    eta=np.expm1(delta)
    bound=stepmean+np.ptp(h)*eta/(gap-eta)
    ratio=.45**2
    base_purity=sum(true_eig**4)/sum(true_eig**2)**2
    purity=base_purity*((1+ratio**2)/(1+ratio)**2)**32
    assert true<=bound<0 and purity<.001
    print("Paired slices with spectators: vacuum mean, upper bound, purity",true,bound,purity)


if __name__=="__main__":
    flat_fibre()
    for n,beta in ((5,F("3.196581051")),(10,F("3.493705679"))):
        certified_floor(n,beta)
    signed_thresholds()
    paired_slice_control()
