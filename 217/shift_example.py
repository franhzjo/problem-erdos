"""Check the eight-transition example with integer determinants and distances."""
from itertools import combinations, permutations
from math import prod

P=[(0,0),(1,1),(2,0),(3,1),(2,6),(3,-5),(4,6),(5,-5),(8,4)]
S=(1,2,3,5,6,7)
def require(ok):
    if not ok: raise ValueError("example mismatch")
def det(A):
    n=len(A)
    return sum((-1)**sum(p[i]>p[j] for i,j in combinations(range(n),2))
               *prod(A[i][p[i]] for i in range(n)) for p in permutations(range(n)))
def dist(i,j):
    (a,b),(x,y)=P[i-1],P[j-1]
    return (a-x)**2+(b-y)**2
def pair(i,j):
    return dist(i,j),dist(i+1,j+1)
for k in (3,4):
    minors=[det([(1,x,y,x*x+y*y)[:k] for x,y in pts]) for pts in combinations(P,k)]
    require(all(minors))
    print(len(minors),"minors, minimum absolute value",min(map(abs,minors)))
for i in S:
    x,y=P[i-1]
    require(P[i]==(x+1,1-y))
for v in (4,8):
    print(v,[pair(v,j) for j in S])
print("4 and 8",pair(4,8))
require(len({dist(i,j) for i,j in combinations(range(1,10),2)})==16)
edges={ij for ij in combinations(range(1,9),2) if len(set(pair(*ij)))==1}
cliques=[C for k in range(9) for C in combinations(range(1,9),k)
         if set(combinations(C,2))<=edges]
require([C for C in cliques if len(C)>=6]==[S])
require(len(edges)==18)
print("max clique",S,"edges",len(edges),"nonedges",28-len(edges))
