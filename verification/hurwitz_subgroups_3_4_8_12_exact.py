#!/usr/bin/env python3
"""Exact subgroup/coset and binary-cut witness for the 24 Hurwitz core.
Requires Python stdlib only. Uses exact rational quaternions, no tolerances.
Source context: original/shadow H6 seam-agreement audit; 2026-11-11.
"""
from fractions import Fraction as F
from itertools import product
from collections import Counter
one=(F(1),F(0),F(0),F(0))
i=(F(0),F(1),F(0),F(0));j=(F(0),F(0),F(1),F(0));k=(F(0),F(0),F(0),F(1))
h=(F(1,2),)*4
def mul(u,v):
 a,b,c,d=u;e,f,g,t=v
 return (a*e-b*f-c*g-d*t,a*f+b*e+c*t-d*g,
         a*g-b*t+c*e+d*f,a*t+b*g-c*f+d*e)
def inv(q):return (q[0],-q[1],-q[2],-q[3])
def negative(q):return tuple(-a for a in q)
def power(q,n):
 x=one
 for _ in range(n):x=mul(x,q)
 return x
def subgroup(gens):
 s={one};front=[one]
 while front:
  q=front.pop()
  for g in gens:
   for x in (mul(q,g),mul(g,q)):
    if x not in s:s.add(x);front.append(x)
 return frozenset(s)
def cosets(H):
 return {frozenset(mul(q,x) for x in H) for q in core}
core=set()
for axis in range(4):
 for sign in (-1,1):
  core.add(tuple(F(sign) if idx==axis else F(0) for idx in range(4)))
core.update(tuple(F(t,2) for t in signs) for signs in product((-1,1),repeat=4))
assert len(core)==24
assert all(mul(a,b) in core for a in core for b in core)
groups={subgroup([a]) for a in core}
groups|={subgroup([a,b]) for a in core for b in core}
assert dict(Counter(len(G) for G in groups))=={1:1,2:1,3:4,4:3,6:4,8:1,24:1}
H3=subgroup([power(h,2)]);H4=subgroup([i]);H6=subgroup([h]);Q8=subgroup([i,j])
assert len(H3)==3 and len(H4)==4 and len(H6)==6 and len(Q8)==8
assert all({mul(mul(g,q),inv(g)) for q in Q8}==set(Q8) for g in core)
rows={'1':H6,'i':frozenset(mul(i,q) for q in H6),
      'j':frozenset(mul(j,q) for q in H6),
      'k':frozenset(mul(k,q) for q in H6)}
assert set().union(*rows.values())==core
assert all(not a&b for x,a in rows.items() for y,b in rows.items() if x!=y)
H3cos=cosets(H3);H4cos=cosets(H4)
assert len(H3cos)==8 and len(H4cos)==6
for row in rows.values():
 triples=[T for T in H3cos if T<=row]
 assert len(triples)==2 and set(map(negative,triples[0]))==set(triples[1])
assert Counter(len(row&Q) for row in rows.values() for Q in H4cos)=={2:12,0:12}
Q8cos=[Q8,frozenset(mul(h,q) for q in Q8),frozenset(mul(power(h,2),q) for q in Q8)]
assert len(set(Q8cos))==3 and set(Q8cos)==cosets(Q8)
assert all(len(row&Q)==2 and all(negative(q) in row&Q for q in row&Q)
           for row in rows.values() for Q in Q8cos)
cuts={}
for t in ('i','j','k'):
 A=rows['1']|rows[t]
 B=frozenset(core-A)
 assert len(A)==len(B)==12
 assert all(len(A&Q)==len(B&Q)==4 for Q in Q8cos)
 cuts[t]=(A,B)
assert len({frozenset((A,B)) for A,B in cuts.values()})==3
def chi(t,q):return 1 if q in cuts[t][0] else -1
assert all(sum(chi(t,q) for q in core)==0 for t in ('i','j','k'))
assert all(sum(chi(t,q)*chi(u,q) for q in core)==(24 if t==u else 0)
           for t in ('i','j','k') for u in ('i','j','k'))
assert all(chi('i',q)*chi('j',q)==chi('k',q) for q in core)
for g,sgns in [(i,(1,-1,-1)),(j,(-1,1,-1)),(k,(-1,-1,1))]:
 assert all(tuple(chi(t,mul(g,q)) for t in ('i','j','k'))==
            tuple(sign*chi(t,q) for sign,t in zip(sgns,('i','j','k')))
            for q in core)
assert all((chi('i',mul(h,q)),chi('j',mul(h,q)),chi('k',mul(h,q)))==
           (chi('k',q),chi('i',q),chi('j',q)) for q in core)
assert {tuple(chi(t,q) for t in ('i','j','k')) for q in core}=={
 (1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)}
print('PASS complete subgroup census: {1:1,2:1,3:4,4:3,6:4,8:1,24:1}')
print('PASS 8 triples, 6 quadruples, 3 octets, and 3 balanced 12+12 cuts')
print('PASS no subgroup of order 12; all 4x3 H6/Q8 intersections antipodal pairs')
print('PASS three orthogonal binary cuts, chi_i*chi_j=chi_k')
print('PASS left Q8 sign flips and left h cyclic permutation of the three cuts')

# 24 Hurwitz group acts on four six-vertex classes via A4, not a 12-subgroup.
labels=('1','i','j','k')
action={}
for g in core:
 action[g]=tuple(labels.index(next(t for t,B in rows.items()
                if frozenset(mul(g,x) for x in rows[src])==B))
                for src in labels)
assert len(set(action.values()))==12
assert {g for g,perm in action.items() if perm==(0,1,2,3)}=={one,negative(one)}
assert all(sum(perm[a]>perm[b] for a in range(4)
               for b in range(a+1,4))%2==0 for perm in action.values())
print('PASS quotient action on 4 H6 classes is A4, kernel {+1,-1}')
