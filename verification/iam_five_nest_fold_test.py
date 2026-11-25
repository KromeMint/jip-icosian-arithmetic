#!/usr/bin/env python3
"""Conditional five-step nesting experiment against native ring-clock offset census.
Requires NumPy and iam_offset_verification.py in the same directory.
The five-clock-shifts-per-scale assumption is a test hypothesis, not a derived law.
"""
import io, contextlib, runpy
from pathlib import Path
import numpy as np
source=Path(__file__).with_name('iam_offset_verification.py')
with contextlib.redirect_stdout(io.StringIO()):
 d=runpy.run_path(str(source))
Q=d['coQ'];P24=d['P24']
def J(k,j):
 return Q[k%30][j%30]-Q[j%30][k%30]
A=J(0,5);B=J(0,10)
assert np.array_equal(J(0,15),np.zeros(120,dtype=np.int64))
assert np.array_equal(J(0,20),A)
assert np.array_equal(J(0,25),B)
assert np.array_equal(J(0,-5),B)
assert np.array_equal(J(0,-10),A)
assert not np.array_equal(A,B) and not np.array_equal(A,-B)
def proj_inner(a,b):return int(a@P24@b)/24
def norm_projected_squared(v):return proj_inner(v,v)
print('nest / phase shift / L1 difference / quintet squared:')
for level in range(7):
 v=J(0,5*level)
 print(level,5*level,int(np.abs(v).sum()),norm_projected_squared(v))
print('A, B L1',int(np.abs(A).sum()),int(np.abs(B).sum()))
print('A+B, A-B L1',int(np.abs(A+B).sum()),int(np.abs(A-B).sum()))
print('quintet A squared, B squared, overlap:',
      norm_projected_squared(A),norm_projected_squared(B),proj_inner(A,B))
# Conditional geometric series with one-tenth decay and five clock phases per nest.
D=10*A+B;U=10*B+A
assert np.array_equal(D-U,9*(A-B))
print('F_down / epsilon = (10A+B)/999')
print('F_up / epsilon = (10B+A)/999')
print('(F_down-F_up)/epsilon = (A-B)/111')
print('projected squared down/epsilon:',norm_projected_squared(D)/999**2)
print('projected squared up/epsilon:',norm_projected_squared(U)/999**2)
print('projected squared difference/epsilon:',norm_projected_squared(D-U)/999**2)
print('CAUTION: these series assume 5 clock-phase shifts for each scale nest.')
print('Five-hop adjacency transport is independent of the two-sided clock.')


# Directed first moments give an independent and geometrically interpretable
# C3 offset control without group-algebra convolution.
V=d['V']; phi=d['phi']; M=d['M']; inv=d['inv']; g6=d['g6']; I=d['I']
neighbors=[i for i in range(120) if abs(V[i,0]-phi/2)<1e-8]
g=I
directions=[]
for phase in range(3):
 if phase:g=M[g,g6]
 phase_vectors=[]
 for p in neighbors:
  h=M[M[inv[g],p],g]
  v=V[h,1:]
  phase_vectors.append(v/np.linalg.norm(v))
 directions.append(np.array(phase_vectors))
for pidx in range(12):
 ps=[directions[t][pidx] for t in range(3)]
 assert max(np.linalg.norm(ps[t]-ps[(t+1)%3]) for t in range(3))>1e-5
 s=ps[0]@ps[1]
 assert abs(abs(s)-1/np.sqrt(5))<1e-9
 assert abs(ps[0]@ps[2]-s)<1e-9
 assert abs(ps[1]@ps[2]-s)<1e-9
 print('pole',pidx,'off-phase dot',round(float(s),9),'directed U-D residual',
       round(float(np.linalg.norm((ps[0]-ps[1])/np.sqrt(5))),9))
print('PASS: each of 12 pole choices has 3 distinct relative phases and dot ±1/sqrt5.')
print('C3 zero at same phase occurs also in signed first moments, independent of convolution.')
