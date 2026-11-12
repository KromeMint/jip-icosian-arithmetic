#!/usr/bin/env python3
"""Native exact golden Z[phi] clock/commutator two-arm history audit; no physical F3 assumption."""
from itertools import combinations
from native_icosian_exact import vertices,qm,qcon,dot,power,order,Z,I
V=vertices(); W=set(V); one=(I,Z,Z,Z)
def neg(q):return tuple((-a,-b) for a,b in q)
z=neg(one)
assert len(V)==120 and all(qm(q,r) in W for q in V for r in V)
assert all(qm(q,qcon(q))==one for q in V)
reps=[];seen=set()
for q in V:
    if q not in seen:reps.append(q);seen.add(q);seen.add(neg(q))
assert len(reps)==60
edges=[(i,j) for i,j in combinations(range(60),2) if dot(reps[i],reps[j])==Z]
assert len(edges)==450
adj=[set() for _ in reps]
for i,j in edges:adj[i].add(j);adj[j].add(i)
assert all(len(x)==15 for x in adj)
tris=[(i,j,k) for i,j,k in combinations(range(60),3)
      if j in adj[i] and k in adj[i] and k in adj[j]]
assert len(tris)==300
for i,j,k in tris:
    p,q,r=reps[i],reps[j],reps[k]
    u,v=qm(qcon(p),q),qm(qcon(p),r)
    assert qm(u,u)==qm(v,v)==z and qm(u,v)==neg(qm(v,u))
    assert qm(qm(qm(u,v),qcon(u)),qcon(v))==z
    assert qm(qm(qm(qcon(p),q),qm(qcon(q),r)),qm(qcon(r),p))==one
print("PASS 300/300 Q8 commutators -1; geometric edge loops +1")
a=next(q for q in V if order(q)==5)
b=next(q for q in V if order(q)==6)
def C(q):return qm(qm(a,q),b)
def D(q):return qm(qm(qcon(a),q),qcon(b))
def advance(T,q,n):
    for _ in range(n):q=T(q)
    return q
assert all(D(C(q))==q for q in V)
assert all(advance(C,q,15)==neg(q) and advance(C,q,30)==q for q in V)
for t in range(31):
    for q in V:
        assert advance(C,neg(q),t)==advance(C,q,t+15)
        assert advance(D,neg(q),t)==advance(D,q,t+15)
print("PASS both forward and inverse 120-node histories: completed -1 equals 15-clock phase offset through 31 phases")
def move(f,T):return {T(q):x for q,x in f.items()}
f={q:i+10 for i,q in enumerate(V)}
def report(f):
    E=[f[q]+f[neg(q)] for q in reps]
    O=[f[q]-f[neg(q)] for q in reps]
    return tuple(E[i]+E[j] for i,j in edges),tuple(O[i]+O[j] for i,j in edges)
flipped=move(f,neg)
assert report(flipped)[0]==report(f)[0]
assert report(flipped)[1]==tuple(-x for x in report(f)[1])
assert any(x for x in report(f)[1])
p,q,r=(reps[i] for i in tris[0])
u,v=qm(qcon(p),q),qm(qcon(p),r)
prefix=[one]
for t in (u,v,qcon(u),qcon(v)):prefix.append(qm(prefix[-1],t))
assert prefix[-1]==z
assert all(h!=z for h in prefix[1:4])
for h in prefix[1:4]:
    assert report(move(f,lambda q:qm(q,h)))!=report(flipped)
assert dot(one,u)==dot(one,v)==Z # NOT nearest-neighbor phi/2 links!
print("PASS 450 unsigned + 450 signed C4 observations: staged events differ at stages 1,2,3")
print("PASS Q8 step factors orthogonal/order4, not physical nearest-neighbor edge hops")
print("BOUNDARY physical F3 causal lag and actual arbitration not established")
