#!/usr/bin/env python3
"""60-ray, Dic5, 24-cell, 5-isotypic bridge. Requires numpy.
Quaternion identification is numerical; incidence identities are integer-exact.
"""
import itertools as it, numpy as np
p=(1+5**.5)/2
V=[]
for j in range(4):
 for s in (-1,1):
  a=np.zeros(4);a[j]=s;V.append(a)
for z in it.product((-1,1),repeat=4):V.append(np.array(z)/2)
for t in it.permutations(range(4)):
 if sum(t[i]>t[j] for i in range(4) for j in range(i+1,4))%2:continue
 a=np.array([0,.5,p/2,1/(2*p)])[list(t)]
 for z in it.product((-1,1),repeat=3):
  b=a.copy();b[np.flatnonzero(b)]*=z;V.append(b)
V=np.array(V);assert V.shape==(120,4)
def ix(v):
 j=int(np.argmax(V@v));assert V[j]@v>1-1e-8;return j
def mul(a,b):
 x,y,z,t=V[a];u,v,w,r=V[b]
 return ix(np.array([x*u-y*v-z*w-t*r,x*v+y*u+z*r-t*w,x*w-y*r+z*u+t*v,x*r+y*w-z*v+t*u]))
M=np.array([[mul(a,b) for b in range(120)] for a in range(120)])
one=ix(np.array([1.,0,0,0]))
inv=np.array([ix(np.array([a[0],-a[1],-a[2],-a[3]])) for a in V])
anti=np.array([ix(-a) for a in V]);order=[]
for g in range(120):
 k=one;n=0
 while True:
  k=M[k,g];n+=1
  if k==one:break
 order.append(n)
ray=np.full(120,-1);reps=[]
for j in range(120):
 if ray[j]>=0:continue
 a=len(reps);ray[j]=ray[anti[j]]=a;reps.append(j)
assert len(reps)==60
X=V[reps];A=(abs(X@X.T)<1e-8).astype(np.int64);I=np.eye(60,dtype=np.int64);e=np.ones(60,dtype=np.int64)
assert A.sum()==900 and np.all(A.sum(0)==15)
assert np.array_equal(A@(A+5*I)@(A-3*I)@(A-15*I),np.zeros((60,60),dtype=np.int64))
Q=A@(A+5*I)@(15*I-A);assert np.array_equal(Q@Q,288*Q)
assert np.trace(Q)==288*25 and np.array_equal(A@Q,3*Q)
dots=X@X.T;chi=16*dots**4-12*dots**2+1
assert max(abs(Q/288-chi/12).flat)<1e-10
sub=set()
for t in range(120):
 if order[t]!=10:continue
 for s in range(120):
  if order[s]!=4 or M[M[s,t],inv[s]]!=inv[t]:continue
  H={one};todo=[one]
  while todo:
   x=todo.pop()
   for g in (s,t):
    for y in (int(M[x,g]),int(M[g,x])):
     if y not in H:H.add(y);todo.append(y)
  assert len(H)==20
  sub.add(frozenset(H))
assert len(sub)==6
D={frozenset(int(M[g,h]) for h in H) for H in sub for g in range(120)}
assert len(D)==36
base=range(24)
tet={frozenset(int(M[M[g,h],inv[g]]) for h in base) for g in range(120)}
assert len(tet)==5
C={frozenset(int(M[g,h]) for h in H) for H in tet for g in range(120)}
assert len(C)==25
def mat(supports,size,expected):
 rows=[]
 for H in supports:
  assert all(int(anti[x]) in H for x in H)
  rays={int(ray[x]) for x in H};assert len(rays)==size
  b=np.array([int(j in rays) for j in range(60)],dtype=np.int64)
  assert np.array_equal(A@b,expected(b))
  rows.append(b)
 return np.array(rows)
B=mat(D,10,lambda b:3*b+2*e)
T=mat(C,12,lambda b:3*e)
assert np.all(B@T.T==2)
assert (np.linalg.matrix_rank(B),np.linalg.matrix_rank(T),np.linalg.matrix_rank(np.vstack((B,T))))==(26,17,42)
print('PASS: 60 rays, 450 C4 orthogonality edges, 300 triangles')
print('spectrum',[(int(x),int(n)) for x,n in zip(*np.unique(np.rint(np.linalg.eigvalsh(A)),return_counts=True))])
print('PASS: Pi5=A(A+5I)(15I-A)/288; rank 25; matches character projector')
print('PASS: 36 Dic5 supports rank26 = 1+25; 25 24-cell supports rank17 = 1+16')
print('PASS: all 900 intersections four original vertices (two antipodal rays), combined rank42')
