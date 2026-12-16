"""Exact enclosure of the two continuous parameters in the ideal block-sum method."""
from fractions import Fraction as F

def prove(limit):
    todo=[(F(0),F(1),F(0),F(1),0)]
    leaves=0
    deepest=0
    while todo:
        l,h,s,t,depth=todo.pop()
        # N=(1-z)^2(1+p^2)-4(p-z)^2. D=2(1+2z-z^2)(1+p^2)+4(p-z)^2.
        d=max(0,l-t,s-h)
        up=(1-s)**2*(1+h*h)-4*d*d
        low=2*(1+2*s-s*s)*(1+l*l)+4*d*d
        if up<=0 or h*h*up*(low+up)<limit*low*(low-h*h*up):
            leaves+=1
            deepest=max(deepest,depth)
            continue
        assert depth<25
        P=(l+h)/2
        Z=(s+t)/2
        for a,b in ((l,P),(P,h)):
            for c,e in ((s,Z),(Z,t)):
                todo.append((a,b,c,e,depth+1))
    print("proved",limit,"boxes",leaves,"depth",deepest)

if __name__=='__main__':
    assert __debug__
    prove(F(37,1000))
