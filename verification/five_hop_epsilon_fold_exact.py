#!/usr/bin/env python3
"""Independent stdlib verification of the 600-cell five-hop/epsilon research note.
Geometric checks use double precision; combinatorial integers are counted exactly.
The closed-form angular identity is proved symbolically in the corresponding note.
"""
from itertools import permutations, product
from collections import deque
from math import sqrt, acos, asin, pi, cos, sin

PHI = (1 + sqrt(5)) / 2
TOL = 1e-9

def even_perm(p):
    return sum(p[i] > p[j] for i in range(4) for j in range(i+1,4)) % 2 == 0

def vertices():
    out = []
    for i in range(4):
        for s in [-1,1]:
            x=[0.]*4; x[i]=float(s); out.append(tuple(x))
    out += [tuple(s/2 for s in signs) for signs in product((-1,1),repeat=4)]
    vals=(0., .5, PHI/2, 1/(2*PHI))
    for p in permutations(range(4)):
        if not even_perm(p):
            continue
        base=[vals[i] for i in p]
        inds=[i for i,x in enumerate(base) if x]
        for signs in product((-1,1),repeat=3):
            x=base.copy()
            for i,s in zip(inds,signs):
                x[i]*=s
            out.append(tuple(x))
    assert len(out)==120
    assert len(set(out))==120
    assert all(abs(dot(q,q)-1)<TOL for q in out)
    return out

def dot(a,b): return sum(x*y for x,y in zip(a,b))
def add(a,b): return tuple(x+y for x,y in zip(a,b))
def scale(c,a): return tuple(c*x for x in a)
def nearest(x,V):
    d=[sum((a-b)**2 for a,b in zip(x,v)) for v in V]
    i=min(range(len(d)),key=d.__getitem__)
    assert d[i]<TOL, (d[i],x)
    return i

V=vertices()
N=len(V)
adj=[[j for j in range(N) if i!=j and abs(dot(V[i],V[j])-PHI/2)<TOL] for i in range(N)]
assert all(len(ns)==12 for ns in adj)
assert sum(map(len,adj))//2==720
root=nearest((1.,0.,0.,0.),V)
anti=nearest((-1.,0.,0.,0.),V)
dist=[-1]*N; dist[root]=0
queue=deque([root])
while queue:
    i=queue.popleft()
    for j in adj[i]:
        if dist[j]<0:
            dist[j]=dist[i]+1;queue.append(j)
assert [dist.count(k) for k in range(6)]==[1,12,32,42,32,1]
assert dist[anti]==5

# All shortest routes, beginning at identity.
paths=[]
def visit(path):
    i=path[-1]
    if i==anti:
        paths.append(path);return
    for j in adj[i]:
        if dist[j]==dist[i]+1:
            visit(path+[j])
visit([root])
assert len(paths)==12
assert len(set(p[1] for p in paths))==12
assert all(len(p)==6 for p in paths)

# Every shortest path follows a single great semicircle.
q=V[root]
tangents=[]
for path in paths:
    first=V[path[1]]
    u=scale(1/sin(pi/5),add(first,scale(-cos(pi/5),q)))
    assert abs(dot(u,q))<TOL and abs(dot(u,u)-1)<TOL
    tangents.append(u)
    for k,i in enumerate(path):
        predicted=add(scale(cos(k*pi/5),q),scale(sin(k*pi/5),u))
        assert sum((x-y)**2 for x,y in zip(predicted,V[i]))<TOL
assert all(sum(1 for v in tangents if abs(dot(u,v)+1)<TOL)==1 for u in tangents)

# Axis -> two poles and two pentagonal rings.
axis=tangents[0]
projections=[dot(axis,u) for u in tangents]
counts={
 '+pole':sum(abs(x-1)<TOL for x in projections),
 '-pole':sum(abs(x+1)<TOL for x in projections),
 '+ring':sum(abs(x-1/sqrt(5))<TOL for x in projections),
 '-ring':sum(abs(x+1/sqrt(5))<TOL for x in projections),
}
assert counts=={'+pole':1,'-pole':1,'+ring':5,'-ring':5},counts

# Ten-step arithmetic identity; no assertion of a physical transport connection.
alpha=acos(PHI/2)
beta=asin(1/sqrt(3))
epsilon=2*pi-5*acos(1/3)
assert abs(alpha-pi/5)<TOL
assert abs(2*beta-acos(1/3))<TOL
assert abs(10*(alpha-beta)-epsilon)<TOL

print('PASS: 120 vertices, 720 edges, degree 12')
print('PASS: shell census [1,12,32,42,32,1], antipodal distance 5')
print('PASS: 12 shortest antipodal geodesics = 6 inverse tangent pairs')
print('PASS: link poles and rings 1+5+5+1')
print('PASS: epsilon = 10*(pi/5 - asin(1/sqrt(3)))')
print('epsilon degrees:',epsilon*180/pi)
print('epsilon/10 degrees:',epsilon*18/pi)
print('CAVEAT: no transport holonomy or physical frustration flow proved.')
