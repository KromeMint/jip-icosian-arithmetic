#!/usr/bin/env python3
"""Exact golden-pair verification: alternating clock and 24-core branch agreement.

Pure Python stdlib; no numeric approximations.
RTL source: KromeMint/prime-framework/Compute Model/Architecture/
Emulation/rtl/golden_tick.sv.
"""
from fractions import Fraction as F
from itertools import product

Z=(F(0),F(0)); O=(F(1),F(0)); H=(F(1,2),F(0)); P=(F(0),F(1))
def add(x,y): return (x[0]+y[0],x[1]+y[1])
def neg(x): return (-x[0],-x[1])
def sub(x,y): return add(x,neg(y))
def mul(x,y): return (x[0]*y[0]+x[1]*y[1],x[0]*y[1]+x[1]*y[0]+x[1]*y[1])
def sigma(x): return (x[0]+x[1],-x[1])
def scale(x,k): return (x[0]*k,x[1]*k)
def summation(xs):
    z=Z
    for x in xs: z=add(z,x)
    return z
def mm(A,B):
    return [[summation(mul(A[i][k],B[k][j]) for k in range(len(B)))
             for j in range(len(B[0]))] for i in range(len(A))]
def identity(n): return [[O if i==j else Z for j in range(n)] for i in range(n)]
def negative(A): return [[neg(x) for x in row] for row in A]
def M(q,side):
    a,b,c,d=q
    if side=="L":
        return [[a,neg(b),neg(c),neg(d)],[b,a,neg(d),c],
                [c,d,a,neg(b)],[d,neg(c),b,a]]
    return [[a,neg(b),neg(c),neg(d)],[b,a,d,neg(c)],
            [c,neg(d),a,b],[d,c,neg(b),a]]
def power(A,n):
    V=identity(len(A))
    while n:
        if n&1: V=mm(V,A)
        A=mm(A,A);n//=2
    return V
def trace(A):return summation(A[i][i] for i in range(len(A)))
def characteristic(A):
    # Faddeev-LeVerrier, exact over Q(phi)
    n=len(A); B=identity(n); coeffs=[O]
    for k in range(1,n+1):
        B=mm(A,B)
        ck=neg(scale(trace(B),F(1,k)))
        coeffs.append(ck)
        B=[[add(B[i][j],ck if i==j else Z)
            for j in range(n)] for i in range(n)]
    return coeffs
def apply(A,v):
    return tuple(summation(mul(A[i][j],v[j]) for j in range(len(v)))
                 for i in range(len(A)))

pm=scale(sub(O,P),F(1,2))
g5=(neg(scale(P,F(1,2))),neg(H),pm,Z)
g6=(H,neg(scale(P,F(1,2))),Z,pm)
C=mm(M(g5,"L"),M(g6,"R"))
Cs=[[sigma(x) for x in row] for row in C]
T=mm(Cs,C)
assert power(C,15)==negative(identity(4))
assert power(Cs,15)==negative(identity(4))
assert power(C,30)==identity(4)==power(Cs,30)
assert T!=mm(C,Cs)
expected=[O,(F(3,4),F(0)),(F(1,2),F(0)),(F(3,4),F(0)),O]
assert characteristic(T)==expected
assert trace(T)==(F(-3,4),F(0))

# Original/shadow shared core: 8 signed axis units + 16 half-Hurwitz units.
K=[]
for j in range(4):
    for s in (-1,1):
        K.append(tuple((F(s if k==j else 0),F(0)) for k in range(4)))
for signs in product((-1,1),repeat=4):
    K.append(tuple((F(s,2),F(0)) for s in signs))
assert len(K)==24 and len(set(K))==24
safe=[q for q in K if apply(C,q)==apply(Cs,q)]
assert len(safe)==6
assert len(K)-len(safe)==18
for q in safe:
    assert add(q[0],q[1])==Z
    assert add(q[1],q[3])==Z
    assert sub(q[0],q[3])==Z
    assert apply(C,q) in K
# The six agreements form a complete right H6 coset, not an arbitrary sextet.
def qmul(u,v):
    a,b,c,d=u; e,f,g,h=v
    return (a*e-b*f-c*g-d*h,
            a*f+b*e+c*h-d*g,
            a*g-b*h+c*e+d*f,
            a*h+b*g-c*f+d*e)
h=(F(1,2),F(1,2),F(1,2),F(1,2))
unit=(F(1),F(0),F(0),F(0))
minus_j=(F(0),F(0),F(-1),F(0))
powers=[unit]
for k in range(1,7):
    powers.append(qmul(powers[-1],h))
assert powers[3]==tuple(-x for x in unit)
assert powers[6]==unit
assert len(set(powers[:6]))==6
h6_coset={qmul(minus_j,elem) for elem in powers[:6]}
assert h6_coset=={tuple(z[0] for z in q) for q in safe}

# All core vectors are fixed under sigma; typed V->W->V maps to C^2.
for q in K:
    odd=tuple(sigma(z) for z in apply(C,q))
    even=tuple(sigma(z) for z in apply(Cs,odd))
    assert even==apply(power(C,2),q)
assert apply(T,(O,Z,Z,Z))[0]==(F(-1,4),F(1,4))
print("PASS: each native clock has C^15=-I and C^30=I")
print("PASS: noncommuting ambient alternate T=sigma(C)C")
print("PASS: chi(T)=[1,3/4,1/2,3/4,1] and trace(T)=-3/4")
print("THEOREM: T infinite order (rational trace not an algebraic integer)")
print("PASS: typed original/shadow alternation yields two native ticks")
print("PASS: 24 shared vertices: six clock-rule agreements, eighteen splits")
print("PASS: six agreement nodes = (-j)<(1+i+j+k)/2>, an exact H6 coset")
print("SAFE CORE:",[tuple(v[0] for v in q) for q in safe])

# Four exact relative-transport classes, not simply a 6/18 split.
# qgmul is the native golden-pair quaternion product; qmul above handles
# rational core points and H6 subgroup/cosets only.
def qgmul(u,v):
    a,b,c,d=u; e,f,g,h=v
    return (sub(sub(sub(mul(a,e),mul(b,f)),mul(c,g)),mul(d,h)),
            sub(add(add(mul(a,f),mul(b,e)),mul(c,h)),mul(d,g)),
            add(sub(add(mul(a,g),mul(c,e)),mul(b,h)),mul(d,f)),
            add(sub(add(mul(a,h),mul(b,g)),mul(c,f)),mul(d,e)))
def qgconj(q): return (q[0],neg(q[1]),neg(q[2]),neg(q[3]))
def lift(q): return tuple((x,F(0)) for x in q)
def relative(q):return qgmul(apply(Cs,q),qgconj(apply(C,q)))
def qgscale(q,coeff):return tuple(scale(v,coeff) for v in q)
def dot(u,v):return qgmul(qgconj(u),v)[0]

subgroup=set(powers[:6])
representatives={
    "1":unit,
    "i":(F(0),F(1),F(0),F(0)),
    "j":(F(0),F(0),F(1),F(0)),
    "k":(F(0),F(0),F(0),F(1))}
cosets={name:{lift(qmul(r,g)) for g in subgroup}
        for name,r in representatives.items()}
assert len(set().union(*cosets.values()))==24
assert sum(len(v) for v in cosets.values())==24
transports={}
for name,coset in cosets.items():
    values={relative(q) for q in coset}
    assert len(values)==1, ("nonconstant relative transport",name)
    transports[name]=values.pop()
    for q in coset:
        assert apply(Cs,q)==qgmul(transports[name],apply(C,q))
assert transports["j"]==(O,Z,Z,Z)
assert len(set(transports.values()))==4
for name,r in transports.items():
    assert qgmul(r,qgconj(r))==(O,Z,Z,Z)
    if name!="j": assert r[0]==scale(O,F(-1,4))
for name,r in transports.items():
    for name2,r2 in transports.items():
        assert dot(r,r2)==(O if name==name2 else scale(O,F(-1,4)))
# The generator commutator explains the coset constancy:
# R(q) = sig(g5) q D q^-1 g5^-1, D=sig(g6) g6^-1.
D=qgmul(tuple(sigma(c) for c in g6),qgconj(g6))
hpair=lift(h)
assert qgmul(hpair,D)==qgmul(D,hpair)
for q in K:
    g5sig=tuple(sigma(z) for z in g5)
    assert relative(q)==qgmul(
        qgmul(qgmul(g5sig,q),D),qgmul(qgconj(q),qgconj(g5)))
# Four equally separated unit transport quaternions have one canonical
# fifth completion on the unit S^3, as a regular 4-simplex.
rs=list(transports.values())
fifth=tuple(neg(add(add(rs[0][i],rs[1][i]),
                    add(rs[2][i],rs[3][i]))) for i in range(4))
assert qgmul(fifth,qgconj(fifth))==(O,Z,Z,Z)
assert all(dot(fifth,r)==scale(O,F(-1,4)) for r in rs)
# Every nonidentity transport has infinite multiplicative order:
# complex trace 2 Re(r)=-1/2 is a rational non-algebraic-integer.
# This does not imply a finite native carrier has an infinite orbit.
print("PASS: original/shadow relative transports partition 24 into four exact H6 cosets")
print("PASS: each coset has one exact constant relative unit quaternion")
print("PASS: H6 commutes with D=sigma(g6)*conj(g6), explaining coset invariance")
print("PASS: four relative quaternions pairwise overlap -1/4")
print("PASS: unique fifth regular-4-simplex completion, native golden coefficients")
for name in ("1","i","j","k"):
    print("TRANSPORT",name,transports[name])
print("FIFTH COMPLETION",fifth)

# Dual-sided comparison: the right-acting relative quaternion produces a
# second H6 partition. Its 18 nontrivial states refine to 3x3 antipodal pairs.
h2=(F(1,2),F(-1,2),F(1,2),F(-1,2))
junit=(F(0),F(0),F(1),F(0))
assert qmul(qmul(junit,h), (F(0),F(0),F(-1),F(0)))==h2
powers2=[unit]
for k in range(1,6):powers2.append(qmul(powers2[-1],h2))
assert len(set(powers2))==6 and qmul(powers2[-1],h2)==unit
cosets2={name:{lift(qmul(g,r)) for g in powers2}
         for name,r in representatives.items()}
assert len(set().union(*cosets2.values()))==24
def relative_right(q):
    return qgmul(qgconj(apply(C,q)),apply(Cs,q))
right_transports={}
for name,coset in cosets2.items():
    values={relative_right(q) for q in coset}
    assert len(values)==1
    right_transports[name]=values.pop()
    for q in coset:
        assert apply(Cs,q)==qgmul(apply(C,q),right_transports[name])
assert right_transports["j"]==(O,Z,Z,Z)
assert len(set(right_transports.values()))==4
for name,r in right_transports.items():
    for name2,t in right_transports.items():
        assert dot(r,t)==(O if name==name2 else scale(O,F(-1,4)))
matrix=[]
for l_name,A in cosets.items():
    row=[]
    for r_name,B in cosets2.items():
        intersection=A & B
        row.append(len(intersection))
        if len(intersection)==2:
            x,y=tuple(intersection)
            assert x==tuple(neg(z) for z in y)
    matrix.append(row)
assert matrix==[[2,2,0,2],[2,2,0,2],[0,0,6,0],[2,2,0,2]]
print("PASS: right-acting relative transport also partitions core into four H6 cosets")
print("PASS: conjugate H6' = j H6 j^-1 generates the transverse left cosets")
print("PASS: nontrivial 18 points are nine intersections of two antipodal vertices")
print("INTERSECTION GRID (1,i,j,k rows/cols):",matrix)
