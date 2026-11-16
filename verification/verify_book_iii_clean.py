#!/usr/bin/env python3
"""Clean-room exact verification of Book III's multiplication-dependent claims.
Imports ONLY the rebuilt foundation. Standard-library integer golden arithmetic.
"""
from collections import Counter
import importlib.util
from pathlib import Path
spec=importlib.util.spec_from_file_location(
    "clean2i",Path(__file__).with_name("verify_foundation_clean.py"))
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
V=m.vertices(); S=set(V); I=(m.E,m.Z,m.Z,m.Z)
def chain(qs):
    acc=I
    for q in qs:acc=m.qmul(acc,q)
    return acc

def conjugation_characters():
    neighbors=[v for v in V if v[0]==m.PHI]
    assert len(neighbors)==12
    orders=Counter(); characters={}
    for g in V:
        order=next((n for n in range(1,121) if m.qpow(g,n)==I),None)
        assert order is not None
        orders[order]+=1
        fixed=sum(m.qmul(m.qmul(g,v),m.conj(g))==v for v in neighbors)
        characters.setdefault(order,set()).add(fixed)
    assert orders==Counter({1:1,2:1,3:20,4:30,5:24,6:20,10:24})
    assert characters=={1:{12},2:{12},3:{0},4:{0},5:{2},6:{0},10:{2}},characters
    print("PASS 120-element element orders and 12-neighbor conjugation character")

def arbiter_R29a():
    imag=[q for q in V if q[0]==m.Z]
    assert len(imag)==30
    counts=Counter()
    for a in imag:
        for b in imag:
            if m.dot4(a,b)!=m.Z:continue
            ab=m.qmul(a,b)
            nums=[m.add(m.add(m.add(((-2,0) if t==0 else m.Z),a[t]),b[t]),ab[t])
                  for t in range(4)]
            assert all(x%2==0 and y%2==0 for x,y in nums)
            w=tuple((x//2,y//2) for x,y in nums)
            assert w in S and w[0]==(-1,0) and m.qpow(w,3)==I
            counts[w]+=1
    assert sum(counts.values())==120 and len(counts)==20 and set(counts.values())=={6}
    print("PASS R29a: 120 orthogonal ordered pairs produce 20 order-three elements x6")

def triangle():
    b=(m.PHI,m.Z,m.H,m.INVPHI)
    c=(m.PHI,m.Z,m.H,m.neg(m.INVPHI))
    assert b in S and c in S
    assert m.dot4(I,b)==m.dot4(b,c)==m.dot4(c,I)==(0,2)
    q01=m.qmul(b,m.conj(I))
    q12=m.qmul(c,m.conj(b))
    q20=m.qmul(I,m.conj(c))
    assert chain((q20,q12,q01))==I
    assert chain((q01,q12,q20))[0]==m.PHI
    print("PASS triangle: proper identity, index product scalar phi/2")

def edge_links_and_transport():
    adj=[set(j for j,b in enumerate(V) if m.dot4(a,b)==(0,2)) for a in V]
    count=0
    for u in range(120):
        for v in sorted(adj[u]):
            if v<=u:continue
            C=adj[u]&adj[v]
            assert len(C)==5
            start=min(C);nxt=min(adj[start]&C);loop=[start,nxt]
            while len(loop)<5:
                previous,current=loop[-2],loop[-1]
                options=(adj[current]&C)-{previous}
                assert len(options)==1
                loop.append(next(iter(options)))
            assert loop[0] in adj[loop[-1]]
            qs=[m.qmul(V[loop[(t+1)%5]],m.conj(V[loop[t]])) for t in range(5)]
            assert chain(reversed(qs))==I
            assert chain(qs)[0]==(-1,0)
            count+=1
    assert count==720
    print("PASS R12: all 720 pentagonal edge-link transport identities and index traces")
    for u in range(120):
        assert [v for v in range(120) if adj[u]<=adj[v]]==[u]
    print("PASS 120 unique 12-neighbor incidence centers")

if __name__=="__main__":
    conjugation_characters()
    arbiter_R29a()
    triangle()
    edge_links_and_transport()
    print("ALL CLEAN BOOK III EXTENSION CHECKS PASSED")
