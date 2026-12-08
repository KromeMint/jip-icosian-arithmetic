"""Exact nonadjacent and trace/antitrace seam audit, including shared-modulus kernel."""
from math import gcd,lcm
from random import Random
from collections import Counter

F=[0,1]
for _ in range(1,400):F.append(F[-1]+F[-2])
L=[2,1]+[0]*(len(F)-2)
for m in range(2,len(L)):L[m]=L[m-1]+L[m-2]

def center(x,m):return (x+m//2)%m-m//2
def seam(n,r,s,u,t):
    e=center(-r*n,s);E=center(-u*n,t)
    D=t*r-s*u;g=gcd(s,t);m=lcm(s,t);h=gcd(D//g,m)
    H=(s*E-t*e)//g
    assert (s*E-t*e)%g==0 and (H-(D//g)*n)%m==0 and H%h==0
    v=(H//h)*pow(D//g//h,-1,m//h)%(m//h)
    assert (n-v)%(m//h)==0
    a=-pow(r,-1,s)*e%s;A=-pow(u,-1,t)*E%t
    assert a%g==A%g
    q=(a+s*(((A-a)//g)*pow(s//g,-1,t//g)%(t//g)))%m
    assert q==n%m
    return g,h

def rows(N,m):
    return [(a,N*pow(a,-1,m)%m) for a in range(m) if gcd(a,m)==1]

def exhaustive():
    checks=0;charts=0
    for s,t in [(8,34),(8,144),(8,2584),(13,21),(13,47),(21,47),(34,76),(34,55),(55,123),(55,144)]:
        g=gcd(s,t)
        for N in [143,221,437,667]:
            if gcd(N,s*t)!=1:continue
            m=lcm(s,t);out=set();ss=s//g;tt=t//g;inv=pow(ss,-1,tt)
            for a,b in rows(N,s):
                for c,d in rows(N,t):
                    if a%g!=c%g:continue
                    assert b%g==d%g
                    p=a+s*((c-a)//g*inv%tt);q=b+s*((d-b)//g*inv%tt)
                    assert (p,q) not in out and (p*q-N)%m==0
                    out.add((p,q))
            assert out==set(rows(N,m))
            checks+=len(out);charts+=1
    print("EXHAUSTIVE",charts,"charts",checks,"distinct compatible pairs and exact unit hyperbolas")

def main():
    exhaustive();rng=Random(54821);hists=Counter();checks=0
    for _ in range(1200):
        m=rng.randrange(4,160);n=rng.randrange(m+1,220);r,s=F[m-1],F[m];u,t=F[n-1],F[n]
        assert t*r-s*u==(-1)**m*F[n-m]
        assert gcd(s,t)==F[gcd(m,n)]
        z=rng.getrandbits(rng.randrange(32,513))
        g,h=seam(z,r,s,u,t);hists["nonadjacent_nonunit"]+=h>1;checks+=1
        u,t=L[m-1],L[m]
        assert t==2*r+s and u==2*s-r and t*r-s*u==2*(-1)**m and t*t-5*s*s==4*(-1)**m
        assert u*u+u*t-t*t==-5*(-1)**m
        g,h=seam(z,r,s,u,t);assert g in (1,2) and h==1
        hists["trace_shared_two"]+=g==2;checks+=1
    print("SEAMS",checks,"checks",dict(hists))
    print("KERNEL_EXAMPLE",seam(1234567,F[5],F[6],F[17],F[18]),"s,t",F[6],F[18])
if __name__=='__main__':main()
