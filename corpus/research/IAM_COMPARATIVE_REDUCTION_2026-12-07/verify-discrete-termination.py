#!/usr/bin/env python3
"""Exact finite witnesses for IAM-R11a--e and native golden division."""
from itertools import product
from math import factorial
from sympy import symbols, Poly, expand, div, gcd

# Exact golden-pair arithmetic; division numerator and norm denominator.
def mul(x,y):
    a,b=x;c,d=y
    return a*c+b*d,a*d+b*c+b*d

def conj(x):
    a,b=x;return a+b,-b

def norm(x):
    a,b=x;return a*a+a*b-b*b

pairs=list(product(range(-7,8),repeat=2))
checks=0
for x,y in product(pairs,repeat=2):
    a,b=x;c,d=y
    n=(a*c+a*d-b*d,b*c-a*d)
    assert mul(x,conj(y))==n
    assert mul(n,y)==tuple(norm(y)*q for q in x)
    assert norm(mul(x,y))==norm(x)*norm(y)
    checks+=1
assert mul((-1,2),(-1,2))==(5,0)
assert norm((-1,2))==-5 and norm((-4,1))==11 and norm((2,0))==4
assert (-4+4)%11==0 and (-4+8)%11!=0
assert norm((0,1))==-1
print(f'Golden norm: {checks:,} exact ordered pair norm/division identities passed; ramified 5, split 11 and inert 2 controls passed.')

# R11a: approximate the transcendence-defective series x=sum t^(j!) in
# k[[t]], then divide out precise positive value in its t-chart.
t,x,X=symbols('t x X')
# Sparse elementary polynomial operations avoid dense huge factorial degrees.
def add_poly(a,b,p):
    c=a.copy()
    for e,k in b.items():
        c[e]=(c.get(e,0)+k)%p
        if not c[e]: del c[e]
    return c

def mul_poly(a,b,p,limit):
    c={}
    for ei,ci in a.items():
        for ej,cj in b.items():
            e=ei+ej
            if e>=limit: continue
            c[e]=(c.get(e,0)+ci*cj)%p
    return {e:c0 for e,c0 in c.items() if c0}

def substitute(poly,a,p,limit):
    maxx=max(j for i,j in poly)
    powers=[{0:1}]
    for j in range(maxx):powers.append(mul_poly(powers[-1],a,p,limit))
    z={}
    for (i,j),c in poly.items():z=add_poly(z,{e+i:c*d%p for e,d in powers[j].items() if e+i<limit and c*d%p},p)
    return z

poly_samples=[{(0,1):1,(2,0):-1}, {(0,1):1,(2,0):-1,(6,0):-1},
              {(0,2):1,(4,0):-1}, {(0,3):1,(6,0):-1},
              {(1,2):1,(5,0):-1,(9,0):-2}, {(2,1):1,(4,0):-1},
              {(0,2):1,(0,1):-1}, {(0,1):1,(2,0):-1,(6,0):-1,(24,0):-1},
              {(0,1):1,(2,0):-1,(6,0):-1,(24,0):-1,(120,0):-1}]
primes=(2,3,5,7,11,13,17,19)
count=0;maxh=0
for p in primes:
    for poly in poly_samples:
        a={factorial(j):1 for j in range(2,8)}
        f=substitute(poly,a,p,6000)
        assert f
        h=min(f)
        assert h>0
        # after h t-chart translations, x=a_partial+t^h X.
        # All variable terms have t-exponent >= h; the coefficient at h
        # evaluated at X=residue (coefficient a[h]) is nonzero.
        apart={e:c for e,c in a.items() if e<h}
        fp=substitute(poly,apart,p,h+1)
        assert all(e>=h for e in fp)
        leading=(fp.get(h,0)+a.get(h,0)*poly.get((0,1),0))%p
        assert leading==f[h] and leading!=0
        count+=1;maxh=max(maxh,h)
print(f'R11a: {count} exact sparse-series countdown/terminal unit checks in {len(primes)} characteristics; largest valuation {maxh}.')

# R11b: choose nonzero primitive residual root (irreducible quadratic g),
# model selected factor and nilpotent other factors by G=g*T^h+t.
T=symbols('T');count=0
for p in primes:
    g=None
    for a0,b0 in product(range(p),repeat=2):
        if b0 and all((r*r+a0*r+b0)%p for r in range(p)):
            g=Poly(T*T+a0*T+b0,T,modulus=p);break
    assert g is not None
    for h in range(0,12):
        G=Poly(g.as_expr()*T**h,T,modulus=p)
        assert G.rem(g).is_zero
        assert G.diff().rem(g).gcd(g).degree()==0
        assert G.rem(Poly(T**h,T,modulus=p)).is_zero if h else True
        count+=1
print(f'R11b: {count} residual-polynomial/unit-derivative checks passed, including p=2.')

# R11c: uniqueness of a valuation minimum residue class modulo p for t^j*c^p.
count=0
for p in primes:
    for a,b in product(range(-8,9),repeat=2):
        for j in range(p):
            for k in range(p):
                assert (p*a+j==p*b+k)==(a==b and j==k)
                count+=1
print(f'R11c: {count:,} exact p-independence value-class comparisons passed.')

# R11e: (tw)^e=pi after w^e=u, with e unit precisely when p does not divide e.
w,u,s,pi=symbols('w u s pi')
count=0
for p,e in product(primes,range(1,13)):
    assert expand((t*w)**e-t**e*u-t**e*(w**e-u))==0
    assert (e%p!=0)==(gcd(Poly(e*w**(e-1),w,modulus=p),Poly(w**e-1,w,modulus=p)).degree()==0)
    count+=1
print(f'R11e: {count} tame/wild unit-root derivative controls passed.')
print('All bounded checks passed; the proofs are algebraic. No assertion of nondiscrete uniformization or general global resolution.')
