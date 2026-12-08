#!/usr/bin/env python3
"""Exact native circle, chord intersection, prime incidence and cell geometry.
Runs with the committed exact area baseline. No float except elapsed time.
"""
from fractions import Fraction as F
from itertools import combinations,permutations
from collections import Counter,defaultdict
from functools import cmp_to_key
from math import gcd,isqrt,comb
from time import perf_counter
try:from iam_exact_area_probe_2026_12_08 import G,Z,O,P,parse,qm,dot,wedge,scale,add,sub
except ImportError:from IAM_exact_area_probe import G,Z,O,P,parse,qm,dot,wedge,scale,add,sub

def sign(x):
    """Exact sign of a+b*phi via a rational square comparison."""
    a,b=2*x.a+x.b,x.b
    if not a:return (b>0)-(b<0)
    if not b:return (a>0)-(a<0)
    if (a>0)==(b>0):return 1 if a>0 else -1
    d=a*a-5*b*b
    return ((d>0)-(d<0))*(1 if a>0 else -1)
def absG(x):return x if sign(x)>=0 else -x
def fmt(x):return f"({x.a},{x.b})"
def vfmt(x):return "["+", ".join(fmt(a) for a in x)+"]"
def norm2(x):return dot(x,x)
def projective(w):
    lead=next(x for x in w if x!=Z)
    return scale(O/lead,w)
def plane_at(q,u,v):
    a,b,c=norm2(u),norm2(v),dot(u,v)
    D=a*b-c*c;assert sign(D)>0
    e,f=-dot(q,u),-dot(q,v)
    t=(b*e-c*f)/D;s=(a*f-c*e)/D
    center=add(q,add(scale(t,u),scale(s,v)))
    assert dot(center,u)==dot(center,v)==Z
    rad=O-norm2(center);assert sign(rad)>0
    return center,rad
def crossing(a,b,c,d):
    """Exact affine chord intersection; parallel/skew/outside are rejected."""
    u,v,w=sub(b,a),sub(d,c),sub(c,a)
    A,B,C=norm2(u),norm2(v),dot(u,v)
    D=A*B-C*C
    if D==Z:return None
    U,V=dot(u,w),dot(v,w)
    t=(B*U-C*V)/D;s=(C*U-A*V)/D
    if not (sign(t)>0 and sign(O-t)>0 and sign(s)>0 and sign(O-s)>0):return None
    x=add(a,scale(t,u));y=add(c,scale(s,v))
    if x!=y:return None
    return x,t,s
def cyclic_polygon(V,ids,center):
    # Project the plane to two coordinates with nonzero direction minor;
    # exact angular half-plane/cross-product comparisons give cyclic order.
    a,b,c=(V[ids[j]] for j in range(3))
    uv=wedge(sub(b,a),sub(c,a));ij=list(combinations(range(4),2))
    i,j=ij[next(k for k,z in enumerate(uv) if z!=Z)]
    pos={k:(V[k][i]-center[i],V[k][j]-center[j]) for k in ids}
    def half(v):return 0 if sign(v[1])>0 or (v[1]==Z and sign(v[0])>=0) else 1
    def cmp(k,l):
        u,v=pos[k],pos[l]
        h=half(u)-half(v)
        if h:return h
        return -sign(u[0]*v[1]-u[1]*v[0])
    cyc=sorted(ids,key=cmp_to_key(cmp))
    assert len(cyc)==len(ids)
    B=(Z,)*6
    for k,l in zip(cyc,cyc[1:]+cyc[:1]):
        B=add(B,scale(F(1,2),wedge(V[k],V[l])))
    # All cyclic triples have a consistent orientation in this projection.
    for i0 in range(len(cyc)):
        a,b,c=(pos[cyc[(i0+j)%len(cyc)]] for j in range(3))
        assert sign((b[0]-a[0])*(c[1]-b[1])-(b[1]-a[1])*(c[0]-b[0]))>0
    return cyc,B
def circle_and_crossings(V):
    q0=V.index((O,Z,Z,Z));q=V[q0];others=[i for i in range(len(V)) if i!=q0]
    dirs={i:sub(V[i],q) for i in others};groups={}
    for i,j in combinations(others,2):
        w=wedge(dirs[i],dirs[j]);assert any(x!=Z for x in w)
        key=projective(w);groups.setdefault(key,set()).update((i,j))
    census=Counter();radii=Counter();area=Counter();localpoints=set();crosses=0
    crossing_t=Counter();plane_examples={};orthogonal_circles=Counter()
    for key,ss in groups.items():
        li=sorted(ss);ids=[q0]+li;k=len(ids)
        center,r2=plane_at(q,dirs[li[0]],dirs[li[1]])
        for i in ids:assert norm2(sub(V[i],center))==r2
        cyc,B=cyclic_polygon(V,ids,center)
        # Independent sector/chord area: translated-center sum equals full shoelace.
        B2=(Z,)*6
        for i,j in zip(cyc,cyc[1:]+cyc[:1]):B2=add(B2,scale(F(1,2),wedge(sub(V[i],center),sub(V[j],center))))
        assert B2==B
        census[k]+=1;radii[(k,r2)]+=1;area[(k,r2,norm2(B))]+=1
        plane_examples.setdefault((k,r2),[i+1 for i in cyc])
        if center==(Z,)*4:orthogonal_circles[k]+=1
        for i,j,l in combinations(li,3):
            # Exactly one crossing pairing among four distinct points on a circle.
            found=[]
            for a,b,c in ((i,j,l),(j,i,l),(l,i,j)):
                z=crossing(q,V[a],V[b],V[c])
                if z:found.append(z)
            assert len(found)==1
            x,t,s=found[0]
            assert sign(O-norm2(x))>0 and x not in V
            localpoints.add(x);crosses+=1;crossing_t[(t,s)]+=1
    def globalize(c):
        out={}
        for key,n in c.items():
            k=key if isinstance(key,int) else key[0]
            assert n*120%k==0
            out[key]=n*120//k
        return out
    glob=globalize(census);R=globalize(radii);AR=globalize(area)
    assert sum(n*comb(k,3) for k,n in glob.items())==comb(120,3)
    print("identity node",q0+1,"affine planes through node",len(groups),"global",sum(glob.values()))
    print("global affine circle vertex-count census",dict(sorted(glob.items())))
    print("global great circles (radius squared 1)",globalize(orthogonal_circles))
    print("radius and polygon area-squared classes:",len(R),len(AR))
    for (k,r),n in sorted(R.items(),key=lambda x:(x[0][0],x[0][1].a,x[0][1].b)):
        print(" circle",k,"r2",fmt(r),"count",n,"example",plane_examples[(k,r)])
    print("area squared census (vertices, radius2, area2, count):")
    for (k,r,a),n in sorted(AR.items(),key=lambda x:(x[0][0],x[0][1].a,x[0][1].b,x[0][2].a,x[0][2].b)):
        print("  ",k,fmt(r),fmt(a),n)
    assert crosses*120%4==0;globalcross=crosses*120//4
    print("strict interior chord crossings through identity",crosses,"global chord pairs",globalcross,"distinct local intersection points",len(localpoints))
    # Generate all crossing points by exact unit quaternion left action.
    points=set();orbits=[];Vset=set(V);incidence=Counter();shells=Counter()
    for x in sorted(localpoints,key=lambda x:tuple((g.a,g.b) for g in x)):
        if x in points:continue
        orb={qm(u,x) for u in V};assert not points.intersection(orb)
        points.update(orb)
        # Each vertex projects along the ray to exactly one opposite
        # sphere point, recover it without searching a chord table.
        endpoints=[]
        for a in V:
            d=sub(x,a);t=-2*dot(a,d)/norm2(d)
            if sign(t-O)<=0:raise AssertionError("interior intersection")
            b=add(a,scale(t,d))
            if b in Vset:endpoints.append(a)
        assert len(endpoints)%2==0
        multiplicity=len(endpoints)//2;assert multiplicity>=2
        k=len(orb);incidence[multiplicity]+=k;shells[(norm2(x),multiplicity)]+=k
        orbits.append((k,multiplicity,norm2(x),x))
    assert sum(n*comb(m,2) for m,n in incidence.items())==globalcross
    print("distinct interior intersection locations",len(points),"left action orbits",len(orbits))
    print("intersection chord multiplicity census",dict(sorted(incidence.items())))
    print("intersection squared radius classes",len({r for r,m in shells}))
    for (r,m),n in sorted(shells.items(),key=lambda x:(x[0][1],x[0][0].a,x[0][0].b)):
        print(" intersection r2",fmt(r),"chords",m,"locations",n)
    # Focus: a non-origin intersection with most distinct incident chords.
    best=max((row for row in orbits if row[2]!=Z),key=lambda row:row[1])
    print("max non-origin chord multiplicity example",best[:3],vfmt(best[3]))
    # Determine whether the radial intersection orbits are exact scalar
    # copies of the original carrier, not just equal-radius point sets.
    scalar_shells={}
    for size,m,r,x in orbits:
        if r==Z:continue
        for u in V:
            lam=dot(x,u)
            if sign(lam)>0 and scale(lam,u)==x:
                assert size==120 and lam**2==r
                assert {scale(lam,v) for v in V}.issubset(points)
                assert lam not in scalar_shells
                scalar_shells[lam]=m
                break
    def direction_set(lam):
        x=(lam,Z,Z,Z);E=set();seen=set()
        for i,a in enumerate(V):
            d=sub(x,a);b=add(a,scale(-2*dot(a,d)/norm2(d),d))
            if b in Vset:
                j=V.index(b)
                edge=tuple(sorted((i,j)))
                if edge not in seen:
                    seen.add(edge);E.add(projective(sub(V[j],a)))
        assert len(E)==scalar_shells[lam]
        ortho=sum(dot(a,b)==Z for a,b in combinations(E,2))
        return E,ortho
    ds={}
    print("exact radially scaled copies of all 120 vertices:")
    for lam,m in sorted(scalar_shells.items(),key=cmp_to_key(lambda a,b:sign(a[0]-b[0]))):
        E,o=direction_set(lam);ds[lam]=E
        print("  scale",fmt(lam),"incident chords per scaled node",m,"orthogonal direction pairs",o)
    assert scalar_shells[P**(-1)]==13 and scalar_shells[P**(-2)]==13
    print("direction sets shared by phi^-1 and phi^-2 shells",len(ds[P**(-1)]&ds[P**(-2)]))
    print("pairwise radial direction overlap (scales):")
    for a,b in combinations(ds,2):
        print(" ",fmt(a),fmt(b),len(ds[a]&ds[b]))
    return q0,dirs,groups,points

# Integer golden-pair arithmetic for universal rank certificates.
def gi(x):
    assert x.a.denominator==x.b.denominator==1
    return x.a.numerator,x.b.numerator
def ai(x,y):return x[0]+y[0],x[1]+y[1]
def si(x,y):return x[0]-y[0],x[1]-y[1]
def mi(x,y):
    a,b=x;c,d=y
    return a*c+b*d,a*d+b*c+b*d
def ni(x):a,b=x;return a*a+a*b-b*b
def w2i(a,b):return tuple(si(mi(a[i],b[j]),mi(a[j],b[i])) for i,j in combinations(range(4),2))
def w3i(w,c):
    x,y,z,u,v,t=w
    # w_ij*c_k-w_ik*c_j+w_jk*c_i in each 3-index component.
    return (ai(si(mi(x,c[2]),mi(y,c[1])),mi(u,c[0])),
            ai(si(mi(x,c[3]),mi(z,c[1])),mi(v,c[0])),
            ai(si(mi(y,c[3]),mi(z,c[2])),mi(t,c[0])),
            ai(si(mi(u,c[3]),mi(v,c[2])),mi(t,c[1])))
def gcdnorm(w):
    r=0
    for x in w:r=gcd(r,abs(ni(x)))
    return r
def primes_div(n):
    r=[];d=2
    while d*d<=n:
        if n%d==0:
            r.append(d)
            while n%d==0:n//=d
        d+=1
    return r+([n] if n>1 else [])
def rank_certificates(dirs):
    ids=sorted(dirs);D=[tuple(gi(2*x) for x in dirs[i]) for i in ids]
    C2=Counter();C3=Counter();candidates2=defaultdict(list);candidates3=defaultdict(list)
    for i,j in combinations(range(len(D)),2):
        w=w2i(D[i],D[j]);h=gcdnorm(w)
        assert h>0;C2[h]+=1
        for p in primes_div(h):
            if p!=2:candidates2[p].append(w)
        for k in range(j+1,len(D)):
            z=w3i(w,D[k]);h=gcdnorm(z)
            if h==0:assert not any(x!=(0,0) for x in z)
            C3[h]+=1
            if h:
                for p in primes_div(h):
                    if p!=2:candidates3[p].append(z)
    print("rank-two gcd norm census",dict(sorted(C2.items())))
    print("rank-three gcd norm census",dict(sorted(C3.items())))
    print("possible odd characteristic new collinearity primes",sorted(candidates2))
    print("possible odd characteristic new coplanarity primes",sorted(candidates3))
    def vanished(w,p,r):
        return all((a+b*r)%p==0 for a,b in w) if r is not None else all(a%p==b%p==0 for a,b in w)
    for p in sorted(set(candidates2)|set(candidates3)):
        roots=[r for r in range(p) if (r*r-r-1)%p==0] or [None]
        for r in roots:
            col=sum(vanished(w,p,r) for w in candidates2[p])
            cop=sum(vanished(w,p,r) for w in candidates3[p])
            print("prime incidence",p,"root",r,"new collinear triples at node",col,"new rank<=2 quadruples at node",cop)
    return C2,C3

def metric_certificates(dirs,groups):
    # The metric restriction on an independent plane degenerates iff
    # its wedge's squared norm vanishes. Norms bound all possible primes.
    D={i:tuple(gi(2*x) for x in u) for i,u in dirs.items()}
    def sqnorm(w):
        u=(0,0)
        for x in w:u=ai(u,mi(x,x))
        return u
    candidates=set();plane_data=[]
    for ss in groups.values():
        ids=sorted(ss);w=w2i(D[ids[0]],D[ids[1]]);N=abs(ni(sqnorm(w)))
        assert N
        candidates.update(p for p in primes_div(N) if p!=2)
        plane_data.append(ids)
    print("possible odd characteristic metric degeneracy primes",sorted(candidates))
    # Count original planes that have no surviving rank-2 pair, or have
    # rank two with degenerate metric after reduction. This is not a count of
    # distinct reduced planes (merging may occur at the incidence exceptions).
    for p in sorted(candidates):
        roots=[r for r in range(p) if (r*r-r-1)%p==0] or [None]
        for r in roots:
            def van(x):
                a,b=x
                return (a+b*r)%p==0 if r is not None else a%p==b%p==0
            collapsed=0;isotropic=0;ordinary=0
            for ids in plane_data:
                W=None
                for i,j in combinations(ids,2):
                    w=w2i(D[i],D[j])
                    if any(not van(x) for x in w):W=w;break
                if W is None:collapsed+=1
                elif van(sqnorm(W)):isotropic+=1
                else:ordinary+=1
            assert collapsed+isotropic+ordinary==len(groups)
            print("prime metric",p,"root",r,"collapsed original planes",collapsed,"rank2 metric-degenerate",isotropic,"ordinary",ordinary)

def det4(v):
    s=Z
    for p in permutations(range(4)):
        parity=sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))%2
        t=O
        for i in range(4):t=t*v[i][p[i]]
        s=s-t if parity else s+t
    return s
def regular_cells(V):
    N=len(V);adj=[set() for _ in V];gram={}
    for i,j in combinations(range(N),2):
        d=dot(V[i],V[j]);gram[i,j]=d
        if d==P/2:adj[i].add(j);adj[j].add(i)
    assert all(len(a)==12 for a in adj)
    def ip(i,j):return O if i==j else gram[min(i,j),max(i,j)]
    cells=[];triangles=Counter();normals=[]
    for i in range(N):
        for j in sorted(x for x in adj[i] if x>i):
            for k in sorted(x for x in adj[i]&adj[j] if x>j):
                for l in sorted(x for x in adj[i]&adj[j]&adj[k] if x>k):
                    cell=(i,j,k,l);cells.append(cell)
                    for t in combinations(cell,3):triangles[t]+=1
                    # Supporting hyperplane: qsum dot x <= 1+3phi/2,
                    # equality precisely its four vertices.
                    level=O+3*P/2
                    for x in range(N):
                        d=sum((ip(i,x) for i in cell),Z)
                        assert d==level if x in cell else sign(level-d)>0
                    det=absG(det4([V[x] for x in cell]))
                    assert det==O/(4*P)
    assert len(cells)==600 and len(triangles)==1200 and set(triangles.values())=={2}
    assert sum(map(len,adj))//2==720
    # Facet adjacency connected; every ridge already has both facets.
    tf=defaultdict(list)
    for j,c in enumerate(cells):
        for t in combinations(c,3):tf[t].append(j)
    neighbors=[set() for _ in cells]
    for a,b in tf.values():neighbors[a].add(b);neighbors[b].add(a)
    seen={0};todo=[0]
    while todo:
        j=todo.pop()
        for k in neighbors[j]-seen:seen.add(k);todo.append(k)
    assert len(seen)==600
    vol=600*(O/(4*P))/24
    assert vol==G(25)/(4*P)
    # Edge, face and tetrahedron squared measures (regular simplices).
    edge2=2-P;face2=3*edge2**2/16;tet2=edge2**3/72
    print("regular 600-cell: vertices 120 edges 720 faces 1200 cells 600")
    print("edge length squared",fmt(edge2),"triangle area squared",fmt(face2),"tetrahedron volume squared",fmt(tet2))
    print("all 600 determinants abs",fmt(O/(4*P)),"unit at every odd prime; exact total four-volume",fmt(vol))
    # Exact area/volume/hypervolume scaling of the recovered nested carrier.
    for lam in (P**(-1),P**(-2),O/2,P/2,P**(-1)/2):
        # Independent determinant check on a cell after applying scale.
        c=cells[0];d=absG(det4([scale(lam,V[i]) for i in c]))
        assert d==lam**4*O/(4*P)
    print("scalar-lifted four-volume determinant checks 5/5")
    return cells

def recursive_shells(V):
    # The detected radial scales, as exponents of phi^a / 2^b.
    generators=((1,1),(-1,0),(0,1),(-2,0),(-1,1))
    exact={(0,0)};all_scales=set(exact)
    for n in range(1,21):
        exact={(a+x,b+y) for a,b in exact for x,y in generators}
        all_scales.update(exact)
        assert len(exact)==(n+1)*(3*n+2)//2
        assert len(all_scales)==(n+1)*(2*n+1)
        assert exact=={(a,b) for b in range(n+1) for a in range(-2*n+b,-n+2*b+1)}
        assert all_scales=={(a,b) for b in range(n+1) for a in range(-2*n+b,b+1)}
        if n in (1,2,5,10,20):
            print("radial recursive depth",n,"exact-depth scales",len(exact),"cumulative",len(all_scales),"carrier nodes",120*len(all_scales))
    # Independent exact checks of cross-scale interpolation: recover two
    # original incident chords for each of the five radial seeds, then
    # solve the same pair after every one of the five parent lifts.
    Vset=set(V);L=[P**a/(2**b) for a,b in generators]
    count=0
    for lam in L:
        x=(lam,Z,Z,Z);edges=set()
        for i,a in enumerate(V):
            d=sub(x,a);b=add(a,scale(-2*dot(a,d)/norm2(d),d))
            if b in Vset:edges.add(tuple(sorted((i,V.index(b)))))
        e,f=sorted(edges)[:2]
        z=crossing(V[e[0]],V[e[1]],V[f[0]],V[f[1]])
        assert z is not None and z[0]==x
        for parent in L:
            c=crossing(*(scale(parent,V[i]) for i in e+f))
            assert c==(scale(parent,x),z[1],z[2])
            count+=1
    print("recursive cross-scale chord solve checks",count)
    # For residue fields two whole radial copies coincide iff lambda/mu
    # is +/-1, since any such equality makes their ratio a scalar unit
    # quaternion of norm 1. Check all six first-generation radii, including
    # the parent, by norms of squared-scale differences.
    scal=[O]+L; aliases=defaultdict(list)
    for i,j in combinations(range(len(scal)),2):
        d=scal[i]**2-scal[j]**2;N=d*d.conj();assert N.b==0 and N.a
        for p in primes_div(abs(N.a.numerator)):
            if p==2:continue
            roots=[r for r in range(p) if (r*r-r-1)%p==0] or [None]
            a,b=d.a,d.b
            for r in roots:
                ar=a.numerator*pow(a.denominator,-1,p)%p
                br=b.numerator*pow(b.denominator,-1,p)%p
                if (ar+br*r)%p==0 if r is not None else ar==br==0:
                    aliases[p,r].append((fmt(scal[i]),fmt(scal[j])))
    print("first generation radial shell alias primes",sorted({p for p,r in aliases}))
    for (p,r),pairs in sorted(aliases.items(),key=lambda t:(t[0][0],t[0][1] or -1)):
        print("  radial aliases",p,r,pairs)

def cross_shell_geometry(V):
    """Complete radial crossing enumeration among six first-generation shells.
    Distinct nonradial endpoints cross the real axis iff their imaginary
    components are opposite on the same projective direction.
    """
    S=[O,P/2,P**(-1),O/2,P**(-2),P**(-1)/2];groups=defaultdict(list)
    for k,lam in enumerate(S):
        for j,q in enumerate(V):
            p=scale(lam,q)
            if any(x!=Z for x in p[1:]):
                i=next(t for t,x in enumerate(p[1:],1) if x!=Z)
                groups[projective(p[1:])].append((k,j,p,p[i]))
    radii={}
    for pts in groups.values():
        for (a,i,p,u),(b,j,q,v) in combinations(pts,2):
            if a==b or sign(u)*sign(v)>=0:continue
            t=-u/(v-u);r=p[0]+t*(q[0]-p[0])
            if sign(r)>0 and sign(O-r)>0:
                assert add(p,scale(t,sub(q,p)))==(r,Z,Z,Z)
                radii.setdefault(r,(a,i,b,j,t))
    # Every nonradial chord intersects the original real-axis diameter
    # uniquely here. Left multiplication generates a full shell of 120.
    for r,(a,i,b,j,t) in radii.items():
        x=crossing(scale(S[a],V[i]),scale(S[b],V[j]),(O,Z,Z,Z),(-O,Z,Z,Z))
        assert x is not None and x[0]==(r,Z,Z,Z) and x[1]==t
    def exponent(r):
        N=(r*r.conj()).a
        if abs(N.numerator)!=1 or N.denominator.bit_count()!=1:return None
        n=N.denominator.bit_length()-1
        if n%2:return None
        b=n//2;u=r*(2**b);a=0
        if sign(u-O)>0:
            while sign(u-O)>0:u=u/P;a+=1
        else:
            while sign(u-O)<0:u=u*P;a-=1
        return (a,b) if u==O and a<=b else None
    outside=[r for r in radii if exponent(r) is None]
    first=set(S).intersection(radii)
    new=set(radii)-set(S)
    assert len(radii)==32 and len(first)==4 and len(new)==28 and len(outside)==21
    print("cross-shell radial intersections: direction groups",len(groups),"scales",len(radii),"new vs first generation",len(new),"outside five-scale multiplicative monoid",len(outside))
    for r in sorted(radii,key=cmp_to_key(lambda a,b:sign(a-b))):
        a,i,b,j,t=radii[r]
        print("  cross radius",fmt(r),"field norm",fmt(r*r.conj()),"old monoid",exponent(r),"witness",fmt(S[a]),i+1,fmt(S[b]),j+1,"fraction",fmt(t))

def main():
    t=perf_counter();V,perm=parse();Vset=set(V)
    assert len(Vset)==120 and all(norm2(q)==O for q in V)
    # Certify transitive action used to globalize the local enumeration.
    for a in V:
        assert {qm(a,b) for b in V}==Vset
    print("left action exact closure 14400/14400; every node equivalent")
    t0=perf_counter();q,dirs,groups,pts=circle_and_crossings(V);print("circle and intersection tests seconds",round(perf_counter()-t0,3))
    t0=perf_counter();rank_certificates(dirs);metric_certificates(dirs,groups);print("rank and metric certificates seconds",round(perf_counter()-t0,3))
    t0=perf_counter();regular_cells(V);print("regular-cell geometry seconds",round(perf_counter()-t0,3))
    t0=perf_counter();recursive_shells(V);cross_shell_geometry(V);print("recursive and cross-shell geometry seconds",round(perf_counter()-t0,3))
    print(f"PASS, elapsed {perf_counter()-t:.3f}s (mathematics exact).")
if __name__=="__main__":main()
