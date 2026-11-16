#!/usr/bin/env python3
"""Global 600-cell edge-link defect: five nonflat faces, reversible orientation.

This is a complete gauge-covariant quaternionic *connection* on the 720
undirected edges (1440 directed), not merely a single isolated loop.
It is a mathematical native extension over Q(phi), NOT a physical F11
source-response law or a promise of a 720-edge independent curvature field.
"""
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import importlib.util

spec=importlib.util.spec_from_file_location("clean600",Path(__file__).with_name("verify_foundation_clean.py"))
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
V=m.vertices()
N=120
assert len(V)==N
Z=(F(0),F(0));ONE=(F(1),F(0))
def za(a,b):return (a[0]+b[0],a[1]+b[1])
def zn(a):return (-a[0],-a[1])
def zs(a,b):return za(a,zn(b))
def zm(a,b):return (a[0]*b[0]+a[1]*b[1],
                      a[0]*b[1]+a[1]*b[0]+a[1]*b[1])
def qa(a,b):
    w,x,y,z=a;W,X,Y,T=b
    return (zs(zs(zs(zm(w,W),zm(x,X)),zm(y,Y)),zm(z,T)),
            za(za(zs(zm(w,X),zm(z,Y)),zm(x,W)),zm(y,T)),
            za(zs(za(zm(w,Y),zm(y,W)),zm(x,T)),zm(z,X)),
            za(zs(za(zm(w,T),zm(x,Y)),zm(y,X)),zm(z,W)))
def qc(q):return (q[0],zn(q[1]),zn(q[2]),zn(q[3]))
def norm(q):
    z=Z
    for x in q:z=za(z,zm(x,x))
    return z
QI=(Z,ONE,Z,Z)
I=(ONE,Z,Z,Z)
def toQ(q):return tuple((F(a,2),F(b,2)) for a,b in q)
QV=tuple(map(toQ,V))
assert all(norm(q)==ONE for q in QV)
ADJ=[{j for j,b in enumerate(V) if m.dot4(a,b)==(0,2)} for a in V]
EDGES=tuple((u,v) for u in range(120) for v in ADJ[u] if u<v)
assert len(EDGES)==720 and all(len(a)==12 for a in ADJ)
TRI=tuple((a,b,c) for a in range(120) for b in ADJ[a] if b>a for c in ADJ[a]&ADJ[b] if c>b)
assert len(TRI)==1200
TETRA=tuple((a,b,c,d) for a,b,c in TRI for d in ADJ[a]&ADJ[b]&ADJ[c] if d>c)
assert len(TETRA)==600, len(TETRA)
# Choose a genuine edge appearing in a tetrahedron with a strictly
# smaller BASE vertex, so omitting transport in Bianchi is detectable.
EDGE=next((u,v) for u,v in EDGES
          if u>0 and any(a<u and a in ADJ[u] and a in ADJ[v]
                         and bool(ADJ[a]&ADJ[u]&ADJ[v]) for a in range(u)))
assert sum(EDGE[0] in t and EDGE[1] in t for t in TRI)==5
def rotor(t):
    return (((1-t*t)/(1+t*t),F(0)),(2*t/(1+t*t),F(0)),Z,Z)
def base_edge(a,b):return qa(QV[b],qc(QV[a]))
def connection(a,b,R):
    """Only one undirected carrier edge is modified; reverse is its exact inverse."""
    u,v=EDGE
    if (a,b)==(u,v):return qa(R,base_edge(a,b))
    if (a,b)==(v,u):return qc(connection(u,v,R))
    return base_edge(a,b)
def holonomy(triangle,R):
    a,b,c=triangle
    # Walk a->b->c->a, newest edge acts on left.
    return qa(connection(c,a,R),qa(connection(b,c,R),connection(a,b,R)))
def audit():
    for t in (F(0),F(1,7),F(1,3),F(1,2)):
        R=rotor(t)
        assert norm(R)==ONE
        assert all(qa(connection(v,u,R),connection(u,v,R))==I for u,v in EDGES)
        support=[]
        for tri in TRI:
            H=holonomy(tri,R)
            assert norm(H)==ONE
            affected=EDGE[0] in tri and EDGE[1] in tri
            if affected:
                assert H[0]==R[0],(tri,H,R)
                if t:assert H!=I
                support.append(tri)
            else:assert H==I,(tri,H)
        assert len(support)==5
        if not t:assert all(holonomy(tri,R)==I for tri in TRI)
        # Nonabelian tetrahedron Bianchi identity, with all four face
        # holonomies compared at the SAME based vertex a:
        # H_adb H_acd H_abc = U_ba H_bcd U_ab.
        wrong_bianchi=0
        for a,b,c,d in TETRA:
            lhs=qa(qa(holonomy((a,d,b),R),holonomy((a,c,d),R)),
                   holonomy((a,b,c),R))
            rhs=qa(qa(connection(b,a,R),holonomy((b,c,d),R)),
                   connection(a,b,R))
            assert lhs==rhs,(a,b,c,d,t,lhs,rhs)
            if lhs!=holonomy((b,c,d),R):
                wrong_bianchi+=1
        if t:
            assert wrong_bianchi>0,"negative-control omission of path conjugation did not fail"


    print("PASS complete 720-edge reversible connection: one nontrivial edge creates exactly five nonflat triangular faces")
    print("PASS four source settings, 1200 faces each, exact loop norm and trace, no unintended curvature elsewhere")
    assert sum(EDGE[0] in tet and EDGE[1] in tet for tet in TETRA)==5
    print("PASS 600 tetrahedral 3-cells x four source settings: exact transported nonabelian Bianchi identity")
    print("PASS exactly five tetrahedral cells incident on the one source edge")
    print("PASS nonabelian Bianchi negative control: removing conjugating base path fails for nontrivial defect")

    R=rotor(F(1,3))
    # An arbitrary, nonconstant Q(phi) unit frame gauge at every vertex.
    frames=[QV[(i*37+11)%120] for i in range(120)]
    def transformed(a,b):
        return qa(qa(frames[b],connection(a,b,R)),qc(frames[a]))
    for a,b,c in TRI:
        H1=qa(transformed(c,a),qa(transformed(b,c),transformed(a,b)))
        H2=qa(qa(frames[a],holonomy((a,b,c),R)),qc(frames[a]))
        assert H1==H2 and H1[0]==H2[0]
    print("PASS 120 independent vertex-frame choices: gauge-conjugacy and scalar trace on all 1200 faces")
    assert R[0]==(F(4,5),F(0))
    # 4/5 is NOT one of the 2I scalar traces (0, +/-1/2, +/-phi/2,
    # +/-(phi-1)/2, +/-1), proving genuine extension beyond the discrete group.
    assert all(R[0]!=(F(a,2),F(b,2)) for a,b in (q[0] for q in V))
    print("PASS nonflat holonomy scalar 4/5 is absent from 2I: variable edge connection genuinely extends the carrier")
    print("PASS scope: support is five FACES surrounding the altered EDGE, not five independently fitted F11 edge curvatures")
    print("ALL GLOBAL VARIABLE LINK CONNECTION TESTS PASSED")

if __name__=="__main__":audit()
