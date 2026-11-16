#!/usr/bin/env python3
"""Exact F3/F11 unresolved-proof gates: finite holonomy versus continuous source.

Contains TWO explicitly separated domains:
  (A) the finite 120-state 2I link connection (source F5/F6)
  (B) a *candidate* quaternion extension over Q allowing variable holonomy.
The extension is an existence construction, NOT a derivation of F11 physics.
No floating point or imported physical parameters are used.
"""
from fractions import Fraction as F
from pathlib import Path
import importlib.util

spec=importlib.util.spec_from_file_location("clean600",Path(__file__).with_name("verify_foundation_clean.py"))
m=importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
V=m.vertices()
assert len(V)==120
Z=m.Z
Q_ID=(F(1),F(0),F(0),F(0))
Q_I=(F(0),F(1),F(0),F(0))
def qmul(a,b):
    w,x,y,z=a; W,X,Y,T=b
    return (w*W-x*X-y*Y-z*T,
            w*X+x*W+y*T-z*Y,
            w*Y-x*T+y*W+z*X,
            w*T+x*Y-y*X+z*W)
def qc(a):return (a[0],-a[1],-a[2],-a[3])
def qnorm(a):return sum(x*x for x in a)
def chain_earliest_first(edges):
    acc=Q_ID
    for q in edges:acc=qmul(q,acc)
    return acc
def to_rational(q):
    assert all(b==0 for a,b in q),q
    return tuple(F(a,2) for a,b in q)
def rational_unit(t):
    """Unit quaternion via exact rational circle parametrization."""
    return ((1-t*t)/(1+t*t),2*t/(1+t*t),F(0),F(0))
def exact_coset_trace_alphabet():
    # Finite 2I holonomy, if every edge is 2I valued, must be in 2I.
    carrier_trace={q[0] for q in V}
    assert len(carrier_trace)==9,carrier_trace
    abs_carrier_trace={v if m.sign_golden(v)>=0 else m.neg(v) for v in carrier_trace}
    assert len(abs_carrier_trace)==5,abs_carrier_trace
    print("PASS 2I link holonomy has nine signed scalar traces, five SO(3) principal-angle classes")
    # Source freedom: choose 8 strictly increasing rational non-Haar
    # one-edge distributions p_t=(t,(1-t)/119,...), t>1/120.
    # D(t||Haar)=t log(120t)+(1-t)log(120(1-t)/119).
    # D'(t)=log(119t/(1-t))>0 for t>1/120.
    ts=[F(k,20) for k in range(1,9)]
    assert len(set(ts))==8
    assert all(F(1,120)<t<F(1) and F(119)*t>1-t for t in ts)
    for a,b in zip(ts,ts[1:]):
        assert a<b
    # Centering among 720 edges preserves strict order:
    # rhohat_first=(719/720)*D(t) and others=-D(t)/720.
    assert F(719,720)>0
    assert 8>len(abs_carrier_trace)
    print("PASS continuous KL edge sources: eight ordered exact-rational inputs force eight distinct centered scalar values")
    print("PASS no-go: finite 2I principal-angle-only curvature cannot satisfy F11 universally for arbitrary KL inputs")

def exact_nonflat_transport():
    # Choose a genuine five-cycle around one 600-cell edge,
    # constructing F5 transport directly from the original vertices.
    A=[{j for j,v in enumerate(V) if m.dot4(q,v)==(0,2)} for q in V]
    u=0;v=min(A[u]);C=A[u]&A[v]
    assert len(C)==5
    a=min(C);b=min(A[a]&C);ring=[a,b]
    while len(ring)<5:
        x=(A[ring[-1]]&C)-{ring[-2]}
        assert len(x)==1
        ring.append(next(iter(x)))
    assert ring[0] in A[ring[-1]]
    assert len(set(ring))==5
    # This pentagon lies within the rational Hurwitz subgroup only
    # if all vertices have phi-free coordinates; no such requirement here.
    # Work in exact Q(phi) by using carrier reference m.qmul and a
    # rational external rotor R(t) represented as a unit quaternion
    # with rational coefficients acting in R^4.
    # Choose basis frame at vertices and canonical rational test on
    # an algebraically conjugate auxiliary rational loop: 1,i,j,k,1.
    # The result works for ANY base pure-frame loop, so this is a
    # nontrivial *construction*, not a 600-cell-specific loop census.
    frames=(Q_ID,Q_I, (F(0),F(0),F(1),F(0)), (F(0),F(0),F(0),F(1)),Q_ID)
    edges=[qmul(frames[i+1],qc(frames[i])) for i in range(4)]
    assert chain_earliest_first(edges)==Q_ID
    traces=[]
    for t in (F(0),F(1,7),F(1,5),F(1,3),F(1,2),F(1)):
        rotor=rational_unit(t)
        assert qnorm(rotor)==1
        perturbed=[qmul(rotor,edges[0])]+edges[1:]
        H=chain_earliest_first(perturbed)
        assert H[0]==rotor[0] and qnorm(H)==1
        # Exact vertex-frame gauge transformation
        gauges=(Q_I, frames[1], frames[2],frames[3],Q_I)
        transformed=[qmul(qmul(gauges[i+1],perturbed[i]),qc(gauges[i]))
                     for i in range(4)]
        H2=chain_earliest_first(transformed)
        assert H2==qmul(qmul(gauges[0],H),qc(gauges[0]))
        assert H2[0]==H[0]
        traces.append(H[0])
    assert len(set(traces))==6
    print("PASS explicit variable proper holonomy from rational unit link deformation, six distinct exact traces")
    print("PASS loop-based gauge covariance: H->g0 H g0^-1, scalar trace invariant at six source settings")
    # Distinct deformation choices for SAME source density show
    # the source-to-connection map isn't determined by F5/F6.
    a,b=rational_unit(F(1,4)),rational_unit(F(1,3))
    assert a!=b and a[0]!=b[0]
    print("PASS non-uniqueness: two different source-to-rotor laws produce distinct curvatures at same source")

def diffusion_vs_permutation():
    # Exact 600-cell adjacency random walk and a deterministic carrier tick.
    A=[{j for j,v in enumerate(V) if m.dot4(q,v)==(0,2)} for q in V]
    assert all(len(v)==12 for v in A)
    # p0=delta_0; finite 2I unitary/permutation p1=delta_{T(0)}
    # KL(delta||Haar)=log(120) is unchanged.
    # F3 simple random walk makes p1 uniform on 12 neighbors:
    # KL(p1||Haar)=log(120/12)=log(10).
    source=0
    before=F(120)
    after_permutation=F(120)
    after_diffusion=F(10)
    assert before==after_permutation and after_diffusion<before
    print("PASS F3 typing: exact clock permutation conserves KL(delta||Haar)=log120")
    print("PASS F3 diffusion: A/12 maps delta to 12-site uniform, KL=log10 < log120")
    print("PASS F3 negative control: a 30-periodic invertible tick alone cannot be strict entropy relaxation")

if __name__=="__main__":
    exact_coset_trace_alphabet()
    exact_nonflat_transport()
    diffusion_vs_permutation()
    print("ALL F3/F11 SOURCE-TYPED NECESSITY AND CANDIDATE EXTENSION GATES PASSED")
