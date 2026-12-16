"""Check a five-qubit stabilizer-fidelity lower bound with exact arithmetic.
Part I: strict pointwise polynomial sign on two covering boxes.
Part II: strict positive expectation from mixed moments.
No network or external libraries. Assertions must be enabled.
"""
from fractions import Fraction as F
from itertools import product
from math import comb, lcm, prod
from functools import lru_cache
if not __debug__:raise RuntimeError("enable assertions")

D=32
M=F(708,125)
N=12
# Ordered (total degree, half the even difference degree), then the mean-zero identities.
indices=[(t,j) for t in range(8) for j in [0,2,3] if 2*j<=t]
w=[-7000,-59529027,1754901638,-19246266456,110824467008,-110391804478,-320098638999,644613205152,410815068868,-1000000000000,-198482932368,-185948852993,414979686529,319421615570,190883904345,-1000000000000,1000000000000,712966417369,-756796670968]
assert len(w)==len(indices)+N-7
def polynomial():
    # z=(X+Y)/6, signed r=(X-Y)/(X+Y)
    # Add the mean-zero functions X^k(X+(D-1)Y-D)/(D*6^k).
    c=dict(zip(indices,w))
    for k in range(7,N):
        for j in range(k+1):
            s=F(w[len(indices)+k-7]*comb(k,j),D*2**k)
            if j%2==0:
                c[k,j//2]=c.get((k,j//2),0)-s*D
                c[k+1,j//2]=c.get((k+1,j//2),0)+s*3*D
            else:
                c[k+1,(j+1)//2]=c.get((k+1,(j+1)//2),0)-s*3*(D-2)
    return c

# Tensor indices are powers of p, t, y, respectively.
# p=largest absolute Bloch coordinate, t=(X+Y)(1+p)/(2*M), y=squared normalized gap.
dims=(N,N,N//4)
keys=list(product(*(range(d+1) for d in dims)))
offset={k:i for i,k in enumerate(keys)}
def polybox(c,side):
    # For each pair (i,j) form the numerator of
    # 3*(1+p)^N*z^i * mean(u^j), u the three squared Bloch coordinates.
    # u = p^2, (1-p^2 +- l(p)*sqrt(y))/2, z=M*t/(3*(1+p)).
    g={k:0 for k in keys}
    a,b=(-1,3) if not side else (1,-1)
    for (i,j),q in c.items():
        assert 2*j<=i<=N
        s=q*(M/3)**i
        for e in range(N+1-i):
            v=s*comb(N-i,e)
            g[2*j+e,i,0]+=v
            for h in range(0,j+1,2):
                for l in range(j-h+1):
                    for r in range(h+1):
                        f=F(2*comb(j,h)*comb(j-h,l)*(-1)**l*comb(h,r)*a**(h-r)*b**r,2**j)
                        g[2*l+2*r+e,i,h//2]+=v*f
    return g

def onto_unit(g,lo,hi):
    out={k:0 for k in keys}
    for (i,j,k),q in g.items():
        if not q:continue
        for t in range(i+1):out[t,j,k]+=q*comb(i,t)*lo**(i-t)*(hi-lo)**t
    return out

@lru_cache(None)
def lines(axis):
    d=dims[axis]
    return [[offset[tuple(i if s==axis else k[s] for s in range(3))] for i in range(d+1)]
            for k in keys if k[axis]==0]
def bernstein(g):
    v=[F(g[k]) for k in keys]
    for axis,d in enumerate(dims):
        out=[0]*len(v)
        for ids in lines(axis):
            for j,i in enumerate(ids):
                out[i]=sum(F(comb(j,r),comb(d,r))*v[ids[r]] for r in range(j+1))
        v=out
    L=lcm(*(x.denominator for x in v))
    return [x.numerator*(L//x.denominator) for x in v]

def bisect(v,axis):
    # Both child nets are multiplied by the positive integer 2^degree.
    d=dims[axis]
    vl=[0]*len(v); vr=[0]*len(v)
    for ids in lines(axis):
        a=[v[i] for i in ids]
        for s in range(d+1):
            vl[ids[s]]=a[0]<<(d-s)
            vr[ids[d-s]]=a[-1]<<(d-s)
            a=[x+y for x,y in zip(a,a[1:])]
    return vl,vr

def certify(v):
    todo=[(v,0)]
    passed=deepest=0
    while todo:
        v,k=todo.pop()
        if max(v)<0:
            passed+=1
            deepest=max(deepest,k)
            continue
        assert k<90,(k,max(v))
        assert all(v[offset[i]]<0 for i in product(*[(0,d) for d in dims])),('positive corner',k)
        # y is only quadratic; choose a cyclic schedule with lower frequency for y.
        axis=[0,1,0,1,2][k%5]
        for w1 in bisect(v,axis):todo.append((w1,k+1))
    return passed,deepest
def test_boxes():
    assert M*M>D
    x0,x1,x2=F(577350269,10**9),F(707106781,10**9),F(707106782,10**9)
    assert x0**2<=F(1,3) and x1**2<=F(1,2)<=x2**2
    for side,(l,r) in enumerate(((x0,x2),(x1,F(1)))):
        b=bernstein(onto_unit(polybox(polynomial(),side),l,r))
        print('box',side,'leaves/depth',certify(b),flush=True)


# 1, U, V, W, T, Y representatives from the seven-copy moment analysis.
# Each is (first order, doubly-even deficiency checks, flip first 6).
cases=[(1,(),False),(4,(15,),False),(6,(),True),(6,(15,60),False),
       (7,(71,),True),(7,(85,102,120),False)]
def relation(t,C,flip):
    mask=63 if flip else 0
    S=(0,)
    for c in C:
        assert c<2**t and c not in S
        S+=tuple(c^x for x in S)
    pairs=[]
    for y in range(2**t):
        if any((c&y).bit_count()%2 for c in S):continue
        for c in S:
            x=y^c
            if (x&mask).bit_count()%2:x^=mask
            pairs.append((x,y))
    assert len(pairs)==2**t and ((1<<t)-1,(1<<t)-1) in pairs
    assert all((x.bit_count()-y.bit_count())%4==0 for x,y in pairs)
    return pairs

def weights(t):
    # count each orbit using the left and right coordinate permutation actions
    from itertools import permutations
    from collections import Counter
    from math import factorial
    def orbit(C,flip):
        def transform(x):return x^63 if flip and (x&63).bit_count()%2 else x
        S=[0]
        for c in C:S+=[u^c for u in S]
        Q=[x for x in range(2**t) if not any((x&c).bit_count()%2 for c in C)]
        rep={x:min(x^u for u in S) for x in Q}
        B=[]
        V=S.copy()
        for b in Q:
            if b not in V:
                B.append(b)
                V+=[b^x for x in V]
        left=Counter();right=Counter()
        for perm in permutations(range(t)):
            def act(x):return sum(1<<h for j,h in enumerate(perm) if x>>j&1)
            def other(x):return transform(act(transform(x)))
            if all(act(x) in S for x in C):
                right[tuple(rep[act(b)] for b in B)]+=1
            if all(other(x) in S for x in C):
                left[tuple(rep[other(b)] for b in B)]+=1
        stab=sum(n*right[k] for k,n in left.items())
        assert factorial(t)**2%stab==0
        return factorial(t)**2//stab
    data=[(relation(t,c,b),orbit(c,b)) for k,c,b in cases if t>=k]
    assert sum(n for _,n in data)==prod(1+2**j for j in range(t-1))
    assert len(set((sum(x==0 for x,y in P),sum(x.bit_count()==y.bit_count()==1 for x,y in P))
                   for P,_ in data))==len(data)
    return data

def joint():
    rows={(0,0):[F(1)]+[F(0)]*5}
    for t in range(1,8):
        data=weights(t)
        Z=prod((1+F(2**j,D) for j in range(t-1)),start=F(1))
        for j in range(t+1):
            row=[F(0)]*6
            for l,(P,n) in enumerate(data):
                if 0<j<t:
                    k=sum(x.bit_count()==y.bit_count()==j for x,y in P)
                    a=F(n*k,comb(t,j)**2)
                    assert a.denominator==1
                    row[l]=((D+2**(t-2))*a-n)/((D-1)*Z)
                else:row[l]=n/Z
            rows[t-j,j]=row
            # The stabilizer input itself has all six invariants equal to one.
        for j in range(t+1):
            assert rows[t-j,j]==rows[j,t-j]
        assert all(rows[t,0][k]+(D-1)*rows[t-1,1][k]==D*rows[t-1,0][k] for k in range(6))
    return rows
def expectation(rows):
    coeff=[F(0)]*6
    for value,(t,j) in zip(w,indices):
        for a in range(t-2*j+1):
            for b in range(2*j+1):
                z=F(value*comb(t-2*j,a)*comb(2*j,b)*(-1)**b,6**t)
                for l,e in enumerate(rows[t-a-b,a+b]):coeff[l]+=z*e
    c,b,v,r,t,y=coeff
    assert min(v,r,t,y)>0
    u=F(2,D+1)
    slope=b+v*2*(D*u-1)/(D-1)+2*u*(r+t)
    minimum=c+b*u+v*(F(1,D)+(D*u-1)**2/(D*(D-1)))+(r+t)*u*u
    assert slope>0 and minimum>0
    print("mixed coefficients",*[str(x) for x in coeff])
    print("slope",slope,"minimum",minimum,"=",float(minimum))

if __name__=='__main__':
    expectation(joint())
    test_boxes()
    print("PASS: f_5 >",M/D)
