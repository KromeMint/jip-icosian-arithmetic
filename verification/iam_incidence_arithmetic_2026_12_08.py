#!/usr/bin/env python3
"""Native IAM straight-line incidence arithmetic, exact projective operations.
Only native frame/seed nodes may enter constructive paths. The independent oracle
uses direct field arithmetic; construction uses homogeneous joins/meets only.
"""
from itertools import combinations
from random import Random
from time import perf_counter
from fractions import Fraction as F
try:
    from iam_exact_area_probe_2026_12_08 import G,Z,O,P,parse
except ImportError:
    from IAM_exact_area_probe import G,Z,O,P,parse
from iam_prime_field_curve_probe_2026_12_08 import GF
from iam_native_geometric_incidence_2026_12_08 import crossing,scale,qm

class Real:
    q=None
    phi=P
    a=staticmethod(lambda x,y:x+y)
    s=staticmethod(lambda x,y:x-y)
    m=staticmethod(lambda x,y:x*y)
    n=staticmethod(lambda x:-x)
    div=staticmethod(lambda x,y:x/y)
    conv=staticmethod(lambda x:x)
    one=O
    zero=Z

class Shadow(Real):
    phi=P.conj()
    conv=staticmethod(lambda x:x.conj())

class Incidence:
    """Homogeneous plane points and lines. Cross products are division-free.
    No normalization on the construction path. normalize() is only for testing
    and size management between operations, not part of a new point placement.
    """
    def __init__(self,F):
        self.F=F; self.zero=F.conv(Z);self.one=F.conv(O)
        self.joins=0; self.meets=0
    def cross(self,a,b):
        f=self.F; m=f.m;s=f.s
        c=(s(m(a[1],b[2]),m(a[2],b[1])),
           s(m(a[2],b[0]),m(a[0],b[2])),
           s(m(a[0],b[1]),m(a[1],b[0])))
        if not any(x!=self.zero for x in c):raise ValueError("coincident points or lines")
        return c
    def join(self,a,b):
        self.joins+=1;return self.cross(a,b)
    def meet(self,a,b):
        self.meets+=1;return self.cross(a,b)
    def norm(self,a):
        d=next(x for x in reversed(a) if x!=self.zero)
        return tuple(self.F.div(x,d) for x in a)
    def equal(self,a,b):
        f=self.F
        return all(f.m(a[i],b[j])==f.m(a[j],b[i]) for i,j in combinations(range(len(a)),2))
    def intersection(self,a,b,c,d):
        """Ambient projective line meet in arbitrary dimension, using only minors.
        Given independent c,d, solve c*alpha+d*beta in span(a,b) by annihilating
        the 3-minors with a,b. Verify proportionality and incidence independently.
        No coordinate division. Reject skew and identical lines.
        """
        f=self.F;m=f.m;s=f.s;add=f.a;z=self.zero
        pairs=list(combinations(range(len(a)),2))
        w={(i,j):s(m(a[i],b[j]),m(a[j],b[i])) for i,j in pairs}
        assert any(x!=z for x in w.values())
        assert any(s(m(c[i],d[j]),m(c[j],d[i]))!=z for i,j in pairs)
        def triple(x,i,j,k):
            return add(s(m(w[i,j],x[k]),m(w[i,k],x[j])),m(w[j,k],x[i]))
        eqs=[(triple(c,i,j,k),triple(d,i,j,k)) for i,j,k in combinations(range(len(a)),3)]
        alpha,beta=next(((v,f.n(u)) for u,v in eqs if u!=z or v!=z),(z,z))
        if alpha==beta==z:raise ValueError("coincident lines")
        if any(add(m(u,alpha),m(v,beta))!=z for u,v in eqs):raise ValueError("skew lines")
        X=tuple(add(m(alpha,x),m(beta,y)) for x,y in zip(c,d))
        assert any(x!=z for x in X)
        assert all(triple(X,i,j,k)==z for i,j,k in combinations(range(len(a)),3))
        self.joins+=2;self.meets+=1
        return X

class Frame:
    """Actual carrier orthogonal diameter frame in a coordinate 2-plane."""
    def __init__(self,V,F,i=0,j=1,gold=None,raw=False):
        self.I=I=Incidence(F); self.F=F;self.i=i;self.j=j;self.V=V
        self.g=I.join;self.h=I.meet;self.X=(lambda x:x) if raw else I.norm
        verts={q:k+1 for k,q in enumerate(V)}
        def axis(k,v):
            return tuple(v if n==k else Z for n in range(4))
        def node(k,v):
            return verts[axis(k,v)]
        self.ids=tuple(node(k,v) for k,v in ((i,O),(i,-O),(j,O),(j,-O)))
        def pv(n):
            q=V[n-1];assert all(q[k]==Z for k in range(4) if k not in (i,j))
            return (F.conv(q[i]),F.conv(q[j]),I.one)
        A,B,C,D=map(pv,self.ids)
        self.U=A; self.Vunit=C
        self.x=self.g(A,B);self.y=self.g(C,D);self.O=self.h(self.x,self.y)
        # Two directions obtained from parallel opposite boundary edges.
        self.minus=self.h(self.g(A,C),self.g(B,D))
        self.plus=self.h(self.g(A,D),self.g(B,C))
        self.infinity=self.g(self.minus,self.plus)
        self.H=self.h(self.x,self.infinity)
        self.K=self.h(self.y,self.infinity)
        # Golden seed from two distinct actual carrier vertices and diameter.
        if gold is None:
            gold=next((a+1,b+1) for a,b in combinations(range(len(V)),2)
                      if V[a][i]==P/2 and V[b][i]==P/2
                      and all(V[a][k]+V[b][k]==Z for k in range(4) if k!=i))
        self.gold_ids=gold
        def ambient(n):return tuple(F.conv(x) for x in V[n-1])+(I.one,)
        r=I.intersection(ambient(self.ids[0]),ambient(self.ids[1]),ambient(gold[0]),ambient(gold[1]))
        assert all(r[k]==I.zero for k in range(4) if k!=i)
        self.halfphi=(r[i],r[j],r[4])
        self.phi=self.add(self.halfphi,self.halfphi)
        assert self.value(self.phi)==F.phi
    def transfer(self,A):return self.h(self.g(A,self.minus),self.y)
    def back(self,Y):return self.h(self.g(Y,self.minus),self.x)
    def xy(self,A,Y):return self.h(self.g(A,self.K),self.g(Y,self.H))
    def add(self,A,B):
        return self.X(self.h(self.g(self.xy(A,self.transfer(B)),self.minus),self.x))
    def neg(self,A):
        return self.X(self.h(self.g(self.transfer(A),self.plus),self.x))
    def sub(self,A,B):return self.add(A,self.neg(B))
    def mul(self,A,B):
        T=self.xy(self.U,self.transfer(B))
        C=self.h(self.g(self.O,T),self.g(A,self.K))
        return self.X(self.back(self.h(self.g(C,self.H),self.y)))
    def div(self,A,B):
        if self.I.equal(B,self.O):raise ZeroDivisionError
        T=self.xy(self.U,self.transfer(B))
        C=self.h(self.g(self.O,T),self.g(self.transfer(A),self.H))
        return self.X(self.h(self.g(C,self.K),self.x))
    def value(self,A):
        assert A[1]==self.I.zero and A[2]!=self.I.zero
        return self.F.div(A[0],A[2])
    def integer(self,n):
        if n<0:return self.neg(self.integer(-n))
        if n==0:return self.X(self.O)
        # Binary addition chains. No field coordinates supplied here.
        A=self.U
        for bit in bin(n)[3:]:
            A=self.add(A,A)
            if bit=="1":A=self.add(A,self.U)
        return self.X(A)
    def build(self,a,b,c=1):
        # a,b,c are integer programs, not injected point coordinates.
        return self.div(self.add(self.integer(a),self.mul(self.integer(b),self.phi)),self.integer(c))

def real_tests(V):
    rng=Random(600120);total=0
    for i,j in combinations(range(4),2):
        f=Frame(V,Real(),i,j)
        print("orthogonal axes",i,j,"native frame",f.ids,"golden chord",f.gold_ids,
              "phi seed",f.value(f.phi))
        # Include 0, negatives and exact golden conjugate; compare directly.
        trials=[(0,0,1,0,0,1),(1,0,1,0,1,1),(2,-1,3,-3,2,7)]
        trials += [tuple(rng.randint(-16,16) if k%3!=2 else rng.randint(1,17) for k in range(6)) for _ in range(30)]
        for a,b,c,d,e,h in trials:
            A=f.build(a,b,c);B=f.build(d,e,h)
            x=G(F(a,c),F(b,c));y=G(F(d,h),F(e,h))
            assert f.value(A)==x and f.value(B)==y
            for actual,expected in ((f.add(A,B),x+y),(f.sub(A,B),x-y),(f.mul(A,B),x*y),(f.neg(A),-x)):
                assert f.value(actual)==expected;total+=1
            if y!=Z:assert f.value(f.div(A,B))==x/y;total+=1
            else:
                try:f.div(A,B)
                except ZeroDivisionError:pass
                else:raise AssertionError("division by zero accepted")
        print("  incidence operations including construction",f.I.joins,f.I.meets)
    print("exact real arithmetic checks",total,"across 6 orthogonal planes")
    f=Frame(V,Real())
    for name,op in (("add",lambda:f.add(f.phi,f.U)),("neg",lambda:f.neg(f.phi)),
                    ("sub",lambda:f.sub(f.phi,f.U)),("mul",lambda:f.mul(f.phi,f.phi)),
                    ("div",lambda:f.div(f.U,f.phi))):
        before=f.I.joins,f.I.meets; x=op()
        print("  kernel",name,"joins",f.I.joins-before[0],"meets",f.I.meets-before[1],"value",f.value(x))
    # Large-width exact programs, bit length describes input integer coefficients.
    for bits in (16,32,64,128,256,512,1024):
        a=rng.getrandbits(bits)|(1<<(bits-1)); b=-rng.getrandbits(bits);c=rng.getrandbits(bits)|1
        d=rng.getrandbits(bits); e=rng.getrandbits(bits);h=rng.getrandbits(bits)|1
        t=perf_counter();before=f.I.joins,f.I.meets
        A=f.build(a,b,c);B=f.build(d,e,h);x=G(F(a,c),F(b,c));y=G(F(d,h),F(e,h))
        for got,ref in ((f.add(A,B),x+y),(f.sub(A,B),x-y),(f.mul(A,B),x*y),(f.div(A,B),x/y)):
            assert f.value(got)==ref
        print("  bit width",bits,"joins",f.I.joins-before[0],"meets",f.I.meets-before[1],"seconds",round(perf_counter()-t,4))

def reciprocal_clock(V,f,p):
    I=f.I;Fp=f.F
    def node(i):return tuple(Fp.conv(x) for x in V[i-1])+(I.one,)
    def meet4(ids):
        R=I.intersection(*(node(i) for i in ids))
        assert R[2]==R[3]==I.zero
        return I.norm((R[0],R[1],R[4]))
    C=meet4((1,75,28,31));D=meet4((46,120,90,93))
    A,B=f.U,f.Vunit;hits=0;visited=set()
    for j in range(1,p+1):
        A,B=I.norm(I.meet(I.join(B,D),f.x)),I.norm(I.meet(I.join(A,C),f.y))
        n=(1+2*j)%p
        assert I.equal(A,(1,0,n)) and I.equal(B,(0,1,n))
        assert A not in visited;visited.add(A)
        hits+=A[2]==0 and B[2]==0
    assert len(visited)==p and hits==1 and I.equal(A,f.U) and I.equal(B,f.Vunit)
    return p

def finite_tests(V):
    # Exhaustively build each scalar of every tested residue field using only
    # 0,1,phi; then verify all binary operations for small fields, seeded samples
    # for larger ones. No imported scalar point in any constructive path.
    rng=Random(120600);total=0;fields=0;points=0;clock_steps=0
    for p in (3,5,7,11,13,17,19,29,41,61,109,241,257):
        roots=[r for r in range(p) if (r*r-r-1)%p==0] or [None]
        for root in roots:
            Fp=GF(p,root);f=Frame(V,Fp)
            assert f.value(f.phi)==Fp.phi
            clock_steps+=reciprocal_clock(V,f,p)
            integer=[f.X(f.O)]
            for a in range(1,p):integer.append(f.add(integer[-1],f.U))
            S={f.value(x):x for x in integer}
            if root is None:
                rows=[f.mul(x,f.phi) for x in integer]
                S={f.value(x):x for B in rows for A in integer for x in (f.add(A,B),)}
            assert set(S)==set(range(Fp.q))
            # Verify each scalar has a valid position and field injection.
            assert len(set(S.values()))==Fp.q
            pairs=((a,b) for a in S for b in S) if Fp.q<=121 else ((rng.randrange(Fp.q),rng.randrange(Fp.q)) for _ in range(500))
            n=0
            for a,b in pairs:
                A,B=S[a],S[b]
                assert f.value(f.add(A,B))==Fp.a(a,b)
                assert f.value(f.sub(A,B))==Fp.s(a,b)
                assert f.value(f.mul(A,B))==Fp.m(a,b)
                n+=3
                if b:
                    assert f.value(f.div(A,B))==Fp.div(a,b);n+=1
                else:
                    try:f.div(A,B)
                    except ZeroDivisionError:pass
                    else:raise AssertionError("division by zero accepted")
            for a in S:assert f.value(f.neg(S[a]))==Fp.n(a);n+=1
            points+=Fp.q;total+=n;fields+=1
            print("prime incidence",p,"root",root,"field size",Fp.q,"generated",len(S),"arith checks",n)
    print("finite residue fields",fields,"generated scalars total",points,"arithmetic checks",total)
    print("reciprocal projective clocks",fields,"all exact period p with one infinity hit","clock steps",clock_steps)

def raw_and_shadow_tests(V):
    # Raw determinant paths: no normalization or inversion within the
    # five kernels. Compare homogeneous equality, not dehomogenization.
    f=Frame(V,Real());r=Frame(V,Real(),raw=True);s=Frame(V,Shadow())
    rng=Random(123120);n=0;shadow=0
    for _ in range(50):
        a,b,c,d,e,h=[rng.randint(-32,32) if i%3!=2 else rng.randint(1,33) for i in range(6)]
        A,B=f.build(a,b,c),f.build(d,e,h)
        SA,SB=s.build(a,b,c),s.build(d,e,h)
        # These are already constructed operands; the extra homogeneous
        # scales are only a representation-invariance test.
        k=G(rng.randint(1,7),rng.randint(-3,3));l=G(rng.randint(1,7),rng.randint(-3,3))
        AA=tuple(k*x for x in A);BB=tuple(l*x for x in B)
        raw_results=[r.add(AA,BB),r.sub(AA,BB),r.mul(AA,BB),r.neg(AA)]
        refs=[f.add(A,B),f.sub(A,B),f.mul(A,B),f.neg(A)]
        shadows=[s.add(SA,SB),s.sub(SA,SB),s.mul(SA,SB),s.neg(SA)]
        if not f.I.equal(B,f.O):
            raw_results.append(r.div(AA,BB));refs.append(f.div(A,B));shadows.append(s.div(SA,SB))
        for R,E,S in zip(raw_results,refs,shadows):
            assert f.I.equal(R,E);n+=1
            assert f.I.equal(S,tuple(x.conj() for x in E));shadow+=1
    print("raw unnormalized kernel projective equality",n,"shadow-conjugate kernel checks",shadow)

class Spatial:
    """Construct the full ambient projective 4-space by native planar kernels
    and two-line intersections. Only the existing scalar register is copied
    to the other axes; no coordinate tuple is inserted as a new point.
    """
    def __init__(self,V,F):
        self.frames=[Frame(V,F,0,i) for i in (1,2,3)]
        self.f=self.frames[0];self.I=self.f.I;self.F=F
        self.O=self.lift(self.f.O,0,1)
        self.axes=[self.lift(self.f.H,0,1)]+[self.lift(g.K,0,j) for j,g in enumerate(self.frames,1)]
    def lift(self,P,i,j):
        point=[self.I.zero]*5
        point[i],point[j],point[4]=P
        return tuple(point)
    def embed_axis(self,A,j):
        if j==0:return self.lift(A,0,1)
        g=self.frames[j-1]
        return self.lift(g.transfer(A),0,j)
    def build(self,registers):
        I=self.I
        X=self.O;D=None
        for j,A in enumerate(registers):
            if I.equal(A,self.f.O):continue
            Y=self.embed_axis(A,j);E=self.axes[j]
            if D is None:X,D=Y,E;continue
            # Parallelogram in plane spanned by old vector and new axis.
            X=I.norm(I.intersection(X,E,Y,D))
            # Direction of the new diagonal as line-line meet at infinity.
            D=I.norm(I.intersection(self.O,X,D,E))
        return X,D
    def test(self,coeffs):
        F=self.F;I=self.I
        # Independent reference only; construct from integer programs.
        registers=[self.f.build(a,b,c) for a,b,c in coeffs]
        vals=[F.div(F.a(F.conv(G(a)),F.m(F.conv(G(b)),F.phi)),F.conv(G(c))) for a,b,c in coeffs]
        X,D=self.build(registers)
        assert I.equal(X,tuple(vals)+(I.one,))
        if any(x!=I.zero for x in vals):assert I.equal(D,tuple(vals)+(I.zero,))
        else:assert D is None
        return D is not None

def spatial_tests(V):
    rng=Random(400600);n=0;directions=0
    for Fp in (Real(),Shadow(),GF(3),GF(5,3),GF(7),GF(11,4),GF(11,8),GF(257)):
        s=Spatial(V,Fp)
        cases=[[(0,0,1)]*4]
        for k in range(4):
            L=[(0,0,1)]*4;L[k]=(1,1,1);cases.append(L)
        cases += [[(rng.randint(-8,8),rng.randint(-8,8),1) for _ in range(4)] for _ in range(25)]
        for coeffs in cases:
            directions+=s.test(coeffs);n+=1
    print("ambient PG(4) independently verified affine point constructions",n,"nonzero infinity point constructions",directions)

def reciprocal_segments(V):
    """Pure STRICT finite chord closure: every reciprocal 1/n, n>=1.
    No point at infinity, extended line, external midpoint or coordinate
    placement in the construction. Each solve verifies both strict fractions.
    """
    Vset=set(V);E0=V[119];E1=V[74]
    def strict(a,b,c,d):
        x=crossing(a,b,c,d)
        assert x is not None
        return x[0]
    def run(u,limit):
        def v(i):
            # Left action only selects another original node.
            x=qm(u,V[i-1]);assert x in Vset;return x
        X=(v(1),v(120));Y=(v(46),v(75))
        C=strict(v(1),v(75),v(28),v(31))
        D=strict(v(46),v(120),v(90),v(93))
        a1,b1=v(120),v(75)
        a2=strict(*X,v(88),v(107))
        b2=strict(*Y,v(12),v(119))
        assert C==scale(O/2,qm(u,tuple(b-a for a,b in zip(E0,E1))))
        assert D==scale(-O,C)
        A={1:a1,2:a2};B={1:b1,2:b2}
        for n in range(3,limit+1):
            A[n]=strict(B[n-2],D,*X)
            B[n]=strict(A[n-2],C,*Y)
        for n in range(1,limit+1):
            assert A[n]==scale(O/n,u)
            assert B[n]==scale(O/n,qm(u,E1))
        return A
    a=run(E0,1024)
    print("strict reciprocal segment checks",2*len(a),"all n=1..1024 on two axes")
    shells={n:set() for n in range(1,18)}
    for u in V:
        r=run(u,17)
        for n,x in r.items():shells[n].add(x)
    for n,S in shells.items():
        assert S=={scale(O/n,v) for v in V}
    assert len(set().union(*shells.values()))==17*120
    print("strict reciprocal shell geometry: complete shells",len(shells),"distinct vertices",17*120,
          "all 120 rotated node-only constructions verified")

def main():
    t=perf_counter();V,_=parse();real_tests(V);raw_and_shadow_tests(V);spatial_tests(V);reciprocal_segments(V);finite_tests(V)
    print("PASS exact incidence arithmetic seconds",round(perf_counter()-t,4))
if __name__=="__main__":main()
