"""Integer recovery of every planar coefficient on a side-six four-torus."""
from collections import defaultdict
from itertools import combinations,product
import json
import random


def main():
    N=6
    rng=random.Random(159)
    def move(x,i,n):
        v=list(x)
        v[i]=(v[i]+n)%N
        return tuple(v)
    matrices=defaultdict(int)
    edges={}
    coefficients={}
    for x in product(range(N),repeat=4):
        for i,j in combinations(range(4),2):
            for u,v in [(1,1),(2,1),(1,2)]:
                key=x,i,j,u,v
                coeff=rng.randrange(-9,10)
                coefficients[key]=coeff
                loop=[]
                a=x
                for axis,n in [(i,u),(j,v),(i,-u),(j,-v)]:
                    sg=1 if n>0 else -1
                    for _ in range(abs(n)):
                        b=move(a,axis,sg)
                        loop.append(((a if sg==1 else b,axis),sg))
                        a=b
                assert a==x
                for (e,s),(f,t) in combinations(loop,2):
                    if e[1]==f[1]:
                        matrices[tuple(sorted((e,f)))]+=coeff*s*t
                long_axis=j if v==2 else i
                sel=i if u==v else (j if u==2 else i)
                length=1 if u==v else 2
                axis=j if u==v else long_axis
                edges[key]=tuple(sorted(((x,sel),(move(x,axis,length),sel))))
    assert len(set(edges.values()))==len(edges)
    for key,e in edges.items():
        x,i,j,u,v=key
        value=-matrices[e]
        if u==v:
            value-=coefficients[(x,i,j,2,1)]+coefficients[(move(x,i,-1),i,j,2,1)]
        assert value==coefficients[key]
    print(json.dumps(dict(period=N,loop_count=len(edges),signed_arrays_seed=159,
                          coincident_witnesses=len(edges)-len(set(edges.values())))))
if __name__=='__main__':
    main()
