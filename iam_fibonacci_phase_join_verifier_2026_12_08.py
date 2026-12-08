"""Independent exact seam and exhaustive CRT-product intersection verifier."""
from math import gcd,isqrt
from random import Random
from sympy import nextprime

def centered(z,m):return (z+m//2)%m-m//2

def pair_rows(N,m):
    for a in range(1,m):
        if gcd(a,m)==1:yield a,N*pow(a,-1,m)%m

def seam_check(N,r,s,t,m):
    eps=(-1)**m
    assert t==r+s and r*r+r*s-s*s==eps
    assert pow(s,-1,t)==(-eps*s)%t
    for a,b in pair_rows(N,s):
        e,f=centered(-r*a,s),centered(-r*b,s)
        assert (e*f-eps*N)%s==0
        for u,v in pair_rows(N,t):
            E,F=centered(-s*u,t),centered(-s*v,t)
            assert (E*F+eps*N)%t==0
            p=a+s*((u-a)*pow(s,-1,t)%t)
            q=b+s*((v-b)*pow(s,-1,t)%t)
            assert p==(eps*(s*E-t*e))%(s*t)
            assert q==(eps*(s*F-t*f))%(s*t)
            assert (p*q-N)%(s*t)==0
            yield p,q

def check(N):
    lo=isqrt(N//2);lo+=2*lo*lo<N
    hi=isqrt(N);qhi=N//lo;qlo=(N+hi-1)//hi
    r,s,m=1,2,3
    while s*(r+s)<=qhi:r,s,m=s,r+s,m+1
    t=r+s
    if gcd(N,s*t)>1:return 0,0
    ans=set();seen=set()
    for p,q in seam_check(N,r,s,t,m):
        assert (p,q) not in seen
        seen.add((p,q))
        if lo<=p<=hi and qlo<=q<=qhi and p*q==N:ans.add((p,q))
    brute={(p,N//p) for p in range(lo,hi+1) if N%p==0}
    assert ans==brute
    return len(seen),1

def main():
    rng=Random(29875);n=0;count=0
    for _ in range(100):
        p=int(nextprime(rng.randrange(17,1000)));q=int(nextprime(rng.randrange(p,2*p-1)))
        if q>=2*p:continue
        seen,hit=check(p*q);n+=seen;count+=hit
    print("EXHAUSTIVE",count,"complete charts,",n,"unique CRT pairs, seam equality and brute intersection passed")
if __name__=='__main__':main()
