#!/usr/bin/env python3
"""Collect smooth (not necessarily square) defects from dual Fibonacci rectangles.
This is a quadratic-relation sieve in dual-seed coordinates, not a new complexity result.
"""
from math import gcd,isqrt
from random import Random
from time import perf_counter
from iam_dual_fib_seed_inverse_2026_12_08 import nextprime

def primes(B):
    a=bytearray(b'\x01')*(B+1);a[:2]=b'\0\0'
    for p in range(2,isqrt(B)+1):
        if a[p]:a[p*p::p]=b'\0'*((B-p*p)//p+1)
    return [i for i in range(2,B+1) if a[i]]

class ModularRoots:
    def __init__(self,ps):
        self.small={};self.parameters={};self.cache={}
        for p in ps:
            if p<=257:
                rt={}
                for i in range(p):rt.setdefault(i*i%p,i)
                self.small[p]=rt
            elif p%4==1:
                q,e=p-1,0
                while q%2==0:q//=2;e+=1
                z=2
                while pow(z,(p-1)//2,p)!=p-1:z+=1
                self.parameters[p]=(q,e,pow(z,q,p))
    def root(self,a,p):
        a%=p
        if not a:return 0
        if p in self.small:return self.small[p].get(a)
        key=(p,a)
        if key in self.cache:return self.cache[key]
        if pow(a,(p-1)//2,p)!=1:r=None
        elif p%4==3:r=pow(a,(p+1)//4,p)
        else:
            q,m,c=self.parameters[p];t=pow(a,q,p);r=pow(a,(q+1)//2,p)
            while t!=1:
                i=1;v=t*t%p
                while v!=1:v=v*v%p;i+=1
                b=pow(c,1<<(m-i-1),p);r=r*b%p;c=b*b%p;t=t*c%p;m=i
        if len(self.cache)<500000:self.cache[key]=r
        return r

def family(N,r,s,x):
    assert gcd(r,s)==1 and (N-r*r*x)%s==0 and x>0
    z0=N*pow(s*s,-1,r)%r
    y0=(N-r*r*x-s*s*z0)//(r*s)
    assert r*r*x+r*s*y0+s*s*z0==N
    A0=2*r*x+s*y0;l=(A0-isqrt(4*N*x))//(s*s)
    z=z0+r*l;y=y0-s*l;A=2*r*x+s*y;D=y*y-4*x*z
    assert A*A-4*N*x==s*s*D and A>=isqrt(4*N*x) and A-isqrt(4*N*x)<s*s
    return A,D,y,z

def verify():
    rng=Random(120826);tests=0
    for bits in (16,64,128,256,512):
        for _ in range(100):
            N=rng.getrandbits(bits)|1|(1<<(bits-1));r,s=1,2
            for _ in range(rng.randrange(15)):r,s=s,r+s
            if gcd(s,N)!=1:continue
            x=N*pow(r*r,-1,s)%s+s*rng.randrange(1,20)
            A,D,y,z=family(N,r,s,x)
            for j in (-31,-1,0,3,55):
                a=A+s*s*j;d=D+2*A*j+s*s*j*j
                yy=y+s*j;zz=z-r*j
                assert N==r*r*x+r*s*yy+s*s*zz
                assert a==2*r*x+s*yy and d==yy*yy-4*x*zz
                assert ((a*pow(s,-1,N))**2-d)%N==0
                tests+=1
    print('Exact smooth-defect bridge witnesses through 512-bit targets:',tests,flush=True)

def inverse(N,B=600,M=1024,rounds=200):
    start=perf_counter();ps=primes(B);base=[-1]+ps;roots=ModularRoots(ps)
    vectors={};relations=[];seen=set();counts={'families':0,'cells':0,'smooth':0,'dependencies':0}
    bases=[(1,2),(2,3),(3,5),(5,8),(8,13),(13,21),(21,34)]
    for k in range(rounds):
        for r,s in bases:
            g=gcd(s,N)
            if 1<g<N:return g,counts,perf_counter()-start
            if g!=1:continue
            # Different input rectangles, not repeated transports of one relation.
            x0=N*pow(r*r,-1,s)%s;x=x0+s*k
            if x==0:continue
            A,D,y,z=family(N,r,s,x);sinv=pow(s,-1,N)
            counts['families']+=1;counts['cells']+=2*M+1
            ss=s*s;j0=-M;u0=D+2*A*j0+ss*j0*j0;u1=2*A+2*ss*j0+ss
            vals=[];v=u0;dv=u1
            for _ in range(2*M+1):vals.append(abs(v) or 1);v+=dv;dv+=2*ss
            for p in ps:
                c2,c1,c0=ss%p,2*A%p,D%p
                if c2:
                    w=roots.root(4*N*x,p)
                    if w is None:continue
                    inv=pow(c2,-1,p);rs={((w-A)*inv-j0)%p,((-w-A)*inv-j0)%p}
                elif c1:rs={(-c0*pow(c1,-1,p)-j0)%p}
                elif c0:continue
                else:rs={0}
                step=1 if not c2 and not c1 and not c0 else p
                for offset in rs:
                    for i in range(offset,len(vals),step):
                        v=vals[i]
                        while v%p==0:v//=p
                        vals[i]=v
            for idx,remaining in enumerate(vals):
                if remaining!=1:continue
                j=idx+j0;d=D+2*A*j+ss*j*j;t=((A+ss*j)*sinv)%N
                if d==0:
                    g=gcd(t,N)
                    if 1<g<N:return g,counts,perf_counter()-start
                    continue
                key=(min(t,N-t),d)
                if key in seen:continue
                seen.add(key);assert (t*t-d)%N==0
                exps={};v=abs(d)
                if d<0:exps[0]=1
                for i,p in enumerate(ps,1):
                    while v%p==0:exps[i]=exps.get(i,0)+1;v//=p
                    if v==1:break
                assert v==1
                mask=sum(1<<i for i,e in exps.items() if e%2)
                combo=1<<len(relations);relations.append((t,d,exps));counts['smooth']+=1
                while mask:
                    h=mask.bit_length()-1
                    if h not in vectors:vectors[h]=(mask,combo);break
                    a,b=vectors[h];mask^=a;combo^=b
                if mask:continue
                counts['dependencies']+=1;X=Y=1;E={}
                while combo:
                    bit=combo&-combo;combo-=bit;i=bit.bit_length()-1
                    ti,di,ei=relations[i];X=X*ti%N
                    for a,b in ei.items():E[a]=E.get(a,0)+b
                for i,e in E.items():
                    assert e%2==0;Y=Y*pow(base[i],e//2,N)%N
                assert (X*X-Y*Y)%N==0
                for g in (gcd(X-Y,N),gcd(X+Y,N)):
                    if 1<g<N:return g,counts,perf_counter()-start
    return None,counts,perf_counter()-start

if __name__=='__main__':
    import argparse
    ap=argparse.ArgumentParser();ap.add_argument('--wide',action='store_true');args=ap.parse_args()
    verify()
    for N,B,M,rounds in [(172590685755799,300,512,200),(13449621708907590023,800,1024,200),(2675015928366988939297,1400,2048,300)]:
        g,c,t=inverse(N,B,M,rounds);assert g and 1<g<N and N%g==0
        print(N,N.bit_length(),g,N//g,f'{t:.6f}',c,flush=True)
    if args.wide:
        rng=Random(102401)
        for bits,B,M,rounds in [(48,4000,4096,400),(64,16000,8192,1000)]:
            while True:
                p=nextprime((1<<(bits-1))+rng.getrandbits(bits-1));q=nextprime((1<<(bits-1))+rng.getrandbits(bits-1));N=p*q
                if N.bit_length()==2*bits and p!=q:break
            print('START',N,N.bit_length(),B,M,rounds,flush=True)
            g,c,t=inverse(N,B,M,rounds);print('RESULT',N,N.bit_length(),g,N//g if g else None,f'{t:.6f}',c,flush=True);assert g in (p,q)
