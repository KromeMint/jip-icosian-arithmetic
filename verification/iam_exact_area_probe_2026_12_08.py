#!/usr/bin/env python3
"""IAM exact area probe, 2026-12-08.
No floating-point arithmetic in mathematical tests. Source: committed IAM
vertices.hex (git blob 9c38876851867eb0fc4ef7823d7cd78227b38f62),
perm.hex (39e0c5bc1967571d83486e7ff22c2bb1db7d44a9), and native
clock C(q)=g5*q*g6. Continuous path is explicitly the two-factor
principal-log interpolation, not inferred uniquely from the samples.
Run with Python 3; no third-party dependency.
"""
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import combinations
from random import Random
from time import perf_counter

@dataclass(frozen=True)
class G:
    """a+b phi, phi^2=phi+1."""
    a: F = F(0)
    b: F = F(0)
    def __post_init__(self):
        object.__setattr__(self,'a',F(self.a))
        object.__setattr__(self,'b',F(self.b))
    def __add__(self,o):
        o = g(o); return G(self.a+o.a,self.b+o.b)
    __radd__=__add__
    def __neg__(self): return G(-self.a,-self.b)
    def __sub__(self,o): return self+-g(o)
    def __rsub__(self,o): return g(o)+-self
    def __mul__(self,o):
        o=g(o); a,b,c,d=self.a,self.b,o.a,o.b
        return G(a*c+b*d,a*d+b*c+b*d)
    __rmul__=__mul__
    def conj(self): return G(self.a+self.b,-self.b)
    def __truediv__(self,o):
        o=g(o); n=o*o.conj(); assert n.b==0 and n.a
        return self*o.conj()*F(1,n.a)
    def __pow__(self,k):
        if k<0: return (G(1)/self)**(-k)
        r=G(1); x=self
        while k:
            if k&1:r=r*x
            k//=2; x=x*x
        return r
    def __str__(self):
        return f"({self.a},{self.b})"
def g(x): return x if isinstance(x,G) else G(x)
Z=G(); O=G(1); P=G(0,1)
def add(x,y): return tuple(a+b for a,b in zip(x,y))
def sub(x,y): return tuple(a-b for a,b in zip(x,y))
def scale(s,x): return tuple(s*a for a in x)
def vsum(xs,d=4):
    z=(Z,)*d
    for x in xs:z=add(z,x)
    return z
def dot(x,y): return sum((a*b for a,b in zip(x,y)),Z)
def wedge(x,y): return tuple(x[i]*y[j]-x[j]*y[i] for i,j in combinations(range(4),2))
def qm(a,b):
    w,x,y,z=a; W,X,Y,Z=b
    return (w*W-x*X-y*Y-z*Z,w*X+x*W+y*Z-z*Y,w*Y-x*Z+y*W+z*X,w*Z+x*Y-y*X+z*W)
def sigma(q): return tuple(x.conj() for x in q)

def weights(n):
    # Product W(z) * log(1+z)/z = 1, coefficient by coefficient.
    w=[F(1)]
    for m in range(1,n+1):
        w.append(-sum((F((-1)**k,k+1)*w[m-k] for k in range(1,m+1)),F(0)))
    return w
def area(samples,h,w):
    s=tuple(samples); total=Z
    for c in w[:len(s)]:
        total+=c*s[0]
        s=tuple(y-x for x,y in zip(s,s[1:]))
    return h*total
def poly(c,x):
    r=Z
    for a in reversed(c):r=r*x+a
    return r
def direct(c,a,b):
    return sum((v*(b**(k+1)-a**(k+1))/F(k+1) for k,v in enumerate(c)),Z)
def poly_tests():
    rng=Random(60030); w=weights(24); n=0; conjugate=0; lift=0; additive=0
    print("area weights k=0..8:", ", ".join(str(x) for x in w[:9]))
    for d in range(25):
        for _ in range(8):
            c=[G(rng.randint(-4,4),rng.randint(-4,4)) for k in range(d+1)]
            c[-1]=G(rng.randint(1,4),rng.randint(-2,2))
            a=G(rng.randint(-2,2),rng.randint(-1,1)); h=G(F(rng.randint(1,4),2),F(rng.randint(0,2),2))
            s=[poly(c,a+k*h) for k in range(d+1)]
            actual=area(s,h,w); expected=direct(c,a,a+h)
            assert actual==expected; n+=1
            assert area(sigma(s),h.conj(),w)==actual.conj(); conjugate+=1
            lam=P**rng.randint(-5,5)
            assert area(scale(lam,s),lam*h,w)==lam**2*actual; lift+=1
            midpoint=h/2
            aa=area([poly(c,a+k*midpoint) for k in range(d+1)],midpoint,w)
            bb=area([poly(c,a+midpoint+k*midpoint) for k in range(d+1)],midpoint,w)
            assert aa+bb==actual; additive+=1
    print(f"polynomials degree 0..24: {n}/{n}; conjugation {conjugate}/{n}; golden lifts {lift}/{n}; interval additivity {additive}/{n}")

def parse():
    def signed(s):
        x=int(s,16); return x-(1<<32) if x>=1<<31 else x
    V=[]
    for line in VERTICES.strip().splitlines():
        p=list(map(signed,line.split()))
        V.append(tuple(G(F(p[i],2),F(p[i+1],2)) for i in range(0,8,2)))
    perm=[int(s,16) for s in PERM.split()]
    return V,perm

def orbit(seed,C,n=30):
    q=seed; path=[]
    for _ in range(n):
        path.append(q); q=C(q)
    assert q==seed
    return path

def clock_tests(V,perm,shadow=False):
    p=P.conj() if shadow else P
    A=(Z,-O,O-p,Z); B=(Z,-p,Z,O-p)
    left=scale(F(1,2),(-p,*A[1:])); right=scale(F(1,2),(O,*B[1:]))
    a2=G(3)-p; b2=G(3)
    assert dot(A,A)==a2 and dot(B,B)==b2
    assert dot(left,left)==O and dot(right,right)==O
    C=lambda q: qm(qm(left,q),right)
    L=lambda q:qm(A,q)
    R=lambda q:qm(q,B)
    def primitive(path,n):
        return scale(-p**(-4),vsum([scale(c,path[(n+i)%30]) for i,c in enumerate((3*p+1,2*p+1,p+1,O))]))
    # 30-tick integrated bivector, retaining exact coefficients of pi/a and pi/b.
    # Native alpha/pi=4/5, shadow alpha/pi=2/5, beta/pi=1/3.
    alpha=F(2 if shadow else 4,5); beta=F(1,3)
    def mean_area(path):
        S=vsum((wedge(q,L(q)) for q in path),6)
        T=vsum((wedge(q,R(q)) for q in path),6)
        return scale(alpha/2,S), scale(beta/2,T)
    def modal_area(q):
        x=L(q); y=R(q); t=L(y)
        return (scale(30*alpha/4,sub(wedge(q,x),scale(O/b2,wedge(t,y)))),
                scale(30*beta/4,sub(wedge(q,y),scale(O/a2,wedge(t,x)))))
    def scalar_primitive(q):
        # P(q) = (U/a + V/b)/pi, with a=sqrt(a2), b=sqrt(b2).
        # dP(q(t))/dt = q(t) for the declared interpolation.
        den=beta*beta-alpha*alpha
        return scale(alpha/den,L(q)),scale(-beta/den,R(q))
    def generator_on_primitive(U,V):
        # H(P(q)) has rational-golden part plus cross term / sqrt(a2*b2).
        return (add(scale(g(alpha)/a2,L(U)),scale(g(beta)/b2,R(V))),
                add(scale(alpha,L(V)),scale(beta,R(U))))
    loops=[]; seen=set(); rec=inv=area_n=poly_n=sign_n=continuous_n=0
    for i,v in enumerate(V):
        assert C(v)==V[perm[i]]
        # Verify endpoint area formula for every committed one-tick interval.
        u0,v0=scalar_primitive(v); u1,v1=scalar_primitive(V[perm[i]])
        U,Vb=sub(u1,u0),sub(v1,v0)
        assert generator_on_primitive(U,Vb)==(sub(V[perm[i]],v),(Z,)*4)
        assert generator_on_primitive(u0,v0)==(v,(Z,)*4)
        continuous_n+=1
        assert dot(v,v)==O
        path=orbit(v,C)
        assert path[15]==scale(-1,v) and len(set(path))==30
        assert vsum(path)==(Z,)*4
        s=primitive(path,0)
        assert sub(primitive(path,1),s)==v; inv+=1
        assert vsum([path[4],scale(p,vsum(path[1:4])),v])==(Z,)*4; rec+=1
        expected=modal_area(v)
        assert mean_area(path)==expected; area_n+=1
        # At the 15-tick antipode q->-q, its oriented two-form is unchanged.
        assert modal_area(path[15])==expected; sign_n+=1
        # Chord/polygon area can be obtained directly from the same two sums.
        S=vsum((wedge(q,L(q)) for q in path),6)
        T=vsum((wedge(q,R(q)) for q in path),6)
        assert vsum((wedge(q,L(R(q))) for q in path),6)==(Z,)*6
        poly=scale(F(1,2),vsum((wedge(path[k],path[(k+1)%30]) for k in range(30)),6))
        assert poly==scale(F(1,8),sub(S,scale(p,T))); poly_n+=1
        if i not in seen:
            seen.update(perm_index for perm_index in (V.index(q) for q in path))
            # signed phase-plane energy weights p+/p- = (1-/+ m/sqrt(3*a2))/2
            m=dot(v,L(R(v)))
            loops.append((i+1,m,expected[0][0],expected[1][0]))
    print(("shadow" if shadow else "native"),f"clock: {rec}/120 recurrence, {inv}/120 discrete primitive, {area_n}/120 continuous area coefficients, {poly_n}/120 polygon check, {sign_n}/120 antipodal area, {continuous_n}/120 continuous endpoint primitive")
    print("clock seed, m, projected wx coefficient of pi/sqrt(3-p), pi/sqrt(3):")
    for seed,m,a,b in loops: print(f"  {seed}: {m}, {a}, {b}")
    return loops

def main():
    t=perf_counter(); poly_tests(); print(f"polynomial checks: {perf_counter()-t:.3f}s")
    t=perf_counter(); V,perm=parse()
    assert len(set(V))==120 and sorted(perm)==list(range(120))
    clock_tests(V,perm)
    print(f"native clock checks: {perf_counter()-t:.3f}s")
    t=perf_counter(); clock_tests([sigma(v) for v in V],perm,True)
    print(f"shadow clock checks: {perf_counter()-t:.3f}s")
    print("PASS: all equalities exact (Fraction golden pairs); timing only uses float.")

VERTICES = """fffffffe 00000000 00000000 00000000 00000000 00000000 00000000 00000000
00000000 ffffffff ffffffff 00000000 00000001 ffffffff 00000000 00000000
00000000 ffffffff ffffffff 00000000 ffffffff 00000001 00000000 00000000
00000000 ffffffff 00000001 ffffffff 00000000 00000000 ffffffff 00000000
00000000 ffffffff 00000001 ffffffff 00000000 00000000 00000001 00000000
00000000 ffffffff 00000000 00000000 ffffffff 00000000 00000001 ffffffff
00000000 ffffffff 00000000 00000000 ffffffff 00000000 ffffffff 00000001
00000000 ffffffff 00000000 00000000 00000001 00000000 00000001 ffffffff
00000000 ffffffff 00000000 00000000 00000001 00000000 ffffffff 00000001
00000000 ffffffff ffffffff 00000001 00000000 00000000 ffffffff 00000000
00000000 ffffffff ffffffff 00000001 00000000 00000000 00000001 00000000
00000000 ffffffff 00000001 00000000 00000001 ffffffff 00000000 00000000
00000000 ffffffff 00000001 00000000 ffffffff 00000001 00000000 00000000
ffffffff 00000000 00000000 ffffffff 00000000 00000000 00000001 ffffffff
ffffffff 00000000 00000000 ffffffff 00000000 00000000 ffffffff 00000001
ffffffff 00000000 ffffffff 00000000 ffffffff 00000000 ffffffff 00000000
ffffffff 00000000 ffffffff 00000000 ffffffff 00000000 00000001 00000000
ffffffff 00000000 ffffffff 00000000 00000001 00000000 ffffffff 00000000
ffffffff 00000000 ffffffff 00000000 00000001 00000000 00000001 00000000
ffffffff 00000000 00000001 ffffffff 00000000 ffffffff 00000000 00000000
ffffffff 00000000 00000001 ffffffff 00000000 00000001 00000000 00000000
ffffffff 00000000 00000000 00000000 00000001 ffffffff 00000000 ffffffff
ffffffff 00000000 00000000 00000000 00000001 ffffffff 00000000 00000001
ffffffff 00000000 00000000 00000000 ffffffff 00000001 00000000 ffffffff
ffffffff 00000000 00000000 00000000 ffffffff 00000001 00000000 00000001
ffffffff 00000000 ffffffff 00000001 00000000 ffffffff 00000000 00000000
ffffffff 00000000 ffffffff 00000001 00000000 00000001 00000000 00000000
ffffffff 00000000 00000001 00000000 ffffffff 00000000 ffffffff 00000000
ffffffff 00000000 00000001 00000000 ffffffff 00000000 00000001 00000000
ffffffff 00000000 00000001 00000000 00000001 00000000 ffffffff 00000000
ffffffff 00000000 00000001 00000000 00000001 00000000 00000001 00000000
ffffffff 00000000 00000000 00000001 00000000 00000000 00000001 ffffffff
ffffffff 00000000 00000000 00000001 00000000 00000000 ffffffff 00000001
00000001 ffffffff 00000000 ffffffff ffffffff 00000000 00000000 00000000
00000001 ffffffff 00000000 ffffffff 00000001 00000000 00000000 00000000
00000001 ffffffff ffffffff 00000000 00000000 00000000 00000000 ffffffff
00000001 ffffffff ffffffff 00000000 00000000 00000000 00000000 00000001
00000001 ffffffff 00000000 00000000 00000000 ffffffff ffffffff 00000000
00000001 ffffffff 00000000 00000000 00000000 ffffffff 00000001 00000000
00000001 ffffffff 00000000 00000000 00000000 00000001 ffffffff 00000000
00000001 ffffffff 00000000 00000000 00000000 00000001 00000001 00000000
00000001 ffffffff 00000001 00000000 00000000 00000000 00000000 ffffffff
00000001 ffffffff 00000001 00000000 00000000 00000000 00000000 00000001
00000001 ffffffff 00000000 00000001 ffffffff 00000000 00000000 00000000
00000001 ffffffff 00000000 00000001 00000001 00000000 00000000 00000000
00000000 00000000 fffffffe 00000000 00000000 00000000 00000000 00000000
00000000 00000000 00000000 ffffffff 00000001 ffffffff ffffffff 00000000
00000000 00000000 00000000 ffffffff 00000001 ffffffff 00000001 00000000
00000000 00000000 00000000 ffffffff ffffffff 00000001 ffffffff 00000000
00000000 00000000 00000000 ffffffff ffffffff 00000001 00000001 00000000
00000000 00000000 ffffffff 00000000 00000000 ffffffff 00000001 ffffffff
00000000 00000000 ffffffff 00000000 00000000 ffffffff ffffffff 00000001
00000000 00000000 ffffffff 00000000 00000000 00000001 00000001 ffffffff
00000000 00000000 ffffffff 00000000 00000000 00000001 ffffffff 00000001
00000000 00000000 00000001 ffffffff ffffffff 00000000 00000000 ffffffff
00000000 00000000 00000001 ffffffff ffffffff 00000000 00000000 00000001
00000000 00000000 00000001 ffffffff 00000001 00000000 00000000 ffffffff
00000000 00000000 00000001 ffffffff 00000001 00000000 00000000 00000001
00000000 00000000 00000000 00000000 fffffffe 00000000 00000000 00000000
00000000 00000000 00000000 00000000 00000000 00000000 fffffffe 00000000
00000000 00000000 00000000 00000000 00000000 00000000 00000002 00000000
00000000 00000000 00000000 00000000 00000002 00000000 00000000 00000000
00000000 00000000 ffffffff 00000001 ffffffff 00000000 00000000 ffffffff
00000000 00000000 ffffffff 00000001 ffffffff 00000000 00000000 00000001
00000000 00000000 ffffffff 00000001 00000001 00000000 00000000 ffffffff
00000000 00000000 ffffffff 00000001 00000001 00000000 00000000 00000001
00000000 00000000 00000001 00000000 00000000 ffffffff 00000001 ffffffff
00000000 00000000 00000001 00000000 00000000 ffffffff ffffffff 00000001
00000000 00000000 00000001 00000000 00000000 00000001 00000001 ffffffff
00000000 00000000 00000001 00000000 00000000 00000001 ffffffff 00000001
00000000 00000000 00000000 00000001 00000001 ffffffff ffffffff 00000000
00000000 00000000 00000000 00000001 00000001 ffffffff 00000001 00000000
00000000 00000000 00000000 00000001 ffffffff 00000001 ffffffff 00000000
00000000 00000000 00000000 00000001 ffffffff 00000001 00000001 00000000
00000000 00000000 00000002 00000000 00000000 00000000 00000000 00000000
ffffffff 00000001 00000000 ffffffff ffffffff 00000000 00000000 00000000
ffffffff 00000001 00000000 ffffffff 00000001 00000000 00000000 00000000
ffffffff 00000001 ffffffff 00000000 00000000 00000000 00000000 ffffffff
ffffffff 00000001 ffffffff 00000000 00000000 00000000 00000000 00000001
ffffffff 00000001 00000000 00000000 00000000 ffffffff ffffffff 00000000
ffffffff 00000001 00000000 00000000 00000000 ffffffff 00000001 00000000
ffffffff 00000001 00000000 00000000 00000000 00000001 ffffffff 00000000
ffffffff 00000001 00000000 00000000 00000000 00000001 00000001 00000000
ffffffff 00000001 00000001 00000000 00000000 00000000 00000000 ffffffff
ffffffff 00000001 00000001 00000000 00000000 00000000 00000000 00000001
ffffffff 00000001 00000000 00000001 ffffffff 00000000 00000000 00000000
ffffffff 00000001 00000000 00000001 00000001 00000000 00000000 00000000
00000001 00000000 00000000 ffffffff 00000000 00000000 00000001 ffffffff
00000001 00000000 00000000 ffffffff 00000000 00000000 ffffffff 00000001
00000001 00000000 ffffffff 00000000 ffffffff 00000000 ffffffff 00000000
00000001 00000000 ffffffff 00000000 ffffffff 00000000 00000001 00000000
00000001 00000000 ffffffff 00000000 00000001 00000000 ffffffff 00000000
00000001 00000000 ffffffff 00000000 00000001 00000000 00000001 00000000
00000001 00000000 00000001 ffffffff 00000000 ffffffff 00000000 00000000
00000001 00000000 00000001 ffffffff 00000000 00000001 00000000 00000000
00000001 00000000 00000000 00000000 00000001 ffffffff 00000000 ffffffff
00000001 00000000 00000000 00000000 00000001 ffffffff 00000000 00000001
00000001 00000000 00000000 00000000 ffffffff 00000001 00000000 ffffffff
00000001 00000000 00000000 00000000 ffffffff 00000001 00000000 00000001
00000001 00000000 ffffffff 00000001 00000000 ffffffff 00000000 00000000
00000001 00000000 ffffffff 00000001 00000000 00000001 00000000 00000000
00000001 00000000 00000001 00000000 ffffffff 00000000 ffffffff 00000000
00000001 00000000 00000001 00000000 ffffffff 00000000 00000001 00000000
00000001 00000000 00000001 00000000 00000001 00000000 ffffffff 00000000
00000001 00000000 00000001 00000000 00000001 00000000 00000001 00000000
00000001 00000000 00000000 00000001 00000000 00000000 00000001 ffffffff
00000001 00000000 00000000 00000001 00000000 00000000 ffffffff 00000001
00000000 00000001 ffffffff 00000000 00000001 ffffffff 00000000 00000000
00000000 00000001 ffffffff 00000000 ffffffff 00000001 00000000 00000000
00000000 00000001 00000001 ffffffff 00000000 00000000 ffffffff 00000000
00000000 00000001 00000001 ffffffff 00000000 00000000 00000001 00000000
00000000 00000001 00000000 00000000 ffffffff 00000000 00000001 ffffffff
00000000 00000001 00000000 00000000 ffffffff 00000000 ffffffff 00000001
00000000 00000001 00000000 00000000 00000001 00000000 00000001 ffffffff
00000000 00000001 00000000 00000000 00000001 00000000 ffffffff 00000001
00000000 00000001 ffffffff 00000001 00000000 00000000 ffffffff 00000000
00000000 00000001 ffffffff 00000001 00000000 00000000 00000001 00000000
00000000 00000001 00000001 00000000 00000001 ffffffff 00000000 00000000
00000000 00000001 00000001 00000000 ffffffff 00000001 00000000 00000000
00000002 00000000 00000000 00000000 00000000 00000000 00000000 00000000
"""
PERM = """6c
72
71
77
5e
6e
5c
6d
5b
6b
4c
58
57
76
64
74
52
73
51
62
61
70
35
6f
34
4e
4d
5a
31
59
30
4b
2d
68
67
75
3d
60
39
5f
38
5d
22
2f
2e
56
6a
45
69
44
54
41
53
40
66
28
65
27
3c
63
14
3b
50
12
4f
11
37
24
36
23
33
0e
32
0d
21
49
48
55
1a
3f
18
3e
17
3a
02
10
0f
4a
2c
47
1e
46
1d
2a
29
43
08
42
07
16
15
26
04
25
03
13
01
20
1f
2b
0c
1c
0a
1b
09
19
00
06
05
0b
"""
if __name__=='__main__':main()
