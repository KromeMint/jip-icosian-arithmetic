#!/usr/bin/env python3
"""Independent exact A5 subgroup/quintet witness. Stdlib + SymPy, no floats."""
from itertools import permutations
from collections import Counter
from sympy import Matrix, eye, ones, zeros, Rational

P = [p for p in permutations(range(5)) if sum(p[i]>p[j] for i in range(5) for j in range(i+1,5))%2==0]
assert len(P)==60
idx = {p:i for i,p in enumerate(P)}
identity = idx[tuple(range(5))]
def prod(a,b): return idx[tuple(P[a][P[b][k]] for k in range(5))]
M = [[prod(a,b) for b in range(60)] for a in range(60)]
inv = [next(b for b in range(60) if M[a][b]==identity and M[b][a]==identity) for a in range(60)]
def power(a,n):
    x=identity
    for _ in range(n): x=M[x][a]
    return x
order = [next(n for n in range(1,61) if power(a,n)==identity) for a in range(60)]
assert Counter(order)=={1:1,2:15,3:20,5:24}
C5 = {frozenset(power(a,n) for n in range(5)) for a in range(60) if order[a]==5}
assert len(C5)==6
D5=[]
for H in sorted(C5,key=lambda h:tuple(sorted(h))):
    N=frozenset(g for g in range(60) if {M[M[g][h]][inv[g]] for h in H}==H)
    assert len(N)==10
    D5.append(N)
assert len(set(D5))==6
A4=[frozenset(i for i,p in enumerate(P) if p[k]==k) for k in range(5)]
assert all(len(h)==12 for h in A4)
def cosets(H): return sorted({frozenset(M[g][h] for h in H) for g in range(60)},key=lambda s:tuple(sorted(s)))
DC=[cosets(h) for h in D5]
TC=[cosets(h) for h in A4]
assert all(len(c)==6 for c in DC) and all(len(c)==5 for c in TC)
assert len({s for c in DC for s in c})==36
assert len({s for c in TC for s in c})==25
assert all(len(x&y)==2 for d in DC for x in d for t in TC for y in t)
A=Matrix(60,60,lambda i,j:int(order[M[inv[i]][j]]==2))
assert all(sum(A.row(i))==15 for i in range(60))
assert A*(A+5*eye(60))*(A-3*eye(60))*(A-15*eye(60))==zeros(60)
Pi=A*(A+5*eye(60))*(15*eye(60)-A)/288
assert Pi*Pi==Pi and Pi.trace()==25
local=[]
for c in DC:
    B=Matrix(60,6,lambda i,j:int(i in c[j]))
    assert B.T*B==10*eye(6)
    Q=eye(6)-ones(6,6)/6
    p=B*Q*B.T/10
    assert p*p==p and p.trace()==5 and Pi*p==p
    local.append(p)
assert sum(local,zeros(60))==Rational(6,5)*Pi
for i in range(6):
    for j in range(i+1,6):
        assert local[i]*local[j]*local[i]==local[i]/25
for omit in range(6):
    Y=sum((local[i] for i in range(6) if i!=omit),zeros(60))
    assert Rational(5,6)*(eye(60)+5*local[omit])*Y==Pi
matchings=[]
for h in A4:
    pairs=tuple(sorted((i,j) for i in range(6) for j in range(i+1,6)
        if len(h&D5[i]&D5[j])==2))
    assert len(pairs)==3 and len({i for pair in pairs for i in pair})==6
    matchings.append(pairs)
assert len(set(pair for fam in matchings for pair in fam))==15
swaps=[]
for pairs in matchings:
    perm=list(range(6))
    for a,b in pairs: perm[a]=b;perm[b]=a
    assert all(perm[perm[i]]==i for i in range(6))
    swaps.append(tuple(perm))
def compose(a,b): return tuple(a[b[i]] for i in range(6))
for i in range(5):
    for j in range(i+1,5):
        p=compose(swaps[i],swaps[j])
        assert compose(compose(p,p),p)==tuple(range(6))
seen={tuple(range(6))}; front=[tuple(range(6))]
while front:
    p=front.pop()
    for m in swaps:
        q=compose(p,m)
        if q not in seen: seen.add(q);front.append(q)
assert len(seen)==720
P0=(A-15*eye(60))*(A-3*eye(60))*(A+5*eye(60))/225
assert P0.trace()==16 and P0*P0==P0 and P0*Pi==zeros(60)
Tc=[]
for fam in TC:
    for c in fam:
        v=Matrix(60,1,lambda i,j:int(i in c)-Rational(1,5))
        assert A*v==zeros(60,1) and Pi*v==zeros(60,1)
        Tc.append(v)
assert Matrix.hstack(*Tc).rank()==16
for g in range(60):
    for side in (0,1):
        dest=[M[g][i] if side==0 else M[i][g] for i in range(60)]
        assert all(Pi[dest[i],dest[j]]==Pi[i,j] for i in range(60) for j in range(60))
print("PASS: 60 A5 rays, six D5, five A4; 36 ten-ray, 25 twelve-ray supports")
print("PASS: 900 intersections each two rays (four signed vertices)")
print("PASS: orthogonality spectrum and Pi5 rank25; 24-cell sector rank16")
print("PASS: six rank-five local operators sum to 6/5 Pi5")
print("PASS: 15 pairwise isoclinic checks and six five-of-six recoveries")
print("PASS: five Q8 matchings partition K6 and generate S6 combinatorially")
print("PASS: left/right group actions preserve Pi5")
