"""Second exact verification of cap5_strong.py.
Uses a separate list of joint counts, rational interpolation and a different
subdivision rule. The primary certificate is not imported.
"""
from math import comb,prod,lcm
from fractions import Fraction as F
from itertools import product
if not __debug__:raise RuntimeError("Use assertions")
coef=[-7000,-59529027,1754901638,-19246266456,110824467008,-110391804478,-320098638999,644613205152,410815068868,-1000000000000,-198482932368,-185948852993,414979686529,319421615570,190883904345,-1000000000000,1000000000000,712966417369,-756796670968]
# Rows by degree then j=0,...,floor(h/2). Each entry counts relations
# in an orbit containing (u,u) of weight j. For j=0 it is the orbit size.
counts=[[[1]],[[1]],[[2],[1]],[[6],[2]],[[24,6],[6,0],[4,2]],[[120,150],[24,6],[12,18]],[[720,2700,720,450],[120,150,0,0],[48,156,48,18],[36,162,36,36]],[[5040,44100,35280,22050,44100,900],[720,2700,720,450,0,0],[240,1500,1200,450,1200,0],[144,1332,1008,738,1332,36]]]
def test_expectation():
    v=[F(0)]*6
    i=0
    for h in range(8):
        Z=prod(1+F(2**j,32) for j in range(h-1))
        for k in range(0,h+1,2):
            if k==2:continue
            # Generate coefficients (1+t)^(h-k) (1-t)^k iteratively.
            pol=[coef[i]]
            i+=1
            for j in range(h):
                s=(-1 if j<k else 1)
                pol=[a+s*b for a,b in zip(pol+[0],[0]+pol)]
            for j,p in enumerate(pol):
                r=min(j,h-j)
                for l,num in enumerate(counts[h][0]):
                    c=F((32+2**(h-2))*counts[h][r][l]-num,31) if r else F(num)
                    v[l]+=p*c/(6**h*Z)
    assert i==14
    c,u,z,w,t,y=v
    assert min(z,w,t,y)>0
    # Quadratic in the excess above 2/33.
    u0=F(2,33)
    a0=c+u*u0+z*(F(1,32)+(32*u0-1)**2/(32*31))+(w+t)*u0*u0
    a1=u+2*z*(32*u0-1)/31+2*(w+t)*u0
    assert a1==F(16770740946777350144,18826887915)>0
    assert a0==F(3394715513122061,621287301195)>0
    print("expectation pass",a0,a1,flush=True)

def sample(p,t,y,side):
    S=F(2*708,125)*t/(1+p)
    a=p*p
    diff=1-a if side else 3*a-1
    bc=((1-a)**2-y*diff**2)/4
    yz=[F(2),1-a]
    for j in range(2,7):yz.append((1-a)*yz[-1]-bc*yz[-2])
    moment=[(t+a**j)/3 for j,t in enumerate(yz)]
    X=[(S/2)**i *sum(comb(i,2*j)*moment[j] for j in range(i//2+1)) for i in range(13)]
    val=F(0)
    idx=0
    for i in range(8):
        for j in (0,2,3):
            if 2*j<=i:
                val+=coef[idx]*(S/6)**i*moment[j]
                idx+=1
    for i in range(7,12):val+=coef[i+7]*((31*S-32)*X[i]-30*X[i+1])/(32*6**i)
    return (1+p)**12*val

def inverse_basis(n):
    A=[]
    for i in range(n+1):
        A.append([F(comb(n,j)*i**j*(n-i)**(n-j),n**n) for j in range(n+1)]
                 +[F(i==j) for j in range(n+1)])
    for i,row in enumerate(A):
        v=row[i]
        assert v
        A[i]=[x/v for x in row]
        for j,r in enumerate(A):
            if j!=i:
                v=r[i]
                A[j]=[x-v*y for x,y in zip(r,A[i])]
    return [r[n+1:] for r in A]

def map_lines(arr,n,d,mat):
    out=[0]*len(arr)
    for k in range(0,len(arr),d*(n+1)):
        for l in range(k,k+d):
            sub=arr[l:l+(n+1)*d:d]
            for j,row in enumerate(mat):
                out[l+j*d]=sum(a*b for a,b in zip(row,sub) if a)
    return out
def halves(n):
    a=[[comb(i,j)*2**(n-i) for j in range(n+1)] for i in range(n+1)]
    return a,[r[::-1] for r in a[::-1]]
def signs(lo,hi,side):
    vals=[sample(lo+(hi-lo)*i/12,F(j,12),F(k,3),side)
          for i,j,k in product(range(13),range(13),range(4))]
    for n,d in ((3,1),(12,4),(12,52)):
        vals=map_lines(vals,n,d,inverse_basis(n))
    # Use a stricter margin than zero. Actual scale is (1+p)^12.
    den=lcm(*(x.denominator for x in vals))
    vals=[int((x+100)*den) for x in vals]
    order=((12,4),(12,52),(3,1),(12,4),(12,52),(12,4))
    jobs=[(vals,0)]
    leaves=depth=0
    while jobs:
        b,k=jobs.pop()
        if max(b)<0:
            leaves+=1
            depth=max(depth,k)
            continue
        assert k<80
        n,d=order[k%len(order)]
        for mat in halves(n):
            jobs.append((map_lines(b,n,d,mat),k+1))
    print("side",int(side),"all coefficients below -100, leaves",leaves,"depth",depth,flush=True)
if __name__=='__main__':
    test_expectation()
    lo,mid1,mid2=F(".57735"),F(".70710678"),F(".70710679")
    assert lo**2<F(1,3) and mid1**2<F(1,2)<mid2**2
    signs(lo,mid2,False)
    signs(mid1,F(1),True)
    print("PASS")
