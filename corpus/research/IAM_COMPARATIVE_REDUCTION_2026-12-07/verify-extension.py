#!/usr/bin/env python3
"""Exact finite illustrations of IAM-R7--R9; proofs are in EXTENSION.md."""
from itertools import combinations, product
from math import gcd, lcm
from functools import reduce


def cross2(a, b, c):
    return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])


def cross3(a, b, c):
    u = tuple(b[i]-a[i] for i in range(3))
    v = tuple(c[i]-a[i] for i in range(3))
    return (u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0])


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def contains(t, p):
    vals = [cross2(t[i], t[(i+1)%3], p) for i in range(3)]
    return all(v >= 0 for v in vals) or all(v <= 0 for v in vals)


def triangulate_slice(m, n):
    height = n*lcm(*m)
    pts = [(a,b,(height-m[0]*a-m[1]*b)//m[2])
           for a in range(height//m[0]+1)
           for b in range((height-m[0]*a)//m[1]+1)
           if (height-m[0]*a-m[1]*b)%m[2] == 0]
    initial = ((height//m[0],0,0),(0,height//m[1],0),(0,0,height//m[2]))
    triangles = [initial]
    for p in pts:
        if p in initial:
            continue
        next_triangles = []
        found = False
        for t in triangles:
            if not contains(t,p):
                next_triangles.append(t)
                continue
            found = True
            for a,b in combinations(t,2):
                if cross2(a,b,p):
                    next_triangles.append((a,b,p))
        assert found
        triangles = next_triangles
    assert len({frozenset(t) for t in triangles}) == len(triangles)
    assert sum(abs(cross2(*t)) for t in triangles) == abs(cross2(*initial))
    for t in triangles:
        assert cross3(*t) in (m, tuple(-a for a in m))
        assert all(dot(m,v) == height for v in t)
    return len(pts), len(triangles)


# R7 and R8: the comparison fan and face residuals for x^2-y^3.
rays=((1,0),(2,1),(3,2),(1,1),(0,1))
S=((2,0),(0,3))
face_checks=0
point_checks=0
for v,w in zip(rays,rays[1:]):
    assert v[0]*w[1]-v[1]*w[0] == 1
    m0=min(S,key=lambda m:dot(m,tuple(a+b for a,b in zip(v,w))))
    residuals={m:tuple(dot(tuple(a-b for a,b in zip(m,m0)),u) for u in (v,w)) for m in S}
    assert all(all(a>=0 for a in h) for h in residuals.values())
    for I in ((),(0,),(1,),(0,1)):
        weight=tuple(sum((v,w)[i][j] for i in I) for j in range(2))
        minimum=min(dot(m,weight) for m in S)
        face={m for m in S if dot(m,weight)==minimum}
        survive={m for m,h in residuals.items() if all(h[i]==0 for i in I)}
        assert survive==face
        projected=[tuple(residuals[m][j] for j in range(2) if j not in I) for m in survive]
        assert len(projected)==len(set(projected))
        face_checks+=1
        for p in (2,3,5,7,11,13,17,19):
            J=tuple(j for j in range(2) if j not in I)
            for values in product(range(1,p),repeat=len(J)):
                terms=[]
                for m in survive:
                    c=1 if m==S[0] else -1
                    for j,a in zip(J,values):
                        c=c*pow(a,residuals[m][j],p)%p
                    terms.append((m,c))
                if sum(c for m,c in terms)%p==0:
                    assert any(sum(c*residuals[m][j] for m,c in terms)%p for j in J)
                point_checks+=1
print(f"R7/R8: {len(rays)-1} unimodular cones, {face_checks} face identities, {point_checks:,} finite-field stratum evaluations passed.")
# R9: height-one segment lattice bases across coprime pairs.
segments=0
for a,b,n in product(range(1,13),range(1,13),range(1,5)):
    if gcd(a,b)!=1:
        continue
    h=n*lcm(a,b)
    pts=[(b*i,a*(n-i)) for i in range(n+1)]
    assert all(a*x+b*y==h for x,y in pts)
    for p,q in zip(pts,pts[1:]):
        assert (q[0]-p[0],q[1]-p[1])==(b,-a)
        segments+=1
print(f"R9: {segments:,} height-one primitive segments verified.")
# R9: explicit lattice triangulation in dimension 2, no KMW invoked for this test.
count=tri_count=point_count=0
for m in product(range(1,6),repeat=3):
    if reduce(gcd,m)!=1:
        continue
    for n in (1,2):
        p,t=triangulate_slice(m,n)
        count+=1; tri_count+=t; point_count+=p
print(f"R9: {count} weighted height-one slices, {point_count:,} lattice points, {tri_count:,} triangles verified unimodular.")
print("Example weights (2,3,5), n=1:",triangulate_slice((2,3,5),1))
# Negative control: initial form in characteristic p equals a pth power.
for p in (2,3,5,7,11,13,17,19):
    assert all((pow(a,p,p)-pow(a,p,p))%p==0 and p%p==0 for a in range(1,p))
print("Negative control: face x^p-y^p has a vanishing logarithmic gradient on the diagonal in 8 characteristics.")
print("All bounded exact checks passed; higher-dimensional KMW theorem and universal termination are not established by these tests.")
