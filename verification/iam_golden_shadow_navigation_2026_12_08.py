#!/usr/bin/env python3
"""Exact two-lane golden strip navigation. No factor data used by locators."""
from math import isqrt,gcd
from random import Random
from time import perf_counter
from iam_golden_product_shadow_2026_12_08 import band,canonical,fib_cover,mul

def ceildiv(a,b):return -((-a)//b)
def linear_interval(a,b,l,h):
    """l<=a*x+b<=h; a != 0."""
    assert a
    if a<0:a,b,l,h=-a,-b,-h,-l
    return ceildiv(l-b,a),(h-b)//a

def floorsum(n,m,a,b):
    """sum_{0<=j<n} floor((a*j+b)/m), exact incl signed a,b."""
    aa,a=divmod(a,m);bb,b=divmod(b,m)
    out=aa*n*(n-1)//2+bb*n
    while True:
        if a>=m:q,a=divmod(a,m);out+=q*n*(n-1)//2
        if b>=m:q,b=divmod(b,m);out+=q*n
        y=a*n+b
        if y<m:return out
        n,b=divmod(y,m);a,m=m,a

def phase_count(L,H,r,s,l,h):
    if L>H or l>h:return 0
    assert 0<=l<=h<s
    n=H-L+1;t=(L+1)*r
    return floorsum(n,s,r,t-l)-floorsum(n,s,r,t-h-1)

def phase_select(L,H,r,s,l,h,index):
    """Zero-based ranked address in exact phase interval, increasing B."""
    assert 0<=index<phase_count(L,H,r,s,l,h)
    while L<H:
        M=(L+H)//2;n=phase_count(L,M,r,s,l,h)
        if index<n:H=M
        else:L=M+1;index-=n
    return L

class Chart:
    def __init__(self,N,phase=None,addresses=None):
        self.N=N;self.L,self.H=band(N) if addresses is None else addresses
        r,s=self.r,self.s=fib_cover(self.H+1)
        self.l,self.h=(2*r-s,3*r-s-1) if phase is None else phase
        assert 0<=self.l<=self.h<s
        B0=self.B0=(self.L+self.H)//2;A0,self.h0=divmod((B0+1)*r,s);self.A0=A0
        # Choose ONE scale, balancing expanding address and contracting phase.
        f,g,m=0,1,0
        while g*g*(self.h-self.l+1)<(self.H-self.L+1)*s:f,g,m=g,f+g,m+1
        # f=F_m, g=F_(m+1), positive row slopes. Scale phi^(m+1).
        self.m=m+1;self.forward=(f,g,g,f+g)
        a,b,c,d=self.forward
        det=a*d-b*c;assert abs(det)==1
        corners=[]
        for B in (self.L,self.H):
            for h in (self.l,self.h):
                db=B-B0;da=r*db-(h-self.h0)
                corners.append((det*(d*da-b*db*s),det*(-c*da+a*db*s)))
        bounds=[]
        for i in (0,1):
            vals=[x[i] for x in corners];bounds.append((ceildiv(min(vals),s),max(vals)//s))
        # Swap loop coordinate only, preserving original two seed channels.
        self.swap=(bounds[1][1]-bounds[1][0])<(bounds[0][1]-bounds[0][0])
        if self.swap:self.forward=(b,a,d,c);bounds=bounds[::-1]
        self.ub,self.vb=bounds
        a,b,c,d=self.forward
        self.k=r*c-s*a;self.j=r*d-s*b
        self.rows=0;self.visited=0

    def defect_row_bounds(self,dl,dh):
        a,b,c,d=self.forward;N=self.N;det=a*d-b*c
        # Project the parabola band directly onto the first integer lane.
        def f(B):
            return det*(d*((B-N)**2+4*N*(N-self.A0))-4*N*b*(B-self.B0))
        vertex=N+(2*N*b)//d
        xs=[self.L,self.H,max(self.L,min(self.H,vertex)),max(self.L,min(self.H,vertex+1))]
        lo=min(map(f,xs))+min(-det*d*dl,-det*d*dh)
        hi=max(map(f,xs))+max(-det*d*dl,-det*d*dh)
        return max(self.ub[0],ceildiv(lo,4*N)),min(self.ub[1],hi//(4*N))

    def row_intervals(self,defect=None):
        a,b,c,d=self.forward
        ub=self.ub if defect is None else self.defect_row_bounds(*defect)
        for u in range(ub[0],ub[1]+1):
            self.rows+=1
            vl,vh=linear_interval(d,self.B0+c*u,self.L,self.H)
            vl=max(vl,self.vb[0]);vh=min(vh,self.vb[1])
            if self.j:
                l,h=linear_interval(self.j,self.h0+self.k*u,self.l,self.h)
                vl=max(vl,l);vh=min(vh,h)
            elif not self.l<=self.h0+self.k*u<=self.h:continue
            if vl<=vh:yield u,vl,vh

    def encode(self,u,v):
        a,b,c,d=self.forward
        A=self.A0+a*u+b*v;B=self.B0+c*u+d*v
        D=(B-self.N)**2-4*self.N*(A-self.N)
        return A,B,D

    def defect_intervals(self,u,vl,vh,dl,dh):
        a,b,c,d=self.forward;N=self.N
        A=self.A0+a*u;B=self.B0+c*u
        qa=d*d;qb=2*(B-N)*d-4*N*b;qc=(B-N)**2-4*N*(A-N)
        disc=qb*qb-4*qa*qc
        low=disc+4*qa*dl;high=disc+4*qa*dh
        if high<0:return
        low=max(0,low)
        l=isqrt(low);l+=l*l<low;h=isqrt(high)
        if l>h:return
        for tl,th in ((-h,-l),(l,h)) if l else ((-h,h),):
            x,y=linear_interval(2*qa,qb,tl,th)
            x=max(vl,x);y=min(vh,y)
            if x<=y:yield x,y

    def points(self,defect=None):
        for u,vl,vh in self.row_intervals(defect):
            intervals=[(vl,vh)] if defect is None else self.defect_intervals(u,vl,vh,*defect)
            for l,h in intervals:
                for v in range(l,h+1):
                    self.visited+=1
                    yield self.encode(u,v)

def proper_square_factor(N,B,D):
    if D<0:return None
    w=isqrt(D)
    if w*w!=D:return None
    assert (B-N-w)%2==0
    for x in ((B-N+w)//2,(B-N-w)//2):
        g=gcd(x,N)
        if 1<g<N:return g

def verify():
    rng=Random(20261208123);checks=0;allsites=0
    for _ in range(1500):
        N=rng.randrange(9,1<<18)|1;L,H=band(N);r,s=fib_cover(H+1)
        l,h=sorted((rng.randrange(s),rng.randrange(s)))
        phase=(l,h);c=Chart(N,phase)
        expected=[]
        for B in range(L,H+1):
            A=canonical(B)[0];rem=(B+1)*r-A*s
            if l<=rem<=h:expected.append((A,B,(B-N)**2-4*N*(A-N)))
        actual=list(c.points());assert sorted(actual)==sorted(expected) and len(set(actual))==len(actual)
        assert len(actual)==phase_count(L,H,r,s,l,h)
        if actual:
            ind=rng.randrange(len(actual));assert phase_select(L,H,r,s,l,h,ind)==sorted(x[1] for x in actual)[ind]
        dl,dh=sorted((rng.randrange(-N,N),rng.randrange(-N,N)))
        a=list(Chart(N,phase).points((dl,dh)))
        assert sorted(a)==sorted(x for x in expected if dl<=x[2]<=dh)
        checks+=1;allsites+=H-L+1
    print('full small chart/rank/defect set comparisons',checks,'address sites',allsites,flush=True)
    # Arbitrarily wide narrow phase geometry, independent exact rank oracle.
    for bits in (64,128,256,512,1024):
        t=perf_counter();N=rng.getrandbits(bits)|1|(1<<(bits-1));L,H=band(N);r,s=fib_cover(H+1)
        radius=max(1,8*s//(H-L+1));l=max(0,r-radius);h=min(s-1,r+radius)
        c=Chart(N,(l,h));points=sorted(c.points(),key=lambda x:x[1]);nav=perf_counter()-t
        assert len(points)==phase_count(L,H,r,s,l,h)
        assert all(canonical(B)[0]==A and l<=(B+1)*r-A*s<=h for A,B,D in points)
        assert all(phase_select(L,H,r,s,l,h,i)==P[1] for i,P in enumerate(points))
        print('narrow direct navigation',bits,'addresses',H-L+1,'rows',c.rows,'located',len(points),'navigation_wall',round(nav,6),'oracle_wall',round(perf_counter()-t-nav,6),flush=True)
    # Actual independently seeded prime product charts, no scan required.
    from sympy import nextprime
    for bits in (32,64,128,256):
        p=int(nextprime((1<<(bits//2-1))+rng.getrandbits(bits//2-1)));q=int(nextprime((1<<(bits//2-1))+rng.getrandbits(bits//2-1)));N=p*q
        A,B=mul(canonical(p),canonical(q));L,H=band(N);r,s=fib_cover(H+1)
        rem=(B+1)*r-A*s
        c=Chart(N,(rem,rem));v=list(c.points())
        assert v==[(A,B,(B-N)**2-4*N*(A-N))]
        assert proper_square_factor(N,B,v[0][2]) in (p,q)
    print('exact phase singleton witness charts through 256-bit targets (phase supplied, not blind)',flush=True)
if __name__=='__main__':verify()
