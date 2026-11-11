#!/usr/bin/env python3
"""Exact finite-dimensional witness for the quaternion 5+3 bivector clock.

Requires SymPy. All expressions use exact Q(sqrt(5)) arithmetic.
Generator coefficients are transcribed from the historical golden_tick.sv in
KromeMint/prime-framework/Compute Model/Architecture/Emulation/rtl/.
"""
import sympy as s

P = (1 + s.sqrt(5))/2
I = s.eye(4)
Z3 = s.zeros(3)
ONE3 = s.eye(3)

def L(q):
    a,b,c,d=q
    return s.Matrix([[a,-b,-c,-d],[b,a,-d,c],[c,d,a,-b],[d,-c,b,a]])

def R(q):
    a,b,c,d=q
    return s.Matrix([[a,-b,-c,-d],[b,a,d,-c],[c,-d,a,b],[d,c,-b,a]])

def eq(a,b):
    return all(s.simplify(t)==0 for t in a-b)

E = [(0,1,0,0),(0,0,1,0),(0,0,0,1)]
K=[L(e) for e in E]
J=[R(e) for e in E]
g5=(-P/2, -s.Rational(1,2), (1-P)/2, 0)
g6=(s.Rational(1,2), -P/2, 0, (1-P)/2)
C=L(g5)*R(g6)

assert s.simplify(sum(x*x for x in g5)-1)==0
assert s.simplify(sum(x*x for x in g6)-1)==0
assert eq(C.T*C,I)
assert eq(C**15,-I)
assert eq(C**30,I)
for family in (K,J):
    for a in range(3):
        assert eq(family[a]**2,-I)
        for b in range(a+1,3):
            assert eq(family[a]*family[b]+family[b]*family[a],s.zeros(4))
for a in K:
    for b in J:
        assert eq(a*b,b*a)

# The matrix Frobenius product gives an exact orthonormal basis on skew forms.
def clock_on_forms(family):
    return s.Matrix.hstack(*[
        s.Matrix([s.simplify(s.trace((-family[k])*(C.T*form*C))/4)
                  for k in range(3)]) for form in family
    ])

left=clock_on_forms(K)
right=clock_on_forms(J)

assert eq(left.T*left,ONE3) and eq(right.T*right,ONE3)
assert eq(left**5,ONE3) and eq(right**3,ONE3)
assert not eq(left,ONE3) and not eq(right,ONE3)
assert s.simplify(left.det()-1)==0
assert s.simplify(right.det()-1)==0
assert s.simplify(s.trace(left)-P)==0
assert s.simplify(s.trace(right))==0

# Hodge dual for oriented 4D with basis 0,1,2,3:
# * e01=e23, *e02=-e13, *e03=e12.
# For a bilinear form B(a,b)=a^T M b, check anti-/self-duality.
def star(M):
    N=s.zeros(4)
    def put(a,b,x):
        N[a,b]=x
        N[b,a]=-x
    put(2,3,M[0,1])
    put(1,3,-M[0,2])
    put(1,2,M[0,3])
    put(0,1,M[2,3])
    put(0,2,-M[1,3])
    put(0,3,M[1,2])
    return N
for k in K:
    assert eq(star(k),k)  # orientation chosen as 0,1,2,3
for j in J:
    assert eq(star(j),-j)
assert all(eq(C.T*star(M)*C,star(C.T*M*C)) for M in K+J)
print("PASS: exact g5/g6 carrier clock C^15=-I, C^30=I")
print("PASS: six independent skew forms split into Hodge +3/-3")
print("PASS: action on left triple order 5, trace phi")
print("PASS: action on right triple order 3, trace 0")
print("PASS: total two-form action order lcm(5,3)=15")
print("left triple matrix =",left)
print("right triple matrix=",right)
