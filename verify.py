"""Exact arithmetic companion to the 13 December 2026 checkpoint.
Run with Python 3.9+ without -O. No network, packages or floating point needed.
"""
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from collections import Counter
from pathlib import Path

if not __debug__:
    raise RuntimeError("Run without -O so assertions are checked.")
w = list(map(int, Path(__file__).with_name("weights.txt").read_text().split()))
n = len(w)
assert n == 1024 and min(w) > 0
r = [sum(x*y for x,y in zip(w,w[j:])) for j in range(n)]
a = r[:0:-1]+r
beta_up = F(n*(2*sum(x*x for x in a)+sum(x*y for x,y in zip(a,a[1:]))),3*sum(w)**4)
B = F(23,40)
assert beta_up < B
y = 1-F(2,9)/B
assert 0 < y < 1 and y*y < B
assert B*(1+y) > (3-y)*y*y
lo = 1/(18*B)
hi = (1-(1-y)**2/(2*y-2*y**3/B))/2
assert F(966,10000) < lo < hi < F(324,1000)
print("exact step energy", beta_up)
print("necessary atom bounds",lo,hi)

# Four-mode real stationary point up to a random time translation and phase.
# t^3+3t^2-3t-3 = 0. Use u=-t in [3.60,3.61].
l,h = F(18,5),F(361,100)
def poly(t):
    return t**3+3*t*t-3*t-3
assert poly(-h)<0<poly(-l)
assert 3*l*l-6*h-3>0
dlo,dhi = 6-3*h+3*l*l,6-3*l+3*h*h
assert dlo>0
assert 8*(3+h)**3 < 4*27*dlo
# A lower bound on the Rayleigh quotient for (1,1,-1,-1).
raylo = 2*(F(3,2)+F(5,2)*l*l+l)/dhi
assert raylo>2
print("four-mode Rayleigh quotient exceeds",raylo)
# Check the polynomial identities independently as coefficient tuples.
def add(*xs):
    return tuple(sum(a) for a in zip(*xs))
def mul(x,y):
    return tuple(sum(x[i]*y[k-i] for i in range(k+1)) for k in range(4))
def dot(x,y):
    return add(*(mul(a,b) for a,b in zip(x,y)))
one,t = (1,0,0,0),(0,1,0,0)
c = [one,t,t,one]
r = [dot(c[j:],c[:4-j]) for j in range(4)]
T = [[r[abs(i-j)] for j in range(4)] for i in range(4)]
assert [dot(row,c) for row in T] == [(3,0,6,1),(0,6,3,3),(0,6,3,3),(3,0,6,1)]
sg = [one,one,(-1,0,0,0),(-1,0,0,0)]
assert dot(sg,[dot(row,sg) for row in T]) == (6,-4,10,0)

# Independent exhaustive finite test of the integer identities used in the audit.
nb=0
for mask in range(1,1<<15):
    A=[j+1 for j in range(15) if mask>>j & 1]
    sums=[sum(z) for z in combinations_with_replacement(A,3)]
    if len(sums)!=len(set(sums)):
        continue
    nb+=1
    k=len(A)
    diff=Counter(a-b for a,b in product(A,repeat=2))
    assert max((m for j,m in diff.items() if j),default=0)<=1
    h=Counter(a+b-c for a,b,c in product(A,repeat=3))
    assert all(h[j]==2*k-1 for j in A)
    assert all(m<=2 for j,m in h.items() if j not in A)
    R=Counter(a+b-c-d for a,b,c,d in product(A,repeat=4))
    assert R[0]==2*k*k-k
    for j in range(-28,29):
        assert R[j]==sum(h[j+a] for a in A)
        assert R[j]<=2*k+2*k*diff[j]
        if j and diff[j]:
            assert R[j]==4*k-4
    assert sum(v*v for v in h.values())==6*k**3-9*k*k+4*k
assert nb==558
print("verified integer identities on",nb,"B3 sets among 32767 nonempty subsets of [15]")
print("PASS. Finite checks only. No inference of a saving in the leading constant.")
