"""Standalone fixed example. No tables, linear form generator or third-party packages."""
from collections import Counter
from itertools import product
from fractions import Fraction

def residue(p,k,l):
    return pow(2,k,p)*pow(3,l,p)%p

def check(condition):
    if not condition:
        raise ArithmeticError("example mismatch")

for p,n in [(67,66),(89,88)]:
    check(next(i for i in range(1,p) if pow(2,i,p)==pow(3,i,p)==1)==n)

def mask(k,l):
    return all(residue(p,k,l)!=1 for p in (5,7,13,19))

M=[(k,l) for k,l in product(range(36),repeat=2) if mask(k,l)]
cells=Counter((k%4,l%4) for k,l in M)
grid=[[cells[k,l] for l in range(4)] for k in range(4)]
check(grid==[[0,54,36,54],[54,0,54,72],[48,81,0,81],[54,72,54,0]])
vis=Counter(((k+3*l)%6,l%4) for k,l in M)
check(len(M)==714 and vis[1,1]==max(vis.values())==45)
hits=total=0
for k,l in product(range(72),repeat=2):
    if mask(k,l):
        total+=1
        hits+= (pow(residue(67,k,l),11,67)==pow(2,11,67) and
                pow(residue(89,k,l),11,89)==pow(3,11,89))
P=Fraction(hits,total)
check((hits,total,P)==(90,2856,Fraction(15,476)))
U=P/49
for i,j in product(range(2),repeat=2):
    check((i+j)*U/2-i*j*U==abs(i-j)*U/2)
print("mask",len(M),"visible",vis[1,1],"lifts",hits,total,"probability",P)
print("pair allowance",U,"each endpoint",U/2)
