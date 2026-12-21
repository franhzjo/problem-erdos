"""Supplement to PROOF.md. Exact arithmetic in F_7[T], Python >=3.10."""
from collections import Counter
from itertools import product

P = 7
F = range(P)
units = range(1, P)
inv3 = pow(3, -1, P)


def add(*args):
    return tuple(sum(f[i] for f in args if len(f) > i) % P
                 for i in range(max(map(len, args))))


def mul(*args):
    ans = (1,)
    for poly in args:
        if isinstance(poly, int):
            poly = (poly,)
        r = [0] * (len(ans) + len(poly) - 1)
        for i, a in enumerate(ans):
            for j, b in enumerate(poly):
                r[i+j] += a*b
        ans = tuple(v % P for v in r)
    return ans


def rhs(b, B, H, Q, J, lam):
    R = (b, 0, 1)
    return add(mul(36, Q, Q, R, R, R),
               mul(-lam*inv3, Q, Q),
               mul(-36, B, H, Q, R, R),
               mul(12, B*B, H, H, R),
               mul(4*inv3, B**3, J))


def family_a():
    for b, c, d, B in product(F, F, F, units):
        yield (b,c,d,B), rhs(b, B, (1,), (d,c,1), (0,), 1)


def family_b():
    for b, q, B, lam in product(F, F, units, (0, 1)):
        H = (q, 1)
        Q = add(mul(H,H), H, (1,))
        yield (b,q,B,lam), rhs(b, B, H, Q, (1-q,-1), lam)


def mismatch(f):
    """Compare with the only possible monic square root from the top down."""
    if len(f) != 11 or f[-1] != 1:
        raise ValueError("expected monic degree ten")
    w = [0]*5 + [1]
    for j in range(4,-1,-1):
        w[j] = (f[j+5] - mul(w,w)[j+5])*pow(2,-1,P) % P
    sq = mul(w,w)
    return next((i for i in range(10,-1,-1) if sq[i] != f[i]), None)


def main():
    # Every monic square of degree ten admits a monic quintic root.
    squares = {mul(w+(1,), w+(1,)) for w in product(F, repeat=5)}
    if len(squares) != 7**5:
        raise AssertionError("incorrect number of squares")
    print("Monic quintic squares over F7:", len(squares))
    for name, data, count in (("A", family_a(), 2058), ("B", family_b(), 588)):
        stats = Counter()
        for args, f in data:
            i = mismatch(f)
            if f in squares or i not in range(5):
                raise AssertionError((name,args,f,i))
            stats[i] += 1
        if sum(stats.values()) != count:
            raise AssertionError("case missing")
        print(f"{name}: checked {count}, squares 0, highest mismatch (degrees 4..0):",
              [stats[i] for i in range(4,-1,-1)])
    # Last rescaling, both coefficients units. Check the coefficient test in
    # the manuscript. We need no extension in this particular rescaling.
    S = (1,1,1)
    for z in units:
        f = add(mul(S,S), mul(-z,(0,1),S), (0,0,z*z*inv3),
                mul(z**3 * pow(27,-1,P), (1,-1)))
        w = (1+z*z*pow(24,-1,P), 1-z*pow(2,-1,P), 1)
        sq = mul(w,w)
        if sq[2:] != f[2:] or (sq[1] == f[1]) != (z == 18%P) or sq == f:
            raise AssertionError(("last rescaling",z))
    print("PASS  both-unit quartics, all six nonzero ratios")
    print("These finite tests supply the indicated residue cases only.")


if __name__ == "__main__":
    main()
