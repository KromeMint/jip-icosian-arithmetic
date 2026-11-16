#!/usr/bin/env python3
"""Clean-room exact 2I group check, rebuilt from the historical source definitions.
Coordinates (a+b*phi)/2; phi^2=phi+1. Standard library only.
The finite group's closure does NOT require projected amplitude states to remain
members of the finite 120-element set.
"""
from itertools import permutations, product
from collections import Counter, deque

Z=(0,0); E=(2,0); H=(1,0); PHI=(0,1); INVPHI=(-1,1)
def add(a,b): return (a[0]+b[0],a[1]+b[1])
def neg(a): return (-a[0],-a[1])
def sub(a,b): return add(a,neg(b))
def mul(a,b): return (a[0]*b[0]+a[1]*b[1], a[0]*b[1]+a[1]*b[0]+a[1]*b[1])
def half(a):
    assert a[0]%2==a[1]%2==0
    return (a[0]//2,a[1]//2)
def parity(p): return sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))%2
def vertices():
    v=set()
    for i in range(4):
        for s in (-1,1):
            q=[Z]*4;q[i]=E if s==1 else neg(E);v.add(tuple(q))
    for ss in product((-1,1),repeat=4):
        v.add(tuple(H if s==1 else neg(H) for s in ss))
    base=(Z,H,PHI,INVPHI)
    for p in permutations(range(4)):
        if parity(p): continue
        for ss in product((-1,1),repeat=3):
            x=[base[i] for i in p];k=0
            for i in range(4):
                if x[i]!=Z:
                    if ss[k]<0:x[i]=neg(x[i])
                    k+=1
            v.add(tuple(x))
    return tuple(sorted(v))
def conj(q): return (q[0],neg(q[1]),neg(q[2]),neg(q[3]))
def dot4(a,b):
    out=Z
    for x,y in zip(a,b): out=add(out,mul(x,y))
    return out
def qmul(a,b):
    """Hamilton multiplication, with independent basis-product gates."""
    w,x,y,z=a;W,X,Y,T=b
    raw=(
        sub(sub(sub(mul(w,W),mul(x,X)),mul(y,Y)),mul(z,T)),
        add(add(sub(mul(w,X),mul(z,Y)),mul(x,W)),mul(y,T)),
        add(sub(add(mul(w,Y),mul(y,W)),mul(x,T)),mul(z,X)),
        add(sub(add(mul(w,T),mul(x,Y)),mul(y,X)),mul(z,W)))
    return tuple(map(half,raw))
def qpow(x,n):
    out=(E,Z,Z,Z)
    for _ in range(n): out=qmul(out,x)
    return out
def signed_negative(q): return tuple(map(neg,q))
def run():
    V=vertices();lookup=set(V);one=(E,Z,Z,Z);minus=(neg(E),Z,Z,Z)
    assert len(V)==120 and one in lookup and minus in lookup
    assert all(dot4(q,q)==(4,0) and conj(q) in lookup for q in V)
    print("PASS 120 norm-1 golden vertices with quaternion conjugates")
    B=[tuple(E if i==j else Z for i in range(4)) for j in range(4)]
    _,i,j,k=B
    assert qmul(i,j)==k and qmul(j,k)==i and qmul(k,i)==j
    assert qmul(j,i)==signed_negative(k)
    assert all(qmul(v,v)==minus for v in (i,j,k))
    assert all(qmul(qmul(a,b),c)==qmul(a,qmul(b,c))
               for a in B for b in B for c in B)
    print("PASS quaternion basis orientations and 64 basis associativity checks")
    table=[qmul(a,b) for a in V for b in V]
    assert len(table)==14400 and all(q in lookup for q in table)
    assert all(qmul(q,conj(q))==one and qmul(one,q)==q==qmul(q,one) for q in V)
    orders=Counter()
    for q in V:
        order=next((n for n in (1,2,3,4,5,6,10) if qpow(q,n)==one),None)
        assert order is not None
        orders[order]+=1
    assert orders==Counter({1:1,2:1,3:20,4:30,5:24,6:20,10:24})
    print("PASS 14400/14400 closure, group identity, conjugate inverses and order census")
    adj=[set(j for j,b in enumerate(V) if dot4(a,b)==(0,2)) for a in V]
    assert all(len(n)==12 for n in adj)
    assert all(u in adj[v] for u in range(120) for v in adj[u])
    assert sum(map(len,adj))==1440
    assert all(sum(dot4(a,b)==Z for b in V)==30 for a in V)
    for o in range(120):
        dist={o:0};queue=deque([o])
        while queue:
            u=queue.popleft()
            for v in adj[u]:
                if v not in dist:
                    dist[v]=dist[u]+1;queue.append(v)
        assert Counter(dist.values())==Counter({0:1,1:12,2:32,3:42,4:32,5:1})
    print("PASS 720 edges, 30 orthogonal/vertex, exact 1/12/32/42/32/1 shells")
    assert all(dot4(q,q)==(4,0) for q in table)
    print("PASS norm preservation for all 14400 unit-pair products")
    links=0
    for u in range(120):
        for v in adj[u]:
            if v<=u:continue
            ring=adj[u]&adj[v]
            assert len(ring)==5 and all(len(adj[t]&ring)==2 for t in ring)
            links+=1
    assert links==720
    print("PASS all 720 edge-link pentagons")
    directed={(u,v) for u in V for v in V if dot4(u,v)==(0,2)}
    def step(e):
        u,v=e
        return (v,tuple(sub(mul(PHI,x),y) for x,y in zip(v,u)))
    assert len(directed)==1440 and {step(e) for e in directed}==directed
    seen=set();cycles=Counter()
    for e in directed:
        z=e
        for _ in range(5):z=step(z)
        assert z==(signed_negative(e[0]),signed_negative(e[1]))
        for _ in range(5):z=step(z)
        assert z==e
        if e in seen:continue
        z=e;n=0
        while z not in seen:
            seen.add(z);n+=1;z=step(z)
        assert z==e;cycles[n]+=1
    assert cycles==Counter({10:144})
    print("PASS 1440 golden directed edges, 144 decagons, T^5=-I and T^10=I")
    print("ALL CLEAN FOUNDATION CHECKS PASSED")
if __name__=="__main__":run()
