# Exact group-valued curve strings and power-closure coverage
2026-12-08. Follow-up to EXACT_TORSION_PRESERVING_CONJUGATE_CHORDS. Independent Python prototypes, not deployed on the pentlet.

## Exact identities
For a smooth curve and point Q of order r, x([u]Q)=x([v]Q) in the projective sign quotient iff r divides u-v or u+v. This includes infinity as a projective point; invalid (0:0) coordinates are not a closure certificate. Cubic power addresses give (a-b)(a²+ab+b²) and (a+b)(a²-ab+b²). A product of two distinct residual primes may divide either annihilator. Across a fixed base curve, changing a chord discriminant only selects the original or quadratic-twist cardinality; different seeds can still have different orders.

Let f(k)=(Dk)^d and S_j(k)=[Δ^j f(k)]Q. Pascal's difference identity gives S_j(k+1)=S_j(k)+S_{j+1}(k); S_d=[d! D^d]Q is constant. Ascending in-place updates retain the old next difference. Proof follows from the scalar-action homomorphism and Δ^d f=d!D^d. There are d+1 point registers and d group additions per sequential tick after setup. This is not d scalar modular additions: group additions use exact field multiplication.

## Exact coverage census
D=210, 1<=m<=40, a=Dm, 1<=b<105 with gcd(b,210)=1 (24 arms), B1=300. Factor both positive integers a^d±b^d (no target integer factoring in the solver). Count distinct prime divisors greater than 300 and products of two distinct such divisors of the SAME integer.
|degree|prime orders|two-prime orders|max prime|max two-prime order|
|---|---:|---:|---:|---:|
|1|998|0|8501|0|
|2|1706|577|70567921|70570609|
|3|2406|1863|71435809|592703998669|
Coverage is conditional on the residual order; not an empirical factoring success rate.

## Independent blind CPU tests
Random seed 2026120819, six nominal balanced composites per width 48,64,80,96; B1=300, 12 lanes, 40 giants, all 24 arms. Random seed 2026120820, six per width 80,96,112,128,144,160; B1=1000, 16 lanes, 100 giants. Prime factors generated independently with sympy.nextprime and kept outside solve; actual product width can be nominal minus one. Same seeds and budgets for all degrees, retained rational Montgomery family from prior audit. All proper gcds checked against product and affine replay. Results for each of degrees 1,2,3 identical in count: 6/6,6/6,7/12,2/12,0/24 (48,64,80,96,112-160 respectively); 21/60 each. All 63 factor runs independently replayed. Example N=10151939763810442007: cubic first lane gives 3525768503, exact residual order 26347, a=4410,b=31; linear second lane gives 2879355169, residual order 647. No new wide factor record. Larger arithmetic coverage did not improve overall success on this sample.

## Field transport comparison
Known Mersenne prime characteristics 2^e-1 for e=127,521,1279,2203. Degrees 1,2,3,5; 256 consecutive points for each pair of degree and characteristic. Independent x-only ladder and full Jacobian group transport agreed on all 4096 projective x coordinates. Cubic reference / setup+transport seconds: 0.032718/0.003389 at 127; 0.159791/0.016747 at 521; 0.710015/0.094573 at 1279; 1.863247/0.245146 at 2203. Timing includes string setup, not hardware benchmarks. Additionally 24 full-width scalar and power comparisons passed against independent affine arithmetic.

## Composite transport
Guarded Jacobian prototype checks proper gcds on potentially exceptional denominators and intermediate projective states. On the harder 36 fixtures, seven proper factors recovered (six comparison closures independently replayed and one guarded seed degeneracy); 29 unknown. Total measured wall times 11.73865 s guarded versus 9.24739 s separate cubic ladders. Guarded arithmetic overhead outweighs the transport advantage at these grids. Do not replace production engine or claim a factoring speedup. No new 600-cell routing claim.

## Reproduction
Power schedule reference:
```python
def seed(f,d,scalar,Q):
    row=[f(k) for k in range(1,d+2)]
    S=[]
    while row:
        S.append(scalar(row[0],Q))
        row=[b-a for a,b in zip(row,row[1:])]
    return S
def advance(S,group_add):
    for j in range(len(S)-1):
        S[j]=group_add(S[j],S[j+1])
```
For coverage use Python math.gcd and sympy.factorint on the two power annihilators for each grid address. The full local source and raw JSON are retained separately in the session's downloadable archive. No production files changed.
