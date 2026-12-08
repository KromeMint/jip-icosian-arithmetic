"""Rank the true residual phase against addresses AND unit hypotheses.
The factor values are used only by the audit, not by any blind solver.
The null control uses random uniform *unit* residues at the same N and scale.
"""
from random import Random
from math import gcd,isqrt
from statistics import median,mean
from sympy import nextprime
from iam_dual_fib_residual_product_2026_12_08 import chart,center

def case(rng,bits):
    while True:
        p,q=sorted(int(nextprime(rng.randrange(2**(bits//2-1),2**(bits//2)))) for _ in range(2))
        if (p*q).bit_length()==bits and q<2*p and p!=q:return p,q

def mag(N,r,s,e):
    return abs(e*center((r*r*N%s)*pow(e,-1,s),s))

def unit(rng,s):
    while True:
        e=rng.randrange(1,s)
        if gcd(e,s)==1:return center(e,s)

def run():
    rng=Random(790823)
    for bits in (48,64,128,256):
        phase,units,null_phase,null_units=[],[],[],[]
        for i in range(160):
            p,q=case(rng,bits);N=p*q
            r,s,m=chart(N,2)
            if gcd(N,s)>1:continue
            truth=mag(N,r,s,center(-r*p,s))
            control=mag(N,r,s,unit(rng,s))
            # Midrank handles ties (same factor pair, opposite signs).
            samples=[mag(N,r,s,unit(rng,s)) for k in range(1024)]
            rank=lambda x:(sum(z<x for z in samples)+.5*sum(z==x for z in samples))/len(samples)
            phase.append(truth/(s//2)**2); units.append(rank(truth))
            null_phase.append(control/(s//2)**2); null_units.append(rank(control))
        print(bits,len(phase),"address_median",round(median(phase),5),"hypothesis_median",round(median(units),5),
              "null_address_median",round(median(null_phase),5),"null_hypotheses_median",round(median(null_units),5),
              "true_first_decile",sum(z<=.1 for z in units),"null_first_decile",sum(z<=.1 for z in null_units),flush=True)
if __name__=='__main__':run()
