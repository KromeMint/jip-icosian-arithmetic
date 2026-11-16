#!/usr/bin/env python3
"""Exact 2I/2T 25-cell double-coset grid and shadow 49-cell check.

No floating point. Every quaternion coefficient is represented as (a+b*phi)/2,
with integer a,b and phi^2=phi+1. Self-contained standard-library witness.
"""
from itertools import combinations, permutations, product
from collections import Counter
from hashlib import sha256

ZERO=(0,0); ONE=(1,0); PHI=(0,1); INVPHI=(-1,1)
def add(a,b):return (a[0]+b[0],a[1]+b[1])
def neg(a):return (-a[0],-a[1])
def sub(a,b):return add(a,neg(b))
def mul(a,b):return (a[0]*b[0]+a[1]*b[1],a[0]*b[1]+a[1]*b[0]+a[1]*b[1])
def half(a):
    assert not (a[0]%2 or a[1]%2)
    return (a[0]//2,a[1]//2)
def sigma(a):return (a[0]+a[1],-a[1])
def dot(q,r):
    v=ZERO
    for a,b in zip(q,r): v=add(v,mul(a,b))
    return v

def qmul(q,r):
    a,b,c,d=q;e,f,g,h=r
    out=(sub(sub(sub(mul(a,e),mul(b,f)),mul(c,g)),mul(d,h)),
         add(sub(add(mul(a,f),mul(b,e)),mul(d,g)),mul(c,h)),
         add(add(sub(mul(a,g),mul(b,h)),mul(c,e)),mul(d,f)),
         add(sub(add(mul(a,h),mul(b,g)),mul(c,f)),mul(d,e)))
    return tuple(half(v) for v in out)
def conjugate(q):return (q[0],neg(q[1]),neg(q[2]),neg(q[3]))
def parity(p):return sum(p[i]>p[j] for i in range(len(p)) for j in range(i+1,len(p)))%2

def vertices():
    V=set()
    for axis in range(4):
        for sg in (-1,1):
            q=[ZERO]*4;q[axis]=(2*sg,0);V.add(tuple(q))
    for signs in product((-1,1),repeat=4):V.add(tuple((sg,0) for sg in signs))
    base=(ZERO,ONE,PHI,INVPHI)
    for perm in permutations(range(4)):
        if parity(perm):continue
        for signs in product((-1,1),repeat=3):
            si=0;q=[]
            for idx in perm:
                if idx==0:q.append(ZERO)
                else:
                    x=base[idx];q.append(x if signs[si]==1 else neg(x));si+=1
            V.add(tuple(q))
    assert len(V)==120
    return sorted(V)

V=vertices();pos={q:i for i,q in enumerate(V)}
assert len(pos)==120
E=pos[((2,0),ZERO,ZERO,ZERO)]
minus=pos[((-2,0),ZERO,ZERO,ZERO)]
prodtab=[]
for q in V:
    row=[]
    for r in V:
        out=qmul(q,r)
        assert out in pos
        row.append(pos[out])
    prodtab.append(row)
assert all(prodtab[E][x]==x and prodtab[x][E]==x for x in range(120))
inv=[pos[conjugate(q)] for q in V]
assert all(prodtab[x][inv[x]]==E for x in range(120))

K=frozenset(i for i,q in enumerate(V) if all(c[1]==0 for c in q))
assert len(K)==24
assert all(prodtab[a][b] in K for a in K for b in K)
assert E in K and minus in K
T=sorted({frozenset(prodtab[prodtab[g][h]][inv[g]] for h in K)
          for g in range(120)},key=lambda H:tuple(sorted(H)))
assert len(T)==5
assert K in T
assert all(len(H)==24 and K!=H for H in T if H!=K)
assert all(len(x&y)==6 for x,y in combinations(T,2))

L=[frozenset(frozenset(prodtab[g][h] for h in H) for g in range(120)) for H in T]
R=[frozenset(frozenset(prodtab[h][g] for h in H) for g in range(120)) for H in T]
assert all(len(x)==5 for x in L+R)
cells=set().union(*L)
assert cells==set().union(*R) and len(cells)==25
assert all(len(l&r)==1 for l in L for r in R)
cell={(i,j):next(iter(L[i]&R[j])) for i in range(5) for j in range(5)}
assert len(set(cell.values()))==25
assert len({i for i in range(5) for j in range(5) if cell[(i,j)]==K})==1
pairs=Counter()
for (i,j),(k,l) in combinations(cell,2):
    size=len(cell[(i,j)]&cell[(k,l)])
    assert size==(0 if i==k or j==l else 6)
    pairs[size]+=1
assert pairs==Counter({0:100,6:200})

# 600-cell address via five coset memberships in the 5x5 grid.
def address(g):
    return tuple(next(j for j in range(5) if g in cell[(i,j)]) for i in range(5))
words=[address(g) for g in range(120)]
wcount=Counter(words)
assert len(wcount)==60 and set(wcount.values())=={2}
assert all(sorted(w)==list(range(5)) and parity(w)==0 for w in wcount)
assert all(words[g]==words[prodtab[minus][g]] for g in range(120))
assert set(wcount)=={p for p in permutations(range(5)) if parity(p)==0}
assert all(sum(g in c for c in cells)==5 for g in range(120))

# Disjointness forms the 5x5 rook graph (25,8,3,2).
disjoint={p:{q for q in cell if q!=p and not(cell[p]&cell[q])} for p in cell}
assert set(map(len,disjoint.values()))=={8}
common=Counter((bool(b in disjoint[a]),len(disjoint[a]&disjoint[b])) for a,b in combinations(cell,2))
assert common==Counter({(True,3):100,(False,2):200})
# Count all 10 unique five-24-cell tilings, one per row/column.
all_tilings=[frozenset(x) for x in combinations(cells,5) if len(set().union(*x))==120]
assert len(all_tilings)==10
assert set(all_tilings)==set(L+R)

# Each 24-cell has eight internal nearest neighbors per vertex, 96 edges.
# Those are NOT 600-cell nearest-neighbor edges: doubled-coordinate dot=2,
# whereas a 600-cell nearest-neighbor doubled-coordinate dot=2*phi.
cell_edges=Counter()
for c in cells:
    degree=Counter();edge_count=0
    for a,b in combinations(sorted(c),2):
        dp=dot(V[a],V[b])
        assert dp!=(0,2)
        if dp==(2,0):
            degree[a]+=1;degree[b]+=1
            cell_edges[(a,b)]+=1
            edge_count+=1
    assert edge_count==96 and len(degree)==24 and set(degree.values())=={8}
assert len(cell_edges)==1200 and set(cell_edges.values())=={2}
adj=[{j for j in range(120) if j!=i and dot(V[i],V[j])==(0,2)} for i in range(120)]
assert set(map(len,adj))=={12}
assert all(len(adj[i]&adj[j])==3 for i,j in cell_edges)

# Golden conjugation gives a second 600-cell meeting the first exactly at K.
W={tuple(sigma(a) for a in q) for q in V}
assert len(W)==120
common_vertices=set(V)&W
assert len(common_vertices)==24
assert {V[i] for i in K}==common_vertices
shadowcells={frozenset(tuple(sigma(a) for a in V[g]) for g in c) for c in cells}
origcells={frozenset(V[g] for g in c) for c in cells}
assert len(shadowcells)==25 and len(origcells|shadowcells)==49
assert origcells&shadowcells=={frozenset(common_vertices)}
all_supports=origcells|shadowcells
counts=Counter(sum(v in c for c in all_supports) for v in set(V)|W)
assert counts==Counter({5:192,9:24})

# Each six-vertex intersection is a regular hexagon in its 24-cell metric.
for c,d in combinations(cells,2):
    shared=c&d
    if len(shared)==6:
        assert all(sum(dot(V[u],V[v])==(2,0) for v in shared if u!=v)==2 for u in shared)

# Canonical 25-by-120 incidence top and its exact three-stage String root.
ordered_cells=[cell[(i,j)] for i in range(5) for j in range(5)]
B=[[int(g in c) for g in range(120)] for c in ordered_cells]
H=[[sum(B[i][g]*B[j][g] for g in range(120)) for j in range(25)] for i in range(25)]
for i in range(25):
    for j in range(25):
        xi,xj=divmod(i,5);yi,yj=divmod(j,5)
        assert H[i][j]==(24 if i==j else 0 if xi==yi or xj==yj else 6)
def matmul(A,B):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)] for row in A]
H2=matmul(H,H);H3=matmul(H2,H)
assert all(H3[i][j]-150*H2[i][j]+3600*H[i][j]==0 for i in range(25) for j in range(25))
for i in range(5):
    assert sum(B[i*5+j][g] for j in range(5) for g in range(120))==120
for g in range(120):
    for i in range(5): assert sum(B[5*i+j][g] for j in range(5))==1
    for j in range(5): assert sum(B[5*i+j][g] for i in range(5))==1
# The 120-by-120 Gram counts depend only on the exact doubled-dot class.
expected={(4,0):5,(-4,0):5,(2,0):2,(-2,0):2,(0,0):1}
for a in range(120):
    for b in range(120):
        count=sum(int(a in c and b in c) for c in ordered_cells)
        assert count==expected.get(dot(V[a],V[b]),0)
print('PASS 120 exact unit icosians and rational 2T subgroup')
print('PASS 5 conjugate H24 subgroups; all intersections are order 6')
print('PASS 25 distinct inscribed 24-cells and 10 five-cell partitions (5 left, 5 right)')
print('PASS all 25 left-right grid intersections unique; 0/6 overlap rule',dict(pairs))
print('PASS 60 even permutation addresses, each with two antipodal quaternions')
print('PASS (25,8,3,2) disjointness graph, rook grid')
print('PASS 25*96=2400 incidences over 1200 two-hop edges with 3 shortest paths each')
print('PASS original and Galois-shadow 600-cells: 216 vertices, 49 distinct 24-cells')
print('PASS all 200 six-vertex intersections form 24-cell hexagons')
print('PASS 25×120 incidence String top, H(H−30I)(H−120I)=0')
print('PASS complete 120×120 common-cell nine-class gram counts')
print('PASS outer vertices have 5 cells, shared-core vertices have 9 cells')
print('ALL EXACT 24-CELL DOUBLE-COSET AND SHADOW TESTS PASSED')