#!/usr/bin/env python3
"""Independent K5 incidence/string witness; standard library, integer-exact."""
from itertools import combinations, permutations
from collections import Counter

verts=tuple(range(5))
edges=tuple(combinations(verts,2))
B=[[int(v in e) for e in edges] for v in verts]
M=[[sum(B[v][i]*B[v][j] for v in verts) for j in range(10)] for i in range(10)]
P=[[int(i!=j and set(edges[i]).isdisjoint(edges[j])) for j in range(10)] for i in range(10)]

def mv(A,v):
    return tuple(sum(a*b for a,b in zip(row,v)) for row in A)

def finite_cycle_counts(A):
    adj=[tuple(j for j,v in enumerate(row) if v) for row in A]
    counts=Counter()
    cycles={}
    for root in range(len(A)):
        def walk(path):
            for nxt in adj[path[-1]]:
                if nxt==root and len(path)>=3:
                    if path[1]<path[-1]:
                        counts[len(path)]+=1
                        cycles.setdefault(len(path),[]).append(tuple(path))
                elif nxt>root and nxt not in path:
                    walk(path+[nxt])
        walk([root])
    return dict(sorted(counts.items())),cycles

# Independent direct counting, without the quaternion group implementation.
assert all(sum(row)==3 for row in P)
M2=[[sum(M[i][k]*M[k][j] for k in range(10))
     for j in range(10)] for i in range(10)]
for i in range(10):
    for j in range(10):
        assert M2[i][j]==3*M[i][j]+4
        assert M2[i][j]-7*M[i][j]+4*(i==j)==4*P[i][j]

# Complementary exact string lineage and a required noncommuting-action null control.
P2=[[sum(P[i][k]*P[k][j] for k in range(10)) for j in range(10)] for i in range(10)]
P3=[[sum(P2[i][k]*P[k][j] for k in range(10)) for j in range(10)] for i in range(10)]
MP=[[sum(M[i][k]*P[k][j] for k in range(10)) for j in range(10)] for i in range(10)]
PM=[[sum(P[i][k]*M[k][j] for k in range(10)) for j in range(10)] for i in range(10)]
assert MP==PM
for i in range(10):
    for j in range(10):
        assert P2[i][j]==2*(i==j)-P[i][j]+1
        assert P3[i][j]==2*P2[i][j]+5*P[i][j]-6*(i==j)
for i in range(10):
    p0=tuple(int(j==i) for j in range(10))
    p1=mv(P,p0);p2=mv(P,p1);p3=mv(P,p2)
    assert tuple(p3[j]-2*p2[j]-5*p1[j]+6*p0[j] for j in range(10))==(0,)*10

# All ten one-hot strings: exact 2nd-order P response, 3rd-order root.
for i in range(10):
    x=tuple(int(j==i) for j in range(10))
    x1=mv(M,x)
    x2=mv(M,x1)
    x3=mv(M,x2)
    assert tuple(x2[j]-7*x1[j]+4*x[j] for j in range(10))==tuple(4*t for t in mv(P,x))
    assert tuple(x3[j]-11*x2[j]+24*x1[j] for j in range(10))==(0,)*10

# Identical result over both lanes of a native Z[phi] string.
x=tuple((j*j-j-5,2*j-3) for j in range(10))
for lane in (0,1):
    state=tuple(a[lane] for a in x)
    first=mv(M,state)
    second=mv(M,first)
    assert tuple(second[j]-7*first[j]+4*state[j] for j in range(10))==tuple(4*t for t in mv(P,state))

# Quadrilateral relations are exactly erased by B and M, retained by P.
for a,b,c,d in combinations(range(5),4):
    x=[0]*10
    for e,sign in [((a,b),1),((c,d),1),((a,c),-1),((b,d),-1)]:
        x[edges.index(e)]+=sign
    assert mv(B,x)==(0,)*5
    assert mv(M,x)==(0,)*10
    assert mv(P,x)==tuple(x)

counts,cycles=finite_cycle_counts(P)
assert counts=={5:12,6:10,8:15,9:20}
print("P-incidence simple cycles:",counts)

def even(perm):
    return sum(perm[i]>perm[j] for i in range(5) for j in range(i+1,5))%2==0

def canon(c):
    c=tuple(c)
    options=[]
    for a in (c,tuple(reversed(c))):
        options.extend(a[i:]+a[:i] for i in range(len(a)))
    return min(options)

perms=[p for p in permutations(range(5)) if even(p)]
assert len(perms)==60
for k,C in sorted(cycles.items()):
    remaining=set(C)
    orbits=[]
    while remaining:
        seed=next(iter(remaining))
        orbit=set()
        for p in perms:
            mapped=[edges.index(tuple(sorted((p[i],p[j])))) for i,j in [edges[u] for u in seed]]
            orbit.add(canon(mapped))
        assert orbit<=set(C)
        remaining-=orbit
        orbits.append(orbit)
    sizes=sorted(map(len,orbits))
    assert sizes=={5:[6,6],6:[10],8:[15],9:[10,10]}[k]
    if len(orbits)==2:
        swap=(1,0,2,3,4)
        transformed={
            canon([edges.index(tuple(sorted((swap[i],swap[j])))) for i,j in [edges[u] for u in seq]])
            for seq in orbits[0]
        }
        assert transformed==orbits[1]
    print("Native even-permutation orbit sizes",k,":",sizes)
print("ALL K5 NATIVE STRING CHECKS PASSED")
