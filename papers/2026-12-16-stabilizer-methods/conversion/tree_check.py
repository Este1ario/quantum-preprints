"""Exact tests for the two measures in (5)-(6) in conversion.tex.
No imports from axis_check.py. Run without -O. Sampling checks the finite
invariants only and is not used to infer the asymptotic result.
"""
from fractions import Fraction as F
from random import Random
from collections import Counter
import json
if not __debug__:raise RuntimeError("assertions required")
rng=Random(162612)
count=Counter()
def sym(p,q):return ((p[0]&q[1])^(p[1]&q[0])).bit_count()%2
def prod(p,q): # i^a X^x Z^z
    x,z,a=p
    y,w,b=q
    return (x^y,z^w,(a+b+2*(z&y).bit_count())%4)
def extend(G,g,sign):
    p=(g[0],g[1],((g[0]&g[1]).bit_count()+2*sign)%4)
    return G+[prod(h,p) for h in G]
def prob(G,s): # projector on definite XY signs
    t=0
    for x,z,a in G:
        if (x&s)==z:
            p=(a-z.bit_count())%4
            assert p in (0,2)
            t+=1-p
    return F(t,len(G))
def trial(n,k,case):
    M=(1<<n)-1
    leaves=[]
    def tree(G,history): # actual policy uses only the binary record
        j=len(history)
        if j==k:
            leaves.append((history,G))
            return
        if case==0:
            v=(M if not j else (1<<(j-1)),0)
        elif case==1:
            v=(0,1<<j)
        else:
            while True:
                v=(rng.randrange(M+1),rng.randrange(M+1))
                if all(not sym(v,w) and v!=w[:2] for w in G):
                    break
        for d in (0,1):
            tree(extend(G,v,d),history+((v,d),))
    tree([(0,0,0)],())
    t=F(8,9)
    b=1/(2*t-1)
    actual=norm=0
    for history,G in leaves:
        prior=0
        cubes={}
        for s in range(1<<n):
            mask=0
            group=[(0,0,0)]
            for v,d in history:
                group=extend(group,v,d)
                while True:
                    H=[(x,z) for x,z,a in group if not (((x&s)^z)&mask)]
                    unseen={(x&~mask,z&~mask) for x,z in H}
                    assert len(unseen)<=2 and (0,0) in unseen
                    unseen.discard((0,0))
                    if not unseen:break
                    x,z=unseen.pop()
                    w=x|z
                    # deterministic choice as a function of exposed information
                    mask|=w&-w
                assert all(not ((x|z)&~mask) for x,z in H)
            q=mask.bit_count()
            p=prob(G,s)
            key=(mask,s&mask)
            if key in cubes:
                assert p==cubes[key][0]
                cubes[key][1]+=1
            else:
                cubes[key]=[p,1]
            norm+=p/(1<<n)
            prior+=t**(-q)/(1<<n)
            actual+=t**(-q)*p/(1<<n)
            count["axis_record_pairs"]+=1
        assert all(c==1<<(n-m.bit_count()) for (m,u),(p,c) in cubes.items())
        assert prior<=b**k
        count["leaves"]+=len(cubes)
        count["prescribed_records"]+=1
    assert norm==1 and actual<=b**k
    if case==1: assert actual==t**(-k)
    count["protocols"]+=1
for n,k in [(4,1),(5,2),(6,3),(7,4)]:
    for case in range(18):trial(n,k,case)
print(json.dumps(count,indent=2))
