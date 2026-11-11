#!/usr/bin/env python3
"""Exact arithmetic proof: RTL golden clock + its Galois shadow = Phi_30.

No empirical constants or floating-point oracle. Needs SymPy.
"""
import sympy as s
x=s.symbols('x')
phi=(1+s.sqrt(5))/2
Id=s.eye(4)
def L(q):
    a,b,c,d=q
    return s.Matrix([[a,-b,-c,-d],[b,a,-d,c],[c,d,a,-b],[d,-c,b,a]])
def R(q):
    a,b,c,d=q
    return s.Matrix([[a,-b,-c,-d],[b,a,d,-c],[c,-d,a,b],[d,c,-b,a]])
def equal(a,b):
    return all(s.simplify(z)==0 for z in a-b)
g5=(-phi/2,-s.Rational(1,2),(1-phi)/2,0)
g6=(s.Rational(1,2),-phi/2,0,(1-phi)/2)
C=L(g5)*R(g6)
Cs=C.applyfunc(lambda z:s.simplify(z.xreplace({s.sqrt(5):-s.sqrt(5)})))
f=x**4+phi*(x**3+x**2+x)+1
fs=x**4+(1-phi)*(x**3+x**2+x)+1
cycl=s.cyclotomic_poly(30,x)
assert s.simplify(C.charpoly(x).as_expr()-f)==0
assert s.simplify(Cs.charpoly(x).as_expr()-fs)==0
assert s.simplify(s.expand(f*fs)-cycl)==0
assert equal(C**15,-Id) and equal(Cs**15,-Id)
assert equal(C**30,Id) and equal(Cs**30,Id)
assert s.factor_list(f,extension=s.sqrt(5))[1][0][1]==1
assert len(s.factor_list(f,extension=s.sqrt(5))[1])==1
assert s.simplify(3*(3-phi)*3*(3-(1-phi))-45)==0

# Exact factor comparison to the primitive 30th roots:
# +/-7, +/-13 belong to f; +/-1, +/-11 belong to sigma(f).
def root_pair_poly(n):
    return s.expand((x-s.exp(2*s.pi*s.I*n/30))*
                    (x-s.exp(-2*s.pi*s.I*n/30)))
assert s.simplify(
    s.expand(root_pair_poly(7)*root_pair_poly(13))-f
)==0
assert s.simplify(
    s.expand(root_pair_poly(1)*root_pair_poly(11))-fs
)==0
print('PASS: original quartic times shadow quartic equals Phi_30')
print('PASS: original roots +/-7, +/-13; shadow roots +/-1, +/-11')
print('PASS: both exact order 30, half-period antipodal')
print('PASS: original quartic irreducible over Q(phi)')
print('PASS: plane-splitting discriminant has field norm 45 (not a square)')
