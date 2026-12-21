"""Experimental search and negative controls. The proof uses verify_pool.py and verify.py."""
from math import gcd
from fractions import Fraction
from itertools import product, combinations
from collections import Counter
from verify_pool import load, verify_rows, cover_check, require
from verify import masks, form, ANCHORS
from census import census

def rejection(f):
    try:
        f()
    except ValueError as e:
        print('Rejected:',e)
        return
    raise RuntimeError('control not rejected')

def small_search():
    # 5*7*13*19 possible periods in m, among units. The two offsets
    # normalized to zero are NEVER imposed here. Enumerate directly.
    P=[5,7,13,19]
    mats={}
    for e,p in ANCHORS:
        fibers={}
        for k,l in product(range(36),repeat=2):
            y=pow(2,k,p)*pow(3,l,p)%p
            fibers[y]=fibers.get(y,0) | (1<<(36*k+l))
        require(len(fibers)==e,('wrong image size',p))
        mats[p]=fibers
    outcomes=Counter(1296-(a|b|c|d).bit_count() for a,b,c,d in
                     product(*(mats[p].values() for p in P)))
    expected=Counter(len(M) for _,M in masks())
    require(outcomes==Counter({v:432*n for v,n in expected.items()}),'orbit comparison')
    print('Direct search:',sum(outcomes.values()),'tuples, holes',dict(sorted(outcomes.items())))
    # Produce an actual positive m for an optimal four-prime pattern.
    for m in range(23,6*5*7*13*19+23):
        if gcd(m,6*5*7*13*19)>1:
            continue
        u=0
        for p in P:
            u |= mats[p].get((-pow(m,-1,p))%p,0)
        if 1296-u.bit_count()==min(outcomes):
            print('Four-prime optimum example m =',m)
            return
    raise RuntimeError('no example')

def main():
    small_search()
    selected=[r for r in load('orders.txt') if r[0]<=500]
    require(list(census(500))==selected,'small census drift')
    verify_rows(selected)
    cover_check(selected,range(1,501))
    rejection(lambda:cover_check([r for r in selected if r[1]!=107],range(1,501)))
    rejection(lambda:verify_rows([(22,23)]))
    rejection(lambda:verify_rows([(4,25)]))
    rejection(lambda:verify_rows([(4,5),(4,5)]))
    grid=[Fraction(x,3) for x in range(4)]
    for x in product(grid,repeat=5):
        for r in range(1,5):
            require((2*r-1)*max(0,sum(x)-r)<=sum(a*b for a,b in combinations(x,2)),
                    ('pair inequality',x,r))
    print('Fractional pair tests:',4**6)
    print('All controls passed.')

if __name__=='__main__':
    main()
