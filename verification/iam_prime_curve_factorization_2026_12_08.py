#!/usr/bin/env python3
"""Native golden elliptic curve orbit decomposition and composite chord experiment.
Known modulus for the field tests; blind-to-factors solver for synthetic composites.
Not a new ECM primitive, a cryptographic attack, or a performance superiority claim.
"""
from collections import Counter,defaultdict
from math import gcd,lcm,isqrt
from random import Random
from functools import lru_cache
from time import perf_counter
from iam_prime_field_curve_probe_2026_12_08 import GF,primes,chi

def factor(n):
    out={};d=2
    while d*d<=n:
        while n%d==0:out[d]=out.get(d,0)+1;n//=d
        d+=1
    if n>1:out[n]=out.get(n,0)+1
    return out
def fmt(n):
    return "*".join(str(p)+(f"^{e}" if e>1 else "") for p,e in factor(n).items()) or "1"
def roots(p):
    r=[x for x in range(p) if (x*x-x-1)%p==0]
    return r or [None]
def powers(B):
    out=[]
    for p in primes(B):
        u=p
        while u*p<=B:u*=p
        out.append((p,u))
    return out

class Curve:
    def __init__(self,F,A):self.F=F;self.A=A;self.ops=0
    def rhs(self,x):
        f=self.F;return f.a(f.a(f.m(f.m(x,x),x),f.m(self.A,x)),1)
    def disc(self):
        f=self.F;return f.a(f.k(f.pow(self.A,3),4),27%f.p)
    def on(self,Q):
        return Q is None or self.F.m(Q[1],Q[1])==self.rhs(Q[0])
    def add(self,Q,R):
        if Q is None:return R
        if R is None:return Q
        f=self.F;x,y=Q;u,v=R
        self.ops+=1
        if x==u and f.a(y,v)==0:return None
        if x==u:
            if y!=v:
                # Only possible in a non-field. Test the two CRT signs.
                f.guard(f.s(y,v),"same-x sign difference")
                f.guard(f.a(y,v),"same-x sign sum")
                raise Ambiguous("same x with incompatible signs")
            num=f.a(f.k(f.m(x,x),3),self.A);den=f.k(y,2)
        else:num,den=f.s(v,y),f.s(u,x)
        m=f.div(num,den)
        X=f.s(f.s(f.m(m,m),x),u);Y=f.s(f.m(m,f.s(x,X)),y)
        return X,Y
    def mul(self,k,P):
        # Left-to-right chain: no unused last doubling.
        Q=None
        for b in bin(k)[2:]:
            Q=self.add(Q,Q)
            if b=="1":Q=self.add(Q,P)
        return Q
    def order(self,P,n):
        if P is None:return 1
        assert self.mul(n,P) is None
        m=n
        for ell in factor(n):
            while m%ell==0 and self.mul(m//ell,P) is None:m//=ell
        assert self.mul(m,P) is None
        assert all(self.mul(m//ell,P) is not None for ell in factor(m))
        return m

def all_points(E):
    f=E.F;sq=defaultdict(list)
    for y in range(f.q):sq[f.m(y,y)].append(y)
    out=[None];torsion=0
    for x in range(f.q):
        h=E.rhs(x)
        if h==0:torsion+=1
        out.extend((x,y) for y in sq[h])
    return out,torsion

def span_certificate(E,pts,rng):
    """Generate actual point set from a seed and extra generators; once its
    cardinality equals exhaustive point count this proves the group exponent."""
    n=len(pts);P=(0,1);H={None};generators=[];gpoints=[];exponent=1
    # Prefer a few random witnesses, then exhaustive fallback if needed.
    candidates=[P]+[rng.choice(pts) for _ in range(12)]+pts
    for Q in candidates:
        if Q in H:continue
        m=E.order(Q,n);exponent=lcm(exponent,m);generators.append(m);gpoints.append((Q,m))
        z=Q;cosets=[];k=1
        while z not in H:
            cosets.append(z);z=E.add(z,Q);k+=1
            assert k<=m
        old=list(H)
        for z in cosets:
            H.update(E.add(h,z) for h in old)
        assert len(H)==len(old)*k
        if len(H)==n:break
    assert H==set(pts) and n%exponent==0
    d1=n//exponent
    assert exponent%d1==0 and (E.F.q-1)%d1==0
    # Construct an actual maximal-order generator by combining primary
    # components of the generating points. Then explicitly find a complementary
    # cyclic orbit, certifying the product without relying on a rank assertion.
    R=None
    for ell,e in factor(exponent).items():
        u=ell**e
        Q,m=next((Q,m) for Q,m in gpoints if m%u==0)
        R=E.add(R,E.mul(m//u,Q))
    assert E.order(R,n)==exponent
    H={None};Q=R
    while Q is not None:H.add(Q);Q=E.add(Q,R)
    assert len(H)==exponent
    S=None
    if d1>1:
        for Q in pts:
            if Q in H or E.mul(d1,Q) is not None:continue
            m=1;T=Q
            while T not in H:
                T=E.add(T,Q);m+=1
                assert m<=d1
            if m==d1:
                assert T is None
                S=Q;break
        assert S is not None and E.order(S,n)==d1
        C=[None];Q=S
        while Q is not None:C.append(Q);Q=E.add(Q,S)
        assert len(C)==d1 and len(set(C)&H)==1
        assert {E.add(a,b) for a in H for b in C}==set(pts)
    return d1,exponent,generators,R,S

def phase_split(E,P,m,rng):
    components=[]
    for ell,e in factor(m).items():
        u=ell**e;c=m//u;idempotent=c*pow(c,-1,u)
        Q=E.mul(idempotent,P)
        assert E.order(Q,m)==u
        components.append((u,idempotent,Q))
    R=None
    for _,_,Q in components:R=E.add(R,Q)
    assert R==P
    ks=list(range(m)) if m<=384 else [0,1,m-1]+[rng.randrange(m) for _ in range(96)]
    for k in ks:
        R=None
        for u,_,Q in components:R=E.add(R,E.mul(k%u,Q))
        assert R==E.mul(k,P)
    return len(ks),[u for u,_,_ in components]

def field_tests():
    t0=perf_counter();rng=Random(600181);records={};totalphase=0;full=0;singular=[];twin=0
    for p in primes(229):
        if p==2:continue
        for r in roots(p):
            f=GF(p,r);E=Curve(f,f.phi)
            if E.disc()==0:
                singular.append((p,r));print("singular",p,r);continue
            pts,two=all_points(E);n=len(pts)
            assert (n-(f.q+1))**2<=4*f.q
            order=E.order((0,1),n)
            checks,parts=phase_split(E,(0,1),order,rng);totalphase+=checks
            # Exhaustive point-set certificate for every realization.
            d1,d2,gens,R,S=span_certificate(E,pts,rng)
            assert 1+two==(2 if d1%2==0 else 1)*(2 if d2%2==0 else 1)
            records[p,r]=(n,d1,d2,order,parts)
            full+=1
            print("field",p,r,"q",f.q,"curve order",n,fmt(n),"invariants",d1,d2,
                  "seed order",order,fmt(order),"CRT components",parts,"phase checks",checks,"generator orders",gens,"independent generators",R,S)
    for p in primes(229):
        rr=roots(p)
        if len(rr)==2 and all((p,r) in records for r in rr):
            a,b=(records[p,r] for r in rr)
            # Product of two conjugate orbits and native period-30 register.
            x=lcm(a[3],b[3],30)
            fs=[GF(p,r) for r in rr];Es=[Curve(f,f.phi) for f in fs];seed=(0,1)
            projections=[]
            for ell,e in factor(x).items():
                u=ell**e;c=x//u;j=c*pow(c,-1,u)
                projections.append((u,j,[E.mul(j,seed) for E in Es],j%30))
            for k in [0,1,x-1]+[rng.randrange(x) for _ in range(40)]:
                coords=[None,None];tick=0
                for u,j,pts,h in projections:
                    t=k%u;tick=(tick+t*h)%30
                    for i,E in enumerate(Es):coords[i]=E.add(coords[i],E.mul(t,pts[i]))
                assert tick==k%30 and all(coords[i]==E.mul(k%(a[3],b[3])[i],seed) for i,E in enumerate(Es))
            twin+=1
            if p==181:
                print("twin181 exact primary phase period",x,"factors",fmt(x),"components",[(u,j) for u,j,_,_ in projections])
                E=Es[1];m=b[3]
                print("  E conjugate seed components",[(u,E.mul((m//u)*pow(m//u,-1,u),seed)) for u in (7,29)])
    print("field total smooth",full,"singular",singular,"phase reconstruction checks",totalphase,"twin split clocks",twin,"twin reconstruction checks",43*twin,
          "cyclic curves",sum(d1==1 for _,d1,_,_,_ in records.values()),"seed generates full group",sum(n==o for n,_,_,o,_ in records.values()),
          "seconds",round(perf_counter()-t0,3))
    return records

class Poly:
    """Exact finite-field polynomials; low-degree coefficient first."""
    def __init__(self,F):self.F=F;self.x=(0,1);self.one=(1,)
    def trim(self,a):
        a=list(a)
        while a and a[-1]==0:a.pop()
        return tuple(a)
    def add(self,a,b):
        F=self.F
        return self.trim(F.a(a[i] if i<len(a) else 0,b[i] if i<len(b) else 0) for i in range(max(len(a),len(b))))
    def sub(self,a,b):return self.add(a,tuple(self.F.n(x) for x in b))
    def scale(self,a,c):return self.trim(self.F.m(x,c) for x in a)
    def mul(self,a,b):
        if not a or not b:return ()
        f=self.F;c=[0]*(len(a)+len(b)-1)
        for i,x in enumerate(a):
            if x:
                for j,y in enumerate(b):
                    if y:c[i+j]=f.a(c[i+j],f.m(x,y))
        return self.trim(c)
    def pow(self,a,k):
        r=self.one
        while k:
            if k&1:r=self.mul(r,a)
            a=self.mul(a,a);k//=2
        return r
    def monic(self,a):return self.scale(a,self.F.inv(a[-1])) if a else a
    def divmod(self,a,b):
        assert b
        if len(a)<len(b):return (),a
        F=self.F;a=list(a);out=[0]*(len(a)-len(b)+1);inv=1 if b[-1]==1 else F.inv(b[-1])
        for i in range(len(out)-1,-1,-1):
            k=F.m(a[i+len(b)-1],inv);out[i]=k
            if k:
                for j,z in enumerate(b):
                    if z:a[i+j]=F.s(a[i+j],F.m(k,z))
        return self.trim(out),self.trim(a)
    def mod(self,a,b):return self.divmod(a,b)[1]
    def div(self,a,b):
        q,r=self.divmod(a,b);assert not r;return q
    def gcd(self,a,b):
        while b:a,b=b,self.mod(a,b)
        return self.monic(a)
    def powmod(self,a,k,m):
        a=self.mod(a,m);r=self.one
        while k:
            if k&1:r=self.mod(self.mul(r,a),m)
            k//=2
            if k:a=self.mod(self.mul(a,a),m)
        return r
    def derivative(self,a):return self.trim(self.F.k(x,i) for i,x in enumerate(a) if i) # i=1 -> constant
    def eval(self,a,x):
        F=self.F;y=0
        for z in reversed(a):y=F.a(F.m(y,x),z)
        return y
    def factor(self,a,rng):
        """Squarefree factorization into monic irreducibles; certificate is
        multiplication and finite-field power/gcd tests on each factor."""
        f=self.F;q=f.q;a=self.monic(a)
        assert len(self.gcd(a,self.derivative(a)))==1
        def equal_degree(g,d):
            if len(g)==d+1:return [g]
            for _ in range(1000):
                u=self.trim(rng.randrange(q) for _ in range(len(g)-1))
                if not u:continue
                h=self.gcd(g,self.sub(self.powmod(u,(q**d-1)//2,g),self.one))
                if len(h)>1 and len(h)<len(g):return equal_degree(h,d)+equal_degree(self.div(g,h),d)
            raise AssertionError("equal degree split exhausted")
        rem=a;x=self.x;h=x;d=1;out=[]
        while len(rem)-1>=2*d:
            h=self.powmod(h,q,rem)
            g=self.gcd(rem,self.sub(h,x))
            if len(g)>1:
                out.extend(equal_degree(g,d))
                rem=self.div(rem,g)
                if len(rem)<=1:break
                h=self.mod(h,rem)
            d+=1
        if len(rem)>1:out.append(rem)
        product=self.one
        for g in out:
            product=self.mul(product,g);d=len(g)-1
            x0=self.mod(x,g)
            assert self.powmod(x,q**d,g)==x0
            for ell in factor(d):
                assert len(self.gcd(g,self.sub(self.powmod(x,q**(d//ell),g),x0)))==1
        assert product==a
        return sorted(out,key=lambda a:(len(a),a))

def torsion_polys(E):
    f=E.F;P=Poly(f);A=E.A;A2=f.m(A,A);A3=f.m(A2,A)
    # The 2,3,5,7 coordinate polynomials from repeated chord-tangent
    # elimination (for odd l, x-coordinates of nonzero l-torsion mod ±).
    cubic=(1,A,0,1)
    g3=P.trim((f.n(A2),12%f.p,f.k(A,6),0,3%f.p))
    h=P.trim((f.n(f.a(8%f.p,A3)),f.k(A,-4),f.k(A2,-5),20%f.p,f.k(A,5),0,1))
    g5=P.sub(P.scale(P.mul(P.pow(cubic,2),h),32%f.p),P.pow(g3,3))
    g7=P.sub(P.mul(g5,P.pow(g3,3)),P.scale(P.mul(P.pow(cubic,2),P.pow(h,3)),128%f.p))
    return P,{2:cubic,3:g3,5:g5,7:g7}

def polynomial_tests(records):
    rng=Random(725319);t0=perf_counter();total=0;roots_total=0;facts=0;checks=0
    # All split realizations plus selected inert fields up through 43 and
    # 173 to include the explicit composite failure's inert side.
    for (p,r),(n,d1,d2,seed_order,parts) in records.items():
        if r is None and p not in (3,7,13,17,23,37,43,173):continue
        F=GF(p,r);E=Curve(F,F.phi);P,polys=torsion_polys(E)
        sq=defaultdict(list)
        for y in range(F.q):sq[F.m(y,y)].append(y)
        for ell,a in polys.items():
            if ell==p:continue
            expected=3 if ell==2 else (ell*ell-1)//2
            assert len(a)==expected+1
            factors_=P.factor(a,rng);lin=[F.n(g[0]) for g in factors_ if len(g)==2]
            count=0
            for x in lin:
                assert P.eval(a,x)==0
                for y in sq[E.rhs(x)]:
                    Q=(x,y);assert E.on(Q) and Q is not None and E.mul(ell,Q) is None
                    count+=1
            # Group product certificate predicts every rational torsion point.
            assert count==gcd(d1,ell)*gcd(d2,ell)-1
            roots_total+=len(lin);facts+=len(factors_);checks+=count;total+=1
            deg=Counter(len(g)-1 for g in factors_)
            print("torsion polynomial",p,r,"ell",ell,"degree",expected,"factor degrees",dict(sorted(deg.items())),
                  "linear roots",len(lin),"rational nonidentity torsion",count)
            if (p,r,ell) in ((181,168,7),(19,5,2),(19,15,5)):
                print("  exact monic factors",factors_)
    print("torsion polynomial total",total,"irreducible factors",facts,"linear roots",roots_total,
          "rational torsion point checks",checks,"seconds",round(perf_counter()-t0,3))

def division_string(F,A):
    """Odd-characteristic evaluated division sequence at P=(0,1).
    Recurrence needs only addition, multiplication and fixed inverse of 2;
    no inversions depending on the input sequence or curve chords."""
    A2=F.m(A,A);A3=F.m(A2,A);half=F.inv(2)
    seeds=[0,1,2%F.p,F.n(A2),F.k(F.s(F.n(8%F.p),A3),4)]
    @lru_cache(None)
    def W(k):
        if k<5:return seeds[k]
        m=k//2
        if k%2:return F.s(F.m(W(m+2),F.pow(W(m),3)),F.m(W(m-1),F.pow(W(m+1),3)))
        return F.m(F.m(W(m),half),F.s(F.m(W(m+2),F.pow(W(m-1),2)),F.m(W(m-2),F.pow(W(m+1),2))))
    return W

def exact_string(A=(0,1)):
    def add(x,y):return x[0]+y[0],x[1]+y[1]
    def neg(x):return -x[0],-x[1]
    def sub(x,y):return add(x,neg(y))
    def mul(x,y):
        a,b=x;c,d=y;return a*c+b*d,a*d+b*c+b*d
    def power(x,k):
        r=(1,0)
        for _ in range(k):r=mul(r,x)
        return r
    seeds=[(0,0),(1,0),(2,0),neg(power(A,2)),mul((4,0),sub((-8,0),power(A,3)))]
    @lru_cache(None)
    def W(k):
        if k<5:return seeds[k]
        m=k//2
        if k%2:return sub(mul(W(m+2),power(W(m),3)),mul(W(m-1),power(W(m+1),3)))
        q=mul(W(m),sub(mul(W(m+2),power(W(m-1),2)),mul(W(m-2),power(W(m+1),2))))
        assert q[0]%2==q[1]%2==0
        return q[0]//2,q[1]//2
    return W
def norm_pair(x):
    a,b=x;return a*a+a*b-b*b

def string_tests(records):
    W=exact_string();total=0;closed=0;xy=0;gcd_checks=0;t0=perf_counter()
    for (p,r),(n,d1,d2,order,parts) in records.items():
        F=GF(p,r);E=Curve(F,F.phi);S=division_string(F,F.phi)
        def red(k):
            # Exact integer pairs are deliberately capped at 1024; above this,
            # carry the same recurrence modulo the field, avoiding quadratic
            # growth of giant integer coefficients.
            z=S(k)
            if k<=1024:
                a,b=W(k);assert z==F.a(a%p,F.k(F.phi,b))
            return z
        for k in list(range(1,65))+[order,199,203,1024]:
            z=red(k)
            Q=E.mul(k,(0,1));assert (z==0)==(Q is None)==(k%order==0)
            if z:
                x=F.div(F.n(F.m(red(k-1),red(k+1))),F.pow(z,2))
                y=F.div(red(2*k),F.k(F.pow(z,4),2))
                assert Q==(x,y);xy+=1
            else:closed+=1
            total+=1
        # Strong zero divisibility individually in each labelled field,
        # including both separate split projections.
        z={k:red(k)==0 for k in range(1,33)}
        for m in z:
            for n in z:
                assert (z[m] and z[n])==z[gcd(m,n)];gcd_checks+=1
    for k in range(1,8):
        w=W(k);N=norm_pair(w);print("exact curve string",k,w,"norm",N,"absolute norm factors",fmt(abs(N)))
    for k in (15,30,199,203,512,1024):
        w=W(k);print("curve string width",k,"pair bits",max(abs(v).bit_length() for v in w),"norm bits",abs(norm_pair(w)).bit_length())
    g=gcd(abs(norm_pair(W(199))),abs(norm_pair(W(203))))
    assert g==181
    residues=[]
    for k in (199,203):
        a,b=W(k);residues.append([(r,(a+b*r)%181) for r in (14,168)])
    assert residues[0][0][1]==residues[1][1][1]==0 and residues[0][1][1]!=0 and residues[1][0][1]!=0
    print("norm alias gcd indices 199,203",g,"index gcd",gcd(199,203),"labelled residues",residues)
    print("curve string tests",total,"closed",closed,"finite coordinate checks",xy,"labelled gcd checks",gcd_checks,"seconds",round(perf_counter()-t0,3))

def closure_primes():
    # Completely factor selected modest exact norms (no heuristic primality
    # or externally supplied prime factors), then verify every labelled root.
    W=exact_string();exact_count=0;all_count=0;singular=0
    for k in (4,5,6,7,8,9,10,12):
        a,b=W(k);N=abs(norm_pair((a,b)));fac=factor(N)
        z=1
        for p,e in fac.items():z*=p**e
        assert z==N
        print("closure tick",k,"absolute norm factors",fmt(N))
        for p in fac:
            if p==2:continue
            a0,b0=a%p,b%p
            rr=[(-a0*pow(b0,-1,p))%p] if b0 else roots(p)
            for r in rr:
                if r is not None:assert (r*r-r-1)%p==0
                F=GF(p,r)
                if F.a(a0,F.k(F.phi,b0))!=0:continue
                E=Curve(F,F.phi)
                if E.disc()==0:
                    print("  bad reduction",p,r);singular+=1;continue
                assert E.mul(k,(0,1)) is None
                order=E.order((0,1),k)
                all_count+=1;exact_count+=order==k
                print("  closure prime",p,"root",r,"exact order",order,"primitive tick",order==k)
    print("closure prime certificates",all_count,"exact first closure ticks",exact_count,"singular occurrences excluded",singular)

def string_trial(N,A_pair,B):
    F=GF(N);A=F.a(A_pair[0]%N,F.k(F.phi,A_pair[1]))
    E=Curve(F,A);g=gcd(F.norm(E.disc()),N)
    if 1<g<N:return g,0,0
    if g!=1:return None,0,0
    W=division_string(F,A);M=1
    for p,k in powers(B):
        M*=k;w=W(M);g=gcd(F.norm(w),N)
        if 1<g<N:return g,p,W.cache_info().currsize
        if g==N:
            a,b=w%N,w//N
            for v in (a,b):
                h=gcd(v,N)
                if 1<h<N:return h,p,W.cache_info().currsize
            return None,p,W.cache_info().currsize
    return None,None,W.cache_info().currsize

class Found(Exception):
    def __init__(self,g,label,value):self.g=g;self.label=label;self.value=value
class Ambiguous(Exception):pass

class Ring(GF):
    """Composite golden quotient, int encoded pairs. Inversion uses norm and
    gcd. Never receives p,q or their orders. Either unit or witnessed failure.
    """
    def __init__(self,N):super().__init__(N);self.gcd_calls=0;self.inversions=0
    def guard(self,x,label):
        self.gcd_calls+=1
        g=gcd(self.norm(x),self.p)
        if 1<g<self.p:raise Found(g,label,x)
        return g
    def inv(self,x):
        self.inversions+=1
        g=self.guard(x,"nonunit chord denominator")
        if g!=1:
            b,a=divmod(x,self.p)
            # Occasionally coefficient gcd disambiguates a norm failure.
            for z in (a,b):
                self.gcd_calls+=1;h=gcd(z,self.p)
                if 1<h<self.p:raise Found(h,"coefficient of nonunit chord denominator",x)
            raise Ambiguous("denominator norm gcd equals whole modulus")
        return self.k(self.conj(x),pow(self.norm(x),-1,self.p))

def trial(N,A_pair,B):
    f=Ring(N);A=f.a(A_pair[0]%N,f.k(f.phi,A_pair[1]));E=Curve(f,A)
    stage=0
    try:
        if f.guard(E.disc(),"singular curve discriminant")!=1:return "bad_disc",None,E.ops,f.gcd_calls,stage,None
        Q=(0,1)
        for p,k in powers(B):
            stage=p
            Q=E.mul(k,Q)
            if Q is None:return "global infinity",None,E.ops,f.gcd_calls,stage,None
        return "no hit",None,E.ops,f.gcd_calls,stage,None
    except Found as e:
        assert 1<e.g<N and N%e.g==0
        return e.label,e.g,E.ops,f.gcd_calls,stage,(e.value%N,e.value//N)
    except Ambiguous as e:return str(e),None,E.ops,f.gcd_calls,stage,None

def conic_trial(N,B):
    f=Ring(N);z=f.pow(f.phi,2);assert f.norm(z)==1
    for p,k in powers(B):
        z=f.pow(z,k)
        d=f.s(z,1);a=d%N;b=d//N
        h=gcd(gcd(a,b),N)
        if 1<h<N:return h,p
        if h==N:return None,p
    return None,None

def prime_random(rng,w,kind):
    while True:
        x=rng.randrange(1<<(w-1),1<<w)|1
        if x%5 not in (1,4) and kind=="split":continue
        if x%5 not in (2,3) and kind=="inert":continue
        if all(x%d for d in range(3,isqrt(x)+1,2)):return x

def family():
    # Golden powers from scalar lifts, one representative per conjugacy
    # orbit: full golden quotient already carries both split projections.
    a,b=0,1;out=[]
    for k in range(1,5):
        out.extend(((a,b),(-a,-b)));a,b=b,a+b
    return out
def batch_tests():
    rng=Random(181173);N=181*173;B=32
    witness=trial(N,(0,1),B)
    print("witness N",N,"bound",B,"golden A=phi",witness)
    assert witness[1]==181
    sw=string_trial(N,(0,1),B);assert sw[0]==181
    print("same composite division-string witness (factor,stage,recurrence cache size)",sw)
    # Post-hoc residue diagnosis only.
    a,b=witness[-1]
    for p in (181,173):
        for r in roots(p):
            f=GF(p,r);v=f.a(a%p,f.k(f.phi,b))
            print("  witness reduction p",p,"root",r,"denominator",f.fmt(v),"zero",v==0)
    golden=family();rational=[(k,0) for k in (1,-1,2,-2,3,-3,5,-5)]
    print("equal curve count families",golden,rational,"stage1 B",64)
    totals=defaultdict(Counter);cases=0;dat=[];seen=set();t=perf_counter()
    for w in (8,12,16,20):
      for kinds in (("split","split"),("split","inert"),("inert","inert")):
       name="+".join(kinds)
       for _ in range(4):
        while True:
            p=prime_random(rng,w,kinds[0]);q=prime_random(rng,w,kinds[1]);N=p*q
            if p!=q and N not in seen:break
        seen.add(N);cases+=1
        row={"bits":w*2,"type":name,"N":N}
        for label,fam in (("golden",golden),("rational",rational)):
            hit=None;ops=gc=0;used=0;fail=Counter()
            for A in fam:
                r=trial(N,A,64);used+=1;ops+=r[2];gc+=r[3];fail[r[0]]+=1
                if r[1] is not None:
                    hit=r[1];assert hit in (p,q);break
            totals[label]["cases"]+=1;totals[label]["hits"]+=hit is not None;totals[label]["chords"]+=ops;totals[label]["gcd_calls"]+=gc;totals[label]["curves"]+=used
            totals[label+":"+name]["cases"]+=1;totals[label+":"+name]["hits"]+=hit is not None
            totals[label+":"+str(w*2)]["cases"]+=1;totals[label+":"+str(w*2)]["hits"]+=hit is not None
            row[label]=(hit,used,ops,gc,dict(fail))
        g,stage=conic_trial(N,64);assert g is None or g in (p,q)
        totals["conic"]["cases"]+=1;totals["conic"]["hits"]+=g is not None;row["conic"]=(g,stage)
        # Same golden family, but only evaluate unit-free division strings at stage boundaries.
        hit=None;size=0;used=0
        for A in golden:
            h,st,c=string_trial(N,A,64);used+=1;size+=c
            if h is not None:hit=h;assert hit in (p,q);break
        totals["golden-string"]["cases"]+=1;totals["golden-string"]["hits"]+=hit is not None;totals["golden-string"]["cached_terms"]+=size;totals["golden-string"]["curves"]+=used
        row["golden-string"]=(hit,used,size)
        dat.append(row)
    for row in dat:print("synthetic composite",row)
    for k,v in sorted(totals.items()):print("batch",k,dict(v))
    print("batch total",cases,"seconds",round(perf_counter()-t,3))
    return seen

def larger_batch(exclude):
    """Disjoint synthetic set, fixed B and <=8 curves for each family. No
    decisions rely on the hidden split class; class only labels the report."""
    rng=Random(605181173);golden=family();rational=[(k,0) for k in (1,-1,2,-2,3,-3,5,-5)]
    hybrid=[t for pair in zip(rational[:4],golden[:4]) for t in pair]
    fams={"golden":golden,"rational":rational,"hybrid":hybrid}
    table=defaultdict(Counter);tot=0;t0=perf_counter();seen=set(exclude)
    for w in (8,12,16,20,24):
      for kinds in (("split","split"),("split","inert"),("inert","inert")):
       cat="+".join(kinds)
       for _ in range(24):
        while True:
            p=prime_random(rng,w,kinds[0]);q=prime_random(rng,w,kinds[1]);N=p*q
            if p!=q and N not in seen:break
        seen.add(N);tot+=1
        cc,stage=conic_trial(N,64);assert cc is None or cc in (p,q)
        for label,fun in fams.items():
            hit=None;calls=ops=0;count=0
            for A in fun:
                res=trial(N,A,64);count+=1;ops+=res[2];calls+=res[3]
                if res[1] is not None:
                    hit=res[1];assert hit in (p,q);break
            for key in (label,label+":"+cat,label+":"+str(2*w)):
                c=table[key];c["cases"]+=1;c["hits"]+=hit is not None;c["chords"]+=ops;c["gcd_calls"]+=calls;c["curves"]+=count
                c["conic_or_curve"]+=cc is not None or hit is not None
        table["conic"]["cases"]+=1;table["conic"]["hits"]+=cc is not None
    print("extended blind synthetic batch cases",tot,"same cap 8 curves, B=64 (nominal widths)")
    for k,v in sorted(table.items()):print("extended",k,dict(v))
    print("extended batch seconds",round(perf_counter()-t0,3))

def main():
    t=perf_counter();records=field_tests();polynomial_tests(records);string_tests(records);closure_primes();seen=batch_tests();larger_batch(seen);print("PASS seconds",round(perf_counter()-t,3))
if __name__=="__main__":main()
