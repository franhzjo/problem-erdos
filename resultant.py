"""Exact certificate for RESULTANT.md. Standard Python 3.10+, integer coefficients."""
from fractions import Fraction
from math import prod, comb

def check(ok):
    if not ok:
        raise ArithmeticError("coefficient identity failed")

class Poly(dict):
    """Sparse polynomials in w, p, d, b, B and q, in that order."""
    def __init__(self, data=0):
        if isinstance(data, int):
            data = {(0,)*6:data}
        super().__init__((m,v) for m,v in data.items() if v)
    def __add__(self, other):
        ans = dict(self)
        for m,v in Poly(other).items():
            ans[m] = ans.get(m,0)+v
        return Poly(ans)
    __radd__ = __add__
    def __neg__(self):
        return Poly({m:-v for m,v in self.items()})
    def __sub__(self, other):
        return self+(-other)
    def __rsub__(self, other):
        return -self+other
    def __mul__(self, other):
        ans = {}
        for m,v in self.items():
            for n,u in Poly(other).items():
                k = tuple(a+b for a,b in zip(m,n))
                ans[k] = ans.get(k,0)+v*u
        return Poly(ans)
    __rmul__ = __mul__
    def __pow__(self,n):
        return prod([self]*n, start=Poly(1))
    def div(self,c):
        check(all(v%c==0 for v in self.values()))
        return Poly({m:v//c for m,v in self.items()})
    def coeff(self,i,j):
        return Poly({m[:i]+(0,)+m[i+1:]:v for m,v in self.items() if m[i]==j})
    def substitute(self,values):
        return sum((v*prod(x**i for x,i in zip(values,m))
                    for m,v in self.items()),Poly())

w,p,d,b,B,q = [Poly({tuple(int(i==j) for j in range(6)):1}) for i in range(6)]

def equations(linear):
    # 192 times the difference, before subtracting the lambda term.
    H,J = (1+q*w, -1+(1-q)*w) if linear else (w,0)
    C = 1+p*w+d*w**2
    V = 1+b*w**2
    root8 = C*(48+72*b*w**2+18*b**2*w**4)-12*B*w**3*H*(2+b*w**2)
    root8 = Poly({m:v for m,v in root8.items() if m[0]<=5})
    e = (6912*C**2*V**3 -6912*B*w**3*H*C*V**2 +2304*B**2*w**6*H**2*V
         +256*B**3*w**9*J -3*root8**2)
    check(all(not e.coeff(0,j) for j in range(6)))
    l = e.coeff(0,6)
    residual = e-l*w**6*C**2
    values = (w,2*q+1,q**2+q+1,b,B,q) if linear else (w,p,d,b,B,q)
    return [a.substitute(values) for a in [l]+[residual.coeff(0,j) for j in range(7,11)]]

def det(A):
    # Laplace expansion by the last row of each leading row block.
    cache = {0:1}
    def minor(mask):
        if mask not in cache:
            i = mask.bit_count()-1
            cache[mask] = sum((-1)**((mask>>(j+1)).bit_count())*v*minor(mask^(1<<j))
                              for j,v in enumerate(A[i]) if mask>>j&1 and v)
        return cache[mask]
    return minor((1<<len(A))-1)

def matrix(f,g,m,n,x):
    rows = []
    for P,k,l in [(f,m,n),(g,n,m)]:
        check(all(i==j==a==c==0 and r<=k and s<=k+1-r for i,j,a,c,r,s in P))
        row = [sum(v*x**h[5] for h,v in P.items() if h[4]==j) for j in range(k+1)]
        for i in range(l):
            rows.append([0]*i+row+[0]*(l-1-i))
    return rows

def compare(f,g,m,n,T):
    check(all(sum(h[:5])==0 and h[5]<=m*n+m+n for h in T))
    # A determinant term has total column index minus row offsets = m*n.
    # For row degree k the bound k+1-r is checked in matrix().
    for x in range(m*n+m+n+1):
        check(det(matrix(f,g,m,n,x))==sum(v*x**h[5] for h,v in T.items()))
    print("Sylvester",m+n,"identity checked at",m*n+m+n+1,"integers")

def gcd_at(f,g,x):
    def strip(z):
        while z and not z[-1]:
            z.pop()
        return z
    def at(P):
        return strip([sum(v*x**h[5] for h,v in P.items() if h[4]==j) for j in range(7)])
    u,v = at(f),at(g)
    while v:
        while len(u)>=len(v):
            a = Fraction(u[-1],v[-1])
            for k,c in enumerate(reversed(v)):
                u[-1-k] -= a*c
            strip(u)
        u,v = v,u
    return [Fraction(c,u[-1]) for c in u]

def main():
    l,g7,g8,g9,g10 = equations(False)
    check(l == 864*b*(-b**2+6*d*b-4*B))
    check(g7 == 1728*p*b*(2*B-3*d*b))
    # Substitute 2B=3db, clearing a denominator of at most 4.
    def rel(h):
        check(all(m[4]<=2 for m in h))
        return sum((h.coeff(4,j)*(3*d*b)**j*2**(2-j) for j in range(3)),Poly())
    check(rel(g9)==4*216*p*(6*d*b**3-9*b**4))
    check(rel(g8)==4*36*(36*d*b**3+36*d**2*b**2-27*b**4))
    # p=0. q represents d/b and B represents B/b^2.
    def normalize(h,j):
        u=h.coeff(1,0)
        check(all(m[2]+m[3]+2*m[4]==j for m in u))
        return u.substitute((w,p,q,1,B,q)).div(36)
    f,g = normalize(g8,4),normalize(g10,5)
    A=16*q**6-128*q**5+304*q**4-312*q**3+144*q**2-24*q+9
    compare(f,g,2,2,331776*A)
    l,g7,g8,g9,_=equations(True)
    check(g7.coeff(3,0)==-1152*(q+1)*B**2)
    check(g8.coeff(3,0).substitute((w,p,d,b,B,-1))==-1152*B**2)
    # B now denotes r. Perform B_old=br and divide by b^2.
    def scale(h):
        check(all(i==a==c==0 and 2<=j+k<=4 for (i,a,c,j,k,_) in h))
        return Poly({(0,0,0,j+k-2,k,s):v for (i,a,c,j,k,s),v in h.items() if i==a==c==0})
    L=18*(2*q+1)*(q**2+q+1)-12*q*(2*q+1)*B+4*(q+1)*B**2
    check(scale(g7)==288*(3*B*b-L))
    def eliminate(h):
        return sum((scale(h).coeff(3,j)*L**j*(3*B)**(2-j) for j in range(3)),Poly())
    f,g=eliminate(g8).div(432),eliminate(g9).div(96)
    D=q**8-20*q**7+22*q**6+247*q**5+505*q**4+682*q**3+535*q**2+190*q+25
    K=q**4+4*q**3+4*q**2-3*q+3
    compare(f,g,5,6,-2**19*3**34*(q+1)*(2*q+1)**6*(q**2+q+1)**8*K*D)
    for t,target in [(A,[2,2,1,2,4,2,6]),(D,[4,3,3,2,4,1,3])]:
        check([sum(v*x**h[5] for h,v in t.items())%7 for x in range(7)]==target)
    check(all(sum(v*x**h[5] for h,v in K.items()) for x in (1,-1,3,-3)))
    check(gcd_at(f,g,-1)==[1] and gcd_at(f,g,Fraction(-1,2))==[0,0,1])
    print("PASS rational root obstructions and special gcds 1, r^2")

if __name__=="__main__":
    main()
