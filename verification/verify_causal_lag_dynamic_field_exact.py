#!/usr/bin/env python3
"""Native causal lag and time-varying edge-field necessity, exact finite test.

Reuses independently audited Hailo ztick8 integer rows from this clean
repository; never imports an asserted shell table. Distinguishes
 a) synchronous common-phase
 b) static vertex lag = BFS depth
 c) gated causal wave max(0,t-depth)
 d) an explicit local time-varying lag injection.
A temporal phase change is mathematically demonstrable, but a sourced F11
curvature and physical dynamics are NOT inferred from it.
"""
from collections import Counter,deque
from pathlib import Path
import importlib.util

HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location("native_clock",HERE/"verify_hailo_four_clock_rtl_source_exact.py")
clock=importlib.util.module_from_spec(spec)
spec.loader.exec_module(clock)
m=clock.m
V=m.vertices()
N=len(V)
assert N==120
INDEX={q:i for i,q in enumerate(V)}
EDGES=[(i,j) for i,u in enumerate(V) for j,v in enumerate(V)
       if j>i and m.dot4(u,v)==(0,2)]
assert len(EDGES)==720
ADJ=[[] for _ in range(N)]
for i,j in EDGES:ADJ[i].append(j);ADJ[j].append(i)
assert all(len(a)==12 for a in ADJ)
start=0
depth={start:0}
queue=deque([start])
while queue:
    u=queue.popleft()
    for v in ADJ[u]:
        if v not in depth:
            depth[v]=depth[u]+1;queue.append(v)
assert len(depth)==120 and Counter(depth.values())==Counter({0:1,1:12,2:32,3:42,4:32,5:1})
MAX_DEPTH=5
TICK=[[q] for q in V]
for j in range(N):
    for k in range(30):
        TICK[j].append(clock.rtl_tick(TICK[j][-1]))
    assert TICK[j][15]==tuple(m.neg(c) for c in V[j])
    assert TICK[j][30]==V[j]
def state(v,phase):
    return TICK[v][phase%30]
def edge_readout(u,v,ta,tb):
    return m.dot4(state(u,ta),state(v,tb))
def edge_profile(t,phase):
    return tuple(edge_readout(u,v,phase(u,t),phase(v,t)) for u,v in EDGES)
def audit():
    # Every common tick is a global isometry.
    base=edge_profile(0,lambda v,t:t)
    assert all(edge_profile(t,lambda v,t:t)==base for t in range(30))
    print("PASS all 720 synchronous 600-cell edge overlaps invariant under 30 ticks")
    # Any STATIC lag, even a wildly nonuniform lag depth(v), is also
    # stationary since a common tick can factor out of every pair.
    fixed=edge_profile(0,lambda v,t:t-depth[v])
    assert all(edge_profile(t,lambda v,t:t-depth[v])==fixed for t in range(30))
    assert any(fixed[k]!=base[k] for k in range(720))
    print("PASS all 720 static BFS-lag edge overlaps time-invariant for all 30 ticks")
    # CAUSAL FAN-OUT: no prehistory before reached, phase=max(0,t-depth).
    profiles=[edge_profile(t,lambda v,t:max(0,t-depth[v])) for t in range(35)]
    assert profiles[5]==fixed
    assert all(profiles[t]==fixed for t in range(5,35))
    assert any(profiles[t]!=profiles[t+1] for t in range(5))
    print("PASS causal max(0,t-depth) is transient (ticks 0-4) and stationary from tick 5")
    # A single local source event changes exactly one vertex phase
    # registration after tick 9, with all others unchanged.
    target=next(v for v in range(N) if depth[v]==3)
    def injection_phase(v,t):
        return t-depth[v]+(int(v==target and t>=9))
    before=edge_profile(8,injection_phase)
    after=edge_profile(9,injection_phase)
    # For a no-injection reference the two readouts would be equal
    # regardless of t, so any difference must come from the source step.
    changed={k for k in range(720) if before[k]!=after[k]}
    incident={k for k,(u,v) in enumerate(EDGES) if target in (u,v)}
    assert changed and changed<=incident and len(incident)==12
    assert all(edge_profile(t,injection_phase)==after for t in range(9,39))
    print("PASS local one-tick phase injection changes "+
          str(len(changed))+"/12 incident edges; all other edge overlaps unchanged")
    print("PASS after one injection the edge readout becomes stationary again")
    # Exhaustive observability census. Scalar dot is just the real component
    # of the FULL oriented relative quaternion. Test 120 independent local
    # +1 phase injections over all 12 incident edges at a fixed tick.
    scalar_detect=Counter()
    full_detect=0
    total_directed=0
    for injected in range(N):
        p0=9-depth[injected]
        q0=state(injected,p0)
        q1=state(injected,p0+1)
        assert q1!=q0
        caught=0
        for neighbor in ADJ[injected]:
            other=state(neighbor,9-depth[neighbor])
            before_scalar=m.dot4(q0,other)
            after_scalar=m.dot4(q1,other)
            if after_scalar!=before_scalar:caught+=1
            before_full=m.qmul(m.conj(q0),other)
            after_full=m.qmul(m.conj(q1),other)
            assert after_full!=before_full
            full_detect+=1;total_directed+=1
        scalar_detect[caught]+=1
    assert total_directed==1440 and full_detect==1440
    assert sum(scalar_detect.values())==120
    assert any(c<12 for c in scalar_detect)
    print("PASS 120-node scalar injection detectability census: "+
          str(dict(sorted(scalar_detect.items()))))
    print("PASS full oriented relative quaternion detects ALL 1440 directed incident-edge injections")
    print("PASS scalar projection misses some phase changes; full transporter distinguishes them exactly")
    # Critical distinction: time-varying vertex frames do NOT create proper
    # connection curvature. Every instantaneous edge link remains the
    # exact coboundary q_(u->v)(t)=q_v(t)*q_u(t)^-1.
    I=(m.E,m.Z,m.Z,m.Z)
    frames={}
    for t in (8,9):
        frames[t]=[state(i,injection_phase(i,t)) for i in range(N)]
    def transporter(u,v,t):
        return m.qmul(frames[t][v],m.conj(frames[t][u]))
    for t in (8,9):
        pentagons=0
        for a,b in EDGES:
            C=set(ADJ[a])&set(ADJ[b])
            assert len(C)==5
            c=min(C);d=min(set(ADJ[c])&C);ring=[c,d]
            while len(ring)<5:
                options=(set(ADJ[ring[-1]])&C)-{ring[-2]}
                assert len(options)==1
                ring.append(next(iter(options)))
            assert ring[0] in ADJ[ring[-1]]
            proper=I
            for k in range(5):
                proper=m.qmul(transporter(ring[k],ring[(k+1)%5],t),proper)
            assert proper==I
            pentagons+=1
        assert pentagons==720
    print("PASS all 720 proper pentagon holonomies remain identity BEFORE/AFTER phase injection")
    # The induced temporal edge q_i(t)->q_i(t+1) is also a pure
    # coboundary. Every space-time square remains flat even if the phase
    # changed at a particular vertex at t=9.
    for u,v in EDGES:
        e0=transporter(u,v,8)
        tv=m.qmul(frames[9][v],m.conj(frames[8][v]))
        e1back=transporter(v,u,9)
        tuback=m.qmul(frames[8][u],m.conj(frames[9][u]))
        square=m.qmul(tuback,m.qmul(e1back,m.qmul(tv,e0)))
        assert square==I
    print("PASS all 720 space-time plaquettes pure-frame flat across injected tick")
    print("PASS no-go: varying only vertex frames/lag does not produce proper curvature; independent edge-link DOF required")
    # Exact conclusion: static phase offsets cannot supply a persistent
    # time-variable F11 source; require evolving source, registration,
    # connection, or external forcing.
    print("PASS no-go: static lags + common orthogonal tick cannot give ongoing variable curvature")
    print("ALL CAUSAL-LAG TYPING AND PHASE-INJECTION TESTS PASSED")

if __name__=="__main__":audit()
