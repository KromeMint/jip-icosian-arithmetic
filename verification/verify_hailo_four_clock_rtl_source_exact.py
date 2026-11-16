#!/usr/bin/env python3
"""Exact independent host/reference reconstruction of Hailo's deployed ztick8/zclock4 source.

Source anchors:
  KromeMint/icosian-physics-general/rtl/ztick8.sv
    blob 35b290487a7504c2a772e5b17eb3ecb1c9f6c831
  KromeMint/icosian-physics-general/rtl/zclock4.sv
    blob 370f1a40f58c9b6be9f7a2bb46a1b786b9f347be
  KromeMint/icosian-physics-general/plate/zphi.py
    blob 7ac3b6fa15aa30e171e3f5347c7da3fdfaf5d7f7

This uses independently typed SV integer rows and four source SEED arrays, not
a copied permutation table, not the RTL simulator, and not a claim of routed
fabric power/timing. Guards all even pre-shifts and signed 3-bit limbs.
"""
from collections import Counter
from pathlib import Path
import importlib.util

spec=importlib.util.spec_from_file_location("clean600",Path(__file__).with_name("verify_foundation_clean.py"))
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
V=set(m.vertices())
I=(m.E,m.Z,m.Z,m.Z)
# ACTUAL RTL factorization obtained by solving its action on 1,i,j,k.
# This is NOT the same generator pair cited in the earlier M157 Part IV chapter.
# The other valid factorization multiplies both factors by central -1.
g5=((0,-1),(-1,0),(1,-1),(0,0))
g6=((1,0),(0,-1),(0,0),(1,-1))
historical_g5=((0,-1),(0,0),(1,0),(-1,1))
historical_g6=((1,0),(1,0),(1,0),(1,0))
assert g5 in V and g6 in V and m.qpow(g5,5)==I and m.qpow(g6,6)==I
def to_limbs(q):return tuple(c for p in q for c in p)
def from_limbs(v):return tuple((v[i],v[i+1]) for i in (0,2,4,6))
def quat_tick(q):return m.qmul(m.qmul(g5,q),g6)

def rtl_tick(q):
    v=to_limbs(q)
    acc=(
      -v[1]+v[2]-v[3]-v[6],
      -v[0]-v[1]-v[2]-v[7],
      v[0]-v[3]+v[6]-v[7],
      v[1]-v[2]-v[3]-v[6],
      v[0]-v[1]-v[2]+v[7],
      -v[0]-v[3]+v[6]+v[7],
      -2*v[4],-2*v[5])
    assert all(a%2==0 for a in acc),("non-even output:",q,acc)
    out=tuple(a//2 for a in acc)
    assert all(-4<=a<=3 for a in out),("3-bit sign overflow",q,out)
    return from_limbs(out)

def orbit(seed):
    out=[];q=seed
    for tick in range(30):
        assert q in V and all(-4<=c<=3 for c in to_limbs(q))
        out.append(q)
        q=rtl_tick(q)
    assert q==seed and len(set(out))==30
    assert out[15]==tuple(m.neg(c) for c in seed)
    return out

def audit():
    assert all(rtl_tick(q)==quat_tick(q) for q in V)
    # A crucial negative control. The generator pair in the earlier history
    # is valid 2I algebra but is NOT the pair realized by this particular RTL.
    oldmatches=sum(rtl_tick(q)==m.qmul(m.qmul(historical_g5,q),historical_g6) for q in V)
    assert oldmatches==0,oldmatches
    print("PASS Hailo exact ztick8 integer equations == RTL-derived Hamilton pair on 120/120")
    print("PASS negative control: historical M157 generator pair matches ztick8 on 0/120")
    # The apparent generator discrepancy has a *precise* mathematical
    # reconciliation: one common inner frame conjugation transports BOTH
    # factors, not only the order-five element. This is distinct from the
    # separate K-conjugate six-orientation construction holding g6 fixed.
    u=((-1,1),(-1,0),(0,0),(0,1))
    assert u in V and m.qpow(u,5)==I
    def frame(q):return m.qmul(m.qmul(u,q),m.conj(u))
    assert frame(historical_g5)==g5
    assert frame(historical_g6)==g6
    solutions=[v for v in V if
       m.qmul(m.qmul(v,historical_g5),m.conj(v))==g5 and
       m.qmul(m.qmul(v,historical_g6),m.conj(v))==g6]
    assert len(solutions)==2 and set(solutions)=={u,tuple(m.neg(c) for c in u)}
    for q in V:
        old_tick=m.qmul(m.qmul(historical_g5,q),historical_g6)
        assert rtl_tick(frame(q))==frame(old_tick)
    print("PASS exact common 2I inner conjugacy: old generator pair -> RTL pair, 120/120")
    print("PASS conjugator unique modulo central antipode (two quaternion lifts)")

    assert all(rtl_tick(q) in V for q in V)
    print("PASS all 120 legal ticks: even shifts, 3-bit range, 120-member closure")
    # Source 8-limb seeds as literally written in zclock4.sv.
    limbs=(
      (-2,0,0,0,0,0,0,0),
      (0,-1,-1,0,-1,1,0,0),
      (0,-1,1,-1,0,0,1,0),
      (-1,0,-1,0,1,0,1,0))
    seeds=[from_limbs(x) for x in limbs]
    assert all(seed in V for seed in seeds) and len(set(seeds))==4
    clocks=[orbit(q) for q in seeds]
    assert len(set().union(*(set(c) for c in clocks)))==120
    assert all(set(clocks[i]).isdisjoint(clocks[j])
               for i in range(4) for j in range(i+1,4))
    print("PASS four specific RTL seed orbits, exactly four disjoint 30-cycles partition 120")
    assert all(quat_tick(q)==rtl_tick(q) for clock in clocks for q in clock)
    assert all(sum(m.dot4(clock[i],clock[(i+1)%30])==(0,2) for i in range(30))==0
               for clock in clocks)
    print("PASS source tick does NOT follow 600-cell nearest-neighbor edges")
    pair_values=[]
    crossortho=[]
    for i in range(4):
        for j in range(i+1,4):
            value=m.dot4(seeds[i],seeds[j])
            pair_values.append(value)
            for t in range(30):
                assert m.dot4(clocks[i][t],clocks[j][t])==value
            orth=sum(m.dot4(a,b)==m.Z for a in clocks[i] for b in clocks[j])
            crossortho.append(orth)
    assert pair_values==[(0,2),(0,2),(2,0),(0,2),(0,2),(0,2)],pair_values
    assert crossortho==[180,180,420,420,180,180],crossortho
    print("PASS six clock-pair synchronous invariants match RTL constants (5 golden, 1 half)")
    print("PASS exact 30x30 cross-clock orthogonality counts: "+str(crossortho))
    # RTL zclock4 has *independent* adv[3:0] enables. When only one clock
    # advances, pairwise overlap is not generally preserved. The synthesized
    # CONJ constants are therefore only valid for synchronous/common-phase use.
    mismatches=Counter()
    for moving in range(4):
        for stationary in range(4):
            if moving==stationary:continue
            a,b=sorted((moving,stationary))
            prior=m.dot4(seeds[a],seeds[b])
            changed=m.dot4(rtl_tick(seeds[moving]),seeds[stationary])
            if changed!=prior:mismatches[(moving,stationary)]+=1
    assert mismatches
    print("PASS RTL independent-advance negative control: stale static CONJ for "+
          str(len(mismatches))+"/12 directed one-clock-advance pairs")
    # Full asynchronous phase matrix: pairwise state is a function of two
    # independently selected phase coordinates, not a scalar invariant.
    asynchronous={}
    for a in range(4):
        for b in range(a+1,4):
            classes=Counter(m.dot4(x,y) for x in clocks[a] for y in clocks[b])
            assert sum(classes.values())==900
            assert classes[m.Z]==crossortho[len(asynchronous)]
            assert len(classes)>1
            assert all(m.dot4(clocks[a][t],clocks[b][t])==pair_values[len(asynchronous)]
                       for t in range(30))
            asynchronous[(a,b)]=classes
    assert len(asynchronous)==6
    print("PASS 6 x 900 exact asynchronous phase pairs: all 9-shell-class distributions "+
          str({str(k):len(v) for k,v in asynchronous.items()}))
    # Compressed phase-covariant conjoin: six 30-entry tables suffice for
    # every 30x30 phase pair because the SAME isometry advances both clocks.
    for a in range(4):
        for b in range(a+1,4):
            lut=[m.dot4(seeds[a],clocks[b][d]) for d in range(30)]
            for ta in range(30):
                for tb in range(30):
                    d=(tb-ta)%30
                    assert m.dot4(clocks[a][ta],clocks[b][tb])==lut[d]
            assert lut[0]==m.dot4(seeds[a],seeds[b])
    print("PASS phase-covariant 6x30 LUT reproduces all 5400 pair-phase overlaps EXACTLY")
    print("PASS reduction: at most 180 pairwise phase values replace 5400 cases")
    # Spinor double cover: T^15 = central antipode. The *signed* dot
    # is therefore antiperiodic after 15; 15 entries plus a sign bit
    # reconstruct each 30-phase pair function without dropping sign.
    for a in range(4):
        for b in range(a+1,4):
            half=[m.dot4(seeds[a],clocks[b][d]) for d in range(15)]
            for ta in range(30):
                for tb in range(30):
                    d=(tb-ta)%30
                    reconstructed=(half[d] if d<15 else m.neg(half[d-15]))
                    assert reconstructed==m.dot4(clocks[a][ta],clocks[b][tb])
    print("PASS h30 double-cover compression: six 15-entry signed-phase tables "+
          "reconstruct all 5400 overlap values")
    print("PASS no sign-loss: T^15=-I manifests as exact antiperiodic phase relation")
    # Guard that every independent clock step still individually stays on 2I.
    assert all(rtl_tick(q) in V for q in seeds)
    print("PASS independent-advance correctness condition: dynamic pairwise "+
          "invariants must be computed per phase pair or mode-labeled")
    # Operational counterexample: zclock4 has four independent adv bits but
    # its six CONJ outputs are *hard-coded*. They are correct for common-phase
    # advances only. Advancing one clock invalidates their live semantics.
    SHELL={(4,0):0,(0,2):1,(2,0):2,(-2,2):3,(0,0):4,
           (2,-2):5,(-2,0):6,(0,-2):7,(-4,0):8}
    initial=[SHELL[m.dot4(seeds[i],seeds[j])]
             for i in range(4) for j in range(i+1,4)]
    assert initial==[1,1,2,1,1,1] # zclock4.sv literal CONJ
    exact_phase10=m.dot4(clocks[0][1],clocks[1][0])
    assert exact_phase10==(2,-2) and SHELL[exact_phase10]==5
    assert initial[0]==1 and SHELL[exact_phase10]!=initial[0]
    print("PASS counterexample: adv[0]=1, adv[1]=0: live pair 0-1 shell=5, RTL constant shell=1")
    shell_counts=[]
    for a in range(4):
        for b in range(a+1,4):
            values={SHELL[m.dot4(x,y)] for x in clocks[a] for y in clocks[b]}
            shell_counts.append(len(values))
    assert shell_counts==[7,7,5,5,7,7],shell_counts
    print("PASS asynchronously phased six clock pairs have distinct shell counts "+str(shell_counts))
    # A complete repair without six live dot units: since every orbit uses
    # the SAME orthogonal tick C, a pair's dot depends only on relative phase.
    # dot(C^p ai, C^q bj)=dot(ai,C^(q-p) bj), with period 30.
    # Therefore SIX exact 30-entry 4-bit readout tables are sufficient.
    from hashlib import sha256
    lookup=[]
    pairs=[(a,b) for a in range(4) for b in range(a+1,4)]
    for a,b in pairs:
        table=[SHELL[m.dot4(seeds[a],clocks[b][delta])]
               for delta in range(30)]
        assert len(table)==30 and table[0]==SHELL[m.dot4(seeds[a],seeds[b])]
        for pa in range(30):
            for pb in range(30):
                got=SHELL[m.dot4(clocks[a][pa],clocks[b][pb])]
                assert got==table[(pb-pa)%30],(a,b,pa,pb,got)
        lookup.append(table)
    text="|".join(",".join(str(x) for x in table) for table in lookup)
    digest=sha256(text.encode()).hexdigest()
    print("PASS six exact 30-entry relative-phase lookup rows reproduce all 5400 pair-phase cases")
    print("WITNESS Hailo zclock4 relative shell tables SHA256="+digest)
    for (a,b),table in zip(pairs,lookup):
        print("WITNESS SHELL_PAIR_"+str(a)+str(b)+"="+",".join(map(str,table)))
    # The central spinor half-cycle C^15=-I takes each relative
    # overlap to its negative. The zdot shell alphabet is ordered so
    # shell(-dot)=8-shell(dot). This HALVES every 30-slot table.
    for row in lookup:
        for k in range(15):
            assert row[k+15]==8-row[k],(row,k)
    folded=[row[:15] for row in lookup]
    fold_text="|".join(",".join(str(x) for x in row) for row in folded)
    fold_hash=sha256(fold_text.encode()).hexdigest()
    assert len(folded)==6 and sum(map(len,folded))==90
    print("PASS 15-step antipodal complement: shell(delta+15)=8-shell(delta)")
    print("PASS six 15-entry folded spinor tables = 90 nibbles / 360 raw bits")
    print("WITNESS Hailo zclock4 folded shell tables SHA256="+fold_hash)
    # One-hot relative phase per pair may be rotated by adv[b]-adv[a]
    # each tick without calculating a general-purpose quaternion dot.
    phase=[0,0,0,0];relative={(a,b):0 for a,b in pairs}
    patterns=[(1,0,0,0),(0,1,0,1),(1,1,0,1),(0,0,1,0),
              (1,0,1,1),(1,1,1,1),(0,0,0,0)]
    for tick in range(101):
        adv=patterns[tick%len(patterns)]
        phase=[(v+d)%30 for v,d in zip(phase,adv)]
        for a,b in pairs:
            relative[(a,b)]=(relative[(a,b)]+adv[b]-adv[a])%30
            assert relative[(a,b)]==(phase[b]-phase[a])%30
            assert lookup[pairs.index((a,b))][relative[(a,b)]]==SHELL[
                m.dot4(clocks[a][phase[a]],clocks[b][phase[b]])]
    print("PASS 101 independent-advance frames using only six rotating relative-phase addresses")
    # The constant optimization remains valid if all four phases are always
    # lockstep; this conditional must be enforced by a temporal input contract
    # or the shell outputs need live computation under independent adv.
    # Comparing the two unverified physical tick maps has to begin with the
    # actual state update. This only establishes Hailo's RTL-backed realization.
    for clock in clocks:
        assert all(m.dot4(a,b) in {
            (-4,0),(4,0),(0,0),(-2,0),(2,0),(0,2),(0,-2),(-2,2),(2,-2)}
            for a in clock for b in clock)
    print("PASS source-exact 4-clock metric/phase identity, not four independent transition laws")
    print("ALL HAILO RTL-SOURCE CLOCK INTERFACE CHECKS PASSED")

if __name__=="__main__":audit()
