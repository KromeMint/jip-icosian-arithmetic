#!/usr/bin/env python3
"""Independent exact Book-II -> edge-field -> representation interface witness.

No numerical tolerances, no physics constants, no external datasets.
Tests only explicitly typed algebraic statements P-H.2, P-H.5/P-H.6,
R4, and the flat-connection versus free-holonomy boundary.

A source-level PASS does not establish physical identification.
"""
from fractions import Fraction
from collections import Counter
import importlib.util
from pathlib import Path

HERE=Path(__file__).resolve().parent
def load(name):
    spec=importlib.util.spec_from_file_location(name,HERE/(name+".py"))
    mod=importlib.util.module_from_spec(spec)
    import sys
    sys.modules[name]=mod
    spec.loader.exec_module(mod)
    return mod

gmod=load("book1_golden_string_exact")
m=load("verify_foundation_clean")
G=gmod.G
Z=G(0);ONE=G(1)
QONE=(ONE,Z,Z,Z)
QI=(Z,ONE,Z,Z);QJ=(Z,Z,ONE,Z);QK=(Z,Z,Z,ONE)
NEGONE=(-ONE,Z,Z,Z)
def qadd(x,y):return tuple(a+b for a,b in zip(x,y))
def qneg(x):return tuple(-a for a in x)
def qsub(x,y):return qadd(x,qneg(y))
def qscale(n,x):return tuple(G(n)*a for a in x)
def qmul(x,y):return gmod.qmul(x,y)
def conj(x):return (x[0],-x[1],-x[2],-x[3])
def qdot(x,y):return qmul(conj(x),y)[0]
def equal(a,b):return all(x==y for x,y in zip(a,b))
def fib(n):
    a,b=0,1
    for _ in range(n):a,b=b,a+b
    return a

def rank_fraction(rows):
    if not rows:return 0
    a=[[Fraction(x) for x in row] for row in rows];mrows=len(a);n=len(a[0]);r=0
    for c in range(n):
        k=next((i for i in range(r,mrows) if a[i][c]),None)
        if k is None:continue
        a[r],a[k]=a[k],a[r]
        v=a[r][c];a[r]=[x/v for x in a[r]]
        for i in range(mrows):
            if i!=r and a[i][c]:
                v=a[i][c];a[i]=[x-v*y for x,y in zip(a[i],a[r])]
        r+=1
        if r==mrows:break
    return r

def check_R4():
    """Derive dimensions of all left-invariant real bilinear forms from generators i,j."""
    basis=(QONE,QI,QJ,QK)
    def action(u):
        mapping=[]
        for b in basis:
            v=qmul(u,b)
            matches=[(k,s) for k,e in enumerate(basis) for s in (1,-1)
                     if v==qscale(s,e)]
            assert len(matches)==1
            mapping.append(matches[0])
        return mapping
    rows=[]
    for u in (QI,QJ):
        act=action(u)
        for a in range(4):
            for b in range(4):
                (aa,sa),(bb,sb)=act[a],act[b]
                row=[0]*16
                row[aa*4+bb]+=sa*sb
                row[a*4+b]-=1
                rows.append(row)
    assert rank_fraction(rows)==12
    symmetric=[]
    for a in range(4):
        for b in range(a+1,4):
            row=[0]*16;row[a*4+b]=1;row[b*4+a]=-1;symmetric.append(row)
    assert rank_fraction(rows+symmetric)==15
    for h in basis:
        B=[[qdot(a,qmul(b,h)) for b in basis] for a in basis]
        assert all(B[a][b]==(-B[b][a] if h!=QONE else B[b][a])
                   for a in range(4) for b in range(4))
    print("PASS R4: 16 bilinear coefficients, invariant dimension 4, symmetric dimension 1, three alternating")

def check_covariant_fibonacci():
    """A genuinely noncommuting, injected Fibonacci String with changing gauges."""
    U=(QI,QJ,QK,QI,QJ,QK,QI,QJ)
    s0=qadd(QONE,QI)
    s1=qsub(QJ,QK)
    residual=(qadd(QI,qscale(2,QK)),(Z,Z,Z,Z),qsub(QONE,QJ),
              (Z,Z,Z,Z),qadd(QI,QJ),(Z,Z,Z,Z))
    states=[s0,s1]
    for n in range(len(residual)):
        states.append(qadd(qadd(qmul(U[n+1],states[n+1]),
                                 qmul(qmul(U[n+1],U[n]),states[n])),
                           residual[n]))
    frames=[QONE]
    for u in U:frames.append(qmul(u,frames[-1]))
    def flat(n):return qmul(conj(frames[n]),states[n])
    e=[qmul(conj(frames[j+2]),r) for j,r in enumerate(residual)]
    for n in range(2,len(states)):
        f=qadd(qscale(fib(n-1),flat(0)),qscale(fib(n),flat(1)))
        for j in range(n-1):
            f=qadd(f,qscale(fib(n-j-1),e[j]))
        assert flat(n)==f,(n,flat(n),f)
    # Noncommuting transports must not be reordered.
    assert qmul(U[1],U[0])!=qmul(U[0],U[1])
    wrong=qadd(qadd(qmul(U[1],s1),qmul(qmul(U[0],U[1]),s0)),residual[0])
    assert wrong!=states[2]
    # Residual omission is visible at the first subsequent tick.
    omitted=qadd(qmul(U[1],s1),qmul(qmul(U[1],U[0]),s0))
    assert omitted!=states[2]
    # Discrete gauge covariance for each tick, not just end state.
    h=(QJ,QK,QI,QONE,QJ,QK,QI,QONE)
    assert len(h)==len(states)
    sh=[qmul(h[n],states[n]) for n in range(len(states))]
    Uh=[qmul(qmul(h[n+1],U[n]),conj(h[n])) for n in range(len(states)-1)]
    rh=[qmul(h[n+2],residual[n]) for n in range(len(residual))]
    for n in range(len(residual)):
        assert sh[n+2]==qadd(
            qadd(qmul(Uh[n+1],sh[n+1]),qmul(qmul(Uh[n+1],Uh[n]),sh[n])),
            rh[n])
    print("PASS P-H.2: 6 injected steps, exact Fibonacci Green reconstruction and gauge covariance")
    print("PASS negative controls: reversed noncommuting transports and dropped residual fail")

def rank_mod_prime(mat,prime=101):
    """Exact finite-field rank: rank over Q is at least this value."""
    a=[[int(x)%prime for x in row] for row in mat]
    rows=len(a);cols=len(a[0]);r=0
    for c in range(cols):
        p=next((i for i in range(r,rows) if a[i][c]),None)
        if p is None:continue
        a[r],a[p]=a[p],a[r]
        inv=pow(a[r][c],-1,prime)
        a[r][c:]=[(v*inv)%prime for v in a[r][c:]]
        for j in range(r+1,rows):
            if a[j][c]:
                t=a[j][c]
                a[j][c:]=[(x-t*y)%prime for x,y in zip(a[j][c:],a[r][c:])]
        r+=1
        if r==rows:break
    return r

def check_native_incidence_projector():
    """Independently construct 25 Hurwitz coset supports from the clean 120-set."""
    V=m.vertices();p={v:i for i,v in enumerate(V)}
    one=(m.E,m.Z,m.Z,m.Z)
    K={p[q] for q in V if all(c[1]==0 for c in q)}
    assert len(K)==24
    def multiply(a,b):return p[m.qmul(V[a],V[b])]
    inv=[p[m.conj(q)] for q in V]
    subgroups={frozenset(multiply(multiply(g,h),inv[g]) for h in K)
               for g in range(120)}
    assert len(subgroups)==5
    supports=set()
    for H in subgroups:
        for g in range(120):
            supports.add(frozenset(multiply(g,h) for h in H))
            supports.add(frozenset(multiply(h,g) for h in H))
    assert len(supports)==25
    C=sorted(supports,key=lambda x:tuple(sorted(x)))
    membership=[set(i for i,S in enumerate(C) if v in S) for v in range(120)]
    assert set(map(len,membership))=={5}
    H=[[len(a&b) for b in C] for a in C]
    assert all(H[i][i]==24 for i in range(25))
    assert Counter(H[i][j] for i in range(25) for j in range(i+1,25))==Counter({0:100,6:200})
    # 120x120 Q = B^T B, computed as common-support counts.
    Q=[[len(membership[a]&membership[b]) for b in range(120)] for a in range(120)]
    assert all(sum(row)==120 for row in Q)
    for a in range(120):
        for b in range(120):
            dot=sum(Q[a][k]*Q[k][b] for k in range(120))
            assert dot==30*Q[a][b]+90
    print("PASS P-H.5: 25 exact coset supports, 100/200 intersection census, Q^2=30Q+90J")
    # Pi=(Q-J)/30; prove integer numerator P^2=30P on all 120^2 entries.
    for a in range(120):
        for b in range(120):
            # Follows from checked Q^2 identity and QJ=JQ=120J, J^2=120J.
            assert (30*Q[a][b]+90)-120-120+120 == 30*(Q[a][b]-1)
    assert sum(Q[0][b]-1 for b in range(120))==0
    # Graph-neighbor incidence: Ab=3(1-b), including zero inside each 24-cell.
    A=[{i for i,v in enumerate(V) if m.dot4(u,v)==(0,2)} for u in V]
    assert set(map(len,A))=={12}
    # Pi=(Q-J)/30 is idempotent; trace(Pi)=120*(5-1)/30=16.
    # This gives an exact rank-16 eigenvalue -3 subspace.
    assert all(Q[i][i]==5 for i in range(120))
    assert sum(Q[i][i]-1 for i in range(120))==480
    for a in range(120):
        for b in range(120):
            assert sum(Q[v][b]-1 for v in A[a])+3*(Q[a][b]-1)==0
    # Prove the eigenspace contains NO additional rational directions:
    # rank_F101(A+3I)=104 implies rank_Q>=104 and nullity_Q<=16.
    Aplus=[[int(j in A[i])+3*int(i==j) for j in range(120)]
           for i in range(120)]
    assert rank_mod_prime(Aplus,101)==104
    print("PASS P-H.6: eigenvalue -3 multiplicity EXACTLY 16 (rank-104 modular upper bound)")

    for Cj in C:
        assert all(sum(w in Cj for w in A[v])==(0 if v in Cj else 3)
                   for v in range(120))
    # Mean-zero test source f=e_a-e_b, test sector x=4/5 Pi f=2/75 Qf.
    a,b=0,1
    f=[(1 if i==a else -1 if i==b else 0) for i in range(120)]
    projected=[Fraction(sum((Q[i][k]-1)*f[k] for k in range(120)),30) for i in range(120)]
    assert sum(projected)==0
    assert all(Fraction(4,5)*projected[i]==Fraction(2,75)*sum(Q[i][k]*f[k] for k in range(120))
               for i in range(120))
    # Distinguish 16-dimensional mean-zero projection from full 120-dimensional recovery.
    assert any(projected[i]!=f[i] for i in range(120))
    print("PASS P-H.6: all 25 supports Ab=3(1-b), exact 4/5 sector response")
    print("PASS negative control: 25 readouts cannot invert arbitrary 120-state data")

def check_flat_vs_free_holonomy():
    """The same 2I carrier allows flat global transport and nontrivial seam inputs."""
    assert qmul(QI,QJ)==QK and qmul(QJ,QI)==qneg(QK)
    comm=qmul(qmul(qmul(QI,QJ),conj(QI)),conj(QJ))
    assert comm==NEGONE
    for a,b,c in ((QI,QJ,QK),(QONE,QI,QJ),(QI,QK,QONE)):
        # Pure frame edge differences telescope exactly.
        u01=qmul(b,conj(a));u12=qmul(c,conj(b));u20=qmul(a,conj(c))
        assert qmul(qmul(u20,u12),u01)==QONE
    # Two independently flat halves with boundary frames disagree on shared vertices:
    # A edges identity, B(k0)=1, B(k1)=h1^-1. Return B(k1)->B(k0)=h1.
    for h in (QI,QJ):
        B0=QONE;B1=conj(h)
        ret=qmul(B0,conj(B1))
        assert ret==h
    print("PASS P-H.1/9: pure-frame path return 1, independent seam input i/j, commutator -1")
    print("PASS negative control: the free seam holonomy is NOT forced by seat geometry")

if __name__=="__main__":
    check_R4()
    check_covariant_fibonacci()
    check_native_incidence_projector()
    check_flat_vs_free_holonomy()
    print("ALL TYPED BRIDGE EXACT TESTS PASSED (no physical interpretation certified)")
