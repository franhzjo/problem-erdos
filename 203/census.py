"""Rebuild the list of all p > 3 with joint order of 2 and 3 at most N."""
from math import gcd
import sys


def census(N):
    seen = [[] for _ in range(N+1)]
    a = 1
    for e in range(1,N+1):
        a *= 3
        g = gcd((1 << e) - 1, a - 1)
        for p in seen[e]:
            while g % p == 0:
                g //= p
        # Any remaining prime has exact joint order e, hence p = 1 mod e.
        step = e if e%2 == 0 else 2*e
        s = step + 1
        while s*s <= g:
            if g % s == 0:
                yield e, s
                for m in range(e+e,N+1,e):
                    seen[m].append(s)
                while g % s == 0:
                    g //= s
            s += step
        if g > 1:
            yield e, g
            for m in range(e+e,N+1,e):
                seen[m].append(g)


if __name__ == '__main__':
    for row in census(int(sys.argv[1])):
        print(*row, flush=True)
