#!/usr/bin/env python3
"""REBUILT from archived 2026-11-10 verifier; repaired 2026-11-16.

Run: python3 -B verification/foundation_exact.py\nCorrects only the historical j-row; requires explicit quaternion orientation gates.
Stdlib only. Every vertex coordinate is stored as (a+b*phi)/2 with
integer a,b. No floating-point arithmetic in acceptance tests.
No claims of validating an entire physical field theory are made.
"""
from collections import Counter, deque
from fractions import Fraction as Q
from itertools import permutations, product

Z = (0, 0)
ONE2 = (2, 0)
HALF2 = (1, 0)
PHI2 = (0, 1)
INVPHI2 = (-1, 1)


def add(a, b):
    return a[0] + b[0], a[1] + b[1]


def neg(a):
    return -a[0], -a[1]


def sub(a, b):
    return add(a, neg(b))


def mul(a, b):
    """Multiplication in Z[phi], phi^2=phi+1."""
    return (a[0] * b[0] + a[1] * b[1],
            a[0] * b[1] + a[1] * b[0] + a[1] * b[1])


def signed(a, s):
    return a if s == 1 else neg(a)


def parity(p):
    return sum(p[i] > p[j] for i in range(4) for j in range(i+1, 4)) % 2


def vertices():
    v = set()
    for k in range(4):
        for sign in (-1, 1):
            q = [Z] * 4
            q[k] = signed(ONE2, sign)
            v.add(tuple(q))
    for signs in product((-1, 1), repeat=4):
        v.add(tuple(signed(HALF2, s) for s in signs))
    base = (Z, HALF2, PHI2, INVPHI2)
    for p in permutations(range(4)):
        if parity(p):
            continue
        coords = [base[j] for j in p]
        for signs in product((-1, 1), repeat=3):
            q = list(coords)
            t = 0
            for k in range(4):
                if q[k] != Z:
                    q[k] = signed(q[k], signs[t])
                    t += 1
            v.add(tuple(q))
    return tuple(sorted(v))


def dot_numer4(a, b):
    """Four times the real Euclidean dot product of two vertices."""
    result = Z
    for x, y in zip(a, b):
        result = add(result, mul(x, y))
    return result


def conj(q):
    return (q[0], neg(q[1]), neg(q[2]), neg(q[3]))


def quat_numerator_mul(a, b):
    """Product of coordinate numerators (denominator 4)."""
    w, x, y, z = a
    W, X, Y, Zz = b
    return (
        sub(sub(sub(mul(w, W), mul(x, X)), mul(y, Y)), mul(z, Zz)),
        add(add(sub(mul(w, X), mul(z, Y)), mul(x, W)), mul(y, Zz)),
        add(sub(add(mul(w, Y), mul(y, W)), mul(x, Zz)), mul(z, X)),
        add(add(sub(mul(w, Zz), mul(y, X)), mul(x, Y)), mul(z, W)),
    )


def quat_mul(a, b):
    """Exact quaternion multiplication where coords are twice coefficients."""
    nums = quat_numerator_mul(a, b)
    assert all(c % 2 == 0 and d % 2 == 0 for c, d in nums)
    return tuple((c//2, d//2) for c, d in nums)


def chain(qs):
    out = (ONE2, Z, Z, Z)
    for q in qs:
        out = quat_mul(out, q)
    return out


def geometry_audit():
    V = vertices()
    assert len(V) == 120
    index = set(V)
    assert all(dot_numer4(v, v) == (4, 0) for v in V)
    assert all(tuple(map(neg, v)) in index for v in V)
    adj = []
    for v in V:
        adj.append(tuple(i for i, w in enumerate(V)
                         if dot_numer4(v, w) == (0, 2)))
    assert all(len(neighbors) == 12 for neighbors in adj)
    assert sum(map(len, adj)) == 1440
    for i, neighbors in enumerate(adj):
        for j in neighbors:
            assert i in adj[j]
    assert all(sum(dot_numer4(v, w) == Z for w in V) == 30 for v in V)
    for i in range(120):
        ds = [-1] * 120
        ds[i] = 0
        todo = deque([i])
        while todo:
            u = todo.popleft()
            for w in adj[u]:
                if ds[w] < 0:
                    ds[w] = ds[u] + 1
                    todo.append(w)
        assert tuple(Counter(ds).get(j, 0) for j in range(6)) == (1,12,32,42,32,1)
    for a in V:
        for b in V:
            assert quat_mul(a, b) in index
    print("PASS 120 unit vertices, closed quaternion group, 720 edges,")
    print("PASS degree 12, 30 orthogonal partners, 60 antipodal pairs,")
    print("PASS every vertex shells (1,12,32,42,32,1), diameter 5")
    return V


def arbiter_tilt_audit(V):
    imag = [q for q in V if q[0] == Z]
    assert len(imag) == 30
    hits = Counter()
    identity = (ONE2, Z, Z, Z)
    for a in imag:
        for b in imag:
            if dot_numer4(a, b) != Z:
                continue
            ab = quat_numerator_mul(a, b)
            # twice w = [-1 + a/2 + b/2 + (ab)/4],
            # hence the numerators below must be exactly divisible by 4
            numerator = []
            for k in range(4):
                u = (-4, 0) if k == 0 else Z
                u = add(u, (2*a[k][0], 2*a[k][1]))
                u = add(u, (2*b[k][0], 2*b[k][1]))
                numerator.append(add(u, ab[k]))
            assert all(x % 4 == 0 and y % 4 == 0 for x, y in numerator)
            w = tuple((x//4, y//4) for x, y in numerator)
            assert w in V
            assert w[0] == (-1, 0)  # Re(w)=-1/2
            assert quat_mul(quat_mul(w, w), w) == identity
            hits[w] += 1
    assert sum(hits.values()) == 120
    assert len(hits) == 20
    assert set(hits.values()) == {6}
    print("PASS R29a: 120 orthogonal pairs -> 20 order-3 elements x6")


def transport_triangle_audit(V):
    one = (ONE2, Z, Z, Z)
    a = one
    b = (PHI2, Z, HALF2, INVPHI2)
    c = (PHI2, Z, HALF2, neg(INVPHI2))
    assert b in V and c in V
    assert dot_numer4(a, b) == dot_numer4(b, c) == dot_numer4(c, a) == (0, 2)
    q01 = quat_mul(b, conj(a))
    q12 = quat_mul(c, conj(b))
    q20 = quat_mul(a, conj(c))
    proper = chain((q20, q12, q01))
    index = chain((q01, q12, q20))
    assert proper == one
    assert index[0] == PHI2
    print("PASS exact transport triangle: proper holonomy 1; index product Re=phi/2")




def order_and_character_audit(V):
    """Exact order census and conjugation character on the 12 neighbor class."""
    ident = (ONE2, Z, Z, Z)
    neighbor_class = [v for v in V if v[0] == PHI2]
    assert len(neighbor_class) == 12
    order_counts = Counter()
    chars_by_order = {}
    for g in V:
        p = ident
        order = None
        for n in range(1, 121):
            p = quat_mul(p, g)
            if p == ident:
                order = n
                break
        assert order is not None
        order_counts[order] += 1
        fixed = sum(quat_mul(quat_mul(g, v), conj(g)) == v
                    for v in neighbor_class)
        chars_by_order.setdefault(order, Counter())[fixed] += 1
    assert order_counts == Counter({1:1,2:1,3:20,4:30,5:24,6:20,10:24})
    assert all(len(v) == 1 for v in chars_by_order.values())
    assert {k:next(iter(v)) for k,v in chars_by_order.items()} == {
        1:12, 2:12, 3:0, 4:0, 5:2, 6:0, 10:2
    }
    print("PASS element-order census and exact 12-neighbor conjugation character")
    # For each vertex v, v alone is adjacent to all twelve of its neighbors.
    neighbors = [set(j for j,w in enumerate(V)
                     if dot_numer4(v,w) == (0,2)) for v in V]
    assert all([j for j in range(120) if neighbors[i] <= neighbors[j]] == [i]
               for i in range(120))
    print("PASS unique twelve-neighbor common-incidence center for all vertices")

def edge_link_transport_audit(V):
    """Exhaustive five-cycle census around all 720 undirected edges."""
    neighbors = [set(j for j, w in enumerate(V)
                     if dot_numer4(v, w) == (0, 2)) for v in V]
    identity = (ONE2, Z, Z, Z)
    count = 0
    for i in range(120):
        for j in sorted(neighbors[i]):
            if j <= i:
                continue
            common = neighbors[i] & neighbors[j]
            assert len(common) == 5
            assert all(len(neighbors[k] & common) == 2 for k in common)
            start = min(common)
            nxt = min(neighbors[start] & common)
            loop = [start, nxt]
            while len(loop) < 5:
                previous, now = loop[-2], loop[-1]
                candidates = (neighbors[now] & common) - {previous}
                assert len(candidates) == 1
                loop.append(next(iter(candidates)))
            assert loop[0] in neighbors[loop[-1]]
            qs = [quat_mul(V[loop[(n + 1) % 5]], conj(V[loop[n]]))
                  for n in range(5)]
            assert chain(reversed(qs)) == identity
            assert chain(qs)[0] == (-1, 0)  # Re = -1/2
            count += 1
    assert count == 720
    print("PASS R12: all 720 edge-links have five-cycle neighborhoods,")
    print("     proper holonomy identity, index product Re=-1/2")


def golden_edge_continuation_audit(V):
    """All 1,440 directed edges: exact phi-step, half-period and 144 decagons."""
    phi = (0, 1)
    H = set()
    for a in V:
        for b in V:
            if dot_numer4(a, b) == (0, 2):
                H.add((a, b))
    assert len(H) == 1440
    def step(pair):
        u, s = pair
        w = tuple(sub(mul(phi, x), y) for x, y in zip(s, u))
        return s, w
    assert {step(x) for x in H} == H
    # Native conserved pair form without renormalizing the edge states.
    def J(pair):
        u,s=pair
        return sub(add(dot_numer4(u,u), dot_numer4(s,s)),
                   mul(phi, dot_numer4(u,s)))
    assert all(J(pair)==J(step(pair)) for pair in H)
    # Ancestor+self+child = phi^2*self at all 1440 directed histories.
    phi_squared = mul(phi, phi)
    for u,s in H:
        child=step((u,s))[1]
        assert all(add(add(u[i],s[i]),child[i])==mul(phi_squared,s[i])
                   for i in range(4))
    seen = set()
    cycle_sizes = Counter()
    for pair in H:
        cur = pair
        for _ in range(5):
            cur = step(cur)
        assert cur == (tuple(map(neg, pair[0])), tuple(map(neg, pair[1])))
        for _ in range(5):
            cur = step(cur)
        assert cur == pair
        if pair in seen:
            continue
        cur = pair
        n = 0
        while cur not in seen:
            seen.add(cur)
            n += 1
            cur = step(cur)
        assert cur == pair
        cycle_sizes[n] += 1
    assert len(seen) == 1440 and cycle_sizes == Counter({10:144})
    # Reversal swaps cycles and conjugates the continuation to its inverse.
    for pair in H:
        u,s=pair
        reverse=(s,u)
        assert step(reverse) == (u,tuple(sub(mul(phi,x),y) for x,y in zip(u,s)))
        cur=pair
        for _ in range(10):
            assert cur != reverse
            cur=step(cur)
    print("PASS golden continuation 1440 edges, 144 decagons, T^5=-I and T^10=I")
    print("PASS pair form and 3-value identity; reversal pairs 144 cycles into 72")

def algebra_audit():
    # Chebyshev: x^2=2/3, T5(x)/x=16x^4-20x^2+5
    coefficient = 16*Q(4,9)-20*Q(2,3)+5
    assert coefficient == -Q(11,9)
    # Therefore T5(sqrt(2/3)) = -11sqrt(6)/27.
    # The erroneous '27*abs(T5)=11' would instead be 11sqrt(6).
    print("PASS R17 correction: 11=(27/sqrt(6))*abs(T5(sqrt(2/3)))")

    # Exact Q(phi) arithmetic: (a,b) := a+b phi with rational a,b.
    def k(a, b=0): return Q(a), Q(b)
    def ka(x, y): return x[0]+y[0], x[1]+y[1]
    def km(x, y):
        return x[0]*y[0]+x[1]*y[1], x[0]*y[1]+x[1]*y[0]+x[1]*y[1]
    def ki(x):
        a,b=x
        norm=a*a+a*b-b*b
        assert norm != 0
        return ((a+b)/norm,-b/norm)
    def kk(x,y):return km(x,y)
    def tau(lam):
        d=ka(k(1),kk(k(-Q(1,12)),lam))
        return ki(d)
    def actual(l1,l2): return kk(tau(l1),tau(l2))
    checks = [
        ("spinor-2",2,k(0,6),k(6,-6), k(4)),
        ("colour-3",3,k(0,4),k(4,-4), k(Q(9,5))),
        ("Clifford-4",4,k(3),k(3), k(Q(16,9))),
        ("quintet-5",5,k(0),k(0), k(1)),
        ("six-6",6,k(-2),k(-2), k(Q(36,49))),
    ]
    failed_general = []
    for name,d,lam,partner,expected in checks:
        got=actual(lam,partner)
        assert got==expected, (name,got,expected)
        proposed=k(Q(d*d,d*d-d-1))
        if got!=proposed:failed_general.append(name)
    assert failed_general==["Clifford-4","quintet-5","six-6"]
    print("PASS R40 check: pair identity only matches spinor-2 and colour-3;")
    print("     fails as stated for Clifford-4, quintet-5, six-6.")


def basis_orientation_audit():
    """Regression gates: fail before any group-census PASS on the original sign defect."""
    I=(ONE2,Z,Z,Z)
    e=[tuple(ONE2 if i==j else Z for i in range(4)) for j in range(4)]
    one,qi,qj,qk=e
    assert quat_mul(qi,qj)==qk
    assert quat_mul(qj,qi)==tuple(neg(x) for x in qk)
    assert quat_mul(qi,qk)==tuple(neg(x) for x in qj)
    assert quat_mul(qk,qi)==qj
    assert all(quat_mul(q,q)==(neg(ONE2),Z,Z,Z) for q in (qi,qj,qk))
    for a in e:
        for b in e:
            for c in e:
                assert quat_mul(quat_mul(a,b),c)==quat_mul(a,quat_mul(b,c))
    print("PASS 64 basis associativity triples and correct Hamilton orientations")


if __name__ == "__main__":
    basis_orientation_audit()
    V = geometry_audit()
    order_and_character_audit(V)
    arbiter_tilt_audit(V)
    transport_triangle_audit(V)
    edge_link_transport_audit(V)
    golden_edge_continuation_audit(V)
    algebra_audit()
    print("ALL EXACT FOUNDATION AUDITS PASSED")
