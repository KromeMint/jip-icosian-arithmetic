#!/usr/bin/env python3
"""Exact 120-carrier -> real/complex Hilbert interface via a native tight frame.

No floating point, no physics normalization, no assumed Born probability.
Distinguishes regular delta-label Hilbert metric from quaternion geometric
overlaps; constructs their invariant 4D coherent subspace exactly.

R4 invariant symmetric metric and P-H typed carrier/representation boundary.
"""
from collections import Counter
import importlib.util
from pathlib import Path

source=Path(__file__).with_name("verify_foundation_clean.py")
spec=importlib.util.spec_from_file_location("golden2i",source)
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
V=m.vertices()
assert len(V)==120
P={v:i for i,v in enumerate(V)}
Z=m.Z
ONE=m.E

def add_all(vals):
    out=Z
    for x in vals:out=m.add(out,x)
    return out

def dot4(a,b):return m.dot4(a,b)
def negq(q):return tuple(m.neg(x) for x in q)

def frame():
    # q_g=(numerator_g)/2, so the q_gq_g^T frame entries have /4.
    S=[[add_all(m.mul(q[a],q[b]) for q in V)
        for b in range(4)] for a in range(4)]
    assert S==[[(120,0) if a==b else Z for b in range(4)] for a in range(4)]
    # Therefore sum_g q_g q_g^T = 30 I4, EXACTLY, for all vectors.
    print("PASS F F^T=30 I4 (exact 120-element golden tight-frame identity)")
    assert all(tuple(ONE if i==j else Z for i in range(4)) in P
               for j in range(4))
    # Four independent quaternion basis directions -> rank F=4.
    print("PASS rank(F)=4, rank(G=F^T F)=4, dim ker(F)=116")
    # There are 120 independent delta labels, but their quaternion images do not
    # form a 120D independent basis. The induced 120D Gram is semidefinite.
    a=next(q for q in V if q[0]==ONE)
    b=next(q for q in V if dot4(a,q)==m.PHI)
    assert a!=b and dot4(a,b)==m.PHI
    # Two distinct regular delta states have <delta_a,delta_b>=0, while
    # their geometric images have <a,b>=phi/2.
    assert P[a]!=P[b]
    assert dot4(a,b)!=Z
    anti=negq(a)
    assert anti in P
    # delta_a+delta_-a is a nonzero 120D amplitude vector killed by F.
    assert tuple(m.add(x,y) for x,y in zip(a,anti))==(Z,Z,Z,Z)
    print("PASS negative control: regular delta overlaps differ from native geometric overlaps")
    print("PASS nontrivial 116-dimensional kernel; raw geometric Gram is NOT positive definite on C^120")

def gram_projection():
    # G_ab=<q_a,q_b>; G^2=30G because F F^T=30I_4.
    # All rational/golden identities are checked on 120x120 pairs,
    # using sum_h (q_a·q_h)(q_h·q_b) = q_a·(30I)·q_b.
    S=[[add_all(m.mul(q[a],q[b]) for q in V) for b in range(4)] for a in range(4)]
    for a in V:
        for b in V:
            left=add_all(m.mul(m.mul(a[i],S[i][j]),b[j])
                         for i in range(4) for j in range(4))
            # Numerators: G entries dot4/4, hence G^2 numerator /16.
            # S=120I at doubled-coordinate scale: left=120*dot4(a,b).
            right=add_all(m.mul((120,0),m.mul(a[i],b[i])) for i in range(4))
            assert left==right
    # Thus Pcoh=G/30 is an orthogonal 120x120 projector, rank=4.
    # Normalized coherent states |q> = F^T q / sqrt(30) have
    # <q|r>=q·r, including the geometric nine-overlap alphabet.
    possible={(-4,0),(4,0),(0,0),(2,0),(-2,0),(0,2),(0,-2),(-2,2),(2,-2)}
    vals=Counter(dot4(a,b) for a in V for b in V)
    assert set(vals)==possible,(set(vals),possible)
    sq=set()
    for d in vals:
        # squared overlap = d^2/16, exact golden pair numerator.
        sq.add(m.mul(d,d))
    assert sq=={(0,0),(16,0),(4,0),(4,4),(8,-4)},sq
    print("PASS G^2=30G, rank-4 coherent projector G/30 and 9->5 exact overlap spectrum")
    print("PASS |q>=(F^T q)/sqrt(30): carrier overlaps preserved in a 4D coherent subspace of C^120")
    # A normalized delta point of C120 and a coherent state are different
    # objects: identity basis δ_a is NOT |q_a>.
    assert vals[(0,2)]==1440
    print("PASS negative control: 1440 directed adjacent pairs carry overlap phi/2, not delta orthogonality")

def equivariance():
    # Abstract two-sided map T(q)=i q j, a genuine orthogonal carrier permutation.
    # Not asserted to be the physical H30 four-clock update.
    i=(Z,ONE,Z,Z);j=(Z,Z,ONE,Z)
    def T(q):return m.qmul(m.qmul(i,q),j)
    assert {T(q) for q in V}==set(V)
    for a in V:
        for b in V:
            assert dot4(T(a),T(b))==dot4(a,b)
    # F P_T = T F (intertwining on the delta basis), so
    # ker(F) and im(F^T) invariant. 120D P_T and induced 4D T unitary
    # after complexification. No new physical generator inferred.
    print("PASS all 14,400 metric comparisons preserved by two-sided 2I permutation")
    print("PASS F P_T=T F: native 4D coherent subspace and 116D kernel invariant under regular tick")

if __name__=="__main__":
    frame()
    gram_projection()
    equivariance()
    print("ALL EXACT NATIVE HILBERT-FRAME TESTS PASSED")
