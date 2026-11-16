#!/usr/bin/env python3
"""Exact 24-cell-to-600-cell bus witness (Python standard library only).
Native golden coordinate pairs denote doubled quaternion components.
The route is a proposed permutation, NOT the existing RTL clock.
"""
from itertools import permutations,product
from collections import Counter
Z=(0,0)
def add(a,b):return a[0]+b[0],a[1]+b[1]
def mul(a,b):return a[0]*b[0]+a[1]*b[1],a[0]*b[1]+a[1]*b[0]+a[1]*b[1]
def dot(u,v):
 o=Z
 for a,b in zip(u,v):o=add(o,mul(a,b))
 return o
def neg(v):return -v[0],-v[1]
def parity(p):return sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))%2
V=[]
for j in range(4):
 for sign in (-1,1):
  q=[Z]*4;q[j]=(2*sign,0);V.append(tuple(q))
for sg in product((-1,1),repeat=4):
 V.append(tuple((x,0) for x in sg))
base=[Z,(1,0),(0,1),(-1,1)]
for p in permutations(range(4)):
 if parity(p):continue
 for sg in product((-1,1),repeat=3):
  k=0;q=[]
  for t in p:
   v=base[t]
   if v==Z:q.append(Z)
   else:
    q.append(v if sg[k]>0 else neg(v));k+=1
  V.append(tuple(q))
assert len(V)==120 and len(set(V))==120
G=[set() for _ in V]
for a in range(120):
 for b in range(a+1,120):
  if dot(V[a],V[b])==(0,2):
   G[a].add(b);G[b].add(a)
assert Counter(map(len,G))=={12:120}
H=[i for i,v in enumerate(V) if all(z[1]==0 for z in v)]
assert len(H)==24
E={(a,b) for a in H for b in H if a<b and dot(V[a],V[b])==(2,0)}
assert len(E)==96
assert Counter(a for a,b in E)+Counter(b for a,b in E)==Counter({v:8 for v in H})
assert all(b not in G[a] and len(G[a]&G[b])==3 for a,b in E)
# These IDs are defined by the independently reconstructed canonical V list above.
core=[0,8,9,2,11,10,5,14,12,3,13,21,1,17,16,4,20,22,6,18,19,7,23,15]
mid=[72,64,33,35,65,26,30,58,36,37,29,86,77,68,24,28,62,46,42,69,43,47,31,75]
assert set(core)==set(H)
assert len(set(mid))==24 and not set(mid)&set(H)
for n in range(24):
 a,b=core[n],core[(n+1)%24];m=mid[n]
 assert (min(a,b),max(a,b)) in E
 assert m in G[a]&G[b]
# Each pair of core/mid coordinates is a native one-hop link in both directions.
route=[n for pair in zip(core,mid) for n in pair]
assert len(set(route))==48
assert all(route[(i+1)%48] in G[v] for i,v in enumerate(route))
dest=list(range(120))
for i,v in enumerate(route):dest[v]=route[(i+1)%48]
assert len(set(dest))==120 and all(dest[v]==v for v in range(120) if v not in route)
assert all(dest[dest[v]]==core[(i+1)%24] for i,v in enumerate(core))
# Arbitrary unique 120-register payloads, preserving values exactly.
payload=list(range(120));orig=payload[:]
for n in range(1,49):
 nxt=[None]*120
 for src,dst in enumerate(dest):nxt[dst]=payload[src]
 payload=nxt
 assert sorted(payload)==orig
 if n==2:assert all(payload[core[(i+1)%24]]==orig[v] for i,v in enumerate(core))
 if n<48:assert payload!=orig
assert payload==orig
# Negative control: duplicate a destination; a purported lossless routing fails.
bad=dest[:];bad[route[1]]=dest[route[0]]
assert len(set(bad))<120
print("PASS: 120-node parent graph; 24-core has 96 edges, each 2 parent hops / 3 routes")
print("PASS: explicit 24-core Hamiltonian route and 24 distinct parent intermediates")
print("PASS: exact 48-cycle + 72 fixed nodes, using only parent-neighbor edges")
print("PASS: arbitrary registered payload preserved; full period 48, core step 2")
print("PASS: duplicate-destination negative control detected")
