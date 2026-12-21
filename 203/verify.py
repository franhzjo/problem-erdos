"""Exact sequential second-moment certificate for the pure-cover problem."""
from collections import Counter, defaultdict
from math import gcd, prod
from functools import lru_cache
from frontier import T, BASE, PRICE, factors, extra, budget
from verify_pool import load, require, verify_rows

SCALE=10**14
ANCHORS=((4,5),(6,7),(12,13),(18,19))
LINE={5:(10,11),7:(28,29)}
SKIP=set(ANCHORS)|set(LINE.values())

def up(a,b):
    return (a+b-1)//b

@lru_cache(None)
def part(e,q):
    v=1
    while e%(v*q)==0:
        v*=q
    return v

@lru_cache(None)
def form(e,p,m):
    """Primitive projection (modulus, coefficient of k, coefficient of l)."""
    require(e%m==0,('not a divisor',e,p,m))
    a=b=0
    d=1
    for q in factors(m):
        s=part(m,q)
        x,y=pow(2,e//s,p),pow(3,e//s,p)
        if pow(x,s//q,p)!=1:
            u,v=1,next(j for j in range(s) if pow(x,j,p)==y)
        else:
            u,v=next(j for j in range(s) if pow(y,j,p)==x),1
        require(gcd(u,v,s)==1 and pow(x,v,p)==pow(y,u,p) and
                (pow(x,s//q,p)!=1 or pow(y,s//q,p)!=1),('bad projection',p,s))
        a+=d*((u-a)*pow(d,-1,s)%s)
        b+=d*((v-b)*pow(d,-1,s)%s)
        d*=s
    return (m,a,b)

@lru_cache(None)
def values(f):
    m,a,b=f
    return tuple((a*k+b*l)%m for k in range(36) for l in range(36))

def masks():
    data=list(zip(*(values(form(e,p,e)) for e,p in ANCHORS)))
    require(len(set((a,b) for a,b,c,d in data))==24,'translation')
    stabilizer=set((c,d) for a,b,c,d in data if not (a or b))
    seen=set()
    for i in range(12):
        for j in range(18):
            if (i,j) in seen:
                continue
            seen.update(((i+s)%12,(j+t)%18) for s,t in stabilizer)
            yield (i,j),tuple(x for x,(a,b,c,d) in enumerate(data)
                              if a and b and c!=i and d!=j)
    require(len(seen)==12*18,'orbit coverage')

def directions(m):
    seen=set()
    for a in range(m):
        for b in range(m):
            if (a,b) in seen or gcd(a,b,m)!=1:
                continue
            seen.update((a*i%m,b*i%m) for i in range(m) if gcd(i,m)==1)
            yield m,a,b

def base_numerator(mask,f,h=None):
    """Amplification over the uniform congruence probability, denominator len(mask)."""
    if f is None:
        return 1296
    m,a,b=f
    X=values(f)
    if h is None:
        return m*max(Counter(X[z] for z in mask).values())
    n,c,d=h
    Y=values(h)
    return m*n//gcd(m,n,a*d-b*c)*max(Counter((X[z],Y[z]) for z in mask).values())

def check_base(mask):
    for g,limit in BASE.items():
        num=max(base_numerator(mask,f) for f in directions(g))
        require(num*1000<=limit*len(mask),('base cap',g,num,len(mask)))

def project(e,p,q):
    # A term with largest prime q >= 11 has weight q/(q-part of e).
    # q=1 denotes a term measured directly on the initial coordinates.
    d=e//part(e,q) if q!=1 else e
    f=form(e,p,gcd(d,36))
    return (d,p,e,f,factors(d))

def overlap(i,j):
    """Index-saving factor for two compatible projected rows, without q."""
    a,p,e,_,_=i
    b,t,h,_,_=j
    g=gcd(a,b)
    result=1
    for r in factors(g):
        s=part(g,r)
        _,x,y=form(e,p,s)
        _,z,w=form(h,t,s)
        result*=gcd(s,x*w-y*z)
    return result

def coeffs(rows):
    groups=defaultdict(list)
    for e,p in rows:
        if (e,p) in SKIP:
            continue
        q=max(factors(e))
        if q<11:
            q=1
        groups[q].append(project(e,p,q))
    cost=defaultdict(Counter)
    charges=defaultdict(Counter)
    for q,L in sorted(groups.items()):
        if q==1:
            for d,p,e,f,F in L:
                R=[r for r in F if r>=5 and form(e,p,r)==form(*LINE[r],r)]
                c=up(SCALE*prod(R),e*prod(r-1 for r in R))
                cost[q][(f,None)]+=c
                charges[p][(f,None)]+=2*c
            continue
        r=budget(q)
        if len(L)<=r:
            continue
        den=(2*r-1)*(q-r)
        for idx,i in enumerate(L):
            a,p,e,f,F=i
            for j in L[:idx]:
                b,t,h,k,H=j
                R=[s for s in set(F+H) if s>=5]
                num=q*q*overlap(i,j)*prod(R)
                denom=e*h*den*prod(s-budget(s) for s in R)
                # Two simultaneous further lifts at a common base prime may
                # impose another condition on the visible pair. Use the
                # pointwise bound there, without assuming independence.
                g=gcd(a,b)
                key=(None,None) if g%8==0 or g%27==0 else tuple(sorted((f,k)))
                c=up(SCALE*num,denom)
                cost[q][key]+=c
                charges[p][key]+=c
                charges[t][key]+=c
    return cost,charges

def evaluate(rows,verbose=True):
    table,charges=coeffs(rows)
    orbits=list(masks())
    require(len(orbits)==12 and set(BASE)=={g for g in range(1,37) if 36%g==0},'base')
    worst=0
    total_lower_bound=10**10
    for rep,mask in orbits:
        check_base(mask)
        mass={k:base_numerator(mask,*k) for k in set().union(*table.values())}
        val={q:sum(c*mass[k] for k,c in C.items()) for q,C in table.items()}
        w=up(sum(val.values()),len(mask))
        den=2*SCALE*len(mask)
        bills=[sum(c*mass[k] for k,c in C.items()) for C in charges.values()]
        require(sum(bills)==2*sum(val.values()),'charge total')
        penalty=sum(max(0,PRICE*b-den) for b in bills)
        needed=PRICE-penalty//den
        total_lower_bound=min(total_lower_bound,needed)
        worst=max(worst,w)
        if verbose:
            print(rep,len(mask),up(val[1],len(mask)),w,needed,flush=True)
    print("Rows",len(rows),"worst bound in units of 1/"+str(SCALE),worst,flush=True)
    return worst,total_lower_bound

def main():
    rows=load('orders.txt')+load('additional.txt')
    verify_rows(rows)
    E=set(extra())
    tested=[(e,p) for e,p in rows if e<=T or e in E]
    require(SKIP<=set(tested),'anchors')
    print('Exceptional orders',len(E),'max',max(E),'rows',len(tested),flush=True)
    print('offsets, mask size, initial and total bounds in 1/'+str(SCALE)+', cardinality')
    worst,total_lower_bound=evaluate(tested)
    print("Number required outside census",up((SCALE-worst)*PRICE,SCALE))
    print("Number required in total",total_lower_bound)

if __name__=='__main__':
    main()
