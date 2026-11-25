#!/usr/bin/env python3
"""Symbolic R26/R40 invariant tests. These do not predict physical rest masses."""
from sympy import sqrt, simplify, Rational, sin, pi, sympify
phi=(1+sqrt(5))/2
sigma=lambda x:simplify(sympify(x).subs(sqrt(5),-sqrt(5)))
# The A5 matter irreps have these twelve-neighbour character eigenvalues.
lam={'1':12,'3':4*phi,'3prime':-4/phi,'5':0}
expected={'1':12,'3':4,'3prime':4,'5':0}
for label,x in lam.items():
    x=simplify(x)
    assert simplify(abs(x*sigma(x))-expected[label]**2)==0
    print(label,'lambda',x,'sigma',sigma(x),'model invariant',expected[label])
assert simplify(sin(2*pi/5)/sin(pi/5)-phi)==0
assert simplify(sin(5*pi/5)/sin(pi/5))==0
tau=lambda x:simplify(Rational(1)/(1-x/Rational(12)))
assert simplify(tau(6*phi)-2*phi**2)==0
assert tau(0)==1
for label,x in lam.items():
    if label=='1': continue  # conserved mode, formal tau=+infinity
    t=tau(x); xrec=simplify(12*(1-1/t))
    assert simplify(xrec-x)==0
    assert simplify(xrec*sigma(xrec)-x*sigma(x))==0
# Historically printed general pair law d²/(d²-d-1) fails on d=4,5,6.
assert tau(3)==Rational(4,3)
assert tau(3)**2==Rational(16,9)!=Rational(16,11)
assert tau(0)**2==1 and tau(0)**2!=Rational(25,19)
assert tau(-2)**2==Rational(36,49)!=Rational(36,29)
print('PASS: exact model mass invariant (12,4,4,0), tau2=2phi², tau5=1')
print('PASS: counterexamples to unrestricted R40 pair law for d4,d5,d6')
