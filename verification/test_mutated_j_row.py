#!/usr/bin/env python3
"""Independent mutation test. The historical foundation j-row MUST be rejected."""
import importlib.util
from pathlib import Path
source=Path(__file__).with_name("verify_foundation_clean.py")
spec=importlib.util.spec_from_file_location("foundation_rebuilt",source)
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
V=m.vertices();S=set(V)
B=[tuple(m.E if n==j else m.Z for n in range(4)) for j in range(4)]
def wrong(a,b):
    w,x,y,z=a; W,X,Y,T=b
    out=list(m.qmul(a,b))
    out[2]=m.add(out[2],m.sub(m.mul(x,T),m.mul(z,X)))
    return tuple(out)
_,i,j,k=B
assert m.qmul(i,k)==m.signed_negative(j)
assert wrong(i,k)==j
assert wrong(m.qmul(i,i),k)!=wrong(i,wrong(i,k))
assert sum(wrong(a,b) in S for a in V for b in V)==4352
assert sum(m.qmul(a,b) in S for a in V for b in V)==14400
print("PASS mutation control: bad j-row fails basis orientation and associativity")
print("PASS mutation control: bad row 4352/14400, clean row 14400/14400")
