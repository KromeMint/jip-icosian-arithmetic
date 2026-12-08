#!/usr/bin/env python3
"""Independent exact checks for family-quotient and relation-normalization proofs."""
from math import gcd,isqrt
from random import Random
from itertools import product

def defect(R):
    x,y,z=R;return y*y-4*x*z

def lift(R):
    x,y,z=R;return x-y+z,y-2*x,x

def readout(R,r,s):
    x,y,z=R;return r*r*x+r*s*y+s*s*z

def linear(R,V):
    x,y,z=R;u,v,w=V;return 2*y*v-4*(x*w+u*z)

def roots(N,p,q,d):
    a=[x for x in range(p) if x*x%p==d%p];b=[x for x in range(q) if x*x%q==d%q]
    return [(x+p*((y-x)*pow(p,-1,q)%q))%N for x,y in product(a,b)]

def main():
    rng=Random(81712026);family=scale=normal=orient=0
    for width in (16,64,128,256,512):
        for _ in range(100):
            N=rng.getrandbits(width)|1|(1<<(width-1));r,s=1,2
            for i in range(rng.randrange(1,25)):r,s=s,r+s
            x=N*pow(r*r,-1,s)%s+s*rng.randrange(1,20)
            z0=N*pow(s*s,-1,r)%r;y0=(N-r*r*x-s*s*z0)//(r*s)
            assert readout((x,y0,z0),r,s)==N
            A=2*r*x+s*y0;B=(r*x+N*pow(r,-1,s*s))%(s*s)
            assert A%(s*s)==B and (B*B-4*N*x)%(s*s)==0
            for h in (-31,-1,0,1,59):
                rr=r+h*s;assert gcd(rr,s)==1
                assert (rr*x+N*pow(rr,-1,s*s))%(s*s)==B
                assert ((-rr)*x+N*pow(-rr,-1,s*s))%(s*s)==(-B)%(s*s)
                family+=1
            k=rng.randrange(1,31);a=rng.getrandbits(width)|1;b=rng.getrandbits(width)
            R=(k,2*b-2*k,N-2*b+k);V=(0,2*a,-2*a);r=s=1
            for j in range(30):
                assert readout(R,r,s)==N and readout(V,r,s)==0
                assert defect(R)==4*(b*b-k*N) and linear(R,V)==8*a*b and defect(V)==4*a*a
                R=lift(R);V=lift(V);r,s=s,r+s;scale+=1
    ps=(7,17,23,31,41,47,71,73,79,89,97,101,103,107,109,127)
    for p,q in product(ps,repeat=2):
        if p>=q:continue
        N=p*q
        for d in (1,2,3,5,6,7,10,11,13,14,15,-1,-2,-3,-5):
            R=roots(N,p,q,d)
            if len(R)!=4:continue
            h=R[0];other=next(v for v in R if v!=h and (v+h)%N)
            a=next(v for v in range(2,100) if gcd(v,N)==1);b=next(v for v in range(5,100) if gcd(v,N)==1)
            for sign in (1,-1):
                h1=a*h%N;h2=sign*b*h%N
                assert (h1*h1-d*a*a)%N==(h2*h2-d*b*b)%N==0
                X=h1*b%N;Y=h2*a%N;assert X==Y or (X+Y)%N==0;normal+=1
            h1=a*h%N;h2=b*other%N;X=h1*b%N;Y=h2*a%N
            assert (X*X-Y*Y)%N==0 and X!=Y and (X+Y)%N
            assert {gcd(X-Y,N),gcd(X+Y,N)}=={p,q};orient+=1
    print(f'Family residue quotient and reflected gauge checks: {family}')
    print(f'Exact compiled rectangle coefficient checks across 30 scales: {scale} (up to 512-bit inputs)')
    print(f'Square-scaled/sign-folded duplicate checks: {normal}')
    print(f'Distinct normalized orientations giving exact nontrivial factors: {orient}')
if __name__=='__main__':main()
