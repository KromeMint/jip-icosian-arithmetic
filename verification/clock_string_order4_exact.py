#!/usr/bin/env python3
"""Rebuilt exact fourth-order native Golden clock String certificate.
Replaces unbounded symbolic matrix-power expansion with exact Q(phi) pairs.
Original historical source blob: b980641a99632c59840277b45278cab4d8f692bf.
"""
from fractions import Fraction as F
from itertools import permutations
import sympy as sp

def g(a=0,b=0):return (F(a),F(b))
def add(a,b):return (a[0]+b[0],a[1]+b[1])
def neg(a):return (-a[0],-a[1])
def sub(a,b):return add(a,neg(b))
def mul(a,b):return (a[0]*b[0]+a[1]*b[1],a[0]*b[1]+a[1]*b[0]+a[1]*b[1])
def sigma(a):return (a[0]+a[1],-a[1])
Z=g(); ONE=g(1); PHI=g(0,1); PSI=g(1,-1)
def qmul(a,b):
 w,x,y,z=a;W,X,Y,T=b
 return (sub(sub(sub(mul(w,W),mul(x,X)),mul(y,Y)),mul(z,T)),
         add(add(sub(mul(w,X),mul(z,Y)),mul(x,W)),mul(y,T)),
         add(sub(add(mul(w,Y),mul(y,W)),mul(x,T)),mul(z,X)),
         add(sub(add(mul(w,T),mul(x,Y)),mul(y,X)),mul(z,W)))
A=(g(0,-F(1,2)),g(-F(1,2)),g(F(1,2),-F(1,2)),Z)
B=(g(F(1,2)),g(0,-F(1,2)),Z,g(F(1,2),-F(1,2)))
def tick(v):return qmul(qmul(A,v),B)
N=4
I=tuple(tuple(ONE if i==j else Z for j in range(N)) for i in range(N))
E=tuple(tuple(Z for j in range(N)) for i in range(N))
def madd(a,b):return tuple(tuple(add(a[i][j],b[i][j]) for j in range(N)) for i in range(N))
def mneg(a):return tuple(tuple(neg(x) for x in row) for row in a)
def mscalar(a,x):return tuple(tuple(mul(x,v) for v in row) for row in a)
def sumg(seq):
 v=Z
 for x in seq:v=add(v,x)
 return v
def mm(a,b):
 return tuple(tuple(sumg(mul(a[i][k],b[k][j]) for k in range(N)) for j in range(N)) for i in range(N))
def mpow(m,n):
 out=I
 while n:
  if n%2:out=mm(out,m)
  m=mm(m,m);n//=2
 return out
def mv(m,v):return tuple(sumg(mul(m[i][j],v[j]) for j in range(N)) for i in range(N))
def vadd(a,b):return tuple(add(x,y) for x,y in zip(a,b))
def vscalar(a,k):return tuple(mul(x,k) for x in a)
def det(a):
 out=Z
 for p in permutations(range(N)):
  odd=sum(p[i]>p[j] for i in range(N) for j in range(i+1,N))%2
  t=ONE
  for i in range(N):t=mul(t,a[i][p[i]])
  out=add(out,neg(t) if odd else t)
 return out

def check():
 bases=[tuple(ONE if i==j else Z for i in range(N)) for j in range(N)]
 C=tuple(tuple(tick(bases[j])[i] for j in range(N)) for i in range(N))
 Cs=tuple(tuple(sigma(x) for x in row) for row in C)
 def poly4(m,x):
  m2=mm(m,m);m3=mm(m2,m);m4=mm(m3,m)
  return madd(madd(m4,mscalar(madd(madd(m3,m2),m),x)),I)
 assert poly4(C,PHI)==E and poly4(Cs,PSI)==E
 print("PASS original and shadow native golden matrix quartics")
 assert mpow(C,15)==mneg(I) and mpow(C,30)==I
 assert mpow(Cs,15)==mneg(I) and mpow(Cs,30)==I
 print("PASS 15-step antipode and exact 30-step clock closure")
 x=sp.symbols("x");phi=(1+sp.sqrt(5))/2
 f=x**4+phi*(x**3+x**2+x)+1
 factors=sp.factor_list(f,extension=sp.sqrt(5))[1]
 assert len(factors)==1 and factors[0][1]==1 and sp.degree(factors[0][0],x)==4
 assert sp.simplify(sp.expand(f*(x**4+(1-phi)*(x**3+x**2+x)+1))-sp.cyclotomic_poly(30,x))==0
 print("PASS original quartic irreducible over Q(phi); original times shadow Phi_30")
 seeds=[bases[0],bases[1],vadd(bases[0],bases[1]),
        vadd(vadd(bases[0],vscalar(bases[1],PHI)),bases[2])]
 for seed in seeds:
  states=[seed]
  for _ in range(34):states.append(mv(C,states[-1]))
  K=tuple(tuple(states[j][i] for j in range(4)) for i in range(4))
  assert det(K)!=Z
  for n in range(31):
   lhs=vadd(states[n+4],vadd(vscalar(vadd(vadd(states[n+3],states[n+2]),states[n+1]),PHI),states[n]))
   assert lhs==(Z,)*4
 print("PASS four sampled nonzero cyclic seeds and 31 exact recurrence positions each")
 print("ALL REBUILT ORDER-4 CLOCK TESTS PASSED")
if __name__=="__main__":check()
