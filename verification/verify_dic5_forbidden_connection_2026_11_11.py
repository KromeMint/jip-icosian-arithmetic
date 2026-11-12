#!/usr/bin/env python3
"""Exact standard-library A5 flat forbidden-coset connection and Q8/V4 matching witness."""
from itertools import permutations, combinations
from collections import Counter
P=[p for p in permutations(range(5)) if sum(p[i]>p[j] for i in range(5) for j in range(i+1,5))%2==0]
assert len(P)==60
ix={p:i for i,p in enumerate(P)}; identity=ix[tuple(range(5))]
def mul(a,b): return ix[tuple(P[a][P[b][k]] for k in range(5))]
inv=[next(j for j in range(60) if mul(i,j)==identity) for i in range(60)]
def power(a,n):
    z=identity
    for _ in range(n): z=mul(z,a)
    return z
order=[next(n for n in (1,2,3,5) if power(a,n)==identity) for a in range(60)]
assert Counter(order)=={1:1,2:15,3:20,5:24}
C5={frozenset(power(a,n) for n in range(5)) for a in range(60) if order[a]==5}
assert len(C5)==6
def conj(g,H):return frozenset(mul(mul(g,h),inv[g]) for h in H)
D=sorted({frozenset(g for g in range(60) if conj(g,H)==H) for H in C5},key=lambda H:tuple(sorted(H)))
assert len(D)==6 and all(len(h)==10 for h in D)
assert all(len(D[i]&D[j])==2 for i,j in combinations(range(6),2))
A4=[frozenset(i for i,p in enumerate(P) if p[k]==k) for k in range(5)]
assert all(len(h)==12 for h in A4)
def cos(H):return sorted({frozenset(mul(g,h) for h in H) for g in range(60)},key=lambda H:tuple(sorted(H)))
DC=[cos(H) for H in D]
labels=[]
for i in range(6):
    names=[]
    for c in DC[i]:
        marks={D.index(conj(g,D[i])) for g in c}
        assert len(marks)==1
        names.append(next(iter(marks)))
    assert sorted(names)==list(range(6))
    labels.append(tuple(names))
F={}
for i,j in combinations(range(6),2):
    X=[[len(DC[i][a]&DC[j][b]) for b in range(6)] for a in range(6)]
    assert all(sorted(row)==[0,2,2,2,2,2] for row in X)
    assert all(sorted([X[a][b] for a in range(6)])==[0,2,2,2,2,2] for b in range(6))
    f=tuple(next(b for b in range(6) if X[a][b]==0) for a in range(6))
    assert all(labels[i][a]==labels[j][f[a]] for a in range(6))
    F[i,j]=f; F[j,i]=tuple(f.index(b) for b in range(6))
for i,j,k in permutations(range(6),3):
    assert all(F[j,k][F[i,j][a]]==F[i,k][a] for a in range(6))
    assert all(F[k,i][F[j,k][F[i,j][a]]]==a for a in range(6))
for i,j,k,l in permutations(range(6),4):
    assert all(F[l,i][F[k,l][F[j,k][F[i,j][a]]]]==a for a in range(6))
match=[]
for H in A4:
    pairs=tuple(sorted((i,j) for i,j in combinations(range(6),2) if len(H&D[i]&D[j])==2))
    assert len(pairs)==3 and len({v for pair in pairs for v in pair})==6
    match.append(pairs)
assert len(set(pair for fam in match for pair in fam))==15
colors={edge:k for k,fam in enumerate(match) for edge in fam}
assert all(len({colors[(i,j)],colors[(j,k)],colors[(i,k)]})==3 for i,j,k in combinations(range(6),3))
swaps=[]
for fam in match:
    a=list(range(6))
    for i,j in fam:a[i]=j;a[j]=i
    swaps.append(tuple(a))
def compose(a,b):return tuple(a[b[i]] for i in range(6))
for i,j in combinations(range(5),2):
    z=compose(swaps[i],swaps[j])
    assert compose(compose(z,z),z)==tuple(range(6))
seen={tuple(range(6))};q=list(seen)
while q:
    v=q.pop()
    for s in swaps:
        w=compose(v,s)
        if w not in seen:seen.add(w);q.append(w)
assert len(seen)==720
print("PASS 15/15 forbidden permutations and canonical six-point coset labeling")
print("PASS 20/20 unoriented K6 triangles, all 120 oriented triangle returns")
print("PASS all oriented K6 four-step loop returns: pure-gauge/flat")
print("PASS five Q8/V4 matchings partition K6 edges; each K6 triangle three colors")
print("PASS Q8 swaps generate S6 (720 coordinate permutations), not 2I")
print("NOTE distinct from 300 orthogonality-graph triangles with spinor commutator -1")
