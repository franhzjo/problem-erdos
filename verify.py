"""Exact checks for PROOF.md. Python >=3.10. No external packages."""
from array import array
from fractions import Fraction as Q
from itertools import combinations_with_replacement, permutations, product


def check(condition, *details):
    if not condition:
        raise AssertionError(details)


def root(n, k):
    """Floor kth root, n >= 0, k >= 1."""
    lo, hi = 0, n + 1
    while hi - lo > 1:
        v = (lo + hi) // 2
        if v**k <= n:
            lo = v
        else:
            hi = v
    return lo


def mul(p, q):
    r = [Q(0)] * (len(p) + len(q) - 1)
    for i, x in enumerate(p):
        for j, y in enumerate(q):
            r[i + j] += x * y
    return r


def cube(p):
    return mul(p, mul(p, p))


def residual(a, b, h):
    """Compute P^3-Q^2 by the square-root recurrence, independent of the displayed Q."""
    f = cube(list(map(Q, [1, a, b, h])))
    q = [Q(1)]
    for i in range(1, 5):
        q.append((f[i] - sum(q[j] * q[i-j] for j in range(1, i))) / 2)
    B = 4*b - a*a
    check(q == [1, 3*a/2, 3*a*a/4+3*B/8, a**3/8+3*a*B/16+3*h/2,
                3*a*h/4+3*B**2/128], "square root", a, b, h)
    return [x-y for x,y in zip(f, mul(q, q)+[0])]


def algebra():
    p = cube([0,0,0,0,9])
    q = cube([0,3,0,0,-9])
    r = cube([1,0,0,-9])
    check([x+y+z for x,y,z in zip(p, q, r+[0]*3)] == [1]+[0]*12, "Mahler")
    # Regression for the wrong coefficient s^4/3 at m=3, s=1.
    check(1**3+2**3+2**3 == 17 != 27)
    # Both sides in (3), c=1, with z=1-s^3/3, D=2s^4/9-s.
    d = [0,-1,0,0,Q(2,9)]
    f = [0] + [3*t for t in mul(d,d)]
    f[3] += 1
    check([x+4*y for x,y in zip(f, cube([1,0,0,-Q(1,3)]))] == [4]+[0]*9)
    # Polynomial identity tests by exact interpolation. For w^i the weights
    # of a,b,h,B are 1,2,3,2. All compared coefficients have i<=8,
    # so the grids exceed the individual degree bounds 8,4,2,4.
    A, Bgrid, H = [tuple(map(Q,range(j))) for j in (9,5,3)]
    for a,b,h in product(A, Bgrid, H):
        B = 4*b-a*a
        R = residual(a,b,h)
        check(R[:5] == [0]*5 and R[5] == 3*B*(16*h-a*B)/128, "w5",a,b,h)
    for a,h in product(A,H):
        check(residual(a,a*a/4,h)[8] == 3*a*a*h*h/16, "w8 at B=0")
    for a,B in product(A,Bgrid):
        R = residual(a,(B+a*a)/4,a*B/16)
        check(R[8] == -3*B**2*(B-2*a*a)*(3*B+2*a*a)/16384, "w8",a,B)
    for a in A:
        for B, i, val in [(2*a*a,6,-a**6/256),(-2*a*a/3,7,a**7/576)]:
            check(residual(a,(B+a*a)/4,a*B/16)[i] == val, "last cases",a,i)
    print("PASS  exact Mahler identity, normalization and coefficient elimination")


def fourth_root_divisor(n):
    t, p = 1, 2
    while p**4 <= n:
        while n % (p**4) == 0:
            t *= p
            n //= p**4
        p += 1
    return t


def family(m):
    """All ordered Mahler triples at level m^3."""
    t = fourth_root_divisor(9*m)
    count = root(t**3//9, 3)  # 9*j^3 <= t^3, equality impossible
    triples = set()
    for j in range(1, count+1):
        x = 9*m*j**4//t**4
        y = 3*m*j//t - x
        z = m-9*m*j**3//t**3
        check(min(x,y,z)>0 and x**3+y**3+z**3 == m**3, "family",m,j)
        triples.update(permutations((x,y,z)))
    check(len(triples) == 6*count, "duplicate",m)
    return triples


def alternate(m):
    """Independent search via l=x+y, without factoring 9m."""
    out = set()
    for l in range(1,root(3*m**3,3)+1):
        x, rem = divmod(l**4,9*m**3)
        if rem:
            continue
        z0, rem = divmod(l**3,3*m**2)
        check(rem==0, "z denominator",m,l)
        out.update(permutations((x,l-x,m-z0)))
    return out


def direct(m):
    """All ordered positive solutions by a search with x<=y<=z."""
    sn = m**3
    cubes = [i**3 for i in range(m)]
    inv = {v:i for i,v in enumerate(cubes)}
    ans = set()
    for x in range(1,m):
        if 3*cubes[x] > sn:
            break
        left = sn-cubes[x]
        for y in range(x,m):
            if 2*cubes[y] > left:
                break
            z = inv.get(left-cubes[y])
            if z is not None:
                ans.update(permutations((x,y,z)))
    return ans


def all_levels(limit):
    r = array('I',[0])*(limit+1)
    for a,b,c in combinations_with_replacement(range(1,root(limit,3)+1),3):
        n = a**3+b**3+c**3
        if n <= limit:
            r[n] += 1 if a==c else 3 if a==b or b==c else 6
    check(r[3]==1 and r[10]==3 and r[36]==6)
    for m in range(1,root(limit,3)+1):
        check(r[m**3]==len(direct(m)), "cubic count",m)
    peak=max(r)
    print(f"DATA  1 <= n <= {limit}, max r3(n) = {peak}, first at n = {r.index(peak)}")


def main():
    algebra()
    for m in range(1,2001):
        check(family(m)==alternate(m), "two parameter counts disagree",m)
    print("PASS  two parameter counts agree for 1 <= m <= 2000")
    for m in range(1,401):
        check(family(m) <= direct(m),"membership",m)
    print("PASS  inclusion in full enumeration for 1 <= m <= 400")
    all_levels(2_000_000)
    print("DATA  extremal progression, complete counts for each listed level")
    print("v,m,n,ordered_family,r3,other")
    for v in range(1,6):
        m = 9*v**4
        special, solutions = family(m), direct(m)
        check(special <= solutions and len(special)==6*root(3*v**3,3),v)
        print(v,m,m**3,len(special),len(solutions),len(solutions-special),sep=',')
    print("Finite checks only. No numerical test here establishes the asymptotics.")


if __name__ == "__main__":
    main()
