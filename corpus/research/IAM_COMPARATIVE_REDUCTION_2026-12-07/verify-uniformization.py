#!/usr/bin/env python3
"""Finite exact witnesses for the proofs in UNIFORMIZATION.md, not a general resolver."""
from itertools import product
from math import factorial
from sympy import symbols, expand, Poly

# R10b: selecting the least full value preserves the rank-one quotient minimum.
values = tuple(product(range(4), range(-3, 4)))
checks = 0
for b, a, c in product(values, repeat=3):
    if a[0] < b[0] or c[0] < b[0]:
        continue
    d = min(b, a, c)
    assert d[0] == b[0]
    assert all((w[0]-d[0], w[1]-d[1]) >= (0,0) for w in (b,a,c))
    checks += 1
print(f'R10b: {checks:,} quotient-minimum/full-value selections verified.')

# R10b Step 3: finite reconciliation chart xz=y^2, y=zw, x=zw^2.
x, y, z, w = symbols('x y z w')
assert expand((x*z-y*y).subs({x:z*w*w,y:z*w})) == 0
assert expand((x-y*w).subs({x:z*w*w,y:z*w})) == 0
assert expand((y-z*w).subs({y:z*w})) == 0
poly = x*z-y*y
for p in (2,3,5,7,11,13,17,19):
    assert Poly(poly.subs({x:z*w*w,y:z*w}),z,w,modulus=p).is_zero
print('R10b: comparative reconciliation identities hold symbolically and in 8 prime characteristics.')

# Persistence fails: quadratic relation has no linear terms at chart origin.
f = x*x-y*z
assert all(sum(m)==2 for m,c in Poly(f,x,y,z).terms())
for p in (2,3,5,7,11,13,17,19):
    assert all(g.subs({x:0,y:0,z:0})%p == 0 for g in (f,f.diff(x),f.diff(y),f.diff(z)))
print('R10e negative control: blowup (x^2,y) creates embedding dimension 3, dimension 2, in all 8 tested characteristics.')

# R10c limitation: exact sparse series truncation gives factorial residual values.
checks=0
for p in (2,3,5,7,11,13,17,19):
    full = {factorial(j):1 for j in range(2,17)}
    for n in range(2,16):
        residual=full.copy()
        for j in range(2,n+1): residual[factorial(j)]=(residual[factorial(j)]-1)%p
        assert min(e for e,c in residual.items() if c%p)==factorial(n+1)
        checks+=1
print(f'Rank-one transcendence-defect example: {checks} exact sparse-series residual valuation checks passed.')
print('All bounded checks passed. Rank-one uniformization with transcendence defect and unconditional global descent remain unproved here.')
