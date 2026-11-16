#!/usr/bin/env python3
"""Exact 600-cell ray-context Born interface: 75 tetrads and positive non-Born control.

No floating point. Distinguish native squared orthogonal-projection overlap
from *uniqueness* among all frame functions on 60 antipodal rays.
"""
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
import importlib.util

src=Path(__file__).with_name("verify_foundation_clean.py")
spec=importlib.util.spec_from_file_location("golden2i",src)
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
V=m.vertices();S=set(V);Z=m.Z
def negq(q):return tuple(m.neg(x) for x in q)
def dot4(a,b):return m.dot4(a,b)
def squash(d):return m.mul(d,d)

RAYS=[];seen=set()
for v in V:
    if v in seen:continue
    assert negq(v) in S and v!=negq(v)
    RAYS.append(v);seen.add(v);seen.add(negq(v))
assert len(RAYS)==60 and len(seen)==120
N=[{j for j in range(60) if j!=i and dot4(u,RAYS[j])==Z} for i,u in enumerate(RAYS)]
TETRADS=[]
for a in range(60):
    for b in sorted(x for x in N[a] if x>a):
        for c in sorted(x for x in N[a]&N[b] if x>b):
            for d in sorted(x for x in N[a]&N[b]&N[c] if x>c):
                TETRADS.append((a,b,c,d))
assert len(TETRADS)==75,(len(TETRADS),TETRADS[:8])
assert len(set(TETRADS))==75
print("PASS exactly 60 antipodal rays and 75 independent orthonormal tetrad contexts")

# Exact Parseval / quadratic Born-overlap spectrum for every carrier state,
# every original context, no numerical tolerance and no imported probability.
for v in V:
    assert squash(dot4(v,v))==(16,0)
    for context in TETRADS:
        num=Z
        for i in context:num=m.add(num,squash(dot4(v,RAYS[i])))
        assert num==(16,0),(v,context,num)
print("PASS 120 x 75 complete tetrad Parseval tests: squared native overlaps sum to 1")

# Rational row reduction with nullspace basis, for A f=1 on tetrads.
def rref_integer(mat):
    A=[[F(x) for x in row] for row in mat]
    height=len(A);width=len(A[0]);row=0;pivots=[]
    for col in range(width):
        p=next((i for i in range(row,height) if A[i][col]),None)
        if p is None:continue
        A[p],A[row]=A[row],A[p]
        t=A[row][col];A[row]=[x/t for x in A[row]]
        for i in range(height):
            if i!=row and A[i][col]:
                t=A[i][col]
                A[i]=[x-t*y for x,y in zip(A[i],A[row])]
        pivots.append(col);row+=1
        if row==height:break
    return A,pivots
A=[[int(i in t) for i in range(60)] for t in TETRADS]
RED,PIVOTS=rref_integer(A)
assert len(PIVOTS)==42,(len(PIVOTS),PIVOTS)
free=sorted(set(range(60))-set(PIVOTS))
NULL=[]
for f in free:
    v=[F(0)]*60;v[f]=F(1)
    for r,c in enumerate(PIVOTS):v[c]=-RED[r][f]
    assert all(sum(v[i] for i in t)==0 for t in TETRADS)
    NULL.append(v)
assert len(NULL)==18
print("PASS tetrad incidence rank 42, affine frame-function dimension 18")

# Exact Q(phi)-linear algebra to distinguish the 10-dimensional real
# symmetric quadratic-form family from the larger frame-function space.
ZP=(F(0),F(0));OP=(F(1),F(0))
def add(a,b):return (a[0]+b[0],a[1]+b[1])
def neg(a):return (-a[0],-a[1])
def sub(a,b):return add(a,neg(b))
def mul(a,b):return (a[0]*b[0]+a[1]*b[1],
                     a[0]*b[1]+a[1]*b[0]+a[1]*b[1])
def inv(a):
    n=a[0]*a[0]+a[0]*a[1]-a[1]*a[1]
    assert n
    return ((a[0]+a[1])/n,-a[1]/n)
def is_zero(a):return a==ZP
def rank_phi(mat):
    M=[[tuple(map(F,x)) for x in row] for row in mat]
    h=len(M);w=len(M[0]);r=0
    for col in range(w):
        p=next((i for i in range(r,h) if not is_zero(M[i][col])),None)
        if p is None:continue
        M[p],M[r]=M[r],M[p]
        factor=inv(M[r][col]);M[r]=[mul(factor,x) for x in M[r]]
        for i in range(h):
            if i!=r and not is_zero(M[i][col]):
                t=M[i][col]
                M[i]=[sub(x,mul(t,y)) for x,y in zip(M[i],M[r])]
        r+=1
        if r==h:break
    return r
QUAD=[]
for q in RAYS:
    x=[tuple(map(F,c)) for c in q] # coordinates have common /2 factor; harmless
    fields=[]
    for i in range(4):
        for j in range(i,4):
            value=mul(x[i],x[j])
            if i!=j:value=add(value,value)
            fields.append(value)
    QUAD.append(fields)
rankQ=rank_phi(QUAD)
assert rankQ==10,rankQ
# Each orthonormal context sees tr(M); quadratic signed variations with
# zero tetrad sum therefore form a 9-dimensional trace-zero family.
exotic=None
for w in NULL:
    augmented=[quad+[(w[i],F(0))] for i,quad in enumerate(QUAD)]
    if rank_phi(augmented)==11:
        exotic=w;break
assert exotic is not None
# A strictly positive exact-rational normalized NON-quadratic frame function.
maxabs=max(abs(v) for v in exotic)
eps=F(1,8)*(F(1)/(1+maxabs))
positive=[F(1,4)+eps*v for v in exotic]
assert all(F(0)<v<F(1) for v in positive)
assert all(sum(positive[i] for i in t)==1 for t in TETRADS)
assert rank_phi([quad+[(positive[i],F(0))] for i,quad in enumerate(QUAD)])==11
digest=sha256("|".join(str(v) for v in positive).encode()).hexdigest()
print("PASS full quadratic space rank 10; normalized quadratic subfamily dimension 9")
print("PASS strictly positive rational non-quadratic frame function on ALL 75 contexts")
print("WITNESS nonBornPositive.sha256="+digest)
print("WITNESS epsilon="+str(eps)+" min="+str(min(positive))+" max="+str(max(positive)))
print("WITNESS entries60="+",".join(str(v) for v in positive))
print("ALL NATIVE TETRAD/BORN-CORRESPONDENCE AUDITS PASSED")
