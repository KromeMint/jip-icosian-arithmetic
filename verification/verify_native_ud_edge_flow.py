#!/usr/bin/env python3
"""Native 2I ring edge-flow / curl / adjacent-receiver / clock-covariance audit.
Requires NumPy. Run: python3 verification/verify_native_ud_edge_flow.py
This constructs a *candidate* field, NOT the unproved physical IAM connection.
"""
from itertools import permutations,product
from collections import Counter
import numpy as np

PHI=(1+5**.5)/2; c=PHI/2
V=[]
for k in range(4):
 for sign in (-1,1):
  v=np.zeros(4);v[k]=sign;V.append(v)
V.extend(np.array(s,dtype=float)/2 for s in product((-1,1),repeat=4))
for p in permutations(range(4)):
 if sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))%2:continue
 x=np.array([0,.5,PHI/2,1/(2*PHI)])[list(p)]
 ix=np.flatnonzero(x)
 for signs in product((-1,1),repeat=3):
  v=x.copy();v[ix]*=signs;V.append(v)
V=np.array(V);N=len(V)
assert N==120
def index(x):
 k=int(np.argmax(V@x));assert (V@x)[k]>1-1e-8;return k
def mul(a,b):
 w,x,y,z=a;u,v,s,t=b
 return np.array((w*u-x*v-y*s-z*t,w*v+x*u+y*t-z*s,w*s-x*t+y*u+z*v,w*t+x*s-y*v+z*u))
def inv(a):return a*np.array([1,-1,-1,-1])
adj=[set(int(j) for j in np.flatnonzero(abs(V@V[i]-c)<1e-8)) for i in range(N)]
assert all(len(A)==12 for A in adj)
edges=[(i,j) for i in range(N) for j in adj[i] if i<j]
faces=[(i,j,k) for i in range(N) for j in adj[i] if i<j for k in adj[i]&adj[j] if j<k]
assert (len(edges),len(faces))==(720,1200)
root=index(np.array([1.,0,0,0]))
H=sorted(adj[root])
labels={}
invaddr=[index(-q) for q in V]
for h in H:
 pole=[index(mul(q,V[h])) for q in V]
 F={}
 for q in range(N):
  a=(V[pole[q]]-c*V[q])/np.sqrt(1-c*c)
  for r in adj[q]:
   v=(V[r]-c*V[q])/np.sqrt(1-c*c)
   s=float(a@v)
   F[q,r]=0 if abs(s)>.999999 else int(round(s*np.sqrt(5)))
  assert Counter(F[q,r] for r in adj[q])=={-1:5,0:2,1:5}
 assert all(F[q,r]==-F[r,q] for q,r in edges)
 assert all(sum(F[q,r] for r in adj[q])==0 for q in range(N))
 assert Counter(F[i,j]+F[j,k]+F[k,i] for i,j,k in faces)=={-2:300,-1:300,1:300,2:300}
 assert all(F[q,r]==F[invaddr[q],invaddr[r]] for q,r in edges)
 for q,r in edges:
  common=adj[q]&adj[r]
  assert len(common)==5
  readings=tuple(sorted((F[q,x],F[r,x]) for x in common))
  assert sum(a+b for a,b in readings)==0
 labels[h]=F
print('PASS all 12 h: 120 nodes, 720 signed edges, 1200 triangular curls')
print('PASS for every h: 5 + / 5 - / 2 zero per vertex, antisymmetry, divergence zero')
print('PASS all h: face curl counts -2,-1,+1,+2 each 300')
print('PASS all 12*720 shared receiving pentagons: aggregate signed input zero')

matrix=np.array([[labels[h][q,r] for q,r in edges] for h in H],dtype=int)
gram=matrix@matrix.T
assert all(gram[i,i]==600 for i in range(12))
assert sorted(gram[i,j] for i in range(12) for j in range(i+1,12))==[-600]*6+[0]*60
assert np.linalg.matrix_rank(matrix)==6
assert np.max(np.abs(gram@gram-1200*gram))==0
print('PASS 12 signed flow vectors = six orthogonal pairs ±; exact Gram²=1200 Gram, rank six')

# Representative order-five and order-six two-sided clock; not hardware ROM IDs.
order={}
for i in range(N):
 x=root;n=0
 while True:
  x=index(mul(V[x],V[i]));n+=1
  if x==root:break
  assert n<=120
 order[i]=n
g5=next(i for i in range(N) if order[i]==5 and abs(V[i,0]+PHI/2)<1e-8)
g6=next(i for i in range(N) if order[i]==6 and abs(V[i,0]-.5)<1e-8)
C=[index(mul(mul(V[g5],q),V[g6])) for q in V]
def c_h(h):return index(mul(mul(inv(V[g6]),V[h]),V[g6]))
orbits=set()
for h in H:
 j=c_h(h);k=c_h(j)
 assert len({h,j,k})==3 and c_h(k)==h
 assert j in H and k in H
 orbits.add(tuple(sorted((h,j,k))))
 for q in range(N):
  for r in adj[q]:
   assert labels[h][q,r]==labels[j][C[q],C[r]]
assert len(orbits)==4
print('PASS 17,280 edge-flow clock covariance tests; 12 pole generators form four 3-cycles')
print('C3 orbits (this script local indices):',sorted(orbits))
print('STATUS: defines mathematically valid typed edge-flow candidates; no physical IAM transport selected.')
