#!/usr/bin/env python3
"""Exact symmetric Laurent product stencil; optional matched MILP experiments."""
from collections import defaultdict
from itertools import product
from random import Random
from time import perf_counter
import argparse

F=[0,1]
while len(F)<2000: F.append(F[-1]+F[-2])

def word(n):
    assert 0<=n<=F[-1]
    out=[]
    for i in range(len(F)-1,1,-1):
        if F[i]<=n: out.append(i); n-=F[i]
        if not n: break
    return tuple(sorted(out))

def add(d,k,v):
    d[k]+=v
    if not d[k]: del d[k]

def cell(i,j):
    """Coefficients of (X^i-(-1)^i X^-i)(X^j-(-1)^j X^-j)."""
    d=defaultdict(int)
    for k,v in ((i+j,1),(-i-j,(-1)**(i+j)),(i-j,-(-1)**j),(j-i,-(-1)**i)):
        add(d,k,v)
    return d

def target(N):
    d=defaultdict(int)
    for i in word(N):
        for k in (-1,1):
            add(d,i+k,1); add(d,-i+k,-(-1)**i)
    return d

def residual(P,Q,N):
    d=defaultdict(int)
    for i,j in product(P,Q):
        for k,v in cell(i,j).items(): add(d,k,v)
    for k,v in target(N).items(): add(d,k,-v)
    return d

def carry(H):
    """High-to-low bounded quotient; return independent coefficients and obstruction."""
    S=max((abs(k) for k in H),default=2)
    S=max(S,2)
    c=defaultdict(int)
    for k in range(S,0,-1):
        c[k-2]=H.get(k,0)+c[k-1]+c[k]
    obstruction=H.get(0,0)+2*c[0]+c[-1]
    return {k:v for k,v in c.items() if v},obstruction

def reflected_quotient(c):
    d=defaultdict(int,c)
    for i,v in c.items():
        if i>=0: d[-i-2]=(-1)**(i+1)*v
    return d

def multiply_kernel(c):
    d=defaultdict(int)
    for i,v in c.items():
        add(d,i+2,v);add(d,i+1,-v);add(d,i,-v)
    return d

def mul(a,b):
    u,v=a;r,s=b
    return u*r+v*s,u*s+v*r+v*s

def local_carry(H):
    """Exact nearest-integer local inverse; no floating-point arithmetic.

    For a divisible Laurent polynomial the full quotient is exactly recovered.
    For a nondivisible polynomial the rounded candidate must be checked.
    """
    from math import isqrt
    if not H:return {},0
    h=max(map(abs,H.values())); R=0
    while 6*h*2**R>=3**R:R+=1
    # g_j = -phi^(-j-1)/sqrt(5) for j>=0;
    # g_j = -psi^(-j-1)/sqrt(5) for j<=-1.
    # Store 5*g_j as integral golden pairs, using 5/sqrt(5)=2phi-1.
    weights={}; power=(1,0)
    for j in range(-1,-R-1,-1):
        weights[j]=mul(power,(1,-2));power=mul(power,(1,-1))
    power=(-1,1)
    for j in range(R+1):
        weights[j]=mul(power,(1,-2));power=mul(power,(-1,1))
    S=max(map(abs,H)); C={}
    for i in range(-S,S-1):
        a=b=0
        for j,(u,v) in weights.items():
            n=H.get(i-j,0);a+=n*u;b+=n*v
        # nearest integer to (a+b*phi)/5, ties upward; exact floor.
        radical=isqrt(5*b*b)
        if b<0:radical=-radical-1
        c=(2*a+b+radical+5)//10
        if c:C[i]=c
    return C,R


def exact_tests():
    rng=Random(20261208); cases=0; negatives=0; max_ratio=(0,1); maxbits=0; maxradius=0
    def check(p,q,N):
        nonlocal cases,negatives,max_ratio,maxbits,maxradius
        H=residual(word(p),word(q),N)
        assert all(H.get(-k,0)==(-1)**k*v for k,v in H.items())
        c,e=carry(H)
        # The obstruction is not merely a Boolean certificate: it is exactly 5(pq-N).
        assert e==5*(p*q-N),(p,q,N,e)
        K=multiply_kernel(reflected_quotient(c))
        D=defaultdict(int,H)
        for k,v in K.items(): add(D,k,-v)
        assert dict(D)==({0:e} if e else {})
        if not e:
            lc,r=local_carry(H); assert lc==reflected_quotient(c)
            maxradius=max(maxradius,r)
            h=max(map(abs,H.values()),default=0); m=max(map(abs,c.values()),default=0)
            assert m<=2*h
            if h and m*max_ratio[1]>max_ratio[0]*h:max_ratio=(m,h)
            cases+=1; maxbits=max(maxbits,N.bit_length())
        else:
            lc,r=local_carry(H); assert multiply_kernel(lc)!=H
            negatives+=1
    for p in range(1,81):
        for q in range(1,81): check(p,q,p*q)
    for bits in (8,16,32,64,128,256):
        for _ in range(20):
            p=rng.randrange(1<<(bits//2-1),1<<(bits//2)); q=rng.randrange(1<<(bits//2-1),1<<(bits//2))
            check(p,q,p*q); check(p,q,p*q+1); check(p,q,p*q-rng.randrange(1,p*q))
    print(f'Exact true products: {cases}; false targets: {negatives}; maximum target width: {maxbits} bits; maximum observed |c|/|h|: {max_ratio[0]}/{max_ratio[1]}; maximum local radius: {maxradius}')
    # Fully specified 256-bit target from prior benchmark not needed to prove existence;
    # deterministic fresh integers select certificate width, not factoring success.
    p=nextprime((3<<126)+rng.getrandbits(126)); q=nextprime((3<<126)+rng.getrandbits(126)); N=p*q
    H=residual(word(p),word(q),N); c,e=carry(H); assert not e
    lc,r=local_carry(H); assert lc==reflected_quotient(c)
    print(f'Fresh prime product: N bits={N.bit_length()} word lengths={max(word(p))-1},{max(word(q))-1}; max |h|={max(map(abs,H.values()))}; max |c|={max(map(abs,c.values()))}; certificate entries={len(c)}; local radius={r}')

def nextprime(n):
    from sympy import nextprime as f
    return int(f(n))

class Model:
    def __init__(self): self.lb=[];self.ub=[];self.rows=[];self.lo=[];self.hi=[]
    def var(self,l,u):
        i=len(self.lb);self.lb.append(l);self.ub.append(u);return i
    def row(self,d,l,u): self.rows.append(d);self.lo.append(l);self.hi.append(u)
    def eq(self,d,k):self.row(d,k,k)
    def solve(self,seconds):
        import numpy as np
        from scipy.optimize import milp, Bounds, LinearConstraint
        from scipy.sparse import coo_matrix
        a=[];r=[];c=[]
        for k,d in enumerate(self.rows):
            for j,v in d.items():
                if v:r.append(k);c.append(j);a.append(v)
        A=coo_matrix((a,(r,c)),shape=(len(self.rows),len(self.lb))).tocsc()
        # Zero objective: pure feasibility. Same integrality and solver options for both models.
        start=perf_counter()
        res=milp(np.zeros(len(self.lb)),integrality=np.ones(len(self.lb)),bounds=Bounds(self.lb,self.ub),constraints=LinearConstraint(A,self.lo,self.hi),options={'time_limit':seconds,'presolve':True,'mip_rel_gap':0.0})
        return res,perf_counter()-start

def inverse_model(N,bits,mode):
    # Public experiment assumption: both factor bit lengths are exactly bits.
    # No true factor words, digits, modular factors, or prime testing passed in.
    from math import inf
    M=Model(); low=1<<(bits-1); high=(1<<bits)-1
    if mode=='golden':
        ids=list(range(2,max(word(high))+1)); weights={i:F[i] for i in ids}
    else: ids=list(range(bits));weights={i:1<<i for i in ids}
    U={i:M.var(0,1) for i in ids};V={i:M.var(0,1) for i in ids}
    for W in (U,V):
        M.row({W[i]:weights[i] for i in ids},low,high)
        if mode=='golden':
            for i,j in zip(ids,ids[1:]): M.row({W[i]:1,W[j]:1},-inf,1)
        else: M.eq({W[ids[0]]:1},1) # odd factors of the odd target
    if mode=='golden':
        # Odd Fibonacci weights occur at indices not divisible by three.
        # Enforce the same parity knowledge in the golden model.
        for W in (U,V):
            a=M.var(0,len(ids)//2)
            M.eq({**{W[i]:1 for i in ids if i%3},a:-2},1)
    # Factor exchange symmetry broken identically in terms of numeric values.
    M.row({**{U[i]:weights[i] for i in ids},**{V[i]:-weights[i] for i in ids}},-inf,0)
    T={}
    for i,j in product(ids,ids):
        t=M.var(0,1); T[i,j]=t
        M.row({t:1,U[i]:-1},-inf,0);M.row({t:1,V[j]:-1},-inf,0)
        M.row({t:1,U[i]:-1,V[j]:-1},-1,inf)
    if mode=='golden':
        tar=target(N); S=max(2*ids[-1],max(map(abs,tar),default=2)); rows=[defaultdict(int) for _ in range(S+1)]
        for (i,j),t in T.items():
            for k,v in cell(i,j).items():
                if k>=0: rows[k][t]+=v
        # Per-index absolute coefficient bound; independent of actual factors.
        H=max(sum(map(abs,d.values()))+abs(tar.get(k,0)) for k,d in enumerate(rows))
        C={i:M.var(-2*H,2*H) for i in range(-1,S-1)}
        def include(row,k,v):
            if k==-2:row[C[0]]-=v
            elif k in C:row[C[k]]+=v
        for k,d in enumerate(rows):
            include(d,k-2,-1);include(d,k-1,1);include(d,k,1)
            M.eq(d,tar.get(k,0))
    else:
        S=2*bits-1; rows=[defaultdict(int) for _ in range(S+1)]
        for (i,j),t in T.items():rows[i+j][t]+=1
        C={i:M.var(0,bits) for i in range(S)}
        for k,d in enumerate(rows):
            if k-1 in C:d[C[k-1]]+=1
            if k in C:d[C[k]]-=2
            M.eq(d,(N>>k)&1)
    return M,U,V,weights

def bench(seconds, widths, trials):
    rng=Random(122608)
    print('MODE,TARGET_BITS,N,STATUS,SECONDS,NODES,VARS,ROWS,VALID')
    for bits in widths:
        for trial in range(trials):
            p=nextprime(rng.randrange(1<<(bits-1),(1<<bits)-100 if bits>=8 else (1<<bits)-2))
            q=nextprime(rng.randrange(1<<(bits-1),(1<<bits)-100 if bits>=8 else (1<<bits)-2))
            while q==p or q.bit_length()!=bits:q=nextprime(rng.randrange(1<<(bits-1),(1<<bits)-2))
            assert p.bit_length()==bits
            N=p*q
            for mode in ('golden','binary'):
                M,U,V,w=inverse_model(N,bits,mode);r,t=M.solve(seconds)
                valid=False
                if r.x is not None:
                    a=sum(w[i]*round(r.x[j]) for i,j in U.items());b=sum(w[i]*round(r.x[j]) for i,j in V.items())
                    valid=a*b==N and a>1 and b>1 and a.bit_length()==bits and b.bit_length()==bits
                    assert valid,(a,b,N,r)
                    if mode=='golden': assert echeck(a,b,N)
                print(f'{mode},{N.bit_length()},{N},{r.status},{t:.4f},{getattr(r,"mip_node_count",None)},{len(M.lb)},{len(M.rows)},{valid}',flush=True)

def echeck(p,q,N):return carry(residual(word(p),word(q),N))[1]==0

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--bench',action='store_true');parser.add_argument('--seconds',type=float,default=3);parser.add_argument('--widths',type=int,nargs='+',default=[5,6,8,10,12]);parser.add_argument('--trials',type=int,default=2)
    args=parser.parse_args();exact_tests()
    if args.bench:bench(args.seconds,args.widths,args.trials)
