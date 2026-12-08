#!/usr/bin/env python3
"""Exact exploratory tests: golden integer words, h30 winding fold,
prime norm rays, and native common-ideal factor witnesses."""
from math import comb,gcd,isqrt
from itertools import combinations
from collections import Counter,defaultdict
from random import Random
from sympy import isprime,primerange,Poly,symbols

def add(u,v):return u[0]+v[0],u[1]+v[1]
def sub(u,v):return u[0]-v[0],u[1]-v[1]
def mul(u,v):
    a,b=u;c,d=v
    return a*c+b*d,a*d+b*c+b*d
def cj(u):return u[0]+u[1],-u[1]
def norm(u):a,b=u;return a*a+a*b-b*b
def power(u,n):
    assert n>=0
    out=(1,0)
    while n:
        if n&1:out=mul(out,u)
        u=mul(u,u);n//=2
    return out
PHI=(0,1);G=1364
Y=mul((G,0),power(PHI,15))
assert power(PHI,30)==add((1,0),Y)
def fibs(n):
    f=[0,1]
    while f[-1]<=n:f.append(f[-1]+f[-2])
    return f
def word(n):
    f=fibs(n);a={};v=n
    for i in range(len(f)-1,1,-1):
        if f[i]<=v:v-=f[i];a[i]=1
    assert v==0 and all(i+1 not in a for i in a)
    return a
def lift(n):
    a=eval_poly(word(n))
    assert a[1]==n
    assert a[0]==(isqrt(5*(n+1)**2)-(n+1))//2
    return a
def eval_poly(d):
    u=(0,0)
    for i,a in d.items():u=add(u,mul((a,0),power(PHI,i)))
    return u
def fold(d):
    m=defaultdict(int)
    for i,a in d.items():
        k,r=divmod(i,30)
        for j in range(k+1):m[r,j]+=a*comb(k,j)
    return {i:a for i,a in m.items() if a}
def unfold(m):
    d=defaultdict(int)
    for (r,j),a in m.items():
        # Y^j=(X^30-1)^j.
        for k in range(j+1):d[30*k+r]+=a*(-1)**(j-k)*comb(j,k)
    return {i:a for i,a in d.items() if a}
def eval_fold(m,depth=None):
    u=(0,0)
    for (r,j),a in m.items():
        if depth is None or j<depth:
            u=add(u,mul((a,0),mul(power(PHI,r),power(Y,j))))
    return u
def fold_product(m,n):
    p=defaultdict(int)
    for (r,j),a in m.items():
        for (s,k),b in n.items():
            q,t=divmod(r+s,30)
            p[t,j+k]+=a*b
            if q:p[t,j+k+1]+=a*b
    return {i:a for i,a in p.items() if a}
def raw_product(a,b):
    d=defaultdict(int)
    for i,v in a.items():
        for j,w in b.items():d[i+j]+=v*w
    return dict(d)
def lift_tests():
    rng=Random(60030)
    for _ in range(5000):
        n=rng.getrandbits(rng.randrange(1,513));lift(n)
    checks=0
    for _ in range(320):
        n=rng.getrandbits(rng.randrange(1,513));d=word(n);m=fold(d)
        assert unfold(m)==d and eval_fold(m)==lift(n)
        for k in (1,2,3,6,12,18):
            u=eval_fold(m,k);v=lift(n);g=G**k
            assert all((a-b)%g==0 for a,b in zip(u,v));checks+=1
    for _ in range(72):
        a=word(rng.getrandbits(rng.randrange(1,257)));b=word(rng.getrandbits(rng.randrange(1,257)))
        A,B=fold(a),fold(b);C=fold_product(A,B)
        assert unfold(C)==raw_product(a,b)
        x,y=eval_fold(A),eval_fold(B)
        assert eval_fold(C)==mul(x,y)
        # Four oriented rails, not a claim that the canonical lift is multiplicative.
        assert mul(sub(x,cj(x)),sub(y,cj(y)))==(5*x[1]*y[1],0)
    f=fibs(2**300);L=lambda i: (f[i-1]+f[i+1] if i else 2) if i>=0 else (-1)**(-i)*L(-i)
    for i in range(2,160):
        for j in range(2,160):assert 5*f[i]*f[j]==L(i+j)-(-1)**j*L(i-j)
    print('PASS 5000 canonical lifts, 320 lossless h30 folds,',checks,'modular depth checks, 72 fold products, 24964 phase sum/difference identities')
    print('h30 step',power(PHI,30),'turn increment',Y,'L15',G)

def Q(t):return t*t+t-1
def R(t):return t**4+t**3-4*t*t-4*t+1
def ray_tests():
    for c in (-9,-7,-5,-3,-1,1,3,5,7,9):
        n=sum(isprime(t*t+t+c) for t in range(1,20001))
        print('quadratic offset',c,'primes',n,'of 20000')
    for c in (-3,-1,0,1,3,5):
        n=sum(isprime(R(t)+c-1) for t in range(3,20003))
        print('quartic constant',c,'primes',n,'of 20000')
    cnt=Counter();x=symbols('x')
    for p in primerange(7,1000):
        p=int(p);d=next(k for k in range(1,5) if pow(p,k,30) in (1,29))
        fs=Poly(x**4+x**3-4*x*x-4*x+1,x,modulus=p).factor_list()[1]
        deg=tuple(sorted(f.degree() for f,e in fs for _ in range(e)))
        assert deg==(d,)*(4//d);cnt[p%30,deg]+=1
        assert sum((r*r-r-1)%p==0 for r in range(p))==(2 if p%5 in (1,4) else 0)
    print('PASS',sum(cnt.values()),'quartic factor pattern and golden split checks',sorted(cnt.items()))
    # Spiral addresses: use the exact edge formulas, no picture detection.
    for r in range(2,10001):
        assert Q(2*r)==(2*r+1)**2-2*r-2
        assert Q(2*r-1)==(2*r+1)**2-6*r-2

def roundfrac(a,b):
    if b<0:a,b=-a,-b
    return (2*a+b)//(2*b)
def golden_gcd(x,y):
    while y!=(0,0):
        d=norm(y);c=mul(x,cj(y));q=tuple(roundfrac(v,d) for v in c)
        r=sub(x,mul(q,y));assert abs(norm(r))<abs(d)
        x,y=y,r
    return x
def reps(N):
    # Complete reduced positive unit-conjugacy sector; not a scalable search.
    ans=[]
    for b in range(isqrt(N//5)+1):
        z=4*N+5*b*b;w=isqrt(z)
        if w*w==z and (w-b)%2==0:
            a=(w-b)//2
            if 2*b<=a:ans.append((a,b));assert norm((a,b))==N
    return ans
def turn(u):return u[1],u[0]+u[1]
def wedge(u,v):return u[0]*v[1]-u[1]*v[0]
def index(u,v):
    return gcd(*(wedge(a,b) for a,b in combinations((u,turn(u),v,turn(v)),2)))
def norm_tests():
    ps=list(map(int,primerange(2,10000)));nr=0
    for p in ps:
        assert len(reps(p))==int(p==5 or p%5 in (1,4))
        if p%5 in (1,4):
            r=next(r for r in range(p) if (r*r-r-1)%p==0)
            z=golden_gcd((p,0),(-r,1));assert abs(norm(z))==p;nr+=1
    print('PASS',len(ps),'prime sector counts;',nr,'split prime generators')
    split=[p for p in ps if 5<p<300 and p%5 in (1,4)]
    for p,q in combinations(split,2):
        N=p*q;rs=reps(N);assert len(rs)==2
        d=gcd(N,index(*rs));assert d in (p,q)
    print('PASS',comb(len(split),2),'split semiprime reduced-pair counts and proper factor recoveries')
    c=0
    for p,q,r in combinations(split[:8],3):
        N=p*q*r;assert len(reps(N))==4;c+=1
    print('PASS',c,'three-split-prime reduced-sector counts')
    N=209;rs=reps(N);print('N',N,'reps',rs,'common index',index(*rs))
    assert rs==[(14,1),(13,5)] and index(*rs)==19
if __name__=='__main__':
    lift_tests();ray_tests();norm_tests()
