"""Stand-alone certificate checks, using integers, trial division and gcd."""
from math import gcd, isqrt
from pathlib import Path
import sys
from frontier import T, extra, factors

ROOT=Path(__file__).resolve().parent

def require(test,reason):
    if not test:
        raise ValueError(reason)

def load(path):
    return [tuple(map(int,line.split())) for line in (ROOT/path).read_text('ascii').splitlines()]

def verify_rows(rows):
    primes=set()
    for e,p in rows:
        require(e>0 and p>3 and p not in primes and (p-1)%e==0,("bad row",e,p))
        require(all(p%i for i in range(2,isqrt(p)+1)),("composite",p))
        require(pow(2,e,p)==pow(3,e,p)==1,("order not a divisor",e,p))
        for q in factors(e):
            require(not pow(2,e//q,p)==pow(3,e//q,p)==1,("smaller order",e,p,q))
        primes.add(p)

def cover_check(rows,orders):
    """Every prime with exact order n in orders must occur in rows."""
    buckets={d:[] for d in orders}
    highest=max(buckets)
    for e,p in rows:
        for d in range(e,highest+1,e):
            if d in buckets:
                buckets[d].append(p)
    for d,lst in buckets.items():
        z=gcd(pow(2,d)-1,pow(3,d)-1)
        for p in lst:
            while z%p==0:
                z//=p
        require(z==1,("missing factor at",d,z))
    print('Complete through gcd checks:',len(buckets),'orders, max',highest,flush=True)

def verify(mode):
    A=load('orders.txt')
    require(all(e<=T for e,p in A),'unexpected small order')
    if mode!='extra':
        verify_rows(A)
        print("Small rows",len(A),"through 35000",sum(e<=35000 for e,p in A),flush=True)
        cover_check(A,range(1,T+1))
    if mode!='small':
        B=load('additional.txt')
        verify_rows(A+B)
        E=set(extra())
        require(all(T<e and any(d%e==0 for d in E) for e,p in B),'unexpected additional order')
        print('Extra rows',len(B),'in exceptional orders',sum(e in E for e,p in B),flush=True)
        cover_check(A+B,sorted(E))

if __name__=='__main__':
    mode=sys.argv[1] if len(sys.argv)>1 else 'all'
    require(mode in ('small','extra','all'),'use small, extra or all')
    verify(mode)
