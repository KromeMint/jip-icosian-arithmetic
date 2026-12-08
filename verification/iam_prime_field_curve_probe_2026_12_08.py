#!/usr/bin/env python3
"""IAM prime-field curve probe. Exact arithmetic only.
No claim of a real-valued area or a factoring speedup. The finite-field
area is an algebraic oriented shoelace/line-integral residue for a declared path.
"""
from math import isqrt,gcd,lcm
from random import Random
from time import perf_counter
from fractions import Fraction
from collections import Counter
from itertools import combinations
try:
    from iam_exact_area_probe_2026_12_08 import G,Z,O,P,parse,weights
except ImportError:
    from IAM_exact_area_probe import G,Z,O,P,parse,weights

class GF:
    """Int encoding a+b*p for golden pairs. root=None -> full algebra;
    root=int -> one split/ramified Fp embedding.
    """
    def __init__(self,p,root=None):
        self.p=p;self.root=root;self.q=p*p if root is None else p
        self.phi=p if root is None else root
    def a(self,x,y):
        p=self.p
        if self.root is not None:return (x+y)%p
        b,a=divmod(x,p);d,c=divmod(y,p)
        return (a+c)%p+p*((b+d)%p)
    def n(self,x):
        p=self.p
        if self.root is not None:return -x%p
        b,a=divmod(x,p);return -a%p+p*(-b%p)
    def s(self,x,y):return self.a(x,self.n(y))
    def m(self,x,y):
        p=self.p
        if self.root is not None:return x*y%p
        b,a=divmod(x,p);d,c=divmod(y,p)
        return (a*c+b*d)%p+p*((a*d+b*c+b*d)%p)
    def k(self,x,n):return self.m(x,n%self.p)
    def conj(self,x):
        if self.root is not None:raise ValueError("conjugation exchanges embeddings")
        p=self.p;b,a=divmod(x,p)
        return (a+b)%p+p*(-b%p)
    def norm(self,x):
        p=self.p;b,a=divmod(x,p)
        return (a*a+a*b-b*b)%p
    def inv(self,x):
        p=self.p
        if self.root is not None:return pow(x,-1,p)
        return self.k(self.conj(x),pow(self.norm(x),-1,p))
    def div(self,x,y):return self.m(x,self.inv(y))
    def pow(self,x,n):
        if n<0:return self.pow(self.inv(x),-n)
        q=1
        while n:
            if n&1:q=self.m(q,x)
            x=self.m(x,x);n//=2
        return q
    def conv(self,x):
        a=x.a.numerator*pow(x.a.denominator,-1,self.p)%self.p
        b=x.b.numerator*pow(x.b.denominator,-1,self.p)%self.p
        return self.a(a,self.k(self.phi,b))
    def sum(self,xs):
        v=0
        for x in xs:v=self.a(v,x)
        return v
    def fmt(self,x):
        if self.root is not None:return str(x)
        b,a=divmod(x,self.p);return f"({a},{b})"
def primes(n):return [p for p in range(2,n+1) if all(p%d for d in range(2,isqrt(p)+1))]
def factors(n):
    r=[];d=2
    while d*d<=n:
        if n%d==0:
            r.append(d)
            while n%d==0:n//=d
        d+=1
    return r+([n] if n>1 else [])
def chi(p,x):
    y=pow(x%p,(p-1)//2,p);return -1 if y==p-1 else y
def qmul(F,a,b):
    w,x,y,z=a;W,X,Y,Z=b
    return (F.sum((F.m(w,W),F.n(F.m(x,X)),F.n(F.m(y,Y)),F.n(F.m(z,Z)))),
            F.sum((F.m(w,X),F.m(x,W),F.m(y,Z),F.n(F.m(z,Y)))),
            F.sum((F.m(w,Y),F.n(F.m(x,Z)),F.m(y,W),F.m(z,X))),
            F.sum((F.m(w,Z),F.m(x,Y),F.n(F.m(y,X)),F.m(z,W))))
def va(F,x,y):return tuple(F.a(a,b) for a,b in zip(x,y))
def vs(F,x,y):return tuple(F.s(a,b) for a,b in zip(x,y))
def scale(F,k,x):return tuple(F.m(k,a) for a in x)
def vdot(F,x,y):return F.sum(F.m(a,b) for a,b in zip(x,y))
def wedge(F,x,y):return tuple(F.s(F.m(x[i],y[j]),F.m(x[j],y[i])) for i,j in combinations(range(len(x)),2))
def poly(F,c,x):
    s=0
    for y in reversed(c):s=F.a(F.m(s,x),y)
    return s
def integrate_string(F,c,a,h,ww):
    s=[poly(F,c,F.a(a,F.k(h,k))) for k in range(len(c))];total=0
    for w in ww:
        wmod=w.numerator*pow(w.denominator,-1,F.p)%F.p
        total=F.a(total,F.k(s[0],wmod))
        s=[F.s(y,x) for x,y in zip(s,s[1:])]
    return F.m(h,total)
def poly_test(F,rng):
    n=0
    for d in range(min(12,F.p-2)+1):
        for _ in range(4):
            c=[rng.randrange(F.q) for _ in range(d+1)]
            a=rng.randrange(F.q);h=rng.randrange(1,F.q);b=F.a(a,h)
            got=integrate_string(F,c,a,h,weights(d))
            ref=F.sum(F.div(F.m(v,F.s(F.pow(b,k+1),F.pow(a,k+1))),(k+1)%F.p) for k,v in enumerate(c))
            assert got==ref;n+=1
    return n
def norm_conic(p):
    """The real golden norm becomes a modular norm-one conic.
    In split case the full algebra is a product, not a field; only units used.
    """
    F=GF(p); N=p-chi(p,5)
    units=[x for x in range(F.q) if F.norm(x)==1]
    assert len(units)==N
    gen=next(g for g in units if all(F.pow(g,N//l)!=1 for l in factors(N)))
    assert F.pow(gen,N)==1
    # Use the exact a,b coefficient-plane determinant, not a real area.
    x=1; area2=0; visited=set(); expected=gen//p
    for k in range(N):
        y=F.m(x,gen); b,a=divmod(x,p);d,c=divmod(y,p)
        det=(a*d-b*c)%p
        assert det==expected
        area2=(area2+det)%p;visited.add(x);x=y
    assert len(visited)==N and x==1 and expected
    assert area2*pow(expected,-1,p)%p==(-chi(p,5))%p
    return N,gen,area2*pow(2,-1,p)%p

def elliptic(F,A):
    """Curve y^2=x^3+A*x+1. Point at infinity None.
    Return full curve count, native seed order and one explicitly closed affine
    orbit's algebraic signed area. The vertical chord -P -> P replaces infinity.
    """
    p=F.p
    B=1;disc=F.a(F.k(F.pow(A,3),4),27%p)
    if disc==0:return None
    squares=Counter(F.m(y,y) for y in range(F.q))
    def rhs(x):return F.sum((F.pow(x,3),F.m(A,x),1))
    count=1+sum(squares[rhs(x)] for x in range(F.q))
    assert (count-(F.q+1))**2<=4*F.q
    def on(Q):return Q is None or F.m(Q[1],Q[1])==rhs(Q[0])
    def add(Q,R):
        if Q is None:return R
        if R is None:return Q
        x,y=Q;u,v=R
        if x==u and F.a(y,v)==0:return None
        if x==u:
            assert y==v
            m=F.div(F.a(F.k(F.m(x,x),3),A),F.k(y,2))
        else:m=F.div(F.s(v,y),F.s(u,x))
        X=F.s(F.s(F.m(m,m),x),u)
        Y=F.s(F.m(m,F.s(x,X)),y)
        return X,Y
    seed=(0,1);Q=seed;pts=[]
    while Q is not None:
        assert on(Q)
        pts.append(Q);Q=add(Q,seed)
        assert len(pts)<count
    order=len(pts)+1
    assert count%order==0 and len(set(pts))==len(pts)
    assert pts[-1]==(0,F.n(1))
    # Independently check group scalar multiplication against the orbit.
    def mul(k,Q):
        R=None
        while k:
            if k&1:R=add(R,Q)
            Q=add(Q,Q);k//=2
        return R
    assert mul(order,seed) is None and all(mul(order//l,seed) is not None for l in factors(order))
    for k in {1,order//2,order-1}:assert mul(k,seed)==pts[k-1]
    # Distinct route data: close the affine chain by an expressly declared chord.
    area2=F.sum(wedge(F,pts[i],pts[(i+1)%len(pts)])[0] for i in range(len(pts)))
    reverse=F.sum(wedge(F,pts[(i+1)%len(pts)],pts[i])[0] for i in range(len(pts)))
    assert reverse==F.n(area2)
    return count,order,F.div(area2,2)

def clock(F,V,perm):
    W=[tuple(F.conv(x) for x in q) for q in V];n=len(set(W))
    p=F.phi;T=F.n(p);S=F.s(1,p);half=F.inv(2)
    L=scale(F,half,(T,F.n(1),S,0));R=scale(F,half,(1,T,0,S))
    assert vdot(F,L,L)==vdot(F,R,R)==1
    for j,q in enumerate(W):
        assert vdot(F,q,q)==1
        assert qmul(F,qmul(F,L,q),R)==W[perm[j]]
        path=[q];k=j
        for _ in range(4):k=perm[k];path.append(W[k])
        assert va(F,va(F,path[4],scale(F,p,va(F,va(F,path[1],path[2]),path[3]))),q)==(0,)*4
        # Native discrete primitive; exact for every characteristic where 2 is invertible.
        invphi4=F.pow(p,-4)
        def D(i):
            c=(F.a(F.k(p,3),1),F.a(F.k(p,2),1),F.a(p,1),1)
            return scale(F,F.n(invphi4),tuple(F.sum(F.m(c[s],path[i+s][k]) for s in range(4)) for k in range(4)))
        assert vs(F,D(1),D(0))==q
    return n

def precompute_diamonds(V):
    # Four straight chords are the finite-field area carrier, not the old
    # continuous pi/radical interpolation. Gold pair coordinates remain exact.
    try:from iam_exact_area_probe_2026_12_08 import qm,scale as gs,sub as gsub,wedge as gw
    except ImportError:from IAM_exact_area_probe import qm,scale as gs,sub as gsub,wedge as gw
    A=(Z,-O,O-P,Z);B=(Z,-P,Z,O-P)
    L=gs(Fraction(1,2),(-P,*A[1:]));R=gs(Fraction(1,2),(O,*B[1:]))
    rows=[]
    LP=[(O,Z,Z,Z)];RP=[(O,Z,Z,Z)]
    for _ in range(4):LP.append(qm(L,LP[-1]))
    for _ in range(5):RP.append(qm(RP[-1],R))
    for q in V:
        qL=qm(A,q);qR=qm(q,B)
        gamma2=sum((x*y for x,y in zip(qL,qR)),Z)**2/(3*(3-P))
        a=[q];b=[q]
        for _ in range(4):a.append(qm(L,a[-1]))
        for _ in range(5):b.append(qm(b[-1],R))
        for m in range(1,5):
            c=a[m]
            for n in range(1,6):
                c=qm(c,R)
                Biv=gs(Fraction(1,2),gw(gsub(a[m],b[n]),gsub(c,q)))
                norm=sum((x*x for x in Biv),Z)
                expected=(O-LP[m][0]**2)*(O-RP[n][0]**2)*(O-gamma2)
                assert norm==expected
                rows.append((Biv,norm))
    assert len(rows)==2400
    return rows
def diamond_counts(F,rows):
    nonzero=0;iso=0;zero=0
    for B,norm in rows:
        bb=tuple(F.conv(x) for x in B);N=F.conv(norm)
        assert vdot(F,bb,bb)==N
        if any(bb):
            nonzero+=1
            if N==0:iso+=1
        else:
            zero+=1;assert N==0
    return zero,iso,nonzero

def universal_certificates(V,rows):
    # Unequal vertices remain unequal under EVERY odd-prime reduction:
    # the gcd of algebraic norms of the four cleared coordinate differences
    # is always a power of two. If every coordinate vanished in some residue
    # field, its characteristic would divide every such norm.
    census=Counter()
    for q,r in combinations(V,2):
        t=0
        for x,y in zip(q,r):
            d=2*(x-y);N=d*d.conj()
            assert N.b==0 and N.a.denominator==1
            t=gcd(t,abs(N.a.numerator))
        assert t in (1,4,16)
        census[t]+=1
    assert sum(census.values())==7140
    print("universal vertex injectivity: gcd norm census",dict(sorted(census.items())))
    zero=0; normc=Counter()
    for j,(B,N) in enumerate(rows):
        m,n=divmod(j%20,5);m+=1;n+=1
        if n==3:
            assert not any(x!=Z for x in B) and N==Z;zero+=1
        else:
            assert N in (O/4,P**2/4,P**(-2)/4)
            U=N*N.conj();assert U==O/16
            normc[str(N)]+=1
    assert zero==480 and sum(normc.values())==1920
    print("universal chord-diamond certificate: 480 zero (right advance 3); 1920 nonzero, norm census",dict(normc))
    print("all nonzero squared chord bivector norms have field norm 1/16; units at every odd characteristic")
    # Full ramified norm-one algebra, rather than its field projection.
    F=GF(5);units=[x for x in range(F.q) if F.norm(x)==1]
    assert len(units)==10
    gen=next(x for x in units if F.pow(x,5)!=1 and F.pow(x,2)!=1)
    assert F.pow(gen,10)==1 and gen//5!=0
    x=1;area2=0
    for _ in range(10):
        y=F.m(x,gen); b,a=divmod(x,5);d,c=divmod(y,5)
        area2=(area2+a*d-b*c)%5;x=y
    assert x==1 and area2==0
    print("ramified norm-one algebra p=5: 10 elements, cyclic orbit area residue 0")
    # The elliptic discriminant without the factor -16 is 31+8phi.
    disc=31+8*P;assert disc*disc.conj()==G(1145)
    assert mroot_check(5,3) and mroot_check(229,82)
    print("elliptic discriminant norm 1145=5*229; only these odd primes can be singular")
def mroot_check(p,r):return (r*r-r-1)%p==0 and (31+8*r)%p==0

def main():
    t=perf_counter(); V,perm=parse(); rng=Random(600229)
    diamond=precompute_diamonds(V);universal_certificates(V,diamond);Pset=primes(199)+[229]
    print("prime, carrier, norm conic N, elliptic #E/order/area, unique IAM nodes, zero diamond bivectors/isotropic nonzero, polynomial tests")
    totals=Counter(); split_pairs=[];singular=[];exceptions=[]
    for p in Pset:
        if p==2:continue
        roots=[r for r in range(p) if (r*r-r-1)%p==0]
        assert len(roots)==(1 if p==5 else 1+chi(p,5))
        if p!=5:nc=norm_conic(p);totals["conics"]+=1
        else:nc=None
        fields=[GF(p,r) for r in roots] if roots else [GF(p)]
        es=[]
        for F in fields:
            n=clock(F,V,perm);zero,iso,nonzero=diamond_counts(F,diamond);tests=poly_test(F,rng)
            e=elliptic(F,F.phi)
            if e is None:singular.append((p,F.root))
            elif F.root is None:
                shadow=elliptic(F,F.conj(F.phi));assert shadow is not None
                assert shadow[:2]==e[:2] and shadow[2]==F.conj(e[2]);totals["elliptic conjugations"]+=1
            es.append(e)
            if n!=120 or zero!=480 or iso:exceptions.append((p,F.root,n,zero,iso))
            assert n==120 and zero==480 and iso==0
            if e is not None:
                totals["nonzero elliptic orbit area"]+=e[2]!=0
            label="inert" if F.root is None else ("ramified projection" if p==5 else str(F.root))
            ed="singular" if e is None else f"{e[0]}/{e[1]}/{F.fmt(e[2])}"
            print(f"{p:3} {label:19} {str(nc[0] if nc else '-'):>4} {ed:>24} {n:3} {zero:4}/{iso:<4} {tests}")
            totals["fields"]+=1;totals["clock nodes"]+=120;totals["diamond reductions"]+=2400
            totals["polynomials"]+=tests;totals["elliptic smooth"]+=e is not None
            totals["zero diamond"]+=zero;totals["isotropic nonzero"]+=iso
        if len(es)==2 and all(x is not None for x in es):
            split_pairs.append((p,es[0][0],es[1][0],es[0][1],es[1][1]))
    assert singular==[(5,3),(229,82)], singular
    print("totals",dict(totals))
    print("singular reductions",singular)
    print("split pairs unequal point counts",sum(a!=b for p,a,b,c,d in split_pairs),"/",len(split_pairs))
    print("split pairs unequal seed orders",sum(c!=d for p,a,b,c,d in split_pairs),"/",len(split_pairs))
    # Cartesian product period of actual native clock and twin elliptic seeds.
    lifts=[]
    for p,_,__,r,s in split_pairs:
        T=lcm(30,r,s)
        assert T%30==T%r==T%s==0
        assert all(any((T//j)%o for o in (30,r,s)) for j in factors(T))
        lifts.append((T,p,r,s))
    print("twin elliptic+h30 phase product periods verified",len(lifts),"; five largest (period,p,r,s):",sorted(lifts,reverse=True)[:5])
    print("deviations from universally proved node and chord classifications:",exceptions)
    print(f"PASS. elapsed {perf_counter()-t:.3f}s; mathematical operations exact.")
if __name__=="__main__":main()
