#!/usr/bin/env python3
"""Exact A5/D5 forbidden coset-pair and clock-lag coverage verification. SymPy only."""
from itertools import permutations, combinations
from collections import Counter
from sympy import Matrix, eye, ones
P=[p for p in permutations(range(5)) if sum(p[i]>p[j] for i in range(5) for j in range(i+1,5))%2==0]
ix={p:i for i,p in enumerate(P)};e=ix[tuple(range(5))]
def mul(a,b):return ix[tuple(P[a][P[b][k]] for k in range(5))]
N=60
inv=[next(j for j in range(N) if mul(i,j)==e) for i in range(N)]
def power(a,n):
 v=e
 for _ in range(n):v=mul(v,a)
 return v
ord=[next(k for k in (1,2,3,5) if power(i,k)==e) for i in range(N)]
assert Counter(ord)=={1:1,2:15,3:20,5:24}
C5={frozenset(power(a,n) for n in range(5)) for a in range(N) if ord[a]==5}
D=sorted({frozenset(g for g in range(N) if {mul(mul(g,h),inv[g]) for h in H}==H) for H in C5},key=lambda x:tuple(sorted(x)))
assert len(D)==6 and all(len(d)==10 for d in D)
assert all(len(D[i]&D[j])==2 for i in range(6) for j in range(i+1,6))
def cos(h):return sorted({frozenset(mul(g,x) for x in h) for g in range(N)},key=lambda x:tuple(sorted(x)))
C=[cos(d) for d in D];Q=eye(6)-ones(6,6)/6
B=[Matrix(N,6,lambda a,b:int(a in C[i][b])) for i in range(6)]
for i in range(6):
 for j in range(i+1,6):
  X=B[i].T*B[j]
  assert set(X)=={0,2}
  assert all(sorted(list(X.row(k)))==[0,2,2,2,2,2] for k in range(6))
  assert all(sorted(list(X.col(k)))==[0,2,2,2,2,2] for k in range(6))
  S=ones(6,6)-X/2
  assert S*S.T==eye(6)
  assert Q*X*Q==-2*Q*S*Q
print('PASS: 15/15 coset-family pairs: five 2-ray intersections and one forbidden pair')
g=next(g for g in range(N) if ord[g]==3)
def conj(g,h):return frozenset(mul(mul(g,x),inv[g]) for x in h)
perm=[D.index(conj(inv[g],h)) for h in D]
def cycles(p):
 seen=set();out=[]
 for i in range(len(p)):
  if i not in seen:
   a=[];k=i
   while k not in seen:seen.add(k);a.append(k);k=p[k]
   out.append(a)
 return out
cy=cycles(perm);assert sorted(map(len,cy))==[3,3]
def step(i,k):
 for _ in range(k%3):i=perm[i]
 return i
lag=[0]*6
for c in cy:
 for i in c:lag[i]=next(k for k in range(3) if step(i,k)==c[0])
aligned=[step(i,lag[i]) for i in range(6)]
assert len(set(aligned))==2
assert tuple(lag)==(0,0,1,1,2,2)
print('PASS: right clock arm permutes Dic5 families in',cy)
print('PASS: ages',lag,'align to only 2 families:',aligned)
for k in range(1,7):
 for ids in combinations(range(6),k):
  rank=Matrix.hstack(*(B[i]*Q for i in ids)).rank()
  assert rank==min(5*k,25),(ids,rank)
 print('PASS:',k,'families yield rank',min(5*k,25),'for all',len(list(combinations(range(6),k))),'subsets')
print('ALL EXACT TESTS PASSED')
