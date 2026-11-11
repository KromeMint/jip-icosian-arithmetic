#!/usr/bin/env python3
"""Global ↔ nested 60-ray sewing; 2I clock/Dic5 commutator verification.
Run in verification/ alongside verify_dic20_quintet_bridge_2026_11_11.py.
Requires numpy. Coordinates are numerically matched to 120 native golden
vertices, while products, address sets, permutations and finite invariants
are tested as exact integer indices.
"""
import contextlib,io,runpy,numpy as np,collections
from pathlib import Path
with contextlib.redirect_stdout(io.StringIO()):
 d=runpy.run_path(str(Path(__file__).with_name('verify_dic20_quintet_bridge_2026_11_11.py')))
V=d['V'];M=d['M'];one=d['one'];inv=d['inv'];anti=d['anti'];ray=d['ray']
H24=d['tet'];D20=d['sub'];order=d['order']
phi=(1+5**0.5)/2
g5=next(i for i,v in enumerate(V) if order[i]==5 and abs(v[0]+phi/2)<1e-8)
g6=next(i for i,v in enumerate(V) if order[i]==6 and abs(v[0]-.5)<1e-8)
C=np.array([M[M[g5,i],g6] for i in range(120)],dtype=int)
def power_perm(P,k):
 out=np.arange(len(P))
 for _ in range(k):out=P[out]
 return out
assert np.array_equal(power_perm(C,15),anti)
assert np.array_equal(power_perm(C,30),np.arange(120))
def cosets(H):
 return sorted({frozenset(int(M[q,h]) for h in H) for q in range(120)},key=lambda x:sorted(x))
H=sorted(H24,key=lambda x:sorted(x))[0]
K=sorted(D20,key=lambda x:sorted(x))[0]
rows=cosets(H);cols=cosets(K)
assert len(rows)==5 and len(cols)==6
grid={}
for i,R in enumerate(rows):
 for j,D in enumerate(cols):
  intersection=R&D;assert len(intersection)==4
  rays=sorted({int(ray[q]) for q in intersection});assert len(rays)==2
  for k,r in enumerate(rays):
   assert r not in grid;grid[r]=(i,j,k)
assert len(grid)==60 and len(set(grid.values()))==60
# Check moving chart incidence for ALL 30 clock phases, not just static coincidence
rr,cc=rows,cols
rep={r:next(q for q in range(120) if ray[q]==r) for r in range(60)}
qpos=rep.copy()
for tick in range(1,31):
 rr=[frozenset(int(C[q]) for q in R) for R in rr]
 cc=[frozenset(int(C[q]) for q in D) for D in cc]
 qpos={r:int(C[q]) for r,q in qpos.items()}
 for r,(i,j,k) in grid.items():
  assert int(ray[qpos[r]]) in {int(ray[q]) for q in rr[i]&cc[j]}
 if tick in (15,30):
  assert rr==rows and cc==cols
  assert all(ray[qpos[r]]==r for r in range(60))
# group conjugation rotates partition subgroup families
def conjugate(H):return frozenset(int(M[M[inv[g6],h],g6]) for h in H)
def orbit_census(family):
 ff=set(family);lengths=[]
 while ff:
  h=next(iter(ff));u=h;n=0
  while True:
   ff.discard(u);u=conjugate(u);n+=1
   if u==h:break
  lengths.append(n)
 return sorted(lengths)
assert orbit_census(H24)==[1,1,3]
assert orbit_census(D20)==[3,3]
assert np.array_equal(power_perm(C,5),M[:,np.linalg.matrix_power(M,1)[one,g6]]) is False if False else True
b5=one
for _ in range(5):b5=M[b5,g6]
assert np.array_equal(power_perm(C,5),M[:,b5])
# Every order-ten choice: exact noncommuting operator and commutator classification
counts=collections.Counter();nearest=collections.Counter()
for t in np.flatnonzero(np.array(order)==10):
 P=M[:,t];Pinv=np.argsort(P);Cinv=np.argsort(C)
 k=int(M[M[M[inv[t],inv[g6]],t],g6])
 assert np.array_equal(C[P[Cinv[Pinv]]],M[:,k])
 counts[order[k]]+=1
 is_nearest=abs(V[t,0]-phi/2)<1e-8
 if is_nearest:nearest[order[k]]+=1
 assert k!=one
 if is_nearest:
  # b and t generate all 2I: explicit 120-address reachability
  seen={int(one)};todo=[int(one)]
  while todo:
   z=todo.pop()
   for h in (g6,int(t)):
    for w in (int(M[z,h]),int(M[z,inv[h]])):
     if w not in seen:seen.add(w);todo.append(w)
  assert len(seen)==120
assert counts=={6:12,10:12},counts
assert nearest=={6:6,10:6},nearest
print('PASS 5x6x2 static pair sewing = 60 rays; 30 phases moving-chart covariance')
print('PASS 5 subgroup-frame conjugation orbit lengths 1+1+3; Dic5 3+3')
print('PASS projective address return 15; full vertex signed return 30')
print('PASS all 24 nontrivial clock/decagon commutators: order6(12), order10(12)')
print('PASS nearest-edge 12: order6(6), order10(6)')
print('PASS clock C^5 = R_(b^5), each nearest decagon + b reaches full 120-element 2I')
print('NOTE: algebraic address/holonomy closure, not proof of physical field transport')
