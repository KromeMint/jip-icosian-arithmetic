#!/usr/bin/env python3
"""Cold exact verification of the two invariant real planes of golden_tick.sv.

Uses rational arithmetic with sqrt(5) and algebraic square roots derived from
the generator's intrinsic quaternion norms. Requires SymPy.
"""
import sympy as s

phi=(1+s.sqrt(5))/2
Id=s.eye(4)
Z=s.zeros(4)
def L(q):
    a,b,c,d=q
    return s.Matrix([[a,-b,-c,-d],[b,a,-d,c],[c,d,a,-b],[d,-c,b,a]])
def R(q):
    a,b,c,d=q
    return s.Matrix([[a,-b,-c,-d],[b,a,d,-c],[c,-d,a,b],[d,c,-b,a]])
def zero(m):
    return all(s.simplify(x)==0 for x in m)

# Literal golden_tick.sv inputs: numerator golden pairs divided by 2.
g5=(-phi/2,-s.Rational(1,2),(1-phi)/2,0)
g6=(s.Rational(1,2),-phi/2,0,(1-phi)/2)
C=L(g5)*R(g6)
assert zero(C.T*C-Id)
assert zero(C**15+Id)
assert zero(C**30-Id)

# Fixed skew operators come from the *imaginary axes* of the two
# generator quaternions, without selecting externally normalized values.
Bi=L((0,-1,1-phi,0))
Bj=R((0,-phi,0,1-phi))
ni=s.simplify(1+(1-phi)**2)
nj=s.simplify(phi**2+(1-phi)**2)
assert s.simplify(ni-(3-phi))==0 and nj==3
assert zero(Bi**2+ni*Id)
assert zero(Bj**2+nj*Id)
assert zero(Bi*Bj-Bj*Bi)
assert zero(C*Bi-Bi*C)
assert zero(C*Bj-Bj*C)

# Their commuting product, divided by the geometry's own norm, is an
# involution. Its +/- eigenspaces are rank-two mutually orthogonal planes.
F=s.simplify(Bi*Bj/s.sqrt(ni*nj))
assert zero(F.T-F)
assert zero(F*F-Id)
assert s.simplify(s.trace(F))==0
assert zero(C*F-F*C)
Pi=[s.simplify((Id+sig*F)/2) for sig in (+1,-1)]
x=s.symbols('x')
for sig,P in zip((+1,-1),Pi):
    assert zero(P.T-P)
    assert zero(P*P-P)
    assert s.simplify(s.trace(P)-2)==0
    assert zero(C*P-P*C)
    # Each invariant two-plane is a proper 2D rotation with this trace:
    tr=s.simplify(s.trace(P*C))
    expected=-phi/2+sig*s.sqrt(3*(3-phi))/2
    assert s.simplify(tr-expected)==0
    assert zero((C**2-tr*C+Id)*P)
assert zero(Pi[0]*Pi[1]) and zero(Pi[0]+Pi[1]-Id)

target=x**4+phi*x**3+phi*x**2+phi*x+1
assert s.simplify(C.charpoly(x).as_expr()-target)==0
# The two restriction traces give eigenvalue sums
# 2cos(7*pi/15) and 2cos(13*pi/15), with angle-magnitude 84 and 156 deg.
assert s.simplify(
  -phi/2+s.sqrt(3*(3-phi))/2-2*s.cos(7*s.pi/15)
)==0
assert s.simplify(
  -phi/2-s.sqrt(3*(3-phi))/2-2*s.cos(13*s.pi/15)
)==0
print('PASS: exact C15=-I, C30=I, charpoly x4+phi(x3+x2+x)+1')
print('PASS: two intrinsic invariant rank-2 orthogonal planes')
print('PASS: two restriction traces equal 2cos(84 deg), 2cos(156 deg)')
print('PASS: no fitted dimensions, constants, or external normalization')
