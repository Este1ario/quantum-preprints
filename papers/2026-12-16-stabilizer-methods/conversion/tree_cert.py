"""Rational enclosures. Standard library only. No native logarithm in assertions."""
from fractions import Fraction as F
from math import isqrt

def ln_small(x):
    assert 1<=x<=2
    z=(x-1)/(x+1)
    t=2*sum(z**j/j for j in range(1,58,2))
    return t,t+2*z**59/(59*(1-z*z))
l2,u2=ln_small(F(2))
def ln(x):
    assert x>0
    k=0
    while x<1:
        x*=2
        k-=1
    while x>2:
        x/=2
        k+=1
    a,b=ln_small(x)
    return a+min(k*l2,k*u2),b+max(k*l2,k*u2)
def H(x):
    a,b=ln(x)
    c,d=ln(1-x)
    return -x*b-(1-x)*d,-x*a-(1-x)*c
def show(name,x):
    m=10**16
    a=x[0]*m//1
    assert 0<=x[0]<=x[1]<F(a+1,m)
    print(name,f'[{a//m}.{a%m:016d},{(a+1)//m}.{(a+1)%m:016d}]')

if not __debug__:raise RuntimeError("assertions required")
d=10**32
y=isqrt(2*d*d)
f=(F(1,2)+F(y,4*d),F(1,2)+F(y+1,4*d))
g=F(9,16)
def root(z,k):
    lo,hi=F(0),F(1)
    for _ in range(104):
        mid=(lo+hi)/2
        if mid**k<z:lo=mid
        else:hi=mid
    return lo,hi
def bound(name,lo,hi):
    show(name,(lo,hi))
    return lo,hi
a=bound("a",root(f[0]**4/g,3)[0],root(f[1]**4/g,3)[1])
for q,p,name in [(1,1,'one reveal'),(2,1,'positive Choi'),(2,2,'operation tree')]:
    w=(root(a[0],p)[0],root(a[1],p)[1])
    assert q*w[0]>q-1
    b=bound("b "+name,(q*w[1]-q+1)**(-p),(q*w[0]-q+1)**(-p))
    l=ln(a[0]*b[0]/f[1])[0]/ln(b[1]**3/g)[1]
    u=ln(a[1]*b[1]/f[0])[1]/ln(b[0]**3/g)[0]
    if q==1:
        assert l<=F(1,4)<=u
    else:
        assert u<(F('.257056') if p==2 else F('.257120'))
        bound("rate "+name,l,u)
        bound("inverse "+name,1/u,1/l)
