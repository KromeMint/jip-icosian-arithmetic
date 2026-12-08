"""Independent exact periodic phase and parity-fold verification."""
from random import Random
from math import gcd,lcm
from functools import reduce
from operator import xor
def dep(rows):
    return {i for i in range(1<<len(rows)) if reduce(xor,(r for j,r in enumerate(rows) if i>>j&1),0)==0}
def fold(rows,ncols):
    live=[(r,1<<i) for i,r in enumerate(rows)]
    for c in range(ncols):
        hits=[i for i,(r,p) in enumerate(live) if r>>c&1]
        if not hits or len(hits)>5:continue
        pivot=min(hits,key=lambda i:live[i][0].bit_count())
        pr,pp=live[pivot]
        for i in hits:
            if i!=pivot:
                r,p=live[i];live[i]=(r^pr,p^pp)
        del live[pivot]
    result=set()
    for ids in dep([r for r,p in live]):
        orig=reduce(xor,(p for i,(r,p) in enumerate(live) if ids>>i&1),0)
        assert orig not in result;result.add(orig)
    return result
def main():
    rng=Random(457618);n=0
    for _ in range(400):
        m=rng.randrange(1,12);k=rng.randrange(1,10)
        rows=[rng.getrandbits(k) for i in range(m)]
        assert fold(rows,k)==dep(rows);n+=1
    print("PARITY_FOLD",n,"complete nullspaces preserved")
    for _ in range(400):
        n=rng.randrange(32,2000);ev=[]
        for i in range(rng.randrange(1,60)):
            p=rng.randrange(1,80);j=rng.randrange(p);w=rng.randrange(1,100)
            ev.append((p,j,w))
        T=1
        for p,j,w in sorted(ev):
            v=lcm(T,p)
            if v<=min(n,256):T=v
        tile=[0]*T;ref=[0]*n
        for p,j,w in ev:
            for z in range(j,n,p):ref[z]=(ref[z]+w)&65535
            if T%p==0:
                for z in range(j,T,p):tile[z]=(tile[z]+w)&65535
        score=[tile[i%T] for i in range(n)]
        for p,j,w in ev:
            if T%p:
                for z in range(j,n,p):score[z]=(score[z]+w)&65535
        assert score==ref
        cut=rng.randrange(0,1000)
        pos=[i for i,v in enumerate(score) if v>=cut]
        words=[0]*((n+63)//64);base=[0]*len(words)
        for rank,i in enumerate(pos):
            k=i//64
            if not words[k]:base[k]=rank
            words[k]|=1<<(i%64)
        for i in range(n):
            k=i//64;b=1<<(i%64)
            if words[k]&b:
                assert pos[base[k]+(words[k]&(b-1)).bit_count()]==i
            else:assert score[i]<cut
    print("PERIODIC_SCORE",400,"full arrays and packed rank maps verified")
if __name__=="__main__":main()
