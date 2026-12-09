# Reversible group-valued strings and shared comparative projections
2026-12-08. Follow-up to EXACT_GROUP_VALUED_CURVE_STRINGS_2026-12-08.md. Independent CPU prototype, no physical pentlet mapping claimed.

## Proof
For an elliptic-curve group, point Q, and integer-valued polynomial f(k) of degree d (in particular f(k)=(Dk)^d), define S_j(k)=[Delta^j f(k)]Q. The advancement operator is E=I+Delta. Since Delta^(d+1)f=0, for every integer h,
    S_j(k+h)=sum_(i=0)^(d-j) [binom(h,i)] S_(j+i)(k).
For h<0 generalized binomial coefficients are integers; the truncated inverse series is valid since Delta is nilpotent on this space. The composition law follows from the binomial convolution identity. Thus the entire oriented point-register state is restored by a jump h followed by -h. A jump uses scalar actions, not a constant-time group operation; storage is fixed by degree. Ascending in-place forward updates need d group additions per tick. They are not d scalar additions.

Every S_j is itself a curve point whose tick polynomial has degree d-j (if the curve order causes leading coefficients to vanish, the observable degree can be lower). For f(k)=(Dk)^5, the five nonconstant registers have distinct integer polynomial schedules. Their comparison to [b]Q yields closure iff the point order divides Delta^j f(k) +/- b, assuming valid projective points in a smooth field. These views are not independent groups. A shared degree-five state uses six registers/five additions versus twenty registers/fifteen additions for five separately seeded degrees 1..5, but the schedules are not identical.

Mixed degrees d,e use [a^d]Q and [b^e]Q; equality in the sign quotient iff order divides a^d-b^e or a^d+b^e. Batch product gcd can screen many determinants. If a product gcd is nonunit, recursively split even when the gcd equals the entire modulus. Leaves with gcd N are not proper factors. This isolates a proper leaf gcd iff one exists. A 1000-case synthetic guard audit passed, including batches containing multiples of both factors.

## Exact finite-field tests
Mersenne primes 2^e-1 with e=127,521,1279,2203; D=210; original retained-torsion rational curve, sigma=17. Degrees 4 and 5, 256 consecutive point comparisons each: 2048/2048 x-coordinate matches to independent Montgomery ladders. Signed jumps 0,1,-1,29,30,31,-30,1080,-1080 and three random intervals (positive and negative 32-bit samples and positive up-to-64-bit sample), full Jacobian point equality and reversal across every register: 1056/1056. Further all six difference projections, 64 ticks per field: 1536/1536 independent x-coordinate comparisons.

Sequential timing ratio independent ladder / (seed+transport), fourth/fifth:
127: 6.788/8.475
521: 8.008/7.770
1279: 7.553/7.064
2203: 7.915/7.326
CPU Python timings, not hardware; signed jump timings not included.

## Coverage
D=210; 40 giant rows, 24 positive reduced residues b<105; both signs; count distinct prime divisors >300 and products of two distinct such prime divisors of a single annihilator. Factor only scheduled tick differences, not target N. 960 addresses per configuration.
|d,e|primes|pairs|max prime|
|---|---:|---:|---:|
|1,1|998|0|8501|
|2,2|1706|577|70567921|
|3,3|2406|1863|71435809|
|4,4|2966|2957|4978713647458321|
|5,5|3535|3881|4979306374568401|
|4,1|3084|1929|4978713600000047|
|5,1|3420|2610|41821194240000000083|
|5,3|3424|2580|41821194240000357911|
Shared fifth-order projections j=0..4, k=1..8, same 960 addresses: 3062 primes, 2002 pairs. Coverage is sparse and conditional; this is not a probability or a bound for general order discovery.

## Matched blind search
Deterministic fixture RNG 2026120821; four independently sampled probable-prime pairs at each nominal width 64,80,96,112,128,144,160; actual product width can be nominal minus one. No deliberate selection for smoothness or closeness. Only N, seeds and fixed search parameters supplied to solver. B1=1000, 12 curve lanes, D=210, 60 rows, 24 arms. Five schedules (1,1),(4,4),(5,5),(4,1),(5,1). All five solve 4/4 at 64 and 3/4 at 80. At 96 only (5,1) solves 1/4. All 80 attempts at 112..160 unresolved. 36/140 successes; 36 affine replays passed. For N=42288929699946644849144205311, factor 158688879320177, lane10 sigma=72239816, a=1470,b=19. Exact residual order 14627 divides a^5+b; verified by affine annihilation and proper-divisor checks. For (5,1) batch gcd calls 17699 / 417024 computed determinants (4.24%); not an end-to-end speedup comparison.

Shared guarded variant, same 28 fixtures, j=0..4 and 12 giant ticks (same total row cap 60). Solves the same eight fixtures as (5,1), including the 96-bit factor at k=7,j=0,b=19. Five actual comparison closures independently affine replayed; three proper gcds from guarded operations separately checked as integer factors, not claimed as closures. Aggregate observed time 5.258 s vs 4.468 s for separate (5,1); not a speedup. No new hard-factor record and no native orthogonal 600-cell routing proof. The production engine is untouched. Full source, dependencies and raw JSON are in the downloadable experimental archive.

## Next mathematical question
Choose projection schedules based on weighted new residual-order coverage rather than maximal order or raw coverage alone; count repeated orders only once. Investigate simultaneous actual carrier holonomy routing separately from the algebraic difference index.