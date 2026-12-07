#!/usr/bin/env python3
"""Finite exact witnesses for the accompanying IAM reduction manuscript.
Requires Python 3.10+ and SymPy 1.14.0 for symbolic polynomial identities.
Finite checks are NOT a proof of the unrestricted resolution conjecture.
"""
from collections import Counter
from itertools import permutations, product
from math import prod
import sympy as S

def require(ok, label):
    if not ok:
        raise AssertionError(label)

def exact(expr):
    return S.expand(expr) == 0

def symbolic():
    A,B,C,lam,x,u,c,v,t,theta = S.symbols("A B C lam x u c v t theta", nonzero=True)
    s=theta+theta**-1
    d=theta-theta**-1
    def J(a,b,c): return a*a+b*b+c*c-a*b*c
    require(exact(J(B,C,B*C-A)-J(A,B,C)), "trace invariance")
    require(exact(B*C-(B*C-A)-A), "trace inverse")
    f=J(s+x,u+theta*c,c)-s*s
    f0=u*(u+d*c-x*c)+x*(x+2*s-theta*c*c)
    require(exact(f-f0), "translated family")
    FX=x*(v*v-c*v+1)+d*c*v+2*s-theta*c*c
    FU=u*(1+t*t-t*c)+d*c+2*s*t-theta*t*c*c
    require(exact(f0.subs(u,x*v)-x*FX), "x chart")
    require(exact(f0.subs(x,u*t)-u*FU), "u chart")
    P=v*v-c*v+1
    Q=theta*v*v*(x-d)+2*theta**2*(v*v+1)-theta**2*P
    target=(v*v-1)*(v*v-theta*theta)
    require(exact(P*Q-target-theta*v*v*FX), "four-factor identity")
    PP,QQ=S.symbols("PP QQ")
    cc=(v*v+1-PP)/v
    xx=QQ/(theta*v*v)+d-2*theta*(v*v+1)/(v*v)+theta*PP/(v*v)
    require(exact(P.subs(c,cc)-PP), "reverse P")
    require(exact(Q.subs({x:xx,c:cc})-QQ), "reverse Q")
    require(exact(S.diff(FX,x).subs(v,0)-1), "first chart smooth outside overlap")
    require(exact(S.diff(FU,u).subs(t,0)-1), "second chart smooth outside overlap")
    require(not exact(P*(Q+1)-target-theta*v*v*FX), "negative control: corrupted Q")
    require(not exact(J(B,C,B*C+A)-J(A,B,C)), "negative control: corrupted trace update")
    w,q,V,U,U1=S.symbols("w q V U U1")
    for m in range(1,13):
        roots=list(range(1,m+1))
        # Distinct integer roots; symbolic chart variables.
        a=roots[0]
        F=S.sympify(S.prod(w-r for r in roots[1:]))
        f=U*V-(w-a)*F
        require(S.factor(f.subs(w,a+U*q)-U*(V-q*F.subs(w,a+U*q))) == 0,
                f"product forward chart {m}")
        require(S.factor(f.subs(U,(w-a)*U1)-(w-a)*(U1*V-F)) == 0,
                f"product inverse chart {m}")
    print("PASS: integral Laurent-polynomial chart identities, rational inverse, two negative controls, split-product identities m=1..12")

# Golden exact pairs: a+b*phi, phi^2=phi+1. Quaternions stored doubled.
Z=(0,0); I=(1,0)
def add(a,b): return (a[0]+b[0],a[1]+b[1])
def neg(a): return (-a[0],-a[1])
def sub(a,b): return add(a,neg(b))
def mul(a,b): return (a[0]*b[0]+a[1]*b[1],a[0]*b[1]+a[1]*b[0]+a[1]*b[1])
def summ(xs):
    r=Z
    for x in xs: r=add(r,x)
    return r
def half(a):
    require(a[0]%2==0 and a[1]%2==0,"nonintegral doubled Hamilton result")
    return (a[0]//2,a[1]//2)
def quatmul(x,y):
    a,b,c,d=x; e,f,g,h=y
    return tuple(half(z) for z in (
        sub(mul(a,e),summ((mul(b,f),mul(c,g),mul(d,h)))),
        summ((mul(a,f),mul(b,e),mul(c,h),neg(mul(d,g)))),
        summ((mul(a,g),neg(mul(b,h)),mul(c,e),mul(d,f))),
        summ((mul(a,h),mul(b,g),neg(mul(c,f)),mul(d,e)))))
def parity(p): return sum(p[i]>p[j] for i in range(len(p)) for j in range(i+1,len(p)))%2
def vertices():
    G=set()
    for i in range(4):
        for sign in (-1,1):
            G.add(tuple((2*sign,0) if j==i else Z for j in range(4)))
    for signs in product((-1,1),repeat=4): G.add(tuple((s,0) for s in signs))
    base=(Z,I,(0,1),(-1,1))
    for signs in product((-1,1),repeat=3):
        a=(Z,)+tuple(z if s==1 else neg(z) for z,s in zip(base[1:],signs))
        for p in permutations(range(4)):
            if parity(p)==0: G.add(tuple(a[i] for i in p))
    return G
def qJ(a,b,c): return sub(summ((mul(a,a),mul(b,b),mul(c,c))),mul(mul(a,b),c))
def carrier():
    G=vertices()
    require(len(G)==120,"vertex count")
    require(all(summ(mul(a,a) for a in q)==(4,0) for q in G),"unit norms")
    # Hamilton basis orientation: i*j=k and j*i=-k.
    i=(Z,(2,0),Z,Z);j=(Z,Z,(2,0),Z);k=(Z,Z,Z,(2,0))
    require(quatmul(i,j)==k and quatmul(j,i)==tuple(neg(z) for z in k),"Hamilton sign control")
    triples=set(); levels=Counter()
    for x,y in product(sorted(G),repeat=2):
        xy=quatmul(x,y);yx=quatmul(y,x)
        require(xy in G and yx in G,"2I closure")
        A,B,C=x[0],y[0],xy[0]
        require(yx[0]==C,"trace cyclicity")
        require(quatmul(y,yx)[0]==sub(mul(B,C),A),"native ordered word trace")
        require(qJ(A,B,C)==qJ(B,C,sub(mul(B,C),A)),"native invariant")
        triples.add((A,B,C));levels[qJ(A,B,C)]+=1
    require(len(triples)==261,"native triple census")
    require(sum(levels.values())==14400,"pair count")
    print("PASS: 120 vertices, 14,400 ordered pairs, 261 distinct trace triples")
    print("Native J levels (a,b): pair counts =", sorted(levels.items()))
    return levels

def finite_fields():
    primes=(2,3,5,7,11,13,17,19,23,29,31)
    n=0
    for p in primes:
        crit=Counter()
        for a,b,c in product(range(p),repeat=3):
            J=lambda a,b,c:(a*a+b*b+c*c-a*b*c)%p
            D=(b*c-a)%p
            require(J(a,b,c)==J(b,c,D),"modular invariant")
            require((b*c-D)%p==a,"modular inverse")
            if (2*a-b*c)%p==(2*b-a*c)%p==(2*c-a*b)%p==0: crit[J(a,b,c)]+=1
            n+=1
        expected=({0:1,1:3} if p==2 else {0:1,4%p:4})
        require(dict(crit)==expected,f"critical locus mod {p}")
    print(f"PASS: {n:,} full trace triples across {len(primes)} prime fields")
    n=0
    for p in primes[:8]:
        for theta in range(1,p):
            s=(theta+pow(theta,-1,p))%p
            d=(theta-pow(theta,-1,p))%p
            for v,c,x in product(range(1,p),range(p),range(p)):
                P=(v*v-c*v+1)%p
                Q=(theta*v*v*(x-d)+2*theta*theta*(v*v+1)-theta*theta*P)%p
                FX=(x*P+d*c*v+2*s-theta*c*c)%p
                require((P*Q-(v*v-1)*(v*v-theta*theta)-theta*v*v*FX)%p==0,
                        "modular factor identity")
                A=s+x; B=x*v+theta*c
                require((A*A+B*B+c*c-A*B*c-s*s-x*FX)%p==0,"modular chart")
                n+=1
    print(f"PASS: {n:,} chart and factorization comparisons across 8 prime fields")

def det(B):
    # Leibniz formula for small integral matrices, independent of symbolic library.
    d=len(B)
    return sum((-1 if parity(p) else 1)*prod(B[i][p[i]] for i in range(d)) for p in permutations(range(d)))
def simplices():
    count=0
    for d in range(1,5):
        for n in range(1,6):
            m=0
            for b in product(range(n),repeat=d):
                if list(b)!=sorted(b): continue
                for p in permutations(range(d)):
                    v=list(b); vs=[tuple(v)]
                    for i in p:
                        v[i]+=1
                        vs.append(tuple(v))
                    if any(list(v)!=sorted(v) for v in vs):continue
                    M=[[vs[j+1][i]-vs[0][i] for j in range(d)] for i in range(d)]
                    require(abs(det(M))==1,"simplex determinant")
                    m+=1
            require(m==n**d,f"simplex count d={d} n={n}")
            count+=m
    require(abs(det([[2,0],[0,1]]))!=1,"non-unimodular negative control")
    print(f"PASS: {count:,} unit-index staircase simplices, dimensions 1..4, n=1..5")
def hasse():
    for p in (2,3,5,7,11):
        h,z=S.symbols("h z")
        for f in (z**3+2*z+1,z**p,z**(p+2)-z):
            # Reduce coefficients modulo p; verify formal, not only field evaluations.
            a=S.Poly(f.subs(z,z+h),z,h,modulus=p)**p
            b=S.Poly(f.subs(z,z+h**p),z,h,modulus=p)
            b=S.Poly(b.as_expr().subs(z,z**p),z,h,modulus=p)
            require(a==b,"Hasse-Frobenius")
    print("PASS: Hasse-Frobenius exact formal polynomial comparisons in five prime characteristics")

if __name__=="__main__":
    symbolic(); carrier(); finite_fields(); simplices(); hasse()
    print("ALL BOUNDED CHECKS PASSED. No claim of unrestricted singularity resolution.")
