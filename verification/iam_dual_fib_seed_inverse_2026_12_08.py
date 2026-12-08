#!/usr/bin/env python3
"""Dual independently seeded Fibonacci channels; exact rank-one inverse.
Scalar integer target is only a projection, not a second independently known channel.
"""
from math import gcd,isqrt
from random import Random
from time import perf_counter

def basis(lo):
    r,s=1,2
    while s*(r+s)<=lo:r,s=s,r+s
    assert gcd(r,s)==1 and r*s<=lo
    return r,s

def lift(n,r,s):
    # Independent seed coordinates b,a in the exact consecutive Fib basis.
    b=(n*pow(r,-1,s))%s
    a=(n-r*b)//s
    assert r*b+s*a==n and 0<=b<s
    return b,a

def project(p,q,r,s):
    b,a=lift(p,r,s);d,c=lift(q,r,s)
    x,u,v,z=b*d,b*c,a*d,a*c
    y=u+v; w=u-v
    assert x*z==u*v and y*y-4*x*z==w*w
    assert r*r*x+r*s*y+s*s*z==p*q
    # The two fundamental residues are separate channels, not an extra N observation.
    assert (x-p*q*pow(r*r,-1,s))%s==0
    assert (z-p*q*pow(s*s,-1,r))%r==0
    # Multiply the true golden state, retaining both lanes.
    left=(r*b,s*a);right=(r*d,s*c)
    P0=left[0]*right[0]+left[1]*right[1]
    P1=left[0]*right[1]+left[1]*right[0]+left[1]*right[1]
    assert (P0,P1)==(r*r*x+s*s*z,r*s*y+s*s*z)
    assert P0+P1-s*s*z==p*q
    return x,y,z,w

def dual_word_residual(left,right,target_pair):
    """Both independently supplied target components need their own closure.
    Values in the four input channels are independently encoded Fibonacci words.
    Reuse the proved scalar local comparator; do not form a missing lane by star.
    """
    from collections import defaultdict
    from itertools import product
    from iam_fibonacci_word_inverse_2026_12_08 import word,cell,target,add
    U=tuple(map(word,left));V=tuple(map(word,right));H=[]
    for terms,n in zip((((0,0),(1,1)),((0,1),(1,0),(1,1))),target_pair):
        h=defaultdict(int)
        for a,b in terms:
            for i,j in product(U[a],V[b]):
                for k,v in cell(i,j).items():add(h,k,v)
        for k,v in target(n).items():add(h,k,-v)
        H.append(h)
    return H

def test_dual_local():
    from iam_fibonacci_word_inverse_2026_12_08 import carry,local_carry,reflected_quotient,multiply_kernel
    rng=Random(20261209);ok=bad=rad=0
    for bits in (5,8,16,32,64,128):
        for _ in range(8):
            l=tuple(rng.getrandbits(bits) for _ in range(2));r=tuple(rng.getrandbits(bits) for _ in range(2))
            a,b=l;c,d=r;w=(a*c+b*d,a*d+b*c+b*d)
            H=dual_word_residual(l,r,w)
            for h in H:
                c,e=carry(h);assert not e
                lc,R=local_carry(h);assert lc==reflected_quotient(c)
                rad=max(rad,R);ok+=1
            # Corrupt either component separately; the other must stay exact.
            for k in (0,1):
                t=list(w);t[k]+=1
                hh=dual_word_residual(l,r,t)
                assert [carry(h)[1] for h in hh]==([-5,0] if k==0 else [0,-5])
                lc,_=local_carry(hh[k]);assert multiply_kernel(lc)!=hh[k]
                bad+=1
    print(f'Dual word independent lane closures: {ok}; isolated incorrect-lane rejections: {bad}; largest local radius: {rad}')

def scale_transport(p,q,r,s):
    b,a=lift(p,r,s);d,c=lift(q,r,s)
    x,y,z,w=project(p,q,r,s)
    original=(r,s,b,a,d,c,x,y,z,w);checks=0
    for _ in range(30):
        r,s=s,r+s;b,a=a-b,b;d,c=c-d,d
        x,y,z,w=x-y+z,y-2*x,x,-w
        assert r*b+s*a==p and r*d+s*c==q
        assert (x,y,z,w)==(b*d,b*c+a*d,a*c,b*c-a*d)
        assert r*r*x+r*s*y+s*s*z==p*q and y*y-4*x*z==w*w
        assert (x-p*q*pow(r*r,-1,s))%s==0 and (z-p*q*pow(s*s,-1,r))%r==0
        checks+=1
    for _ in range(30):
        r,s=s-r,r;b,a=a,b+a;d,c=c,d+c
        x,y,z,w=z,y+2*z,x+y+z,-w
        assert r*b+s*a==p and r*d+s*c==q
        assert (x,y,z,w)==(b*d,b*c+a*d,a*c,b*c-a*d)
        checks+=1
    assert (r,s,b,a,d,c,x,y,z,w)==original
    return checks

def solve(N,bits):
    """Search product-seed lift coordinates only, not the factor values.
    The equal known bit width is a test condition; can instead supply bounds.
    """
    lo,hi=1<<(bits-1),(1<<bits)-1
    r,s=basis(lo)
    x0=(N*pow(r*r,-1,s))%s;z0=(N*pow(s*s,-1,r))%r
    amin=(lo-r*(s-1)+s-1)//s;amax=hi//s
    xmax=(s-1)**2;zmin,zmax=amin*amin,amax*amax
    zstart=zmin+(z0-zmin)%r
    counts={'x':0,'rectangles':0,'nonnegative':0,'square':0,'gcd':0}
    for x in range(x0,xmax+1,s):
        counts['x']+=1
        # Since y>=0 for this chart, restrict before testing square closure.
        zcap=min(zmax,(N-r*r*x)//(s*s))
        for z in range(zstart,zcap+1,r):
            counts['rectangles']+=1
            num=N-r*r*x-s*s*z
            assert num%(r*s)==0
            y=num//(r*s)
            if not 0<=y<=2*(s-1)*amax:continue
            delta=y*y-4*x*z
            if delta<0:continue
            counts['nonnegative']+=1
            w=isqrt(delta)
            if w*w!=delta or (y-w)%2:continue
            counts['square']+=1
            u=(y+w)//2;v=(y-w)//2
            assert u*v==x*z
            # Projections of the two rows/columns are b*q,a*q,d*p,c*p.
            # No trial divisor over p or q is used.
            for row in (r*x+s*u,r*x+s*v,r*v+s*z,r*u+s*z):
                g=gcd(N,row);counts['gcd']+=1
                if 1<g<N and lo<=g<=hi and lo<=N//g<=hi:
                    p,q=sorted((g,N//g))
                    # Candidate need not encode the discovered factors canonically;
                    # independent verification of result is the integer product.
                    assert p*q==N
                    return (p,q),counts,(r,s),(x,u,v,z)
    return None,counts,(r,s),None

def trial(N,bits):
    cnt=0
    for p in range((1<<(bits-1))|1,isqrt(N)+1,2):
        cnt+=1
        if N%p==0:return (p,N//p),cnt
    return None,cnt

def nextprime(n):
    from sympy import nextprime
    return int(nextprime(n))

def main():
    rng=Random(20261208);checks=scale_checks=0
    for bits in (5,8,16,32,64,128):
        r,s=basis(1<<(bits-1))
        for _ in range(100):
            p=rng.randrange(1<<(bits-1),1<<bits);q=rng.randrange(1<<(bits-1),1<<bits)
            x,y,z,w=project(p,q,r,s)
            # A true row always reveals a divisor; not necessarily a prime for arbitrary p,q.
            assert gcd(p*q,r*x+s*((y+w)//2))%q==0
            checks+=1
            scale_checks+=scale_transport(p,q,r,s)
    print('Exact independently seeded dual-fib product/projection checks:',checks)
    print('Reversible dual-seed scale transport steps:',scale_checks)
    test_dual_local()
    print('BITS,N,DUAL_SEC,RECTANGLES,SQUARES,TRIAL_SEC,TRIAL_DIVISIONS,FACTORS')
    for bits in (6,8,10,12,16,20):
        for _ in range(3 if bits<=16 else 1):
            while True:
                p=nextprime(rng.randrange(1<<(bits-1),(1<<bits)-8));q=nextprime(rng.randrange(1<<(bits-1),(1<<bits)-8))
                if p!=q and p.bit_length()==q.bit_length()==bits:break
            N=p*q
            t=perf_counter();ans,counts,rs,M=solve(N,bits);dt=perf_counter()-t
            t=perf_counter();ans2,cnt=trial(N,bits);dt2=perf_counter()-t
            assert ans==ans2==tuple(sorted((p,q)))
            print(f'{bits},{N},{dt:.6f},{counts["rectangles"]},{counts["square"]},{dt2:.6f},{cnt},{ans}',flush=True)
if __name__=='__main__':main()
