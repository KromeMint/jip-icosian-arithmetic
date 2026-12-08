#!/usr/bin/env python3
"""Exact partial-rectangle scale strips and modular phase intersection.
No true factor word supplied to solver; standalone reproduction of matched experiment.
"""
from math import gcd,isqrt
from fractions import Fraction as Q
from random import Random
from time import perf_counter
from dataclasses import dataclass
import argparse
from iam_dual_fib_seed_inverse_2026_12_08 import basis,lift,solve as prior,trial,nextprime

def ceildiv(a,b):return -((-a)//b)

def product_bounds(A,B):
    v=[a*b for a in A for b in B];return min(v),max(v)

@dataclass
class Strip:
    label:str
    k:int
    l:int
    lo:int
    hi:int
    def restrict(self,k,L,H):
        a=self.lo-self.k*k;b=self.hi-self.k*k
        if self.l>0:return max(L,ceildiv(a,self.l)),min(H,b//self.l)
        if self.l<0:return max(L,ceildiv(b,self.l)),min(H,a//self.l)
        return (L,H) if a<=0<=b else (1,0)

class Chart:
    def __init__(self,N,bits):
        self.N=N;self.bits=bits;self.lo=1<<(bits-1);self.hi=(1<<bits)-1
        self.r,self.s=r,s=basis(self.lo)
        self.x0=x0=N*pow(r*r,-1,s)%s
        self.z0=z0=N*pow(s*s,-1,r)%r
        self.y0=y0=(N-r*r*x0-s*s*z0)//(r*s)
        assert r*r*x0+r*s*y0+s*s*z0==N
        amin=ceildiv(self.lo-r*(s-1),s);amax=self.hi//s
        self.amax=amax
        self.K=( (s-1)**2-x0)//s
        self.L=ceildiv(amin*amin-z0,r);self.H=(amax*amax-z0)//r
        self.base=[self.strip('y nonnegative/bounded',(0,1,0),0,2*(s-1)*amax)]
        self.pinterval=(max(self.lo,ceildiv(N,self.hi)),min(self.hi,isqrt(N),N//self.lo))
        self.qinterval=(max(self.lo,ceildiv(N,isqrt(N))),min(self.hi,N//self.pinterval[0]))
        assert self.pinterval[0]<=self.pinterval[1] and self.qinterval[0]<=self.qinterval[1]
    def state(self,k,l):return self.x0+self.s*k,self.y0-self.r*k-self.s*l,self.z0+self.r*l
    def strip(self,label,co,lo,hi):
        a,b,c=co; const=a*self.x0+b*self.y0+c*self.z0
        return Strip(label,a*self.s-b*self.r,c*self.r-b*self.s,lo-const,hi-const)
    def scale_strips(self,depth):
        """Exact rectangle bounds from both independent seed domains, preserving transport.
        use B/p and D/q ratio rectangles (p*q=N) rather than independent magnitudes.
        """
        r,s=self.r,self.s
        T=(Q(0),Q(s-1,self.pinterval[0]));U=(Q(0),Q(s-1,self.qinterval[0]))
        out=[];seen=set()
        def row(g,t):return (g[1]+(s*g[0]-r*g[1])*t)/s
        def add(label,g,h):
            a,b,c=g[0]*h[0],g[0]*h[1]+g[1]*h[0],g[1]*h[1]
            co=(a,b,c)
            # diagonal is product; mixed is symmetric pair of products, factor 2 below.
            if g==h: vals=[self.N*row(g,t)*row(g,u) for t in T for u in U]
            else: vals=[self.N*(row(g,t)*row(h,u)+row(h,t)*row(g,u))/2 for t in T for u in U]
            # For mixed, the monomials of half the symmetric expression are
            # (g0*h0)*x + ((g0*h1+g1*h0)/2)*y + (g1*h1)*z.
            if g==h:co=(g[0]**2,g[0]*g[1],g[1]**2)
            else:co=(2*a,b,2*c);vals=[2*v for v in vals]
            lo=ceildiv(min(vals).numerator,min(vals).denominator);hi=max(vals).numerator//max(vals).denominator
            if (co,lo,hi) in seen:return
            seen.add((co,lo,hi));out.append(self.strip(label,co,lo,hi))
        # rows of T^-j, j positive or negative; retain same B,D.
        for direction in (1,-1):
            g,h=(1,0),(0,1)
            for j in range(depth+1):
                add(f'{direction*j}:diag0',g,g);add(f'{direction*j}:mixed',g,h);add(f'{direction*j}:diag1',h,h)
                if direction==1:g,h=(h[0]-g[0],h[1]-g[1]),g
                else:g,h=h,(g[0]+h[0],g[1]+h[1])
        return out

    def ratio_interval(self,k,L,H):
        # Exact continuous feasibility of the two bounded seed ratios.
        # T=(s-1)/p_min >= U=(s-1)/q_min, t=b/p in [0,T], u=d/q in [0,U].
        # X=t*u=x/N, S=t+u=(2*r*x+s*y)/N. At fixed X the range
        # of S is [2sqrt(X), T+X/T] for X<=U^2, else [U+X/U,T+X/T].
        # The first lower bound is handled by the discriminant monotone cut.
        x,y,z=self.state(k,0);r,s=self.r,self.s;m=s-1;p0=self.pinterval[0];q0=self.qinterval[0]
        N=self.N
        if x*p0*q0>N*m*m:return 1,0
        S0=2*r*x+s*y  # N*S at l=0; decreases by s^2 per unit l.
        # Upper bound: m*p0*(S0-s^2*l) <= N*m^2+p0^2*x.
        L=max(L,ceildiv(m*p0*S0-N*m*m-p0*p0*x,m*p0*s*s))
        if x*q0*q0>N*m*m:
            # Lower: m*q0*(S0-s^2*l) >= N*m^2+q0^2*x.
            H=min(H,(m*q0*S0-N*m*m-q0*q0*x)//(m*q0*s*s))
        return L,H

def interval(C,k,strips):
    L,H=C.L,C.H
    for S in strips:
        L,H=S.restrict(k,L,H)
        if L>H:return L,H
    return L,H

def make_masks(C,moduli):
    """Each residue tile is the exact existence of a wedge mod m.
    Lift tile periodically into the l-address interval; repeated bits never overlap.
    """
    length=C.H-C.L+1;allmask=(1<<length)-1;tiles=[]
    for m in moduli:
        squares={w*w%m for w in range(m)}
        reps=(length+m-1)//m;repeat=((1<<(m*reps))-1)//((1<<m)-1)
        masks=[]
        for k in range(m):
            pattern=0
            for j in range(m):
                x,y,z=C.state(k,C.L+j)
                if (y*y-4*x*z)%m in squares:pattern|=1<<j
            masks.append((pattern*repeat)&allmask)
        tiles.append((m,masks))
    return tiles

MODULI=(64,9,25,7,11,13,17,19,23,29,31,37,41,43,47,53)

def solve(N,bits,depth=0,use_phase=False,moduli=MODULI,ratio=False):
    C=Chart(N,bits);start=perf_counter();strips=C.base
    if depth: strips=strips+C.scale_strips(depth)
    tiles=make_masks(C,moduli) if use_phase else []
    setup=perf_counter()-start
    counts=dict(rows=0,span=0,survive=0,root=0,squares=0)
    for k in range(C.K+1):
        counts['rows']+=1
        L,H=interval(C,k,strips)
        if ratio:L,H=C.ratio_interval(k,L,H)
        if L>H:continue
        # Delta is decreasing in l wherever original x,z,y>=0; exact monotone cut.
        def delta(l):
            x,y,z=C.state(k,l);return y*y-4*x*z
        if delta(L)<0:continue
        if delta(H)<0:
            a,b=L,H
            while a<b:
                mid=(a+b+1)//2
                if delta(mid)>=0:a=mid
                else:b=mid-1
            H=a
        counts['span']+=H-L+1
        if use_phase:
            # Align the repeated phase masks to current row interval, then intersect.
            mask=((1<<(H-L+1))-1)<<(L-C.L)
            for m,table in tiles:
                mask &= table[k%m]
                if not mask:break
            candidates=[]
            # Extract ascending addresses. No loop over the rejected rectangle cells.
            while mask:
                b=mask&-mask; candidates.append(b.bit_length()-1+C.L);mask-=b
        else:candidates=range(L,H+1)
        for l in candidates:
            counts['survive']+=1;x,y,z=C.state(k,l);D=y*y-4*x*z
            assert D>=0
            w=isqrt(D);counts['root']+=1
            if w*w!=D or (y-w)%2:continue
            counts['squares']+=1
            u,v=(y+w)//2,(y-w)//2
            assert u*v==x*z
            for row in (C.r*x+C.s*u,C.r*x+C.s*v,C.r*v+C.s*z,C.r*u+C.s*z):
                g=gcd(N,row)
                if 1<g<N and C.lo<=g<=C.hi and C.lo<=N//g<=C.hi:
                    counts['setup']=setup;counts['strips']=len(strips);counts['masks']=len(tiles)
                    return tuple(sorted((g,N//g))),counts,perf_counter()-start
    counts['setup']=setup;counts['strips']=len(strips);counts['masks']=len(tiles)
    return None,counts,perf_counter()-start

def exact_tests():
    rng=Random(80012026);checked=0;phase=0
    for bits in (6,10,16,32,64,128):
        for _ in range(100):
            p,q=sorted(rng.randrange(1<<(bits-1),1<<bits) for i in range(2));N=p*q;C=Chart(N,bits)
            b,a=lift(p,C.r,C.s);d,c=lift(q,C.r,C.s)
            x,y,z=b*d,b*c+a*d,a*c;w=b*c-a*d
            k,l=(x-C.x0)//C.s,(z-C.z0)//C.r;assert C.state(k,l)==(x,y,z)
            assert 0<=k<=C.K and C.L<=l<=C.H
            ll,hh=C.ratio_interval(k,C.L,C.H);assert ll<=l<=hh
            for S in C.scale_strips(8)+C.base:
                assert S.lo<=S.k*k+S.l*l<=S.hi,(bits,p,q,S,k,l)
                checked+=1
            for m in MODULI:
                assert (y*y-4*x*z)%m==w*w%m;phase+=1
            if bits<=16:
                for m,table in make_masks(C,MODULI):assert table[k%m]>>(l-C.L)&1
    print(f'Exact transported-strip memberships: {checked}; wedge phase checks: {phase}; true factor pairs through 128-bit per factor')

def benchmark(widths,trials,full):
    rng=Random(20261210)
    print('FACTOR_BITS,N,MODE,SECONDS,SETUP,ROWS,GEOMETRIC_SPAN,SQRT_TESTS,SQUARES,VALID')
    for bits in widths:
        for _ in range(trials):
            while True:
                p=nextprime(rng.randrange(1<<(bits-1),(1<<bits)-8));q=nextprime(rng.randrange(1<<(bits-1),(1<<bits)-8))
                if p!=q and p.bit_length()==q.bit_length()==bits:break
            N=p*q;ans=tuple(sorted((p,q)))
            if bits<=20:
                t=perf_counter();a,c,_,_=prior(N,bits);t=perf_counter()-t;assert a==ans
                print(f'{bits},{N},prior,{t:.6f},0,{c["x"]},{c["rectangles"]},{c["nonnegative"]},{c["square"]},True',flush=True)
            if bits<=24:
                t=perf_counter();a,c=trial(N,bits);t=perf_counter()-t;assert a==ans
                print(f'{bits},{N},trial,{t:.6f},0,0,{c},{c},0,True',flush=True)
            modes=[('phase',0,True),('scale+phase',6,True),('ratio+phase',0,True)]
            if bits<=20 or full:modes=[('monotone',0,False),('scale',6,False)]+modes
            for name,depth,use_phase in modes:
                a,c,t=solve(N,bits,depth,use_phase,ratio=name=='ratio+phase');assert a==ans,(bits,N,name,a,ans,c)
                print(f'{bits},{N},{name},{t:.6f},{c["setup"]:.6f},{c["rows"]},{c["span"]},{c["root"]},{c["squares"]},True',flush=True)
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--widths',nargs='+',type=int,default=[10,16,20,24,28,32]);ap.add_argument('--trials',type=int,default=2);ap.add_argument('--full',action='store_true');args=ap.parse_args()
    exact_tests();benchmark(args.widths,args.trials,args.full)
