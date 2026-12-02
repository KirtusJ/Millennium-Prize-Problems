"""Rational enclosure for the weighted, compact-curl Maxwell trial coefficient."""
from fractions import Fraction as F
from math import factorial
import json
scale=10**13
def enclosure(lo,hi):
    return (F((lo*scale).__floor__(),scale),F((hi*scale).__ceil__(),scale))
def pair(x):
    return x if isinstance(x,tuple) else (F(x),F(x))
def add(x,y):
    a,b=pair(x);c,d=pair(y)
    return enclosure(a+c,b+d)
def neg(x):
    a,b=pair(x)
    return -b,-a
def mul(x,y):
    a,b=pair(x);c,d=pair(y)
    v=[a*c,a*d,b*c,b*d]
    return enclosure(min(v),max(v))
def inv(x):
    a,b=pair(x)
    assert a>0
    return enclosure(1/b,1/a)
def power(x,n):
    y=1
    for _ in range(n):
        y=mul(y,x)
    return y
def atan_small(x):
    partial=sum((-1)**k*x**(2*k+1)/(2*k+1) for k in range(20))
    return enclosure(partial,partial+x**41/41)
pi=add(mul(16,atan_small(F(1,5))),neg(mul(4,atan_small(F(1,239)))))
def sine(x):
    a,b=pair(x)
    mid=(a+b)/2
    s=sum((-1)**k*mid**(2*k+1)/factorial(2*k+1) for k in range(20))
    rem=mid**40/factorial(40)+(b-a)/2
    return enclosure(s-rem,s+rem)
def integrals(r):
    length=1-2*r
    i=neg(mul(sine(mul(2*r,pi)),inv(pi)))
    j=neg(mul(sine(mul(4*r,pi)),inv(mul(2,pi))))
    A=add(add(3*length/8,mul(F(-1,2),i)),mul(F(1,8),j))
    B=mul(mul(F(1,2),power(pi,2)),add(length,neg(j)))
    C=mul(mul(2,power(pi,4)),add(length,j))
    D=mul(power(pi,2),add(i,mul(F(-1,2),add(length,j))))
    return A,B,C,D
def J(r):
    a,b,c,d=integrals(r)
    return add(mul(3,mul(c,power(a,3))),
               mul(add(mul(6,power(d,2)),mul(3,power(b,2))),power(a,2)))
def bound(n):
    upper=sum(J(F(i,2*n))[1] for i in range(n))/n
    lower=sum(J(F(i,2*n))[0] for i in range(1,n+1))/n
    a,b,_,_=integrals(F(0))
    three_variance=mul(9,mul(b,power(a,3)))
    return mul((lower,upper),inv(three_variance))
if __name__=="__main__":
    lo,hi=bound(32)
    assert F(12)<lo<=hi<F(136,10)
    print(json.dumps(dict(rectangles=32,lower=str(lo),upper=str(hi),
          decimal_lower=float(lo),decimal_upper=float(hi),
          local_threshold=45,strict_trial_allowance=14),indent=2))
