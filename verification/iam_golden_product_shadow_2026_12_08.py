#!/usr/bin/env python3
"""Exact canonical product-shadow, dual seed scale, and primitive ray checks."""
from math import isqrt,gcd
from random import Random

def add(x,y):return x[0]+y[0],x[1]+y[1]
def mul(x,y):
    a,b=x;c,d=y
    return a*c+b*d,a*d+b*c+b*d
def scale(x,n):return x[0]*n,x[1]*n
def conj(x):return x[0]+x[1],-x[1]
def tr(x):return 2*x[0]+x[1]
def norm(x):return x[0]*x[0]+x[0]*x[1]-x[1]*x[1]
def power(x,n):
    r=(1,0)
    while n:
        if n&1:r=mul(r,x)
        x=mul(x,x);n>>=1
    return r
def floorphi_inv(n):
    assert n>=0
    return (isqrt(5*n*n)-n)//2
def canonical(n):return floorphi_inv(n+1),n

def fib_cover(bound):
    r,s=1,1
    while s<=bound:r,s=s,r+s
    return r,s

def band(N):
    # balanced q/p < 2; S >= sqrt(9N/2).
    h=(9*N+1)//2;S=isqrt(h)
    if S*S<h:S+=1
    lo=N-S+floorphi_inv(2*N+S)+1
    return lo,lo+S-1

def product_phase(a,b,r,s):
    rem=(b+1)*r-a*s
    return 2*r-s<=rem<3*r-s

def inverse(N):
    lo,hi=band(N);r,s=fib_cover(max(hi+1,2*N+(hi-lo+1)))
    a,rem=divmod((lo+1)*r,s)
    d=(lo-N)**2-4*N*(a-N)
    masks=[(m,{i*i%m for i in range(m)}) for m in (64,63,65,11)]
    passed=squares=0
    for b in range(lo,hi+1):
        if 2*r-s<=rem<3*r-s and d>=0 and all(d%m in q for m,q in masks):
            passed+=1;w=isqrt(d)
            if w*w==d:
                squares+=1
                for x in ((b-N+w)//2,(b-N-w)//2):
                    g=gcd(x,N)
                    if 1<g<N:return g,b-lo+1,passed,squares
        rem+=r;c=rem>=s
        if c:rem-=s;a+=1
        d+=2*b+1-2*N-4*N*c
    return None,hi-lo+1,passed,squares

def main():
    rng=Random(2026120833);checks=0;scalechecks=0;phasechecks=0;rootchecks=0
    for bits in (4,8,16,32,64,128,256,512):
        for _ in range(625):
            p,q=(rng.randrange(1<<(bits-1),1<<bits) for j in range(2))
            N=p*q;A=canonical(p);B=canonical(q);Z=mul(A,B);a,b=Z
            assert Z==canonical(b)
            lo,hi=band(N);assert lo<=b<=hi
            r,s=fib_cover(hi+1)
            assert a==(b+1)*r//s and product_phase(a,b,r,s)
            w=A[0]*q-B[0]*p
            assert w*w==(b-N)**2-4*N*(a-N)==b*b-2*N*tr(Z)+5*N*N
            assert gcd(N,A[0]*q)%q==0
            checks+=1
            # Chart transport restores both exact canonical factors; the mixed
            # product is not secretly identified with a conjugate seed.
            m=rng.randrange(0,100)
            U=mul(A,power((-1,1),m));V=mul(B,power((-1,1),m))
            P=mul(U,V);I=tr(mul(U,conj(V)))
            assert mul(power((0,1),2*m),P)==Z
            assert tr(Z)-(-1)**m*I==5*N
            assert I*I-4*norm(P)==5*w*w
            for j in range(3):
                U=mul(U,(-1,1));V=mul(V,(-1,1))
                P=mul(P,(2,-1));I=-I;m+=1
                assert P==mul(U,V) and I==tr(mul(U,conj(V)))
                assert mul(power((0,1),2*m),P)==Z
                assert tr(Z)-(-1)**m*I==5*N and I*I-4*norm(P)==5*w*w
                scalechecks+=1
            for z in (lo,b,hi,rng.randrange(lo,hi+1)):
                assert canonical(z)[0]==(z+1)*r//s
                e=canonical(z)[0];rem=(z+1)*r-e*s
                assert product_phase(e,z,r,s)==(floorphi_inv(z-2)<e-1<=floorphi_inv(z-1))
                phasechecks+=1
            # A Fibonacci jump adds a unit, plus at most one carry. Test
            # both signs of the conjugate increment on the exact defect.
            k=rng.randrange(2,100);rk,sk=power((0,1),k)
            az,bz=canonical(b+sk);eta=az-a-rk
            assert eta in (-1,0,1)
            d0=b*b-2*N*tr(Z)+5*N*N
            d1=bz*bz-2*N*tr((az,bz))+5*N*N
            assert d1-d0==2*b*sk+sk*sk-2*N*(2*rk+sk)-4*N*eta
    # Exact ray root transport, including repetitions/singular primes.
    for p in (2,3,5,7,11,13,17,19,23,31,127,257,1009):
        for _ in range(300):
            A=rng.randrange(1,p);b=rng.randrange(p);m=rng.randrange(-10000,10000);h=rng.randrange(p)
            C=(b*b-h*h)*pow(A,-1,p)%p
            r=(h-b)*pow(A,-1,p)%p;s=(-h-b)*pow(A,-1,p)%p
            R=(r-m)%p;S=(s-m)%p;prev=(R,S);cur=(R,S);v0=v=1
            for _ in range(8):
                bb=(A*m+b)*v%p;cc=(A*m*m+2*b*m+C)*v*v%p
                assert cur==((h*v-bb)*pow(A,-1,p)%p,(-h*v-bb)*pow(A,-1,p)%p)
                assert all((A*j*j+2*bb*j+cc)%p==0 for j in cur)
                prev,cur=cur,((prev[0]+cur[0])%p,(prev[1]+cur[1])%p)
                v0,v=v,v+v0;rootchecks+=1
    # Primitive scaling does not add a modular orientation.
    for _ in range(1000):
        N=101*103;A=rng.randrange(1,100);b=rng.randrange(-100,100);u=rng.randrange(-100,100);v=rng.randrange(1,100);d=rng.randrange(2,100)
        H=A*u+b*v;D=H*H-N*v*v
        H2=A*d*u+b*d*v;D2=H2*H2-N*(d*v)**2
        assert H2==d*H and D2==d*d*D
    # Independently compile exact carry and residue masks for random blocks,
    # including 512-bit targets. Bit-by-bit agreement with the direct formula.
    tile_checks=0
    mods=(64,63,65,11,17,19,23)
    squaresets={m:{i*i%m for i in range(m)} for m in mods}
    for bits in (16,32,64,128,256,512):
        for _ in range(100):
            N=rng.randrange(1<<(bits-1),1<<bits)|1
            lo,hi=band(N);b0=rng.randrange(lo,hi+1);length=min(64,hi-b0+1)
            r,s=fib_cover(hi+1);a0,h=divmod((b0+1)*r,s)
            D0=(b0-N)**2-4*N*(a0-N)
            phase=[0,0];masks={m:[0,0] for m in mods};direct=0
            for j in range(length):
                q,t=divmod(j*r,s)
                for c in (0,1):
                    if max(0,2*r-s+c*s-t)<=h<min(s,3*r-s+c*s-t):phase[c]|=1<<j
                    d=D0+2*(b0-N)*j+j*j-4*N*(q+c)
                    for m in mods:
                        if d%m in squaresets[m]:masks[m][c]|=1<<j
                b=b0+j;a=canonical(b)[0];d=(b-N)**2-4*N*(a-N)
                assert a==a0+q+(h+t>=s)
                assert d==D0+2*(b0-N)*j+j*j-4*N*(q+(h+t>=s))
                if product_phase(a,b,r,s) and all(d%m in squaresets[m] for m in mods):direct|=1<<j
                tile_checks+=1
            for c in (0,1):
                for m in mods:phase[c]&=masks[m][c]
            assert phase[0]&phase[1]==0 and phase[0]|phase[1]==direct
    print(f'exact tile site checks {tile_checks}')
    print(f'canonical product checks {checks}; transported dual modes {scalechecks}; phase floor/strip checks {phasechecks}; Fibonacci jump checks {checks}; root rail checks {rootchecks}; primitive scaling checks 1000')
    # True factor data only generated and checked outside the inverse.
    from sympy import nextprime
    import time
    for bits in (12,20,28,36,40):
        while True:
            p,q=(int(nextprime(rng.randrange(1<<(bits//2-1),1<<(bits//2)))) for j in range(2))
            N=p*q
            if p!=q and N.bit_length()==bits and p.bit_length()==q.bit_length()==bits//2:break
        start=time.perf_counter();g,steps,passes,squares=inverse(N);wall=time.perf_counter()-start
        assert N%g==0 and sorted((g,N//g))==sorted((p,q))
        print(f'blind {bits} N={N} factors={g},{N//g} scanned={steps} square_filter={passes} exact_squares={squares} wall={wall:.6f}')
if __name__=='__main__':main()
