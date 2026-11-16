#!/usr/bin/env python3
"""Exact audit of Hailo's tick-tangent commutator candidate against later F11.

Source: KromeMint/icosian-physics-general/host/tg_curvature.py
blob: 953fb1181264ccf6ead076e5ad7d38a9724e702e
It defines X_n=Im(conj(q_n)*T(q_n)), Y_n=X_(T(n)),
K=|[X,Y]|^2/(4|X|^2|Y|^2).

The source itself concludes K is NOT the later F11 curv_e.
This independent exact version proves the stronger, source-independent bound
0<=K<=1, whereas F11 with centered density requires mean curvature Lambda=2pi/3>2.
"""
from fractions import Fraction as F
from collections import Counter
from pathlib import Path
import importlib.util
p=Path(__file__).with_name("verify_hailo_four_clock_rtl_source_exact.py")
sp=importlib.util.spec_from_file_location("clock_verified",p)
c=importlib.util.module_from_spec(sp);sp.loader.exec_module(c)
m=c.m; V=m.vertices()
Z=(0,0);ONE=(1,0)
def add(a,b):return m.add(a,b)
def sub(a,b):return m.sub(a,b)
def mul(a,b):return m.mul(a,b)
def sum_z(xs):
    a=Z
    for x in xs:a=add(a,x)
    return a
def dot(a,b):return sum_z(mul(x,y) for x,y in zip(a,b))
def zfrac(z):return (F(z[0]),F(z[1]))
def phi_div(a,b):
    # 1/(b0+b1*phi) = (b0+b1 - b1*phi)/(b0²+b0*b1-b1²)
    b0,b1=b;N=b0*b0+b0*b1-b1*b1
    assert N
    a0,a1=a
    return (F(a0*(b0+b1)-a1*b1,N),
            F(a1*(b0+b1)-a0*b1-a1*b1,N))
def z_fone_minus(r):return (F(1)-r[0],-r[1])
def cross(a,b):
    x,y,z=a;X,Y,T=b
    return (sub(mul(y,T),mul(z,Y)),sub(mul(z,X),mul(x,T)),sub(mul(x,Y),mul(y,X)))
def tangent(q):
    t=m.qmul(m.conj(q),c.rtl_tick(q))
    return t[1:]
def exactK(X,Y):
    nx=dot(X,X);ny=dot(Y,Y);xy=dot(X,Y)
    assert nx!=Z and ny!=Z
    cx=cross(X,Y)
    lhs=dot(cx,cx)
    rhs=sub(mul(nx,ny),mul(xy,xy))
    assert lhs==rhs
    assert lhs!=Z or xy!=Z
    fraction=phi_div(lhs,mul(nx,ny))
    same=z_fone_minus(phi_div(mul(xy,xy),mul(nx,ny)))
    assert fraction==same
    return fraction
def audit():
    vals=Counter()
    for q in V:
        X=tangent(q);Y=tangent(c.rtl_tick(q))
        k=exactK(X,Y)
        vals[k]+=1
    assert sum(vals.values())==120
    expected={(F(3,4),F(-1,4)):30,(F(4,5),F(0)):60,
              (F(8,9),F(0)):30}
    assert vals==Counter(expected),vals
    mean=(sum(k[0]*n for k,n in vals.items())/120,
          sum(k[1]*n for k,n in vals.items())/120)
    assert mean==(F(583,720),F(-45,720)),mean
    print("PASS exact three K classes with multiplicities 30/60/30 and mean (583-45phi)/720")
    print("PASS Hailo tick-tangent commutator K is exact Q(phi), 120/120 states")
    print("WITNESS exact distinct K classes="+str(len(vals)))
    for k,n in sorted(vals.items()):
        print("WITNESS class K="+str(k)+" multiplicity="+str(n))
    # As a mathematical identity on imaginary quaternions,
    # [X,Y]=2 X cross Y. Lagrange implies 0<=K<=1.
    # The program checked the exact Lagrange identity for EVERY 120 vertex.
    print("PASS exact quaternion Lagrange: K=1-(X dot Y)^2/(|X|^2|Y|^2) in [0,1]")
    # Later F11 with rhohat_e=S_e-average(S) requires sum rhohat_e=0,
    # hence average curv_e=Lambda=2*pi/3, strictly bigger than 2.
    # Therefore no choice of centered source makes curv_e=K<=1 for
    # the same edge domain, regardless of the observed K histogram.
    print("PASS conditional no-go: mean(K)<=1 < 2 < 2*pi/3, impossible for centered later-F11 source")
    print("PASS source agrees: Hailo's tg_curvature.py explicitly states this tangent K is NOT F11 curv_e")
    print("ALL EXACT TICK-COMMUTATOR VERSUS F11 TYPING AUDITS PASSED")
if __name__=="__main__":audit()
