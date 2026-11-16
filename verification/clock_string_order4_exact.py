#!/usr/bin/env python3
"""Exact proof of the 4th-order native Golden clock String recurrence.

RTL source: KromeMint/prime-framework/Compute Model/Architecture/
Emulation/rtl/golden_tick.sv. SymPy only; exact Q(phi) arithmetic.
"""
import sympy as s
phi=(1+s.sqrt(5))/2
I=s.eye(4)
def L(q):
    a,b,c,d=q
    return s.Matrix([[a,-b,-c,-d],[b,a,-d,c],[c,d,a,-b],[d,-c,b,a]])
def R(q):
    a,b,c,d=q
    return s.Matrix([[a,-b,-c,-d],[b,a,d,-c],[c,-d,a,b],[d,c,-b,a]])
def z(M):
    return all(s.simplify(t)==0 for t in M)
a=(-phi/2,-s.Rational(1,2),(1-phi)/2,0)
b=(s.Rational(1,2),-phi/2,0,(1-phi)/2)
C=L(a)*R(b)
Cs=C.applyfunc(lambda e:s.simplify(e.xreplace({s.sqrt(5):-s.sqrt(5)})))
assert z(C**4+phi*(C**3+C**2+C)+I)
assert z(Cs**4+(1-phi)*(Cs**3+Cs**2+Cs)+I)
assert z(C**15+I) and z(C**30-I)
assert z(Cs**15+I) and z(Cs**30-I)
# Quartic is irreducible over Q(phi), hence every nonzero vector is cyclic.
x=s.symbols('x')
f=x**4+phi*(x**3+x**2+x)+1
fac=s.factor_list(f,extension=s.sqrt(5))[1]
assert len(fac)==1 and fac[0][1]==1 and s.degree(fac[0][0],x)==4
for seed in [s.Matrix([1,0,0,0]),s.Matrix([0,1,0,0]),
             s.Matrix([1,1,0,0]),s.Matrix([1,phi,1,0])]:
    K=s.Matrix.hstack(seed,C*seed,C**2*seed,C**3*seed)
    assert s.simplify(K.det())!=0
    states=[C**n*seed for n in range(35)]
    for n in range(31):
        assert z(states[n+4]+phi*(states[n+3]+states[n+2]+states[n+1])+states[n])
# Over Q, the two quartics combine to the primitive 30th cyclotomic polynomial.
assert s.simplify(s.expand(
    f*(x**4+(1-phi)*(x**3+x**2+x)+1))-s.cyclotomic_poly(30,x))==0
print('PASS: original and shadow exact fourth-order Golden String recurrence')
print('PASS: quartic irreducible and all sampled nonzero initial states cyclic')
print('PASS: 30-step closure with four-state recurrence, no fitted parameter')
print('PASS: paired order-eight integer cyclotomic recurrence')
