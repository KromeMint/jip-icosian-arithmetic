#!/usr/bin/env python3
"""IAM bounded strict-chord arithmetic compiler.
Coordinates are evaluated exactly; arithmetic paths are strict segment meets,
not ideal points, external line extensions or inserted scalar coordinates.
"""
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import combinations
from random import Random
from time import perf_counter
import ast
import json
import argparse
from math import gcd,lcm
try:
    from iam_exact_area_probe_2026_12_08 import G,Z,O,P,parse,qm,scale,dot
except ImportError:
    from IAM_exact_area_probe import G,Z,O,P,parse,qm,scale,dot
from iam_native_geometric_incidence_2026_12_08 import crossing, sign
from iam_incidence_arithmetic_2026_12_08 import Frame,Real,Shadow,GF,Incidence

R=O/16
def ab(x):return x if sign(x)>=0 else -x

class Bounded:
    """Four rotated copies of each bounded real scalar, ratio registers.
    Each scalar is on the y axis in frame 0. Rotation is implemented by
    separate operations on the rotated seed and operand bundles, not by
    rotating the computed result.
    """
    def __init__(self,V,base=None,trace=False):
        self.base=V[119] if base is None else base; self.axis=qm(self.base,V[74]);
        self.V=V;self.Vset=set(V);self.meets=0;self.lifts=0;self.gates=0
        self.log=[];self.capture=trace;self.ids={v:i+1 for i,v in enumerate(V)} if trace else None;self.maxbits=0;self.seeds=[]
        for k in range(4):
            u=V[74] # i
            u0=V[119]
            for _ in range(k):u0=qm(u,u0)
            self.seeds.append(self.frame(qm(self.base,u0)))
        self.zero=tuple(f["origin"] for f in self.seeds)
        self.unit=tuple(f["Y"][16] for f in self.seeds)
        self.half=tuple(f["Y"][32] for f in self.seeds)
        ph=[]
        for f in self.seeds:
            g=f["gold"]
            p=self.meet(g,f["X"][15],*f["right"])
            q=self.meet(g,f["negativeX"][15],*f["left"])
            ph.append(self.meet(p,q,*f["ydiam"]))
        self.phi=tuple(ph)
        assert self.scalar(self.phi)==R*P/2
        assert self.scalar(self.half)==R/2
        self.constants={"0":Reg(self.zero,self.unit),"1":Reg(self.unit,self.unit),"phi":Reg(self.phi,self.half)}
        self.setup_meets=self.meets
    def meet(self,a,b,c,d):
        self.meets+=1
        got=crossing(a,b,c,d)
        if got is None:
            raise AssertionError(("non-strict or skew intersection",a,b,c,d))
        x,t,s=got
        # crossing() requires both strict parameters and exact agreement.
        if self.capture:
            ids=self.ids
            assert all(q in ids for q in (a,b,c,d)), "unconstructed geometric operand"
            if x not in ids:ids[x]=len(ids)+1
            self.log.append([ids[a],ids[b],ids[c],ids[d],ids[x]])
        for v in x:
            self.maxbits=max(self.maxbits,v.a.numerator.bit_length(),v.a.denominator.bit_length(),v.b.numerator.bit_length(),v.b.denominator.bit_length())
        return x
    def frame(self,u):
        def v(n):
            x=qm(u,self.V[n-1]);assert x in self.Vset;return x
        X=(v(1),v(120));Y=(v(46),v(75))
        origin=self.meet(*X,*Y)
        C=self.meet(v(1),v(75),v(28),v(31))
        D=self.meet(v(46),v(120),v(90),v(93))
        # Obtain both signs of each reciprocal via separate native frames.
        def seq(negative=False):
            if not negative:
                a1,b1=v(120),v(75);a2=self.meet(*X,v(88),v(107));b2=self.meet(*Y,v(12),v(119));c,d=C,D
            else:
                # antipodal original-node selection only
                def nv(n):
                    x=tuple(-x for x in v(n));assert x in self.Vset;return x
                a1,b1=nv(120),nv(75);a2=self.meet(*X,nv(88),nv(107));b2=self.meet(*Y,nv(12),nv(119));c,d=self.meet(nv(1),nv(75),nv(28),nv(31)),self.meet(nv(46),nv(120),nv(90),nv(93))
            A={1:a1,2:a2};B={1:b1,2:b2}
            for n in range(3,33):
                A[n]=self.meet(B[n-2],d,*X);B[n]=self.meet(A[n-2],c,*Y)
            return A,B
        A,B=seq();NA,NB=seq(True)
        # rational intersections n*x+m*y=1 with chosen signed axes.
        # vertices of square of half width r: 7+9=8+8=16.
        def corner(a,b):return self.meet(a[7],b[9],a[8],b[8])
        pp=corner(A,B);pm=corner(A,NB);mp=corner(NA,B);mm=corner(NA,NB)
        # Lift anchors (-2r,+r/2), (+2r,-r/2):
        # 4*n+m=32, e.g. n=4,m=16 or n=6,m=8.
        def liftcorner(a,b):return self.meet(a[4],b[16],a[6],b[8])
        lc=liftcorner(NA,B);ld=liftcorner(A,NB)
        g=self.meet(*Y,v(32),v(107))
        return dict(X=A,Y=B,negativeX=NA,negativeY=NB,origin=origin,xdiam=X,ydiam=Y,right=(pm,pp),left=(mm,mp),top=(mp,pp),bottom=(mm,pm),lc=lc,ld=ld,gold=g)
    def scalar(self,A):return dot(A[0],self.axis)
    def bound(self,A):
        # Verify all four rotated geometrical copies and scalar bound, not
        # used to synthesize any points.
        v=self.scalar(A);assert sign(R-ab(v))>=0
        expected=[(Z,v,Z,Z),(-v,Z,Z,Z),(Z,-v,Z,Z),(v,Z,Z,Z)]
        assert list(A)==[qm(self.base,q) for q in expected]
        return v
    def neg(self,A):return tuple(A[(k+2)%4] for k in range(4))
    def add(self,A,B):
        out=[]
        for k,f in enumerate(self.seeds):
            p=self.meet(A[k],f["X"][8],*f["right"])
            q=self.meet(B[k],f["negativeX"][8],*f["left"])
            out.append(self.meet(p,q,*f["ydiam"]))
        self.gates+=1
        return tuple(out)
    def mul(self,A,B):
        # b=0: return the zero point assembled from original diameter meets.
        if B==self.zero:return self.zero
        out=[]
        for k,f in enumerate(self.seeds):
            ap=self.meet(A[k],f["X"][8],*f["right"])
            an=self.meet(A[(k+2)%4],f["negativeX"][8],*f["left"])
            bp=self.meet(A[(k+2)%4],f["X"][8],*f["right"])
            bn=self.meet(A[k],f["negativeX"][8],*f["left"])
            bx=B[(k+3)%4];nx=B[(k+1)%4]
            bt=self.meet(bx,f["Y"][8],*f["top"])
            bb=self.meet(bx,f["negativeY"][8],*f["bottom"])
            nt=self.meet(nx,f["Y"][8],*f["top"])
            nb=self.meet(nx,f["negativeY"][8],*f["bottom"])
            p=self.meet(ap,an,bt,bb)
            q=self.meet(bp,bn,nt,nb)
            out.append(self.meet(p,q,*f["ydiam"]))
        self.gates+=1
        return tuple(out)
    def twice(self,A):
        # Perform strict amplification via opposite sign anchor heights.
        # Base y-axis input -> x-axis output 2a. Use prior rotated frame
        # (k+1) to get its x-axis output at frame k's positive y axis.
        out=[]
        for k in range(4):
            j=(k+1)%4;f=self.seeds[j]
            p=self.meet(A[j],f["lc"],*f["left"])
            q=self.meet(A[j],f["ld"],*f["right"])
            out.append(self.meet(p,q,*f["xdiam"]))
        self.lifts+=1
        return tuple(out)
    def fold(self,N,D):
        if D==self.zero:raise ZeroDivisionError
        while sign(R/2-ab(self.scalar(N)))>0 and sign(R/2-ab(self.scalar(D)))>0:
            N,D=self.twice(N),self.twice(D)
        return Reg(N,D)
    def op(self,kind,A,B=None):
        if kind=="neg":return Reg(self.neg(A.N),A.D)
        if kind in ("add","sub") and A.D==B.D:
            n=self.add(A.N,self.neg(B.N) if kind=="sub" else B.N);d=self.add(A.D,A.D);d=self.add(d,d)
        elif kind in ("add","sub"):
            n=self.add(self.mul(A.N,B.D),self.mul(self.neg(B.N) if kind=="sub" else B.N,A.D))
            d=self.mul(A.D,B.D);d=self.add(d,d);d=self.add(d,d)
        elif kind=="mul":n=self.mul(A.N,B.N);d=self.mul(A.D,B.D)
        elif kind=="div":
            if B.N==self.zero:raise ZeroDivisionError
            n=self.mul(A.N,B.D);d=self.mul(A.D,B.N)
        else:raise ValueError(kind)
        return self.fold(n,d)
    def twice_reg(self,A):
        return self.op("add",A,A)
    def inc(self,A):
        return self.op("add",A,Reg(A.D,A.D))
    def val(self,A):
        return self.bound(A.N)/self.bound(A.D)

@dataclass(frozen=True)
class Reg:
    N:tuple
    D:tuple

class Program:
    """Restricted expressions -> deduplicated arithmetic DAG, not values.
    All literals are synthesized from native 0 and 1 by dbl/inc/neg.
    phi is a native seed. Powers are compiled into multiplication chains.
    """
    def __init__(self):
        self.code=[];self.cache={};self.env={}
        self.zero=self.emit("const","0");self.one=self.emit("const","1");self.phi=self.emit("const","phi")
        self.env["phi"]=self.phi
    def emit(self,op,*args):
        if op in ("add","mul"):args=tuple(sorted(args))
        key=(op,args)
        if key not in self.cache:
            self.cache[key]=len(self.code);self.code.append(key)
        return self.cache[key]
    def integer(self,n):
        if n<0:return self.emit("neg",self.integer(-n))
        if n==0:return self.zero
        a=self.one
        for bit in bin(n)[3:]:
            a=self.emit("dbl",a)
            if bit=="1":a=self.emit("inc",a)
        return a
    def power(self,a,n):
        if n<0:return self.emit("div",self.one,self.power(a,-n))
        if n==0:return self.one
        r=None
        while n:
            if n&1:r=a if r is None else self.emit("mul",r,a)
            n//=2
            if n:a=self.emit("mul",a,a)
        return r
    def walk(self,node):
        if isinstance(node,ast.Constant) and type(node.value) is int:return self.integer(node.value)
        if isinstance(node,ast.Name) and node.id in self.env:return self.env[node.id]
        if isinstance(node,ast.UnaryOp):
            a=self.walk(node.operand)
            if isinstance(node.op,ast.USub):return self.emit("neg",a)
            if isinstance(node.op,ast.UAdd):return a
        if isinstance(node,ast.BinOp):
            a=self.walk(node.left)
            if isinstance(node.op,ast.Pow):
                n=ast.literal_eval(node.right)
                if type(n) is not int:raise ValueError("integer exponent required")
                return self.power(a,n)
            name={ast.Add:"add",ast.Sub:"sub",ast.Mult:"mul",ast.Div:"div"}.get(type(node.op))
            if name:return self.emit(name,a,self.walk(node.right))
        raise ValueError("unsupported syntax: "+ast.dump(node))
    def compile(self,expr):
        return self.walk(ast.parse(expr,mode="eval").body)
    def bind(self,name,expr):
        if name=="phi":raise ValueError("phi is native")
        self.env[name]=self.compile(expr)
    def plan(self,out):
        live=set();stack=[out]
        while stack:
            i=stack.pop()
            if i in live:continue
            live.add(i);op,args=self.code[i]
            if op!="const":stack.extend(args)
        depth={}
        for i in sorted(live):
            op,args=self.code[i];depth[i]=0 if op=="const" else 1+max(depth[j] for j in args)
        return [(i,*self.code[i]) for i in sorted(live)],max(depth.values())
    def execute(self,backend,out):
        table={};plan,depth=self.plan(out)
        for i,op,args in plan:
            if op=="const":r=backend.constants[args[0]]
            elif op=="dbl":r=backend.twice_reg(table[args[0]])
            elif op=="inc":r=backend.inc(table[args[0]])
            else:r=backend.op(op,*(table[j] for j in args))
            table[i]=r
        return table[out]
    def stats(self,out):
        plan,depth=self.plan(out)
        return sum(op!="const" for _,op,args in plan),depth

class Projective:
    def __init__(self,V,F):
        self.f=Frame(V,F);self.constants={"0":self.f.O,"1":self.f.U,"phi":self.f.phi}
    def op(self,kind,A,B=None):
        return getattr(self.f,kind)(A) if kind=="neg" else getattr(self.f,kind)(A,B)
    def twice_reg(self,A):return self.op("add",A,A)
    def inc(self,A):return self.op("add",A,self.f.U)
    def val(self,A):return self.f.value(A)

def reference(expr,env=None):
    env={"phi":P,**(env or {})}
    def go(n):
        if isinstance(n,ast.Constant) and type(n.value) is int:return G(n.value)
        if isinstance(n,ast.Name):return env[n.id]
        if isinstance(n,ast.UnaryOp):
            x=go(n.operand);return -x if isinstance(n.op,ast.USub) else x
        if isinstance(n,ast.BinOp):
            a=go(n.left)
            if isinstance(n.op,ast.Pow):return a**ast.literal_eval(n.right)
            b=go(n.right)
            return {ast.Add:lambda:a+b,ast.Sub:lambda:a-b,ast.Mult:lambda:a*b,ast.Div:lambda:a/b}[type(n.op)]()
        raise ValueError
    return go(ast.parse(expr,mode="eval").body)

def trace_export(B,A,expr,program,out):
    ids=B.ids
    return {"format":"IAM strict segment MEET trace v1","expr":expr,
            "native_seed_count":120,"instruction_fields":["endpoint1","endpoint2","endpoint3","endpoint4","result"],
            "instructions":B.log,"registers":{"numerator":[ids[q] for q in A.N],"denominator":[ids[q] for q in A.D]},
            "program":[[i,op,list(args)] for i,op,args in program.plan(out)[0]]}

def replay(V,T):
    """Independent replay: only original 120 vertices and integer instructions."""
    points={i+1:v for i,v in enumerate(V)}
    point_ids={v:i+1 for i,v in enumerate(V)}
    for a,b,c,d,e in T["instructions"]:
        z=crossing(*(points[i] for i in (a,b,c,d)))
        assert z is not None
        x=z[0]
        if x in point_ids:assert e==point_ids[x]
        else:
            assert e==len(points)+1;points[e]=x;point_ids[x]=e
    N=[points[i] for i in T["registers"]["numerator"]];D=[points[i] for i in T["registers"]["denominator"]]
    assert D[0][1]!=Z
    for A in (N,D):
        v=A[0][1]
        assert A==[(Z,v,Z,Z),(-v,Z,Z,Z),(Z,-v,Z,Z),(v,Z,Z,Z)]
        assert sign(R-ab(v))>=0
    return N[0][1]/D[0][1],len(points)

def homogeneous_replay(V,T):
    """Independent homogeneous arithmetic replay with no golden-field inversion
    in the point-construction path. Integer-content folds keep the exact
    projective representative compact. Strict order is checked by cross minors.
    """
    I=Incidence(Real())
    def compact(q):
        # All raw input coefficients are integral. Multiply by the conjugate
        # of h, making h rational, then strip common INTEGER content.
        assert q[-1]!=Z
        q=tuple(z*q[-1].conj() for z in q)
        assert q[-1].b==0
        assert all(z.a.denominator==z.b.denominator==1 for z in q)
        d=0
        for z in q:
            d=gcd(d,z.a.numerator);d=gcd(d,z.b.numerator)
        if sign(q[-1])<0:d=-d
        return tuple(G(z.a.numerator//d,z.b.numerator//d) for z in q)
    def seed(v):
        v=v+(O,);d=1
        for z in v:d=lcm(d,z.a.denominator,z.b.denominator)
        return compact(tuple(d*z for z in v))
    def strict(a,b,x):
        assert all(sign(q[-1])>0 for q in (a,b,x))
        for j in range(4):
            w=b[j]*a[-1]-a[j]*b[-1]
            if w!=Z:
                d=sign(w)
                return d*sign(x[j]*a[-1]-a[j]*x[-1])>0 and d*sign(b[j]*x[-1]-x[j]*b[-1])>0
        return False
    pts={i+1:seed(v) for i,v in enumerate(V)};ids={q:i for i,q in pts.items()}
    # Prohibit field division in the entire new-point construction path.
    # (int // above divides common integer content, not a field element.)
    I.F.div=lambda *args:(_ for _ in ()).throw(AssertionError("field division in homogeneous path"))
    maxbits=0
    for a,b,c,d,e in T["instructions"]:
        A,B,C,D=(pts[i] for i in (a,b,c,d))
        raw=I.intersection(A,B,C,D)
        assert raw[-1]!=Z
        if sign(raw[-1])<0:raw=tuple(-z for z in raw)
        assert strict(A,B,raw) and strict(C,D,raw)
        X=compact(raw)
        for z in raw:maxbits=max(maxbits,z.a.numerator.bit_length(),z.b.numerator.bit_length())
        if X in ids:assert ids[X]==e
        else:
            assert e==len(pts)+1;pts[e]=X;ids[X]=e
    N=pts[T["registers"]["numerator"][0]];D=pts[T["registers"]["denominator"][0]]
    # Only final external readout divides.
    result=(N[1]*D[-1])/(D[1]*N[-1])
    assert result==reference(T["expr"])
    return result,maxbits,len(pts)

def layer_schedule(V,T):
    """First-witness spatial dependency graph; independent intersections can
    be evaluated as a single layer, duplicate witnesses removed."""
    depth={i:0 for i in range(1,121)};layers={}
    for a,b,c,d,e in T["instructions"]:
        if e in depth:continue
        lev=1+max(depth[i] for i in (a,b,c,d));depth[e]=lev
        layers.setdefault(lev,[]).append((a,b,c,d,e))
    pts={i+1:v for i,v in enumerate(V)}
    for lev,ops in sorted(layers.items()):
        new={}
        for a,b,c,d,e in ops:
            z=crossing(*(pts[i] for i in (a,b,c,d)));assert z is not None
            new[e]=z[0]
        pts.update(new)
    assert len(pts)==len(depth)
    N=pts[T["registers"]["numerator"][0]];D=pts[T["registers"]["denominator"][0]]
    assert N[1]/D[1]==reference(T["expr"])
    return len(layers),max(map(len,layers.values())),len(depth)-120

def wide(V,start=256):
    # Separate extended-width run, reset geometry setup once.
    B=Bounded(V);rng=Random(102416);t=perf_counter()
    for w in (8,16,32,64,128):rng.getrandbits(w)
    for w in (256,512,1024):
        a=rng.getrandbits(w)|(1<<(w-1))
        if w<start:continue
        expr=f"(({a}+phi)*(phi-1))/(phi+1)"
        p=Program();o=p.compile(expr);t0=perf_counter();c=B.meets;l=B.lifts
        A=p.execute(B,o);assert B.val(A)==reference(expr)
        print("wide",w,"dag",p.stats(o),"strict meets",B.meets-c,"scalar lifts",B.lifts-l,"seconds",round(perf_counter()-t0,3),"max coefficient bits",B.maxbits)
    print("PASS extended width seconds",round(perf_counter()-t,3))

def test(V,trace_path):
    t=perf_counter();B=Bounded(V);Pj=Projective(V,Real())
    print("strict native setup meets",B.setup_meets,"phi",B.val(B.constants["phi"]))
    # Raw kernels and lifted scale using a safe bounded set of constructed operands.
    p=Program()
    for expr in ["0","1","-1","phi","1/3","-phi/7","(3-phi)/11","-2"]:
        out=p.compile(expr);A=p.execute(B,out);assert B.val(A)==reference(expr)
    print("constant, negative and zero seed constructions passed")
    # Program-level exact comparisons. The oracle is never used to place a point.
    cases=["phi*phi-phi-1","(phi+1)/(phi-1)","(phi-1)**-7","(2*phi+3)*(7-phi)/(5+2*phi)",
           "(phi+1)*(phi+1)+(phi+1)/(phi-1)","0*phi","phi*0","0/phi","-phi+phi",
           "(1/3-2/5)/(phi+1)","(phi-2)**9","((phi+1)/(phi-1))**3",
           "(7-4*phi)/(3+2*phi)","(123+phi)/(56-phi)"]
    rng=Random(60016)
    for i in range(12):
        a,b,c,d=[rng.randint(-8,8) for _ in range(4)]
        cases.append(f"(({a})+({b})*phi)*(({c})-({d})*phi)/(1+phi)")
    total=0
    for expr in cases:
        p=Program();out=p.compile(expr);before=B.meets;start=perf_counter()
        A=p.execute(B,out);ref=reference(expr)
        assert B.val(A)==ref and Pj.val(p.execute(Pj,out))==ref
        print("expr",expr,"value",ref,"dag",p.stats(out),"strict meets",B.meets-before,"seconds",round(perf_counter()-start,3));total+=1
    for Backend in (B,Pj):
        for expr in ("1/0","phi/(phi*phi-phi-1)"):
            p=Program();out=p.compile(expr)
            try:p.execute(Backend,out)
            except ZeroDivisionError:pass
            else:raise AssertionError("zero division accepted")
    print("compiled exact programs",total,"zero division rejects 4/4")
    # Rotated native frames, all four phase copies in each frame.
    for i in (1,32,47,75,108):
        b=Bounded(V,V[i-1]);p=Program();o=p.compile("(phi+2)*(phi-1)/(phi+1)")
        assert b.val(p.execute(b,o))==reference("(phi+2)*(phi-1)/(phi+1)")
    print("carrier-transported frame programs 5/5 (each four rotated copies)")
    # Wide literal programs use native dbl and inc, ratio arithmetic with
    # equal-denominator paths and geometrical common scale lifts.
    rng=Random(102416)
    for width in (8,16,32,64,128):
        a=rng.getrandbits(width)|(1<<(width-1))
        # Construct exact width-bit integer from native units; one literal,
        # plus nontrivial golden operations.
        expr=f"(({a}+phi)*(phi-1))/(phi+1)"
        p=Program();o=p.compile(expr);t0=perf_counter();c=B.meets;l=B.lifts
        A=p.execute(B,o);assert B.val(A)==reference(expr)
        print("width",width,"dag",p.stats(o),"strict meets",B.meets-c,"scalar lifts",B.lifts-l,"seconds",round(perf_counter()-t0,3),"max coefficient bits",B.maxbits)
    # Same compiled DAG over both split roots, inert and ramified residue
    # fields, including exceptional geometry primes. Projective only here:
    # ordered strict interior is not defined in finite fields.
    expr="(phi*phi-phi-1)+(37*phi-19)/(phi+1)"
    p=Program();o=p.compile(expr);n=0
    for prime in (3,5,7,11,13,17,19,29,41,61,109,241,257):
        roots=[r for r in range(prime) if (r*r-r-1)%prime==0] or [None]
        for root in roots:
            f=GF(prime,root);b=Projective(V,f)
            assert b.val(p.execute(b,o))==f.conv(reference(expr));n+=1
    print("same DAG prime residue projective backends",n,"/20 passed")
    # Provenance trace: replay each listed intersection from native point
    # IDs only, including all setup, without executing arithmetic macros.
    expr="(phi+1)/(phi-1)"
    p=Program();o=p.compile(expr);b=Bounded(V,trace=True);a=p.execute(b,o)
    T=trace_export(b,a,expr,p,o);val,points=replay(V,T)
    assert val==b.val(a)==reference(expr)
    if trace_path:
        with open(trace_path,"w") as fp:json.dump(T,fp,separators=(",",":"));fp.write("\n")
    print("strict native provenance replay",len(T["instructions"]),"crossings",points,"unique points","value",val)
    print("PASS elapsed seconds",round(perf_counter()-t,3))

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--expr",help="compile and run an exact expression over integers and phi")
    ap.add_argument("--backend",choices=["bounded","projective"],default="bounded")
    ap.add_argument("--trace-out")
    ap.add_argument("--wide",action="store_true",help="extended 256/512/1024-bit tests")
    ap.add_argument("--wide-start",type=int,default=256,choices=[256,512,1024])
    ap.add_argument("--replay",help="replay a saved strict geometric trace and its parallel layers")
    args=ap.parse_args();V,_=parse()
    if args.replay:
        with open(args.replay) as fp:T=json.load(fp)
        print("replay",replay(V,T),"first-witness layer schedule (layers,max width,new points)",layer_schedule(V,T))
        print("homogeneous replay (result, raw coordinate max bits, total points)",homogeneous_replay(V,T))
    elif args.wide:wide(V,args.wide_start)
    elif args.expr is None:test(V,args.trace_out)
    else:
        p=Program();o=p.compile(args.expr)
        b=Bounded(V,trace=bool(args.trace_out)) if args.backend=="bounded" else Projective(V,Real())
        a=p.execute(b,o)
        print("expression",args.expr,"DAG instructions/depth",p.stats(o),"result",b.val(a))
        if args.trace_out:
            if args.backend!="bounded":raise ValueError("strict trace requires bounded backend")
            T=trace_export(b,a,args.expr,p,o);assert replay(V,T)[0]==b.val(a)
            with open(args.trace_out,"w") as fp:json.dump(T,fp,separators=(",",":"));fp.write("\n")
if __name__=="__main__":main()
