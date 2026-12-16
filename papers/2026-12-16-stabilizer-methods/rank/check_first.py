"""Exact checks for the first anticommuting swap bound. Python 3.10+, no nonstandard packages."""
from fractions import Fraction as F
from math import isqrt
from itertools import product
import sys

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

def sqrtbox(x):
    scale=10**18
    a=isqrt(x.numerator*scale**2//x.denominator)
    return F(a,scale), F(a+1,scale)

def lnbox(x):
    assert F(1)<=x<=2
    w=(x-1)/(x+1)
    z=2*sum(w**j/j for j in range(1,51,2))
    return z,z+2*w**51/(51*(1-w*w))

L,U=lnbox(F(2))
def logbox(x):
    shift=0
    while x>2:
        shift+=1
        x/=2
    while x<1:
        shift-=1
        x*=2
    l,u=lnbox(x)
    return shift+l/U,shift+u/L

def constants():
    x=F(3,5)
    u=F(4,5)
    v=F(23,40)
    rate=F(1,30)
    s=F(7,125)
    Hupper=-s*logbox(s)[0]-(1-s)*logbox(1-s)[0]
    W=2*(u+x)
    lower=(2*(1-sqrtbox(F(2,5))[1])-2*x*Hupper)/W
    assert lower>F(129,1000)
    # Prove 1-log2(1+2^-A)>1/30+2(1+1/30)/(25*2.8)
    # by powering up the rational upper bound 2^-0.129 < 0.9145.
    a=F(9145,10000)
    assert a**1000 * 2**129>1
    v0=rate+2*(1+rate)/(25*W)
    assert (1+a)**v0.denominator<2**(v0.denominator-v0.numerator)
    move=1-v*x-u*sqrtbox(1-v*v)[0]
    sharp=((1-v)*rate-(1+rate)*move)/(1+v)*F(3,5)
    assert sharp>F(5208,10**6)
    assert F(2)/U>F(288,100)
    assert F(288,100)*F(12,100)**2>rate
    assert logbox(F(23,10))[0]/2>F(3,5)
    slope=logbox(F(103,38))[1]-F(65,103)/U
    assert slope<F(53,100)
    lowerErr=s*F(3,5)-(s*F(53,100))**2/(4*F(288,100))
    assert lowerErr>rate
    assert 3-2*sqrtbox(F(2))[0]<F(172,1000)
    assert 2-F(4,100)/(3*F(82,100))>F(198,100)
    assert F(32,100)*F(198,100)+F(2,75)*F(828,1000)>F(65,100)
    assert F(32,100)*F(18,100)>F(3,100)>U*rate
    assert F(2,75)*(-logbox(F(255,1000))[1])*L>F(3,100)
    print("price slack certificate",float(1-logbox(1+a)[1]-v0),"error slack",float(lowerErr-rate),"exponent >",float(sharp)-1e-14)

def symp(x,y,n):
    return (((x & (y>>n)) ^ (y & (x>>n))).bit_count() & 1)

def finite():
    total=0
    for q in range(1,6):
        m=2*q
        gs=[(1<<i) | (((1<<i)-1 | (j<<i))<<q) for i in range(q) for j in range(2)]
        assert all(symp(g,h,q)==(g!=h) for g,h in product(gs,repeat=2))
        labels=[0]
        for g in gs:
            labels+= [t^g for t in labels]
        assert len(set(labels))==1<<m
        for support in range(2,1<<m):
            if support.bit_count()%2:continue
            # The symplectic projector on the selected Majoranas.
            def proj(code):
                return (code&support) ^ (support if (code&~support).bit_count()%2 else 0)
            for code in range(1<<m):
                part=labels[proj(code)]
                assert all(symp(part^labels[code],gs[j],q)==0 for j in range(m) if support>>j & 1)
                if code & ~support==0:
                    t=code.bit_count()
                    assert (3*t+t*(t-1))%4 == (3 if t%2 else 0)
                    assert symp(labels[support],labels[code],q)==t%2
                total+=1
    for c,d,x in product(range(2),repeat=3):
        l=c^d
        assert ((d-c)*x-l*x-2*c*l*x)%4==0
    print("exact projected masks",total,"+ 8 offset phase checks")

if __name__=="__main__":
    constants()
    finite()
