"""An order-dependent threshold. Only standard Python integer arithmetic."""
from math import gcd, prod
from functools import lru_cache

T = 60000
PRICE = 26000
# Uniform upper bounds for the base amplification, in thousandths.
BASE = {1:1000, 2:1406, 3:1211, 4:1487, 6:1678, 9:1211, 12:1753, 18:1678, 36:1753}

@lru_cache(maxsize=50000)
def factors(n):
    out=[]
    q=2
    while q*q<=n:
        if n%q==0:
            out.append(q)
            while n%q==0:
                n//=q
        q+=1
    if n>1:
        out.append(n)
    return tuple(out)

def budget(q):
    if q<=7:
        return 1
    if q<=31:
        return (q+1)//3
    return min(16,q//4)

def extra():
    # At e >= 500000, the inequality is automatic (see proof).
    for e in range(T+1,500000):
        S=[q for q in factors(e) if q>=5]
        if PRICE*BASE[gcd(36,e)]*prod(S)>1000*e*prod(q-budget(q) for q in S):
            yield e
