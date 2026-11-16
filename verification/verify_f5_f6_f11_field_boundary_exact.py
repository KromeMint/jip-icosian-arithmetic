#!/usr/bin/env python3
"""Native F5/F6 -> F11 typed boundary, exact 600-cell finite verification.

Verifies 1200 triangles and 720 edge links. Separates proper flat
transport from forward-index products. Gives an explicit nonuniform
edge-entropy counterexample to treating constant F6 development as a
universal variable F11 curvature field.

No physical assumption that this source is the actual observed field.
"""
from collections import Counter
from fractions import Fraction
from pathlib import Path
import importlib.util

p=Path(__file__).with_name("verify_foundation_clean.py")
spec=importlib.util.spec_from_file_location("clean600",p)
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
V=m.vertices()
I=(m.E,m.Z,m.Z,m.Z)
def dot(a,b):return m.dot4(a,b)
def mul(a,b):return m.qmul(a,b)
def con(a):return m.conj(a)
def directed(u,v):return mul(v,con(u))
def prod(args):
    v=I
    for q in args:v=mul(v,q)
    return v
ADJ=[{j for j,b in enumerate(V) if dot(a,b)==(0,2)} for a in V]
assert len(V)==120 and all(len(a)==12 for a in ADJ)

def ordered_link(C):
    root=min(C)
    candidates=sorted(ADJ[root]&C)
    assert len(candidates)==2
    ring=[root,candidates[0]]
    while len(ring)<len(C):
        cand=(ADJ[ring[-1]]&C)-{ring[-2]}
        assert len(cand)==1
        ring.append(next(iter(cand)))
    assert ring[0] in ADJ[ring[-1]]
    assert set(ring)==C
    return ring

def audit():
    triangle_count=0
    proper_triangle=Counter();forward_triangle=Counter()
    # Each undirected triangular face counted exactly once a<b<c.
    for a in range(120):
        for b in sorted(v for v in ADJ[a] if v>a):
            for c in sorted(v for v in ADJ[a]&ADJ[b] if v>b):
                seats=[V[a],V[b],V[c]]
                q=[directed(seats[i],seats[(i+1)%3]) for i in range(3)]
                # Proper transport acts in chronological order: q2 q1 q0.
                proper=mul(mul(q[2],q[1]),q[0])
                # Index-written product q0 q1 q2 is the *different* F6 object.
                forward=prod(q)
                assert proper==I
                assert forward[0]==(0,1),("triangle scalar",forward[0])
                proper_triangle[proper[0]]+=1
                forward_triangle[forward[0]]+=1
                triangle_count+=1
    assert triangle_count==1200,triangle_count
    print("PASS F5 all 1200 triangles: proper transport exactly I")
    print("PASS F6 all 1200 triangles: index development Re=phi/2")

    link_count=0
    proper_links=Counter();forward_links=Counter()
    for a in range(120):
        for b in sorted(v for v in ADJ[a] if v>a):
            C=ADJ[a]&ADJ[b]
            assert len(C)==5
            ring=ordered_link(C)
            seats=[V[x] for x in ring]
            q=[directed(seats[i],seats[(i+1)%5]) for i in range(5)]
            proper=prod(reversed(q));forward=prod(q)
            assert proper==I
            assert forward[0]==(-1,0),("edge link scalar",a,b,forward[0])
            proper_links[proper[0]]+=1
            forward_links[forward[0]]+=1
            link_count+=1
    assert link_count==720,link_count
    print("PASS F5 all 720 pentagonal links: proper transport exactly I")
    print("PASS F6 all 720 pentagonal links: forward index Re=-1/2")
    # 1200 triangular 4D spinor Re(phi/2) gives canonical SO3
    # 72 degrees; 720 pentagonal Re(-1/2) gives 120 degrees.
    print("PASS F6 every edge-link SO(3) development has constant angle 2pi/3")
    # If curv_e is IDENTIFIED solely with this constant link development,
    # curv_e-Lambda=0 for all edges.
    # For nonzero G_nat, F11 then requires ALL rho_hat_e=0.
    # The source does not define a separate variable curvature field map.
    # Exhibit per-edge distributions on 120 carrier addresses:
    # first edge has delta distribution => KL(delta || Haar)=log(120);
    # other 719 edges equal Haar => KL(Haar || Haar)=0.
    # We keep exact rational coefficients of ln120.
    KL_MULTIPLIER=[1]+[0]*719
    avg=Fraction(sum(KL_MULTIPLIER),720)
    rho=[Fraction(k)-avg for k in KL_MULTIPLIER]
    assert rho[0]==Fraction(719,720)
    assert all(x==Fraction(-1,720) for x in rho[1:])
    assert sum(rho)==0
    assert any(rho)
    # F11 constant curv_e=Lambda for every edge can match only zero rho.
    # G_nat=2phi^2*pi^2/9 is nonzero, so cannot make RHS vanish.
    impossible=[idx for idx,r in enumerate(rho) if r!=0]
    assert len(impossible)==720
    print("PASS F11 negative control: nonuniform centered edge KL state is nonzero on all 720 edges")
    print("PASS F11 typing: constant F6 edge-link angle + nonzero G_nat cannot equal G_nat*rho_hat at every edge")
    print("NOTE: conditional contradiction only IF curv_e is defined as uniform F6 development")
    print("NOTE: a separate dynamic curv_e definition/edge-source response law may resolve this; NOT supplied here")
    print("ALL FINITE F5/F6 AND CONDITIONAL F11 BOUNDARY GATES PASSED")

if __name__=="__main__":audit()
