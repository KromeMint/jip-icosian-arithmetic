#!/usr/bin/env python3
"""Exact curve area witness: polynomial strings, Fourier/holonomy, piecewise boundaries.
Run alongside iam_exact_area_probe_2026_12_08.py (or the original local filename).
No floating point except elapsed-time reporting. Q(phi), Q(zeta_60), and
formal A+pi*B are used; no approximation of a curve by chords.
"""
from fractions import Fraction as F
from itertools import combinations
from random import Random
from time import perf_counter
try:
    from iam_exact_area_probe_2026_12_08 import G, Z, O, P, g, weights, poly, area, parse, qm, sigma
except ImportError:
    from IAM_exact_area_probe import G, Z, O, P, g, weights, poly, area, parse, qm, sigma

def va(a,b): return tuple(x+y for x,y in zip(a,b))
def vs(a,b): return tuple(x-y for x,y in zip(a,b))
def vm(s,a): return tuple(s*x for x in a)
def vd(a,b): return sum((x*y for x,y in zip(a,b)),0)
def wedge(a,b): return tuple(a[i]*b[j]-a[j]*b[i] for i,j in combinations(range(len(a)),2))
def vzero(d,z=Z): return (z,)*d
def vsum(seq,d,z=Z):
    r=vzero(d,z)
    for a in seq:r=va(r,a)
    return r
def qp(c,t):
    r=vzero(len(c[0]))
    for v in reversed(c):r=va(vm(t,r),v)
    return r
def param_coeff_area(c,a,b):
    """Independent power-basis reference for 1/2 integral r wedge dr."""
    d=len(c[0]); s=vzero(d*(d-1)//2)
    for k,u in enumerate(c):
        for l,v in enumerate(c):
            if l and k+l:
                s=va(s,vm(g(F(l,2*(k+l)))*(b**(k+l)-a**(k+l)),wedge(u,v)))
    return s
def param_string_area(samples):
    """Native string derivative log(E), wedge, then terminating area operator.
    Samples r(a+j*h), j=0..degree; returned area is over [a,a+h].
    All later states are advanced by exact simultaneous difference additions.
    The degree must be declared, not guessed from an observed zero row.
    """
    degree=len(samples)-1; dim=len(samples[0]); bd=dim*(dim-1)//2
    if degree==0:return vzero(bd)
    dif=[]; cur=list(samples)
    while cur:
        dif.append(cur[0]); cur=[vs(y,x) for x,y in zip(cur,cur[1:])]
    # r wedge dr/dt has degree <=2d-2: highest coefficient wedges with itself.
    n=2*degree-2; ww=weights(n); obs=[]
    for _ in range(n+1):
        dr=vsum((vm(F((-1)**(k+1),k),dif[k]) for k in range(1,degree+1)),dim)
        obs.append(wedge(dif[0],dr))
        dif=[va(dif[k],dif[k+1]) for k in range(degree)]+[dif[-1]]
    ans=[]
    for j in range(bd):ans.append(area([v[j] for v in obs],O,ww)/2)
    return tuple(ans)
def string_interval(c,a,b):
    return param_string_area([qp(c,a+(b-a)*j) for j in range(len(c))])
def chord(p,q):return vm(F(1,2),wedge(p,q))
def close_area(parts,policy="strict"):
    """Parts=(start,end,oriented swept bivector); close each gap explicitly.
    strict rejects gaps; chord means straight connectors including last->first.
    Independent closed components must be passed as separate calls.
    """
    if not parts:raise ValueError("empty boundary")
    if policy not in ("strict","chord"):raise ValueError("unknown gap policy")
    r=vzero(len(parts[0][2]))
    for j,(p,q,B) in enumerate(parts):
        r=va(r,B); nextp=parts[(j+1)%len(parts)][0]
        if q!=nextp:
            if policy=="strict":raise ValueError("open boundary: select connector")
            r=va(r,chord(q,nextp))
    return r
def line(p,q):return p,q,chord(p,q)
def point(x,y):return (g(x),g(y))
def polygon(v):return close_area([line(v[k],v[(k+1)%len(v)]) for k in range(len(v))])[0]
def poly_tests():
    rng=Random(600308); counts=0; checks=0
    for dim in (2,4):
        for degree in range(0,13):
            for _ in range(4):
                c=[tuple(G(rng.randint(-3,3),rng.randint(-3,3)) for j in range(dim)) for k in range(degree+1)]
                a=G(-1,1); b=a+G(F(3,2),0)
                got=string_interval(c,a,b); ref=param_coeff_area(c,a,b)
                assert got==ref; counts+=1
                mid=(a+b)/2
                assert va(string_interval(c,a,mid),string_interval(c,mid,b))==got; checks+=1
                assert string_interval(c,b,a)==vm(-1,got); checks+=1
                lam=P**rng.randint(-8,8)
                assert string_interval([vm(lam,v) for v in c],a,b)==vm(lam**2,got); checks+=1
                assert string_interval([sigma(v) for v in c],a.conj(),b.conj())==sigma(got); checks+=1
                shift=tuple(G(rng.randint(-4,4),rng.randint(-4,4)) for j in range(dim))
                D=vs(qp(c,b),qp(c,a))
                cs=list(c); cs[0]=va(cs[0],shift)
                assert string_interval(cs,a,b)==va(got,chord(shift,D)); checks+=1
    print(f"polynomial parametric curves: {counts}/{counts}; split/reverse/lift/shadow/translate: {checks}/{checks}")
    # Asymmetric two-route polynomial diamond: upper y=t(1-t)(1+phi*t),
    # lower y=-t(1-t)/2, both x=t, endpoints (0,0), (1,0).
    upper=[point(0,0),point(1,1),point(0,P-1),point(0,-P)]
    lower=[point(0,0),point(1,F(-1,2)),point(0,F(1,2))]
    B=close_area([(qp(upper,O),qp(upper,Z),string_interval(upper,O,Z)),
                  (qp(lower,Z),qp(lower,O),string_interval(lower,Z,O))])[0]
    assert B==G(F(1,4),F(1,12))
    print("asymmetric polynomial diamond enclosed area:",B,"(1/4+phi/12)")
    # Crossing graph y=t(t-1/2)(t-1): roots known and signs certified by factors.
    coeff=[Z,G(F(1,2)),G(F(-3,2)),O]
    left=area([poly(coeff,F(j,2)) for j in range(4)],G(F(1,2)),weights(3))
    right=area([poly(coeff,F(1+j,2)) for j in range(4)],G(F(1,2)),weights(3))
    assert left==G(F(1,64)) and right==-left
    print("crossing cubic graph signed area 0; unsigned area",left-right)
    # Vertical jumps do not contribute to integral y dx. Explicit chord closure.
    # Piecewise y=1 for x in [0,1], y=2+phi for x in [1,3]; close against x-axis.
    parts=[line(point(0,0),point(0,1)),line(point(0,1),point(1,1)),
           line(point(1,2+P),point(3,2+P)),line(point(3,0),point(0,0))]
    try:close_area(parts);raise AssertionError("missing boundary not rejected")
    except ValueError:pass
    assert close_area(parts,"chord")[0]==G(-5,-2)
    print("discontinuous step graph: explicit vertical connectors, unsigned area 5+2phi")
    # Bow tie: winding cancellation is not union area.
    v=[point(0,0),point(2,2),point(0,2),point(2,0)]
    cross=point(1,1)
    a=polygon([cross,v[1],v[2]]); b=polygon([cross,v[3],v[0]])
    assert polygon(v)==a+b==Z and a==O and b==-O
    print("bow-tie: signed area 0; two disjoint lobe interiors total area 2")
    # Explicit disconnected closed loops: additive, no invented bridge.
    square=[point(0,0),point(1,0),point(1,1),point(0,1)]
    shifted=[va(p,point(5,0)) for p in square]
    assert polygon(square)+polygon(shifted)==G(2)
    assert polygon(square)+polygon(shifted[::-1])==Z
    print("disconnected unit loops: geometric total 2; opposite orientation signed total 0")

# Exact cyclotomic ring Q(zeta_60), using Phi_60(z)=z^16+z^14-z^10-z^8-z^6+z^2+1.
# The 60th root contains both i and phi; pi is carried as a separate formal tag.
N=16
MOD={14:1,10:-1,8:-1,6:-1,2:1,0:1}
def reduce_poly(a):
    a=list(a)+[0]*max(0,N-len(a))
    for j in range(len(a)-1,N-1,-1):
        q=a[j]
        if q:
            for k,v in MOD.items():a[j-N+k]-=q*v
    return tuple(a[:N])
class C:
    __slots__=("v",)
    def __init__(self,x=0):self.v=x if isinstance(x,tuple) else (x,)+(0,)*15
    def __add__(self,o):
        o=cc(o);return C(tuple(a+b for a,b in zip(self.v,o.v)))
    __radd__=__add__
    def __neg__(self):return C(tuple(-a for a in self.v))
    def __sub__(self,o):return self+-cc(o)
    def __rsub__(self,o):return cc(o)+-self
    def __mul__(self,o):
        if not isinstance(o,C):return C(tuple(a*o for a in self.v))
        a=[0]*31
        for i,x in enumerate(self.v):
            if x:
                for j,y in enumerate(o.v):
                    if y:a[i+j]+=x*y
        return C(reduce_poly(a))
    __rmul__=__mul__
    def __truediv__(self,n):return self*F(1,n)
    def __eq__(self,o):return self.v==cc(o).v
    def __hash__(self):return hash(self.v)
    def __repr__(self):return str(self.v)
    def shift(self,j):
        j%=60
        return C(reduce_poly([0]*j+list(self.v)))
    def conj(self):
        x=C()
        for j,a in enumerate(self.v):
            if a:x=x+C(a).shift(-j)
        return x
def cc(x):return x if isinstance(x,C) else C(x)
CZ=C(); CO=C(1); I=CO.shift(15); PHI=CO.shift(6)+CO.shift(-6)
assert I*I==-CO and PHI*PHI==PHI+1 and CO.shift(60)==CO
def embed(x):return cc(g(x).a)+PHI*g(x).b
def cv(v):return tuple(embed(x) for x in v)
def shiftv(v,k):return tuple(x.shift(k) for x in v)
def zeroC(d):return (CZ,)*d
def fourier_real(cos_sin,center):
    """Input k -> (cos coefficient vector, sin coefficient vector) in Q(phi)."""
    ret={0:cv(center)}
    for k,(u,v) in cos_sin.items():
        assert k>0
        u,v=cv(u),cv(v)
        ret[k]=vm(F(1,2),vs(u,vm(I,v)))
        ret[-k]=vm(F(1,2),va(u,vm(I,v)))
    return ret
def fourier_eval(co,n):
    d=len(next(iter(co.values())))
    return vsum((shiftv(v,2*k*n) for k,v in co.items()),d,CZ)
def fourier_deriv(co,n):
    d=len(next(iter(co.values())))
    return vsum((vm(I*k,shiftv(v,2*k*n)) for k,v in co.items()),d,CZ)
class FourierArea:
    """B(na,nb) = 1/2 integral r wedge dr over theta=2pi*n/30.
    A formal tuple (constant, pi coefficient), each in Q(zeta_60).
    """
    def __init__(self,co):
        d=len(next(iter(co.values()))); self.d=d*(d-1)//2
        B={}
        for k,u in co.items():
            for l,v in co.items():
                if l:
                    m=k+l
                    B[m]=va(B.get(m,zeroC(self.d)),vm(l,wedge(u,v)))
        self.slope=vm(I/30,B.get(0,zeroC(self.d))) # coefficient per tick of pi
        self.nonzero={m:vm(F(1,2*m),v) for m,v in B.items() if m}
        self.prim=[vsum((shiftv(v,2*m*n) for m,v in self.nonzero.items()),self.d,CZ) for n in range(30)]
        assert all(x.conj()==x for row in self.prim for x in row)
        assert all(x.conj()==x for x in self.slope)
    def interval(self,a,b):
        return vs(self.prim[b%30],self.prim[a%30]),vm(b-a,self.slope)
def pair_add(a,b):return va(a[0],b[0]),va(a[1],b[1])
def pair_neg(a):return vm(-1,a[0]),vm(-1,a[1])
def pair_scale(s,a):return vm(s,a[0]),vm(s,a[1])
def weighted_full(cos_sin):
    d=len(next(iter(cos_sin.values()))[0]); bd=d*(d-1)//2
    return cv(vsum((vm(k,wedge(u,v)) for k,(u,v) in cos_sin.items()),bd))
def fourier_tests():
    # Eccentric ellipse, shear and shift, with extreme golden axis ratios.
    checks=0
    for k in (0,1,2,5,10,20,40,80,160):
        a=P**k; b=P**(-k)
        u=point(a,0); v=point(a/3,b); c=point(P**3,-P**5)
        coef=fourier_real({1:(u,v)},c); A=FourierArea(coef)
        assert A.interval(0,30)==((CZ,),(CO,))  # area pi, determinant exactly one
        assert A.interval(0,15)[1]==(CO/2,)
        # General arc formula includes center cross endpoint displacement.
        for start,end in ((0,1),(3,12),(14,25),(22,49)):
            p,q=fourier_eval(coef,start),fourier_eval(coef,end)
            assert A.interval(start,end)==(vm(F(1,2),wedge(cv(c),vs(q,p))), (CO*F(end-start,30),))
            checks+=1
    print(f"eccentric/sheared/off-center ellipses: 9/9 full loops; {checks}/{checks} open arcs; axis ratio phi^320")
    # Offset asymmetric harmonic family: x=cos(theta)+phi/5 cos(2theta),
    # y=sin(theta)+1/5 sin(2theta). Simple for small perturbation; signed
    # full area pi*(1+2phi/25). A third harmonic can be included without changing solver.
    asymmetric={1:(point(1,0),point(0,1)),2:(point(P/5,0),point(0,F(1,5)))}
    A=FourierArea(fourier_real(asymmetric,point(P,2)))
    assert A.interval(0,30)==((CZ,),(embed(1+2*P/25),))
    # Cardioid x=2cos(theta)-cos(2theta), y=2sin(theta)-sin(2theta).
    cardioid={1:(point(2,0),point(0,2)),2:(point(-1,0),point(0,-1))}
    assert FourierArea(fourier_real(cardioid,point(0,0))).interval(0,30)==((CZ,),(CO*6,))
    # Lissajous: opposite-signed lobes, zero signed area.
    liss={1:(point(0,0),point(1,0)),2:(point(0,0),point(0,1))}
    assert FourierArea(fourier_real(liss,point(0,0))).interval(0,30)==((CZ,),(CZ,))
    # Random full loops compare independent harmonic determinant formula.
    rng=Random(60060); n=0
    for dim in (2,4):
        for _ in range(8):
            modes={k:(tuple(G(rng.randint(-3,3),rng.randint(-3,3)) for j in range(dim)),
                      tuple(G(rng.randint(-3,3),rng.randint(-3,3)) for j in range(dim))) for k in (1,2,5,7,17)}
            co=fourier_real(modes,tuple(G(rng.randint(-3,3),rng.randint(-3,3)) for j in range(dim)))
            f=FourierArea(co)
            assert f.interval(0,30)==(zeroC(f.d),weighted_full(modes))
            assert f.interval(3,19)==pair_add(f.interval(3,11),f.interval(11,19))
            assert f.interval(19,3)==pair_neg(f.interval(3,19))
            n+=1
    print(f"asymmetric harmonic curve, cardioid, Lissajous: 3/3; randomized Fourier loops/split/reverse: {n}/{n}")
    print("cardioid signed area 6*pi; asymmetric harmonic signed area pi*(1+2phi/25); Lissajous signed area 0")

def orbit_tables(V,perm):
    seen=set()
    for idx in range(len(V)):
        if idx in seen:continue
        route=[]; j=idx
        for _ in range(30):
            route.append(V[j]);seen.add(j);j=perm[j]
        assert j==idx
        yield idx+1,route
def dft_mode(path,k):
    d=len(path[0])
    return vm(F(1,30),vsum((shiftv(cv(q),-2*k*n) for n,q in enumerate(path)),d,CZ))
def clock_tests(shadow=False):
    V,perm=parse()
    if shadow:V=[sigma(v) for v in V]
    ph=P.conj() if shadow else P
    A=(Z,-O,O-ph,Z); B=(Z,-ph,Z,O-ph)
    L=lambda q:qm(A,q)
    R=lambda q:qm(q,B)
    a=-(CO.shift(12 if shadow else 6)-CO.shift(-12 if shadow else -6))*I
    b=-(CO.shift(10)-CO.shift(-10))*I
    assert a*a==embed(3-ph) and b*b==cc(3)
    ab=a*b
    modes=(-11,-1,1,11) if shadow else (-17,-7,7,17)
    lrate=6 if shadow else 12
    n=0; full=0; interval_count=0; independent=0; route_count=0
    for seed,path in orbit_tables(V,perm):
        co={k:dft_mode(path,k) for k in modes}
        area_op=FourierArea(co)
        ydx,ydx_slope=ydx_primitive(co)
        d=area_op.d
        for j,q in enumerate(path):
            assert fourier_eval(co,j)==cv(q)
            # Verify derivative of chosen continuous interpolation at every node:
            # dr/dtheta=(lrate L_A/a +5 R_B/b)q.
            assert vm(ab,fourier_deriv(co,j))==va(vm(lrate*b,cv(L(q))),vm(5*a,cv(R(q))))
            n+=1
        # Independent closed-area proof via group orbit mean, as in baseline.
        S=vsum((wedge(q,L(q)) for q in path),6)
        T=vsum((wedge(q,R(q)) for q in path),6)
        ac=F(1,5) if shadow else F(2,5)
        const,pi=area_op.interval(0,30)
        assert const==zeroC(d)
        assert vm(ab,pi)==va(vm(ac*b,cv(S)),vm(F(1,6)*a,cv(T)))
        full+=1
        for j in range(30):
            acc=(zeroC(d),zeroC(d))
            for k in range(31):
                direct=area_op.interval(j,j+k)
                assert direct==acc
                assert area_op.interval(j+k,j)==pair_neg(direct)
                # All bivector terms have even frequencies: area repeats at antipodal phase.
                assert area_op.interval(j+15,j+15+k)==direct
                interval_count+=1
                # Route 1: forward arc. Route 2: backward arc to same endpoint.
                # Their difference closes the complete 30-tick holonomy.
                if 0<k<30:
                    backward=area_op.interval(j,j+k-30)
                    assert pair_add(direct,pair_neg(backward))==area_op.interval(0,30)
                    route_count+=1
                # Check open projected integral y dx from endpoint identity.
                p=path[j];q=path[(j+k)%30];x0,y0=p[0],p[1];x1,y1=q[0],q[1]
                boundary=embed((x1*y1-x0*y0)/2)
                # Independent coefficient primitive for integral y dx.
                # Precomputed below for all endpoints, not by integrating chords.
                if k<30:
                    Y=ydx[j%30]; E=ydx[(j+k)%30]
                    got=(E[0]-Y[0],ydx_slope*k)
                    assert got==(boundary-direct[0][0],-direct[1][0]);independent+=1
                acc=pair_add(acc,area_op.interval(j+k,j+k+1))
    print(("shadow" if shadow else "native"),f"h30: state and derivative {n}/120; independent six-component full loops {full}/4; exact interval/reversal/antipode {interval_count}; alternate-route closure {route_count}; projected y dx {independent}")
    return n

# Derive and evaluate the independent y dx primitive from scalar Fourier
# coefficient multiplication, without wedge or using integration by parts.
def ydx_primitive(co,i=0,j=1):
    D={}
    for k,u in co.items():
        for l,v in co.items():
            if l:D[k+l]=D.get(k+l,CZ)+u[j]*v[i]*l
    entries=[]
    for n in range(30):
        entries.append((sum((x.shift(2*m*n)/m for m,x in D.items() if m),CZ),))
    return entries,I*D.get(0,CZ)/15

def close_cyclotomic(parts,policy="strict"):
    if not parts:raise ValueError("empty boundary")
    if policy not in ("strict","chord"):raise ValueError("unknown connector")
    d=len(parts[0][2][0]); total=(zeroC(d),zeroC(d))
    for j,(p,q,ar) in enumerate(parts):
        total=pair_add(total,ar); nextp=parts[(j+1)%len(parts)][0]
        if q!=nextp:
            if policy=="strict":raise ValueError("open boundary: select connector")
            total=pair_add(total,(vm(F(1,2),wedge(q,nextp)),zeroC(d)))
    return total

def mixed_and_inverse():
    circle=fourier_real({1:(point(1,0),point(0,1))},point(0,0)); A=FourierArea(circle)
    def arc(a,b):
        return fourier_eval(circle,a),fourier_eval(circle,b),A.interval(a,b)
    # Two separated curved arcs; explicit straight connectors, not an implicit fill.
    parts=[arc(0,5),arc(10,15)]
    try:close_cyclotomic(parts);raise AssertionError("open arcs not rejected")
    except ValueError:pass
    sqrt3=-(CO.shift(10)-CO.shift(-10))*I
    assert close_cyclotomic(parts,"chord")==((sqrt3/4,),(CO/3,))
    # Circle plus independent polynomial lower boundary (no connector needed).
    curve=[point(-1,0),point(2,-4),point(0,4)]
    p,q=qp(curve,Z),qp(curve,O)
    par=(cv(p),cv(q),(cv(string_interval(curve,Z,O)),(CZ,)))
    assert close_cyclotomic([arc(0,15),par])==((CO*F(4,3),),(CO/2,))
    # Annulus: oriented component subtraction, never join the two loops.
    R=P**5; r=P**(-3)
    outer=FourierArea(fourier_real({1:(point(R,0),point(0,R))},point(0,0)))
    inner=FourierArea(fourier_real({1:(point(r,0),point(0,r))},point(0,0)))
    assert pair_add(outer.interval(0,30),inner.interval(30,0))==((CZ,),(embed(R**2-r**2),))
    print("mixed and discontinuous curved boundaries: two arcs + chord pi/3+sqrt(3)/4; semicircle + parabola pi/2+4/3; annulus exact")
    # Inverse geometry: prescribed area, recover unknown geometric coefficient.
    rng=Random(1080); n=0
    for _ in range(80):
        target=G(rng.randint(1,10),rng.randint(0,10))
        # Ellipse target is pi*target, a known; solve b without approximation.
        a=P**rng.randint(-80,80); b=target/a
        assert wedge(point(a,0),point(0,b))[0]==target
        # Polynomial lobe y=lambda*t(1-t)(1+phi*t), x=t.
        base=[point(0,0),point(1,1),point(0,P-1),point(0,-P)]
        # CCW return orientation makes upper area positive.
        sensitivity=string_interval(base,O,Z)[0]
        lam=target/sensitivity
        c=[(v[0],lam*v[1]) for v in base]
        assert param_coeff_area(c,O,Z)[0]==target
        assert string_interval(c,O,Z)[0]==target
        n+=1
    print(f"inverse prescribed-area solves: ellipse minor axis {n}/{n}; asymmetric polynomial amplitude {n}/{n}")

def factor_diamonds(shadow=False):
    V,perm=parse()
    if shadow:V=[sigma(v) for v in V]
    ph=P.conj() if shadow else P
    A=(Z,-O,O-ph,Z); B=(Z,-ph,Z,O-ph)
    left=vm(F(1,2),(-ph,*A[1:]));right=vm(F(1,2),(O,*B[1:]))
    L=lambda q:qm(left,q); R=lambda q:qm(q,right)
    L0=lambda q:qm(A,q); R0=lambda q:qm(q,B)
    alpha=F(2 if shadow else 4,5); beta=F(1,3)
    a2=3-ph; b2=G(3)
    ac=-(CO.shift(12 if shadow else 6)-CO.shift(-12 if shadow else -6))*I
    bc=-(CO.shift(10)-CO.shift(-10))*I
    Vset=set(V); n=0; nonzero=0; zero=0; sample=0; signs=0
    norm_classes=set(); representative=[]; norm_tests=0
    def star(w):
        x,y,z,u,v,t=w
        return (t,-v,u,z,-y,x)
    def powers(f,n):
        r=[(O,Z,Z,Z)]
        for _ in range(n):r.append(qm(r[-1],f))
        return r
    LP=powers(left,4); RP=powers(right,5)
    # Each single-factor arc has B/pi=alpha*m*q wedge L0(q)/(2a)
    # or beta*n*q wedge R0(q)/(2b). Retain both golden coefficients.
    def areas(q,m,n,left_first):
        x=q
        if left_first:
            l=x
            for _ in range(m):x=L(x)
            r=x
            for _ in range(n):x=R(x)
        else:
            r=x
            for _ in range(n):x=R(x)
            l=x
            for _ in range(m):x=L(x)
        return x,vm(alpha*m/2,wedge(l,L0(l))),vm(beta*n/2,wedge(r,R0(r)))
    # Independent single-factor Fourier primitive using algebraic normalized axes.
    def arc_check(q,step,which):
        u=cv(q); norm=ac if which=="L" else bc
        invnorm=norm*embed(O/(a2 if which=="L" else b2))
        v=vm(invnorm,cv((L0 if which=="L" else R0)(q)))
        k=(6 if shadow else 12) if which=="L" else 5
        coef={k:vm(F(1,2),vs(u,vm(I,v))),-k:vm(F(1,2),va(u,vm(I,v)))}
        f=FourierArea(coef)
        end=q
        for _ in range(step):end=(L if which=="L" else R)(end)
        assert fourier_eval(coef,step)==cv(end)
        expected=vm((alpha if which=="L" else beta)*step/2,wedge(u,v))
        assert f.interval(0,step)==(zeroC(6),expected)
    # All 120 seeds, all nonidentity factor advances 1..4 x 1..5.
    for j,q in enumerate(V):
        for m in range(1,5):
            for k in range(1,6):
                x,U,W=areas(q,m,k,True)
                y,U2,W2=areas(q,m,k,False)
                assert x==y and x in Vset
                DU,DW=vs(U,U2),vs(W,W2)
                # Left-arc difference lives in the anti-self-dual sector,
                # right-arc difference in the self-dual sector.
                assert star(DU)==vm(-1,DU) and star(DW)==DW
                assert vd(DU,DW)==Z
                norm2=vd(DU,DU)/a2+vd(DW,DW)/b2
                gamma2=vd(L0(q),R0(q))**2/(a2*b2)
                sinl2=O-LP[m][0]**2; sinr2=O-RP[k][0]**2
                expected=(O-gamma2)*(G(alpha**2*m*m)*sinr2+G(beta**2*k*k)*sinl2)/2
                assert norm2==expected
                norm_classes.add(norm2);norm_tests+=1
                if j in (0,2,4,18) and m==k==1:representative.append((j+1,norm2))
                # a/b is not in Q(phi): norm((3-phi)/3)=5/9 nonsquare.
                # Therefore the two radical coefficients vanish independently.
                if DU==vzero(6) and DW==vzero(6):zero+=1
                else:nonzero+=1
                # Antipodal coupling does not change swept area.
                if m==1 and k==1:
                    neg=vm(-1,q)
                    x0,U0,W0=areas(neg,m,k,True);x1,U1,W1=areas(neg,m,k,False)
                    assert x0==x1==vm(-1,x)
                    assert vs(U0,U1)==DU and vs(W0,W1)==DW
                    signs+=1
                n+=1
        if j in (0,2,4,18):
            for m in (1,4):
                for k in (1,5):
                    arc_check(q,m,"L");arc_check(q,k,"R")
                    l=q;r=q
                    for _ in range(m):l=L(l)
                    for _ in range(k):r=R(r)
                    arc_check(l,k,"R");arc_check(r,m,"L")
                    sample+=4
    assert n==2400 and nonzero+zero==n
    print(("shadow" if shadow else "native"),f"commuting factor diamonds: {n}/{n} endpoint closure; {nonzero} nonzero / {zero} zero swept bivectors; {signs}/120 antipodal; independent Fourier arc checks {sample}/{sample}")
    print(f"  exact Hodge split and norm factorization {norm_tests}/{n}; {len(norm_classes)} distinct squared norms / pi^2; 1x1 seeds "+", ".join(f"{j}:{v}" for j,v in representative))


class LiftedFourierArea:
    """For r(t)=phi^t q(t), q finite Fourier at theta=pi*t/15.
    Each returned m entry is the numerator of the exact term
       numerator_m/(2*s+i*m/15), s=ln(phi)/pi.
    Distinct denominators are intentionally kept symbolic. Integer endpoints
    are exact in the same cyclotomic field; all comparisons below are
    termwise identities of this formal rational-function representation.
    """
    def __init__(self,co):
        d=len(next(iter(co.values()))); self.d=d*(d-1)//2
        B={}
        for k,u in co.items():
            for l,v in co.items():
                if l:B[k+l]=va(B.get(k+l,zeroC(self.d)),vm(l,wedge(u,v)))
        self.co={m:vm(I/30,v) for m,v in B.items() if v!=zeroC(self.d)}
    def endpoint(self,t):
        scale=embed(P**(2*t))
        return {m:vm(scale,shiftv(v,2*m*t)) for m,v in self.co.items()}
    def interval(self,a,b):
        A,B=self.endpoint(a),self.endpoint(b)
        return {m:vs(B[m],A[m]) for m in self.co}
def lifted_tests():
    # Planar golden spiral, one phase tick=pi/15, r_n=phi^n.
    # B(a,b)=pi*(phi^(2b)-phi^(2a))/(60*ln(phi)).
    circ=fourier_real({1:(point(1,0),point(0,1))},point(0,0))
    S=LiftedFourierArea(circ)
    assert set(S.co)=={0}
    for a,b in ((0,1),(0,30),(-3,7),(12,5),(-10,40)):
        val=S.interval(a,b)[0][0]
        assert val==embed((P**(2*b)-P**(2*a))/30)
    # Apply the exact same lift to the actual four native and four shadow
    # double-rotation clock curves. Check symbolic interval operations;
    # no evaluation or approximation of log(phi)/pi.
    n=0; terms=set()
    for shadow in (False,True):
        V,perm=parse()
        if shadow:V=[sigma(v) for v in V]
        modes=(-11,-1,1,11) if shadow else (-17,-7,7,17)
        for seed,path in orbit_tables(V,perm):
            op=LiftedFourierArea({k:dft_mode(path,k) for k in modes})
            terms.update(op.co)
            for a,b,c in ((0,5,30),(-5,4,17),(4,11,53),(17,12,7)):
                AB,BC,AC=op.interval(a,b),op.interval(b,c),op.interval(a,c)
                BA=op.interval(b,a); lifted=op.interval(a+30,b+30)
                for m in op.co:
                    assert va(AB[m],BC[m])==AC[m]
                    assert BA[m]==vm(-1,AB[m])
                    assert lifted[m]==vm(embed(P**60),AB[m])
                    assert -m in op.co and tuple(x.conj() for x in AB[m])==AB[-m]
                n+=1
    print(f"golden logarithmic spiral: 5/5 exact endpoint evaluations; lifted h30/shadow {n}/{n} split/reverse/scale/reality; modes {sorted(terms)}")


def main():
    t=perf_counter();poly_tests();print(f"polynomial/boundary tests {perf_counter()-t:.3f}s")
    t=perf_counter();fourier_tests();print(f"Fourier ellipse and closed curve tests {perf_counter()-t:.3f}s")
    t=perf_counter();clock_tests(False);print(f"native h30 test {perf_counter()-t:.3f}s")
    t=perf_counter();clock_tests(True);print(f"shadow h30 test {perf_counter()-t:.3f}s")
    t=perf_counter();mixed_and_inverse();print(f"mixed/inverse tests {perf_counter()-t:.3f}s")
    t=perf_counter();factor_diamonds(False);print(f"native factor diamonds {perf_counter()-t:.3f}s")
    t=perf_counter();factor_diamonds(True);print(f"shadow factor diamonds {perf_counter()-t:.3f}s")
    t=perf_counter();lifted_tests();print(f"golden lifted curve tests {perf_counter()-t:.3f}s")
    print("PASS: all exact equalities; timing only uses float.")

if __name__=="__main__":main()
