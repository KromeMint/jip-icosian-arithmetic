#!/usr/bin/env python3
"""Exact-address IAM 120-vertex ring-clock offset census.
NumPy required. Native 2I group products identified from precise 4D coordinates.
Generator choices representative, not claimed to match committed ROM indices.
Outputs full 1800-row fixed/comoving offset census to supplied CSV filename.
"""
import argparse, csv, itertools
import numpy as np
phi=(1+5**.5)/2
V=[]
for i in range(4):
 for s in [-1,1]:
  x=np.zeros(4);x[i]=s;V.append(x)
for signs in itertools.product([-1,1],repeat=4):
 V.append(np.array(signs,dtype=float)/2)
for p in itertools.permutations(range(4)):
 if sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))%2:continue
 z=np.array([0,.5,phi/2,1/(2*phi)])[list(p)]
 ix=np.where(z!=0)[0]
 for signs in itertools.product([-1,1],repeat=3):
  v=z.copy();v[ix]*=signs;V.append(v)
V=np.array(V);N=len(V)
assert N==120 and len({tuple(np.round(v,9)) for v in V})==120

def idx(v):
 dots=V@v;m=np.argmax(dots)
 assert dots[m]>1-1e-8,(v,dots[m])
 return int(m)
I=idx(np.array([1.,0,0,0]))
NEG=np.array([idx(-v) for v in V])
def mul(a,b):
 w,x,y,z=a;u,v,s,t=b
 return np.array([w*u-x*v-y*s-z*t,w*v+x*u+y*t-z*s,w*s-x*t+y*u+z*v,w*t+x*s-y*v+z*u])
M=np.array([[idx(mul(a,b)) for b in V] for a in V])
inv=np.array([idx(np.array([v[0],-v[1],-v[2],-v[3]])) for v in V])
orders=[]
for i in range(N):
 j=I;n=0
 while True:
  j=M[j,i];n+=1
  if j==I:break
  assert n<200
 orders.append(n)
orders=np.array(orders)
g5=next(i for i,v in enumerate(V) if orders[i]==5 and abs(v[0]+phi/2)<1e-8)
g6=next(i for i,v in enumerate(V) if orders[i]==6 and abs(v[0]-.5)<1e-8)
C=np.array([M[M[g5,i],g6] for i in range(N)])
ct=np.arange(N)
for t in range(15):ct=C[ct]
assert np.array_equal(ct,NEG)
neigh=[i for i in range(N) if abs(V[i,0]-phi/2)<1e-8]
assert len(neigh)==12
pole=neigh[0];axis=V[pole].copy();axis[0]=0;axis/=np.linalg.norm(axis)
up=[];dn=[];poles=[]
for i in neigh:
 d=np.dot(V[i,1:]/np.linalg.norm(V[i,1:]),axis[1:])
 if abs(d-1/5**.5)<1e-8:up.append(i)
 elif abs(d+1/5**.5)<1e-8:dn.append(i)
 else:poles.append(i)
assert [len(up),len(dn),len(poles)]==[5,5,2]

def conv(a,b):
 out=np.zeros(N,dtype=np.int64)
 for i in np.flatnonzero(a):
  for j in np.flatnonzero(b):out[M[i,j]]+=a[i]*b[j]
 return out
def shift(s,phase):
 x=np.array(s,dtype=int)
 for _ in range(phase%30):x=C[x]
 return x
def vec(ix):return np.bincount(ix,minlength=N).astype('int64')
Us=[vec(shift(up,t)) for t in range(30)]
Ds=[vec(shift(dn,t)) for t in range(30)]
def station(t):
 q=I
 for _ in range(t%30):q=C[q]
 return q
coUs=[];coDs=[]
for t in range(30):
 ii=inv[station(t)]
 coUs.append(vec([M[ii,j] for j in shift(up,t)]))
 coDs.append(vec([M[ii,j] for j in shift(dn,t)]))
assert all(np.array_equal(coUs[t],coUs[(t+3)%30]) for t in range(30))
assert all(np.array_equal(coDs[t],coDs[(t+3)%30]) for t in range(30))
def chi5(i):
 r=V[i,0]
 return int(round(16*r**4-12*r*r+1))
P24=np.array([[chi5(M[a,inv[b]]) for b in range(N)] for a in range(N)],dtype=np.int64)
assert np.array_equal(P24@P24,24*P24)
assert np.trace(P24)==24*25
def metrics(a,b):
 d=a-b
 return (int(np.abs(d).sum()),int(np.count_nonzero(d)),int(d@P24@d))
def table(US,DS):
 Q=[[conv(US[k],DS[j]) for j in range(30)] for k in range(30)]
 A=[[metrics(Q[k][j],Q[j][k]) for j in range(30)] for k in range(30)]
 return Q,A
Q,A=table(Us,Ds);coQ,coA=table(coUs,coDs)
assert all(coA[k][j][0]==0 if (j-k)%3==0 else coA[k][j][0]>0 for k in range(30) for j in range(30))
def write(path):
 with open(path,'w',newline='') as f:
  w=csv.writer(f)
  w.writerow(['frame','k','j','phase_offset','l1_discrepancy','support','projected_norm_squared_num_over_24'])
  for label,Z in [('fixed',A),('comoving',coA)]:
   for k in range(30):
    for j in range(30):w.writerow([label,k,j,(j-k)%30,*Z[k][j]])
 print('Wrote 1800 rows:',path)
print('Representative g5, g6:',g5,g6)
print('Quintet isotypic rank:',np.trace(P24)//24)
print('Comoving discrepancy phase offsets 0,1,2:',[coA[0][j][0] for j in range(3)])
print('Fixed-frame offset-1 L1 by tick:',[A[n][(n+1)%30][0] for n in range(30)])
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--output',default='all_offsets.csv')
 write(p.parse_args().output)
