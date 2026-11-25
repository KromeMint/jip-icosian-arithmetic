#!/usr/bin/env python3
"""Exhaustive 600-cell fold audit: 43,200 source/receiver/axis cases,
plus 1,440 ten-ring collective fold operators. Requires numpy.
Round-three-sphere parallel transport is a GEOMETRIC CONTROL, not yet IAM's
specified physical/arbiter connection. Run from repository root:
python3 verification/verify_fold_golden_modes_2026_11_11.py
"""
import contextlib,io,runpy,math,collections
from pathlib import Path
import numpy as np
with contextlib.redirect_stdout(io.StringIO()):
 d=runpy.run_path(str(Path(__file__).with_name('iam_offset_verification.py')))
V=d['V'];phi=d['phi'];c=phi/2;N=len(V);E=np.eye(4)
adj=[set(map(int,np.flatnonzero(np.abs(V@V[x]-c)<1e-9))) for x in range(N)]
assert N==120 and sum(map(len,adj))//2==720
def tan(x,y):return (V[y]-c*V[x])/math.sqrt(1-c*c)
def F(a,P):return 2*np.outer(a,a)-P
count=collections.Counter();maximum=0.;cases=0
for q in range(N):
 for r in adj[q]:
  if r<=q:continue
  com=adj[q]&adj[r]
  assert len(com)==5
  for x in com:
   u=-tan(x,q);v=-tan(x,r)
   assert abs(u@v-1/math.sqrt(5))<1e-9
   s=(u+v)/np.linalg.norm(u+v);t=(u-v)/np.linalg.norm(u-v)
   assert abs(s@t)<1e-9
   assert abs(np.linalg.norm(u+v)/np.linalg.norm(u-v)-phi)<1e-9
   for y in adj[x]:
    a=tan(x,y);ps=a@s;pd=a@t
    FS=F(a,E)@s;FD=F(a,E)@t
    ss=s@FS;dd=t@FD;sd=s@FD
    assert abs(FS@FD)<1e-9 and abs(FS@FS-1)<1e-9
    assert np.linalg.norm(F(a,E)@FS-s)<1e-9
    if abs(ps)<1e-9:
     typ='S_eigen_minus__D_leaks'
     assert abs(ss+1)<1e-9 and abs(dd-1/math.sqrt(5))<1e-9 and abs(sd)<1e-9
    elif abs(pd)<1e-9:
     typ='D_eigen_minus__S_leaks'
     assert abs(dd+1)<1e-9 and abs(ss+1/math.sqrt(5))<1e-9 and abs(sd)<1e-9
    else:
     typ='in_plane_golden_mix'
     assert abs(abs(ss)-1/math.sqrt(5))<1e-9
     assert abs(abs(dd)-1/math.sqrt(5))<1e-9
     assert abs(abs(sd)-2/math.sqrt(5))<1e-9
     assert abs(ps*ps+pd*pd-1)<1e-9
    count[typ]+=1;cases+=1
   # TWO distinct five-hop folds through source directions yield 3-4-5 rotation.
   P=E-np.outer(V[x],V[x])
   H=F(u,P)@F(v,P)
   aa=s@H@s;ab=s@H@t;ba=t@H@s;bb=t@H@t
   assert abs(aa+3/5)<1e-9 and abs(bb+3/5)<1e-9
   assert abs(abs(ab)-4/5)<1e-9 and abs(ab+ba)<1e-9
assert cases==43200 and list(sorted(count.values()))==[14400]*3,count
# For each vertex and choice of pole, the link's 12 axes are an icosahedral 2-design.
for x in range(N):
 P=E-np.outer(V[x],V[x])
 directions={y:tan(x,y) for y in adj[x]}
 moment=sum((np.outer(a,a) for a in directions.values()),np.zeros((4,4)))
 assert np.max(np.abs(moment-4*P))<1e-9
 all_avg=sum((F(a,P) for a in directions.values()),np.zeros((4,4)))/12
 assert np.max(np.abs(all_avg+P/3))<1e-9
 for p in adj[x]:
  axis=directions[p]
  antipole=next(y for y,a in directions.items() if np.linalg.norm(a+axis)<1e-9)
  ring=[a for y,a in directions.items() if y not in (p,antipole)]
  assert len(ring)==10
  T=sum((F(a,P) for a in ring),np.zeros((4,4)))/10
  expected=-(P+2*np.outer(axis,axis))/5
  assert np.max(np.abs(T-expected))<1e-9
  assert np.linalg.norm(T@axis+3*axis/5)<1e-9
  for y in adj[x]:
   a=directions[y];w=a-(a@axis)*axis
   if np.linalg.norm(w)>1e-8:
    assert np.linalg.norm(T@w+w/5)<1e-9
print('PASS 720 adjacent pairs, 3,600 common receivers, 43,200 five-hop fold axes')
print('PASS each of 3 axis families occurs 14,400 times:',dict(count))
print('PASS golden mixing [1,2;2,-1]/sqrt5 and 3-4-5 paired-fold rotation')
print('PASS 1,440 vertex/polar-axis cases, ten-ring mean fold axial -3/5 transverse -1/5')
print('PASS 120 full-neighbor isotropic controls with response -1/3')
print('CAUTION: a chosen round-S3 connection, not empirically identified IAM field transport')
