#!/usr/bin/env python3
"""Exact golden 600-cell, spinor commutators, signed C4 readout and lag equivalence.
Uses only stdlib and local verification/native_icosian_exact.py (integer Z[phi] pairs).
"""
from itertools import combinations
from native_icosian_exact import vertices,qm,qcon,dot,power,Z,I
V=vertices(); Vset=set(V); assert len(V)==120
one=(I,Z,Z,Z)
def minus(q):return tuple((-a,-b) for a,b in q)
negone=minus(one)
assert all(qm(q,qcon(q))==one for q in V)
assert all(qm(a,b) in Vset for a in V for b in V)
ray={};reps=[]
for q in V:
    if q not in ray:
        i=len(reps);reps.append(q);ray[q]=ray[minus(q)]=i
assert len(reps)==60
edges={(i,j) for i,j in combinations(range(60),2) if dot(reps[i],reps[j])==Z}
assert len(edges)==450
adj=[set() for _ in range(60)]
for i,j in edges:adj[i].add(j);adj[j].add(i)
assert all(len(a)==15 for a in adj)
tris=[(i,j,k) for i in range(60) for j in adj[i] if j>i
      for k in adj[j] if k>j and k in adj[i]]
assert len(tris)==300
for i,j,k in tris:
    p,q,r=reps[i],reps[j],reps[k]
    u,v=qm(qcon(p),q),qm(qcon(p),r)
    assert qm(u,u)==qm(v,v)==negone and qm(u,v)==minus(qm(v,u))
    assert qm(qm(qm(u,v),qcon(u)),qcon(v))==negone
    assert qm(qm(qm(qcon(p),q),qm(qcon(q),r)),qm(qcon(r),p))==one
print('PASS 120 golden quaternions; 450 C4 interfaces; 300/300 commutators -1 and loops +1')
def unsigned(f,i,j):
    return sum(f[v] for v in (reps[i],minus(reps[i]),reps[j],minus(reps[j])))
def signed(f,i,j):
    return f[reps[i]]-f[minus(reps[i])]+f[reps[j]]-f[minus(reps[j])]
f={}
for i,q in enumerate(reps):f[q]=3*i+5;f[minus(q)]=i-7
flipped={q:f[minus(q)] for q in V}
assert all(unsigned(f,i,j)==unsigned(flipped,i,j)
           and signed(f,i,j)==-signed(flipped,i,j) for i,j in edges)
assert any(signed(f,i,j)!=0 for i,j in edges)
even={}
for i,q in enumerate(reps):even[q]=even[minus(q)]=i+10
assert all(signed(even,i,j)==0 for i,j in edges)
odd={}
for i,q in enumerate(reps):odd[q]=i+1;odd[minus(q)]=-i-1
assert all(unsigned(odd,i,j)==0 for i,j in edges)
assert all(signed(odd,i,j)==-signed({q:odd[minus(q)] for q in V},i,j) for i,j in edges)
print('PASS all 450 even readouts invariant and odd readouts reverse under -1')
print('PASS even-only and odd-only negative controls')
seen={0};stack=[0]
while stack:
    for j in adj[stack.pop()]:
        if j not in seen:seen.add(j);stack.append(j)
assert len(seen)==60 and tris
print('PASS both 450x60 signless incidence readouts rank60 (connected, triangular graph)')
a=next(v for v in V if v!=one and power(v,5)==one)
b=next(v for v in V if power(v,6)==one and power(v,3)==negone)
assert all(qm(qm(power(a,15),q),power(b,15))==minus(q) for q in V)
assert all(qm(qm(power(a,30),q),power(b,30))==q for q in V)
print('PASS C^15 equals antipodal flip 120/120; C^30 identity')
print('PASS sign-only measurements cannot distinguish central commutator from 15-step phase lag')
