"""Integer arithmetic for the 768-qubit certificate.
The argument is a counting bound, not a search over 768-qubit states.
"""
from math import comb
if not __debug__:raise RuntimeError("Enable assertions")
n=768
t=4096
L=[18,39,59,77,95,112,129,145,161,177,192,207,222,236,251]
for j,l in enumerate(L):
    assert 32*sum(comb(t,h) for h in range(1,2*j+2))<=2**l
assert len(L)==15
# A high step at zero-based row i has increment at least the number
# of active thresholds. Low steps take a separate entropy charge.
a=0
high=0
for i in range(n):
    high+=max(0,t//2-a)
    a+=sum(l<=i for l in L)
assert high==392382
# Once a >= t/2 the trivial bound suffices; only earlier low steps
# need the extra j*log2(t+1) bits. A step crossing t/2 uses
# min(t-a,a+2j*log2(t+1)), so its charge is at most t/2-a.
low=13*t//2
assert t+1<2**13
patterns=t+n
slack=1+high+low+patterns
stabilizers=(n*(n+3))//2+2
tail=slack+stabilizers-(n-416)*t//2
assert tail==-959
h=48
assert n-h>=n-64+2
failrank=2+n-comb(h,2)
assert failrank==-358
print("prefix lengths",L)
print("excess bits",slack,"log2 count ceiling",stabilizers)
print("log2 exceptions, fidelity and derivative ranks:",tail,failrank)
print("PASS: joint failure < 2^-357")
