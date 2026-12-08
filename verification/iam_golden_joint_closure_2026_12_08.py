#!/usr/bin/env python3
"""Exact rank of the common golden closure ideal; no scalar-norm alias."""
from itertools import combinations
from math import gcd
from random import Random
from time import perf_counter
from functools import lru_cache
from iam_prime_curve_factorization_2026_12_08 import exact_string, division_string, norm_pair, GF, roots, Curve, primes

def turn(u):
    a,b=u;return b,a+b # multiplication by phi in integral coefficient frame

def wedge(u,v):return u[0]*v[1]-u[1]*v[0]

def orthogonal(u):
    a,b=u;return -b,a

def dot(u,v):return u[0]*v[0]+u[1]*v[1]

def ideal_index(*pairs):
    cols=[v for u in pairs for v in (u,turn(u))]
    return gcd(*(wedge(a,b) for a,b in combinations(cols,2)))

def common_support(N,*pairs):
    """A proper gcd is a divisor; index modulo N requires no factor truth."""
    return gcd(N,ideal_index(*pairs))

def mod_string(N):
    F=GF(N);S=division_string(F,F.phi)
    return lambda k:(S(k)%N,S(k)//N)

def rank_checks():
    rng=Random(60030);total=0
    for p in primes(229):
        rr=roots(p)
        for _ in range(600):
            V=[(rng.randrange(p),rng.randrange(p)) for _ in range(rng.randrange(1,5))]
            # Explicitly synthesize lots of zeros / same and opposite arms.
            if rr[0] is not None and rng.randrange(2):
                V=[(-rng.choice(rr)*b%p,b) for _,b in V]
            elif rng.randrange(8)==0:V=[(0,0) for u in V]
            if rr[0] is None:want=all(u==(0,0) for u in V)
            else:want=any(all((a+b*r)%p==0 for a,b in V) for r in rr)
            assert (common_support(p,*V)==p)==want
            assert all(wedge(a,b)==dot(orthogonal(a),b) for a,b in combinations(V,2))
            total+=1
    print('PASS',total,'common prime-support / orthogonal checks including ramified 5')

def exact_checks():
    W=exact_string();t=perf_counter();k=0
    for m in range(1,151):
        for n in range(1,m+1):
            assert ideal_index(W(m),W(n))==abs(norm_pair(W(gcd(m,n))))
            k+=1
    rng=Random(181600)
    for _ in range(240):
        m,n=(rng.randrange(1,513) for i in range(2))
        assert ideal_index(W(m),W(n))==abs(norm_pair(W(gcd(m,n))))
        k+=1
    x,y=W(199),W(203)
    assert gcd(abs(norm_pair(x)),abs(norm_pair(y)))==181
    assert ideal_index(x,y)==1 and wedge(x,y)%181==179
    print('PASS',k,'exact ideal-index strong divisibility comparisons (observed, not a general theorem)',round(perf_counter()-t,3),'s')
    print('alias 181: scalar common gcd',181,'joint index',1,'wedge mod181',179)

def composite_scan():
    # Only odd, split, smooth small prime products used to create an audit set.
    # The solver sees N and the fixed index cap, not the factors or arm orders.
    ps=[p for p in primes(199) if p>5 and len(roots(p))==2]
    def solve(N,cap):
        W=mod_string(N);aliases=[];count=0
        for k in range(1,cap+1):
            u=W(k);d=gcd(N,norm_pair(u));c=gcd(N,*u)
            if d not in (1,N):return 'scalar',d,k,count
            if c not in (1,N):return 'coeff',c,k,count
            if d==N:
                for j,v in aliases:
                    count+=1;g=common_support(N,u,v)
                    if 1<g<N:return 'joint',g,(j,k),count
                # Ignore all-zero states: they cannot add an independent arm.
                if c!=N:aliases.append((k,u))
        return 'unknown',0,None,count
    results={};witness=None
    for p,q in combinations(ps,2):
        N=p*q;r=solve(N,512);results[r[0]]=results.get(r[0],0)+1
        if r[1]:assert r[1] in (p,q)
        if r[0]=='joint' and witness is None:witness=(N,p,q,r)
    print('composite scan',results,'first joint',witness)
    # Stress full aliases with independent pairs, deliberately not a general search test.
    count=0;first=None
    for p,q in combinations(ps,2):
        N=p*q;W=mod_string(N);aliases=[]
        for k in range(1,257):
            u=W(k)
            if gcd(norm_pair(u),N)==N and gcd(N,*u)==1:
                for j,v in aliases:
                    g=common_support(N,u,v)
                    if 1<g<N:
                        assert g in (p,q);count+=1
                        if first is None:first=(N,p,q,j,k,v,u,g)
                aliases.append((k,u))
    print('conditioned full-norm aliases resolved by joint wedge',count,'first',first)
if __name__=='__main__':
    rank_checks();exact_checks();composite_scan()
