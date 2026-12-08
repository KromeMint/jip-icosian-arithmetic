#!/usr/bin/env python3
"""Measure phase rank of true canonical products. Witness diagnostic, not blind factorization."""
from iam_golden_shadow_navigation_2026_12_08 import phase_count,Chart
from iam_golden_product_shadow_2026_12_08 import canonical,band,fib_cover,mul
from random import Random
from statistics import median,mean
from sympy import nextprime
from math import isqrt
rng=Random(20261208941)
for bits in (48,64,128,256):
    phase_ranks=[];ascending_ranks=[];defect_fractions=[];hits=[0]*5
    for _ in range(160):
        while True:
            p,q=[int(nextprime((1<<(bits//2-1))+rng.getrandbits(bits//2-1))) for _ in range(2)];N=p*q
            if p!=q and N.bit_length()==bits and p.bit_length()==q.bit_length()==bits//2:break
        L,H=band(N);r,s=fib_cover(H+1);l,h=2*r-s,3*r-s-1
        A,B=mul(canonical(p),canonical(q));rem=(B+1)*r-A*s
        radius=abs(rem-r);total=phase_count(L,H,r,s,l,h)
        phase_ranks.append(phase_count(L,H,r,s,max(l,r-radius),min(h,r+radius))/total)
        ascending_ranks.append(phase_count(L,B,r,s,l,h)/total)
        D=(B-N)**2-4*N*(A-N);defect_fractions.append(D/N)
        for i,k in enumerate((4,6,8,12,16)):
            hits[i]+=radius<=s//(1<<k)
    print(bits,'n',len(phase_ranks),'phase percentile mean/median',round(mean(phase_ranks),5),round(median(phase_ranks),5),
          'address order mean/median',round(mean(ascending_ranks),5),round(median(ascending_ranks),5),
          'D/N median',round(median(defect_fractions),5),'hits radius s/2^[4,6,8,12,16]',hits,flush=True)
