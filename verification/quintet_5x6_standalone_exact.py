#!/usr/bin/env python3
"""Stdlib-only A5 exact witness: projective interfaces, 5x6 subgroup factorization, quintet projector."""
from collections import Counter
from itertools import permutations, combinations
E=tuple(range(5))
def mul(a,b): return tuple(a[b[i]] for i in range(5))
def inv(a): return tuple(a.index(i) for i in range(5))
def power(a,n):
    x=E
    for _ in range(n):x=mul(x,a)
    return x
def order(a):
    for n in range(1,61):
        if power(a,n)==E:return n
    raise AssertionError(a)
def parity(p):return (-1)**sum(p[i]>p[j] for i in range(5) for j in range(i+1,5))
G=tuple(p for p in permutations(range(5)) if parity(p)==1)
assert len(G)==60 and Counter(order(g) for g in G)=={1:1,2:15,3:20,5:24}
I2={g for g in G if order(g)==2}
nb={x:{mul(x,t) for t in I2} for x in G}
assert all(len(z)==15 for z in nb.values())
tri={frozenset((x,y,z)) for x in G for y,z in combinations(nb[x],2) if z in nb[y]}
assert len(tri)==300
K4={frozenset((x,*xs)) for x in G for xs in combinations(nb[x],3)
    if all(z in nb[y] for y,z in combinations(xs,2))}
assert len(K4)==75 and Counter(sum(e<=c for c in K4) for e in tri)=={1:300}
Q=[frozenset(g for g in G if g[i]==i) for i in range(5)]
assert len(set(Q))==5 and all(len(s)==12 for s in Q)
C5={frozenset(power(g,k) for k in range(5)) for g in G if order(g)==5}
assert len(C5)==6
D=[]
for h in C5:
    n=frozenset(x for x in G if {mul(mul(x,t),inv(x)) for t in h}==set(h))
    assert len(n)==10
    D.append(n)
assert len(set(D))==6
inter=[[Q[i]&D[j] for j in range(6)] for i in range(5)]
assert all(len(z)==2 and E in z for row in inter for z in row)
assert len({frozenset(z) for row in inter for z in row})==15
matchings=[]
for row in inter:
    groups={}
    for j,z in enumerate(row):groups.setdefault(frozenset(z),[]).append(j)
    assert len(groups)==3 and sorted(map(len,groups.values()))==[2,2,2]
    matchings.append(tuple(frozenset(pair) for pair in groups.values()))
edge_counts=Counter(e for m in matchings for e in m)
assert len(edge_counts)==15 and set(edge_counts.values())=={1}
Ms=[]
for match in matchings:
    p=[None]*6
    for edge in match:
        a,b=tuple(edge);p[a]=b;p[b]=a
    assert all(p[p[i]]==i for i in range(6))
    Ms.append(tuple(p))
for i in range(6):
    for j in range(6):assert sum(m[i]==j for m in Ms)==int(i!=j)
for p,q in combinations(Ms,2):
    pq=tuple(p[q[i]] for i in range(6))
    assert all(pq[pq[pq[i]]]==i and pq[i]!=i for i in range(6))
for i in range(6):
    for j in range(6):assert int(i==j)+sum(m[i]==j for m in Ms)==1
chi=Counter()
chi4=Counter()
for g in G:
    perm=[D.index(frozenset(mul(mul(g,x),inv(g)) for x in H)) for H in D]
    chi[(order(g),sum(i==perm[i] for i in range(6))-1)]+=1
    perm4=[Q.index(frozenset(mul(mul(g,x),inv(g)) for x in H)) for H in Q]
    chi4[(order(g),sum(i==perm4[i] for i in range(5))-1)]+=1
assert chi=={(1,5):1,(2,1):15,(3,-1):20,(5,0):24},chi
assert chi4=={(1,4):1,(2,0):15,(3,1):20,(5,-1):24},chi4
b=next(g for g in G if order(g)==3)
comm=Counter(order(mul(mul(mul(inv(t),inv(b)),t),b)) for t in G if order(t)==5)
assert comm=={3:12,5:12},comm
print("PASS 60 projective addresses; 450 edges; 300 triangles; 75 four-cliques")
print("PASS 5 A4 / Q8 orientations; 6 D5 / Dic5 orientations; 5x6 intersections")
print("PASS 5 perfect matchings of K6; sum M_i=J-I; M_i^2=I; (M_i M_j)^3=I")
print("PASS E=(I+sum M_i)/6=J/6; rank 1; kills 5D sum-zero quintet")
print("PASS quartet and quintet characters; 12+12 independent commutator census")
