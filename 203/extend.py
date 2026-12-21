"""Compute the exceptional part of the order census. Recheck with verify_pool.py."""
from math import gcd, isqrt
from frontier import extra, factors
from pathlib import Path

def small_orders():
    return [(int(a),int(b)) for a,b in (s.split() for s in Path(__file__).with_name("orders.txt").read_text().splitlines())]

def additions():
    rows=small_orders()
    by_order={}
    for e,p in rows:
        by_order.setdefault(e,[]).append(p)
    for d in extra():
        g=gcd((1<<d)-1,3**d-1)
        for i in range(1,1+isqrt(d)):
            if d%i==0:
                for j in {i,d//i}:
                    for p in by_order.get(j,[]):
                        while g%p==0:
                            g//=p
        # Strip any new factors by trial division. Proper divisors of d can
        # also exceed T, so test exact joint order for every new prime.
        step=2
        while g>1:
            if step*step>g:
                step=g
            if g%step==0:
                while g%step==0:
                    g//=step
                e=d
                for h in factors(d):
                    while e%h==0 and pow(2,e//h,step)==pow(3,e//h,step)==1:
                        e//=h
                by_order.setdefault(e,[]).append(step)
                yield e,step
            step+=1

if __name__=="__main__":
    for e,p in additions():
        print(e,p,flush=True)
