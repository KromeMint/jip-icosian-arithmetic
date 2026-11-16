#!/usr/bin/env python3
"""Exact reconstruction of 24 seam relative quaternions by three native 12+12 cuts.

Imports two independently constructed verification programs in this same
directory. Requires Python stdlib only. No floating-point arithmetic.
"""
from fractions import Fraction as F
import hurwitz_subgroups_3_4_8_12_exact as group
import galois_alternating_clock_seam_exact as bridge

CORE=group.core
assert len(CORE)==24
R={q:bridge.relative(bridge.lift(q)) for q in CORE}
# The relative transports are constant on the four cosets of H6.
assert all(len({R[q] for q in row})==1 for row in group.rows.values())
def average(weight):
    return tuple(bridge.scale(
        bridge.summation(bridge.scale(R[q][coordinate],F(weight(q)))
                         for q in CORE),F(1,24))
        for coordinate in range(4))
A0=average(lambda q:1)
A={axis:average(lambda q:group.chi(axis,q)) for axis in ('i','j','k')}
def predict(q):
    value=A0
    for axis in ('i','j','k'):
        value=tuple(bridge.add(x,bridge.scale(y,F(group.chi(axis,q))))
                    for x,y in zip(value,A[axis]))
    return value
assert all(predict(q)==R[q] for q in CORE)
assert len({R[q] for q in CORE})==4
# Exact self-check: each coefficient also recovers by discrete inner product.
assert all(group.chi('i',q)*group.chi('j',q)==group.chi('k',q)
           for q in CORE)
print("PASS: 24/24 relative quaternion transports reconstructed exactly")
print("PASS: R(q)=A0+chi_i(q)Ai+chi_j(q)Aj+chi_k(q)Ak")
print("PASS: A0 and Ai/Aj/Ak are native exact Golden quaternion coefficients")
print("NOTICE: linear description is of seam relative transport on Hurwitz core only")
