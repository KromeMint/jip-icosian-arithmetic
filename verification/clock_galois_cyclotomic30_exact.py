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

# Exact plane-trace factorizations; no floating-point root matching.
disc=s.sqrt(3*(3-phi))
disc_shadow=s.sqrt(3*(2+phi))
tr_orig=(-phi/2+disc/2, -phi/2-disc/2)
tr_shadow=((phi-1)/2+disc_shadow/2, (phi-1)/2-disc_shadow/2)
def pair_factor(traces):
    return s.expand((x*x-traces[0]*x+1)*(x*x-traces[1]*x+1))
assert s.simplify(pair_factor(tr_orig)-f)==0
assert s.simplify(pair_factor(tr_shadow)-fs)==0
assert s.simplify(tr_orig[0]-2*s.cos(7*s.pi/15))==0
assert s.simplify(tr_orig[1]-2*s.cos(13*s.pi/15))==0
assert s.simplify(tr_shadow[0]-2*s.cos(s.pi/15))==0
assert s.simplify(tr_shadow[1]-2*s.cos(11*s.pi/15))==0
print('PASS: original quartic times shadow quartic equals Phi_30')
print('PASS: original roots +/-7, +/-13; shadow roots +/-1, +/-11')
print('PASS: both exact order 30, half-period antipodal')
print('PASS: original quartic irreducible over Q(phi)')
print('PASS: plane-splitting discriminant has field norm 45 (not a square)')
