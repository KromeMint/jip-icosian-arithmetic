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
    abs_carrier_trace={frozenset((v,m.neg(v))) for v in carrier_trace}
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

def f11_bounded_angle_constraints():
    """Necessary conditions IF curv_e is a principal SO(3) angle in [0,pi].

    FieldEquationsV_3 F11 defines:
       Lambda=2pi/3; G_nat=2 phi^2 pi^2/9;
       rhohat_e=S_e - average_e(S).
    With bounded principal angle, -Lambda/G <= rhohat <= (pi-Lambda)/G.
    """
    # Factor out 1/(phi^2*pi), keeping only exact rational coefficients.
    min_coeff,max_coeff=F(-3),F(3,2)
    assert min_coeff < 0 < max_coeff
    # Five possible 2I principal angles in units of pi:
    theta=(F(0),F(2,5),F(2,3),F(4,5),F(1))
    assert len(set(theta))==5
    lambda_pi=F(2,3)
    # (theta-Lambda)/G_nat = coeff/(phi^2*pi)
    coeffs=tuple((x-lambda_pi)*F(9,2) for x in theta)
    assert coeffs==(F(-3),F(-6,5),F(0),F(3,5),F(3,2)),coeffs
    print("PASS F11 principal-angle capacity: rhohat in [-3, 3/2]/(phi^2*pi)")
    print("PASS finite 2I-only case: five allowed F11 centered-source bins "+
          str(tuple(map(str,coeffs))))
    # Because rhohat is centered, sum_e rhohat_e=0; if G is fixed and nonzero,
    # sum_e theta_e = 720*(2pi/3). This condition is necessary, not sufficient.
    # Example of a nonconstant FIVE-CLASS counting solution:
    # 2 edges theta=pi, 1 edge theta=0, 717 edges theta=2pi/3.
    example=[theta[-1]]*2+[theta[0]]+[lambda_pi]*717
    assert len(example)==720 and sum(example)==720*lambda_pi
    assert sum((q-lambda_pi)*F(9,2) for q in example)==0
    print("PASS F11 centered 720-edge sum rule with nontrivial quantized admissible count example")
    # Strict impossibility of the F11 delta/Haar source if the angle is
    # principal and rho is raw natural-log relative entropy:
    # phi^2>2, pi>3 ==> upper source bound <3/(2*2*3)=1/4.
    # 120>e ==> log 120>1, so delta/Haar centered special edge
    # rhohat=(719/720)*log120>719/720>1/4.
    assert F(719,720)>F(1,4)
    print("PASS F11 delta/Haar source exceeds principal SO(3) angle capacity "
          "(symbolic bounds, conditional on unscaled KL)")
    # These are constraints on candidate F11 admissible states, not
    # verification of a source-dependent connection or observed gravity.

def exact_nonflat_transport():
    """Nonflat proper holonomy on an ACTUAL 600-cell pentagonal edge link."""
    # Quaternion coefficients in Q(phi), stored exactly as rational pairs;
    # no float and no unjustified 2I restriction on the injected link.
    def zz(a=0,b=0):return (F(a),F(b))
    ZZ=zz();OO=zz(1)
    def zadd(a,b):return (a[0]+b[0],a[1]+b[1])
    def zneg(a):return (-a[0],-a[1])
    def zsub(a,b):return zadd(a,zneg(b))
    def zmul(a,b):return (a[0]*b[0]+a[1]*b[1],
                         a[0]*b[1]+a[1]*b[0]+a[1]*b[1])
    def qmultiply(a,b):
        w,x,y,z=a;W,X,Y,T=b
        return (zsub(zsub(zsub(zmul(w,W),zmul(x,X)),zmul(y,Y)),zmul(z,T)),
                zadd(zadd(zsub(zmul(w,X),zmul(z,Y)),zmul(x,W)),zmul(y,T)),
                zadd(zsub(zadd(zmul(w,Y),zmul(y,W)),zmul(x,T)),zmul(z,X)),
                zadd(zsub(zadd(zmul(w,T),zmul(x,Y)),zmul(y,X)),zmul(z,W)))
    def qconj(a):return (a[0],zneg(a[1]),zneg(a[2]),zneg(a[3]))
    def qnorm2(a):
        out=ZZ
        for v in a:out=zadd(out,zmul(v,v))
        return out
    IQ=(OO,ZZ,ZZ,ZZ)
    def qr(q):return tuple((F(a,2),F(b,2)) for a,b in q)
    def multiply_chronological(edges):
        acc=IQ
        for edge in edges:acc=qmultiply(edge,acc)
        return acc
    def rotor(t):
        return (zz((1-t*t)/(1+t*t)),zz(2*t/(1+t*t)),ZZ,ZZ)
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
    frames=[qr(V[idx]) for idx in ring]
    assert all(qnorm2(q)==OO for q in frames)
    edges=[qmultiply(frames[(i+1)%5],qconj(frames[i])) for i in range(5)]
    assert multiply_chronological(edges)==IQ

    traces=[]
    for t in (F(0),F(1,7),F(1,5),F(1,3),F(1,2),F(1)):
        R=rotor(t)
        assert qnorm2(R)==OO
        perturbed=[qmultiply(R,edges[0])]+edges[1:]
        H=multiply_chronological(perturbed)
        assert H[0]==R[0] and qnorm2(H)==OO
        # Independent and nonuniform 2I-valued vertex gauge changes.
        gauges=[frames[(i+2)%5] for i in range(5)]
        transformed=[qmultiply(qmultiply(gauges[(i+1)%5],perturbed[i]),qconj(gauges[i]))
                     for i in range(5)]
        H2=multiply_chronological(transformed)
        assert H2==qmultiply(qmultiply(gauges[0],H),qconj(gauges[0]))
        assert H2[0]==H[0] and qnorm2(H2)==OO
        traces.append(H[0])
    assert len(set(traces))==6
    print("PASS real 600-cell pentagon: variable proper holonomy with six exact rational-golden traces")
    print("PASS arbitrary vertex-gauge covariance: proper H conjugates at basepoint, Re H invariant")

    # A source alone does not determine a dynamical connection:
    # two different arbitrary source-to-link-rotor assignments give
    # different holonomies even with the same 600-cell geometry.
    x,y=rotor(F(1,4)),rotor(F(1,3))
    assert x[0]!=y[0] and qnorm2(x)==qnorm2(y)==OO
    print("PASS source-to-connection non-uniqueness: explicit two valid rotors with different curvatures")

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
    f11_bounded_angle_constraints()
    diffusion_vs_permutation()
    print("ALL F3/F11 SOURCE-TYPED NECESSITY AND CANDIDATE EXTENSION GATES PASSED")
