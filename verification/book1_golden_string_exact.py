#!/usr/bin/env python3
"""Exact foundational witnesses for Book I Part A; standard library only.

Uses Z[phi] integer-lane arithmetic and integer/dyadic quaternion operations.
No approximate floats, normalization to fitted targets, or imported physics.
"""
from math import comb
from dataclasses import dataclass

@dataclass(frozen=True)
class G:
    a: int
    b: int = 0

    def __add__(self, other):
        return G(self.a + other.a, self.b + other.b)

    def __neg__(self):
        return G(-self.a, -self.b)

    def __sub__(self, other):
        return self + (-other)

    def __mul__(self, other):
        return G(self.a*other.a + self.b*other.b,
                 self.a*other.b + self.b*other.a + self.b*other.b)

    def sigma(self):
        return G(self.a+self.b, -self.b)

    def norm(self):
        return (self*self.sigma()).a

    def phi(self):
        return G(self.b,self.a+self.b)

    def inverse_phi(self):
        return G(self.b-self.a,self.a)

Z=G(0)
I=G(1)
P=G(0,1)
PSI=G(1,-1)

def difference(s):
    return [s[i+1]-s[i] for i in range(len(s)-1)]

def tuned(s,r):
    return [s[i+1]-r*s[i] for i in range(len(s)-1)]

def anchor_reconstruct(c,n):
    v=Z
    for j,x in enumerate(c):
        if j<=n:
            v=v+G(comb(n,j))*x
    return v

def gpows(n):
    v=I
    for _ in range(n):
        v=v*P
    return v

def qmul(x,y):
    a,b,c,d=x
    e,f,g,h=y
    return (a*e-b*f-c*g-d*h,
            a*f+b*e+c*h-d*g,
            a*g-b*h+c*e+d*f,
            a*h+b*g-c*f+d*e)

def test_golden():
    assert P*P==G(1,1)
    assert P*PSI==G(-1)
    assert P.phi()==G(1,1)
    for a in range(-4,5):
        for b in range(-4,5):
            x=G(a,b)
            assert x.phi().inverse_phi()==x
            assert x.sigma().sigma()==x
            assert (x*x.sigma())==G(x.norm())
            for c in range(-3,4):
                for d in range(-3,4):
                    y=G(c,d)
                    assert (x*y).sigma()==x.sigma()*y.sigma()
                    assert (x*y).norm()==x.norm()*y.norm()
    assert [gpows(n) for n in range(7)]==[
        G(1),G(0,1),G(1,1),G(1,2),G(2,3),G(3,5),G(5,8)]
    print("PASS golden lanes, Galois, norm, phi/inverse-phi, power Fibonacci register")

def test_strings():
    seq=[G(n*n,n*n+n) for n in range(9)] # (1+phi)n^2 + phi n
    assert seq[:4]==[G(0),G(1,2),G(4,6),G(9,12)]
    d1=difference(seq)
    d2=difference(d1)
    d3=difference(d2)
    assert set(d2)=={G(2,2)}
    assert set(d3)=={Z}
    anchors=[seq[0],d1[0],d2[0]]
    for n in range(9):
        assert anchor_reconstruct(anchors,n)==seq[n]
    for k in range(9):
        a=[G(n**k) for n in range(k+4)]
        for _ in range(k):
            a=difference(a)
        assert set(a)=={G(__import__('math').factorial(k))}
        assert set(difference(a))=={Z}
    polygeom=[G(n+1)*gpows(n) for n in range(10)]
    t1=tuned(polygeom,P)
    assert t1==[gpows(n+1) for n in range(9)]
    assert set(tuned(t1,P))=={Z}
    fib=[G(0),G(1)]
    for _ in range(10): fib.append(fib[-1]+fib[-2])
    for i in range(len(fib)-2):
        assert fib[i+2]-fib[i+1]-fib[i]==Z
    # D_phi D_psi = E^2-E-1 on every golden-valued string.
    assert tuned(tuned(seq,P),PSI)==[
        seq[i+2]-seq[i+1]-seq[i] for i in range(len(seq)-2)]
    print("PASS root/terminator/ghost, golden reconstruction, tuned strings and recurrence")

def test_quaternion():
    # Work with numerator G lanes /2^s; multiplying numerators adds dyadic exponents.
    numerator=(I,-I,-I,-I)
    power=(I,Z,Z,Z)
    for n in range(1,7):
        power=qmul(power,numerator)
        if n==3:
            assert power==(G(-8),Z,Z,Z)
        if n==6:
            assert power==(G(64),Z,Z,Z)
    # Ordered quaternion product has a nontrivial commutator.
    qi=(Z,I,Z,Z)
    qj=(Z,Z,I,Z)
    qk=(Z,Z,Z,I)
    assert qmul(qi,qj)==qk
    assert qmul(qj,qi)==tuple(-x for x in qk)
    assert qmul(qmul(qmul(qi,qj),tuple(-x for x in qi)),
                tuple(-x for x in qj))==(-I,Z,Z,Z)
    # Discrete product identity for noncommutative quaternion strings.
    p=[qi,qj,qk]
    q=[qj,qk,qi]
    for i in range(2):
        lhs=tuple(x-y for x,y in zip(qmul(p[i+1],q[i+1]),qmul(p[i],q[i])))
        dp=tuple(x-y for x,y in zip(p[i+1],p[i]))
        dq=tuple(x-y for x,y in zip(q[i+1],q[i]))
        rhs=tuple(x+y for x,y in zip(qmul(dp,q[i]),qmul(p[i+1],dq)))
        assert lhs==rhs
    print("PASS exact quaternion six-cycle, noncommutativity and discrete product rule")

if __name__=="__main__":
    test_golden()
    test_strings()
    test_quaternion()
    print("ALL NATIVE BOOK I PART A CHECKS PASSED")
