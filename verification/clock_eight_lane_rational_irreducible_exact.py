#!/usr/bin/env python3
"""Exact rational 8-lane realization of the 4D Golden quaternion clock.

Eight lanes are (a0,b0,...,a3,b3), where each quaternion coordinate is a+b*phi.
The fixed representation has rational matrix entries (dyadic in the RTL);
hardware stores integer numerators with an explicit scale exponent.
"""
import sympy as s
phi=(1+s.sqrt(5))/2
def L(q):
 a,b,c,d=q
 return s.Matrix([[a,-b,-c,-d],[b,a,-d,c],[c,d,a,-b],[d,-c,b,a]])
def R(q):
 a,b,c,d=q
 return s.Matrix([[a,-b,-c,-d],[b,a,d,-c],[c,-d,a,b],[d,c,-b,a]])
g5=(-phi/2,-s.Rational(1,2),(1-phi)/2,0)
g6=(s.Rational(1,2),-phi/2,0,(1-phi)/2)
C=L(g5)*R(g6)

def golden_pair(expr):
    expr=s.expand(expr)
    sr=s.sqrt(5)
    v=expr.coeff(sr)
    u=s.simplify(expr.subs(sr,0))
    a,b=s.simplify(u-v),s.simplify(2*v)
    assert s.simplify(a+b*phi-expr)==0
    assert a.is_Rational and b.is_Rational
    return a,b

T=s.zeros(8)
for column in range(8):
    q=s.zeros(4,1)
    q[column//2]=phi if column%2 else 1
    out=C*q
    for k in range(4):
        a,b=golden_pair(out[k])
        T[2*k,column]=a
        T[2*k+1,column]=b

assert all(a.is_Rational for a in T)
assert all((4*a).is_Integer for a in T)
x=s.symbols('x')
poly=s.cyclotomic_poly(30,x)
assert s.simplify(T.charpoly(x).as_expr()-poly)==0
assert T**15==-s.eye(8) and T**30==s.eye(8)
assert T**8+T**7-T**5-T**4-T**3+T+s.eye(8)==s.zeros(8)
assert s.factor_list(poly)[1]==[(poly,1)]

for seed in [s.eye(8)[:,0],s.eye(8)[:,1],s.ones(8,1)]:
    orbit=s.Matrix.hstack(*[T**k*seed for k in range(8)])
    assert orbit.det()!=0
scalar_seed=s.eye(8)[:,0]
det=s.Matrix.hstack(*[T**k*scalar_seed for k in range(8)]).det()
assert det==-s.Rational(1,16)
print('PASS: native eight-lane rational clock with 4T integral')
print('PASS: characteristic/minimal polynomial is Phi_30, irreducible over Q')
print('PASS: all tested nonzero seeds cyclic over Q; scalar-1 determinant = -1/16')
print('PASS: exact 30-step signed clock and shared 8th-order recurrence')
