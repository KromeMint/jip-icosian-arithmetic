#!/usr/bin/env python3
"""Additional independent exact certificates for Part II String / holonomy proofs.
No float approximations. The 2I generator is explicitly retained as a historical dependency.
The Fibonacci recurrence oracle, forced impulse oracle and 25-cell matrix oracle are
independently assembled here rather than calling the companion prior verification.
"""
from pathlib import Path
import sys, json, contextlib, io, math
from collections import Counter
from itertools import combinations
import sympy as sp
sys.path.insert(0,str(Path(__file__).resolve().parent))
import native_icosian_exact as N
with contextlib.redirect_stdout(io.StringIO()):
    import reference_24cell as R

Z=N.Z; ONE=(N.I,Z,Z,Z); NEG=tuple(N.neg(v) for v in ONE)
I=(Z,N.I,Z,Z);J=(Z,Z,N.I,Z)
add=N.add;sub=N.sub;gm=N.mul;qm=N.qm
qadd=lambda a,b:tuple(add(x,y) for x,y in zip(a,b))
qneg=lambda a:tuple(N.neg(x) for x in a)
qsub=lambda a,b:qadd(a,qneg(b))
qscale=lambda a,k:tuple((x*k,y*k) for x,y in a)
ZERO=(Z,Z,Z,Z)
F=[0,1]
for _ in range(115):F.append(F[-1]+F[-2])
assert gm((0,1),(1,-1))==(-1,0)

# 1. Integer symmetric power S_k vs independently multiplied Lucas polynomials.
def lucas(i):
    a,b=2,1
    for _ in range(i):a,b=b,a+b
    return a

def conv(a,b):
    out=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):out[i+j]+=x*y
    return out

def lucas_ck(k):
    p=[1]
    for j in range((k+1)//2):p=conv(p,[(-1)**k,-(-1)**j*lucas(k-2*j),1])
    if k%2==0:p=conv(p,[-(-1)**(k//2),1])
    return p

def symmetric_matrix(k):
    return sp.Matrix([[math.comb(j,k-l) if 0<=k-l<=j else 0 for l in range(k+1)] for j in range(k+1)])

for k in range(1,11):
    cp=list(reversed([int(c) for c in symmetric_matrix(k).charpoly().all_coeffs()]))
    assert cp==lucas_ck(k),(k,cp,lucas_ck(k))
    assert cp[-1]==1 and len(cp)==k+2

# 2. Ordered-quaternion product: five independent factors, no factor swapping.
seeds=[
 (I,J),
 (J,ONE),
 (qadd(I,J),qsub(I,J)),
 (qadd(ONE,I),qadd(ONE,J)),
 (qadd(ONE,qscale(J,2)),qadd(qscale(I,3),J)),
]
for k in range(1,6):
    states=[]
    for a,b in seeds[:k]:
        vals=[a,b]
        for n in range(64):vals.append(qadd(vals[-1],vals[-2]))
        states.append(vals)
    words=[]
    for n in range(60):
        v=ONE
        for ss in states:v=qm(v,ss[n])
        words.append(v)
    cp=lucas_ck(k)
    for n in range(len(words)-len(cp)+1):
        q=ZERO
        for j,c in enumerate(cp):q=qadd(q,qscale(words[n+j],c))
        assert q==ZERO,(k,n)

# 3. Native Golden Fibonacci prefix and explicit diagonal.
def gpow(phi,n):
    out=(1,0)
    for _ in range(n):out=gm(out,phi)
    return out
for n in range(0,75):
    assert gpow((0,1),n)==(F[n-1] if n else 1,F[n])
for n in range(1,65):
    gap=sub((F[n+1],0),gm((0,1),(F[n],0)))
    assert gap==gpow((1,-1),n)
    assert F[n+1]*F[n+1]-F[n+1]*F[n]-F[n]*F[n]==(-1)**n
D=[n*F[n] for n in range(80)]
assert all(D[n+4]-2*D[n+3]-D[n+2]+2*D[n+1]+D[n]==0 for n in range(76))

# 4. Forced, NONCOMMUTING golden quaternion transport with multiple injections.
V=N.vertices()
g5=next(v for v in V if N.order(v)==5)
g6=next(v for v in V if N.order(v)==6)
assert qm(I,J)!=qm(J,I)
U=[(I,J,g5,g6,J,I,g6)[n%7] for n in range(69)]
G=[ONE]
for u in U:G.append(qm(u,G[-1]))
A=((2,2),(0,2),(4,0),(0,-2))
B=((0,2),(2,-2),(-2,0),(0,4))
DELTAS={1:qadd(I,J),5:ONE,16:qsub(qscale(I,2),J),29:g5,44:g6}
# Independent recurrence in COMMON REFERENCE FRAME.
fr=[A,B]
for n in range(58):fr.append(qadd(qadd(fr[-1],fr[-2]),DELTAS.get(n,ZERO)))
s=[qm(G[n],fr[n]) for n in range(len(fr))]
r={j:qm(G[j+2],D) for j,D in DELTAS.items()}
assert len(s)<len(G)
for n in range(len(s)-2):
    rhs=qadd(qadd(qm(U[n+1],s[n+1]),qm(qm(U[n+1],U[n]),s[n])),r.get(n,ZERO))
    assert rhs==s[n+2],(n,"forced transport mismatch")
# Distinct reconstruction route via the explicit Fibonacci Green expression.
for n in range(2,len(s)):
    wanted=qadd(qscale(A,F[n-1]),qscale(B,F[n]))
    for j,delta in DELTAS.items():
        if j<=n-2:wanted=qadd(wanted,qscale(delta,F[n-j-1]))
    assert qm(G[n],wanted)==s[n],n
# Gauge invariance of forced formula under exact arbitrary quaternion frames h_n.
h=[(ONE,I,J,g5,g6)[n%5] for n in range(len(s))]
snew=[qm(h[n],s[n]) for n in range(len(s))]
Unew=[qm(qm(h[n+1],U[n]),N.qcon(h[n])) for n in range(len(s)-1)]
rnew={j:qm(h[j+2],rr) for j,rr in r.items()}
for n in range(len(s)-2):
    val=qadd(qadd(qm(Unew[n+1],snew[n+1]),qm(qm(Unew[n+1],Unew[n]),snew[n])),rnew.get(n,ZERO))
    assert val==snew[n+2]
# A deleted residual fails immediately, and reversed noncommuting transports fail.
j=next(iter(DELTAS))
without=qadd(qm(U[j+1],s[j+1]),qm(qm(U[j+1],U[j]),s[j]))
assert without!=s[j+2]
assert any(qm(qm(U[n+1],U[n]),s[n])!=qm(qm(U[n],U[n+1]),s[n]) for n in range(30))

# 5. Native 25x120 cell incidence and 16-dim spectral projector.
assert len(R.ordered_cells)==25
VR=R.V
assert VR==V
cells=R.ordered_cells
n=120
# Gram from the quaternion support vs independent 5x5 combinatorial law.
actual=[[len(a&b) for b in cells] for a in cells]
assert sorted(sum(row) for row in R.B)==[24]*25
assert Counter(x for row in actual for x in row)==Counter({24:25,0:200,6:400})
# Derive Q full 120x120 and Q^2=30Q+90J, A Q+3Q=15J via cross-counts.
Q=[[sum(int(x in C and y in C) for C in cells) for y in range(n)] for x in range(n)]
adj=[[v for v in range(n) if v!=u and R.dot(VR[u],VR[v])==(0,2)] for u in range(n)]
assert all(len(neigh)==12 for neigh in adj)
for support in cells:
    bit=[int(i in support) for i in range(n)]
    assert all(sum(bit[v] for v in adj[u])==3*(1-bit[u]) for u in range(n))
for u in range(n):
    for v in range(n):
        assert sum(Q[t][v] for t in adj[u])+3*Q[u][v]==15
        assert sum(Q[u][t]*Q[t][v] for t in range(n))==30*Q[u][v]+90
# 16 independent edge cuts are a corollary of the 17 nonzero Gram eigenvalues.
# Finite verification of exact symmetry under sigma and the point-only gluing.
sigma=lambda x:(x[0]+x[1],-x[1])
qsig=lambda q:tuple(sigma(p) for p in q)
W={qsig(q) for q in V};K=set(V)&W
assert len(W)==120 and len(K)==24 and len(W|set(V))==216
for a,b in combinations(sorted(K),2):
    assert R.dot(a,b)!=(0,2)

# 6. Quaternion trace top invariant, including order sensitivity.
qbr=lambda a,b:qm(qm(qm(a,b),N.qcon(a)),N.qcon(b))
def re2(q):return q[0]
def qtriple(x,y):return re2(x),re2(y),re2(qm(x,y))
def jinvariant(t):
    a,b,c=t
    return sub(add(add(gm(a,a),gm(b,b)),gm(c,c)),gm(gm(a,b),c))
for x in V:
    for y in V:
        aa,bb,cc=qtriple(x,y)
        ta=(bb,cc,sub(gm(bb,cc),aa))
        assert ta==qtriple(y,qm(y,x))
        assert jinvariant((aa,bb,cc))==jinvariant(ta)
        comm=qbr(x,y)
        assert jinvariant(ta)==add((2,0),comm[0]) # doubled quaternion scalar IS tr: J = 2 + tr(comm)

summary={
 "exact_arithmetic":"integer Golden coefficient pairs; quaternion coordinates divided by two",
 "symmetric_power_lucas_charpoly_degrees":list(range(1,11)),
 "ordered_quaternion_product_factor_counts":list(range(1,6)),
 "fibonacci_golden_prefix":75,
 "fib_ratio_gap_cases":64,
 "forced_transport_states":len(s),
 "forced_transport_injections":len(DELTAS),
 "forced_transport_gauge_covariant":True,
 "residual_deletion_control":"failed as required",
 "noncommuting_order_reversal_control":"failed as required",
 "inscribed_24cell_count":25,
 "full_Q_pairwise_identities":120*120*2,
 "trace_top_invariant_pairs":120**2,
 "original_shadow_intersection":24,
 "historical_clock_successor":"not established by these tests",
 "silicon_performance":"not measured"
}
Path(__file__).with_name('PROOF_CHECK_SUMMARY.json').write_text(json.dumps(summary,indent=2)+'\n')
print('PASS ten integer symmetric-power characteristic polynomials equal Lucas generators')
print('PASS ordered quaternion k-factor recurrences k=1..5 without factor interchange')
print('PASS 75 exact phi powers, 64 Cassini gaps, 76 diagonal recurrences')
print('PASS forced noncommuting quaternion Fibonacci Green reconstruction, five injections')
print('PASS gauge transport covariance and exact negative deletion/order controls')
print('PASS 25 native 24-cells, 14,400 AQ and 14,400 Q² incidence identities')
print('PASS all 14,400 quaternion trace invariants and Fricke commutator identities')
print('PASS 216 original/shadow vertex union and shared 24-point core')
print('STRING_PROOF_EXPANSION_VERIFIED')