"""Integer-only tests. No libraries outside Python's standard library."""
from itertools import permutations,combinations
from math import isqrt
from collections import Counter
def dist(a,b):
    return (a[0]-b[0])**2+weight*(a[1]-b[1])**2
def area(a,b,c):
    return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
def circle(a,b,c,d):
    return dist(a,d)*area(d,b,c)-dist(b,d)*area(d,a,c)+dist(c,d)*area(d,a,b)
def general(P):
    return all(area(*t) for t in combinations(P,3)) and all(circle(*t) for t in combinations(P,4))
def conflicts(P):
    out=[]
    for i,j,k in combinations(range(len(P)),3):
        for x,y in [(i,j),(j,k)]:
            if dist(P[i],P[k])<=dist(P[x],P[y]):
                out.append(((i,k),(x,y)))
    return out
def cover(C):
    if not C:return 0
    return 1+min(cover([t for t in C if e not in t]) for e in C[0])
def crescent(P):
    return general(P) and sorted(Counter(dist(*t) for t in combinations(P,2)).values())==list(range(1,len(P)))

samples=[
 (1,[(0,0),(0,1),(1,1),(1,2)],0),
 (3,[(0,0),(0,2),(1,1),(1,3),(5,1)],2),
 (1,[(0,0),(0,2),(1,1),(1,2),(2,1),(2,3)],4)]
def test():
    global weight
    for weight,P,target in samples:
        n=len(P)
        assert crescent(P)
        pairs=list(combinations(range(n),2))
        # Independent direct avoidance test for all subsets of size target-1
        masks=[sum(1<<i for i in S) for S in combinations(range(len(pairs)),max(0,target-1))]
        winner=None
        for Q in permutations(range(n)):
            C=conflicts([P[i] for i in Q])
            if target:
                F=[(1<<pairs.index(a))|(1<<pairs.index(b)) for a,b in C]
                assert all(any((c&m)==0 for c in F) for m in masks)
            if winner is None and cover(C)==target:
                winner=Q
        assert winner is not None
        print(n,'weight',weight,'multiplicities',sorted(Counter(dist(*t) for t in combinations(P,2)).values()),'minimum',target,'order',winner)
if __name__=='__main__':
    if not __debug__:raise SystemExit('Run without -O')
    test()
