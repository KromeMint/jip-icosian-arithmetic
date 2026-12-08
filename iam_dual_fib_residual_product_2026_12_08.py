"""Exact dual rational Fibonacci residual product. Conditional and blind tests separated."""
from math import isqrt, gcd, comb
from random import Random
from time import perf_counter
from sympy import Matrix, Poly, symbols, nextprime, ground_roots, divisors
import sympy.polys.matrices.lll as lll_module

# SymPy 1.14's pure-Python LLL floor can coerce an exact rational to float.
# Keep nearest-integer reduction exact. No floating arithmetic in certification.
lll_module.mfloor = lambda q: q.numerator // q.denominator
XVAR = symbols("x")

def ceildiv(a,b):
    return -(-a//b)

def chart(N,C):
    target=C*(isqrt(isqrt(N))+1)
    r,s,m=0,1,1
    while s<target:
        r,s,m=s,r+s,m+1
    assert r*r+r*s-s*s==(-1)**m
    return r,s,m

def center(k,s):
    return (k+s//2)%s-s//2

def lower(N):
    lo=isqrt(N//2)
    return lo+(2*lo*lo<N)

def residue_recover(N,s,a,m=5,t=5,small_limit=256):
    """Given a proposed residue, recover the smaller balanced factor.
    A return of None is *not* a certificate of absence unless direct scan completed.
    """
    lo,hi=lower(N),isqrt(N)
    xl,xh=ceildiv(lo-a,s),(hi-a)//s
    if xl>xh:return None,0,0
    if xh-xl<small_limit:
        for z in range(xl,xh+1):
            p=s*z+a
            if N%p==0:return p,0,z-xl+1
        return None,0,xh-xl+1
    mid=(xl+xh)//2
    X=max(mid-xl,xh-mid)
    c=(mid+a*pow(s,-1,N))%N
    dim=m+t
    basis=[]
    for i in range(dim):
        h=min(i,m)
        shift=i-h
        row=[0]*dim
        for k in range(h+1):
            j=k+shift
            row[j]=comb(h,k)*c**(h-k)*X**j*N**(m-h)
        basis.append(row)
    R,T=Matrix(basis).lll_transform()
    # Verify the exact integer-linear-combination certificate, independently of LLL.
    assert R==T*Matrix(basis)
    certs=0
    for row in R.tolist():
        if sum(abs(v) for v in row)>=lo**m:continue
        certs+=1
        assert all(row[j]%X**j==0 for j in range(dim))
        poly=Poly.from_list([int(row[j])//X**j for j in reversed(range(dim))],XVAR)
        if poly.is_zero:continue
        for rt in ground_roots(poly):
            if rt.q==1 and xl<=mid+rt<=xh:
                p=int(s*(mid+rt)+a)
                if 1<p<N and N%p==0:return p,certs,0
    return None,certs,0

def phase_values(N,r,s):
    """Increasing absolute value; each signed admissible product visited once."""
    h=(s//2)**2
    z=r*r*N%s
    a,b=z,z-s
    while a<=h or b>=-h:
        if b < -h or (a<=h and a<=-b):
            yield a
            a+=s
        else:
            yield b
            b-=s

def phase_residues(N,r,s,M):
    """Yield both orientations/signs; no repeated residues."""
    # If coprime(N,s), M is a unit modulo s, hence nonzero.
    assert M and gcd(M,s)==1
    ir=pow(r,-1,s)
    out=set()
    for d in divisors(abs(M)):
        for e in (int(d),-int(d)):
            f=M//e
            if center(e,s)==e and center(f,s)==f:
                assert (e*f-r*r*N)%s==0
                out.update((-ir*e%s,-ir*f%s))
    return sorted(out)

def blind(N,C):
    r,s,m=chart(N,C)
    g=gcd(N,s)
    if 1<g<N:return min(g,N//g),0,0,0,s
    assert g==1
    seen=set()
    checks=0
    phases=0
    for M in phase_values(N,r,s):
        phases+=1
        for a in phase_residues(N,r,s,M):
            if a in seen:continue
            seen.add(a)
            # Exhaustive quotient interval; no lattice false negatives.
            p,_,k=residue_recover(N,s,a,small_limit=10**10)
            checks+=k
            if p:return p,phases,len(seen),checks,s
    return None,phases,len(seen),checks,s

def recover_phase(N,C,M,m=5,t=5):
    """Conditional on a supplied product phase M, not a supplied factor residue."""
    r,s,_=chart(N,C)
    assert gcd(N,s)==1 and (M-r*r*N)%s==0
    residues=phase_residues(N,r,s,M)
    for i,a in enumerate(residues,1):
        f,k,_=residue_recover(N,s,a,m,t)
        if f:return f,k,i,len(residues)
    return None,0,len(residues),len(residues)

def make_case(rng,bits):
    while True:
        p,q=sorted(int(nextprime(rng.randrange(3*2**(bits//2-2),2**(bits//2)))) for _ in range(2))
        if (p*q).bit_length()==bits and p!=q:return p,q

def audit_charts():
    n=0
    for s,r in ((5,3),(8,5),(13,8),(21,13),(34,21),(55,34),(89,55),(144,89),(233,144),(377,233)):
        for N in (143,221,437,667,1333):
            if gcd(N,s)!=1:continue
            seen=set()
            for M in phase_values(N,r,s):
                for a in phase_residues(N,r,s,M):
                    assert a not in seen
                    seen.add(a)
            assert seen=={a for a in range(s) if gcd(a,s)==1}
            n+=1
    print("EXHAUSTIVE",n,"charts: exactly one occurrence of every unit residue",flush=True)

def main():
    audit_charts()
    rng=Random(79015)
    for bits in (32,40,48,56):
        for case in range(3):
            p,q=make_case(rng,bits)
            N=p*q
            st=perf_counter()
            f,k,a,checks,s=blind(N,2)
            dt=perf_counter()-st
            assert f==p
            r,s,m=chart(N,2)
            e,ee=center(-r*p,s),center(-r*q,s)
            print("BLIND",bits,case,"N",N,"p",p,"q",q,"s",s,"M",e*ee,
                  "phases",k,"unique_residues",a,"divisions",checks,"s",round(dt,6),flush=True)
    for bits in (64,128,192,256,320):
        p,q=make_case(rng,bits)
        N=p*q
        r,s,m=chart(N,16 if bits<=128 else 256)
        e,f=center(-r*p,s),center(-r*q,s)
        ap=(e+r*p)//s;aq=(f+r*q)//s
        A=ap*aq+N;B=ap*q+aq*p+N
        assert e*f==s*(s*A-r*B)+(-1)**m*N
        assert (e*f-r*r*N)%s==0
        a=-pow(r,-1,s)*e%s
        st=perf_counter()
        ans,k,_=residue_recover(N,s,a,m=5 if bits<=256 else 7,t=5 if bits<=256 else 7)
        sec=perf_counter()-st
        assert ans==p
        print("CONDITIONAL_RESIDUE",bits,"N",N,"p",p,"q",q,"s",s,"a",a,"M",e*f,"certificate_rows",k,"sec",round(sec,6),flush=True)
    print("PASS: exact product identity, blind phase enumeration, conditional integer root certificates",flush=True)

if __name__=="__main__":
    import sys
    if len(sys.argv)>1 and sys.argv[1]=="--phase":
        N,C,M=map(int,sys.argv[2:5])
        st=perf_counter()
        p,k,n,total=recover_phase(N,C,M)
        print("CONDITIONAL_PHASE",N.bit_length(),"N",N,"M",M,"p",p,
              "q",N//p if p else None,"residues_tried",n,"residue_count",total,
              "certificate_rows",k,"sec",perf_counter()-st)
    else:
        main()
