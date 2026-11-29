"""Pivot minor, cubic witnesses and periodic ownership for four-dimensional cube translates."""
from itertools import combinations,product
import json
from fractions import Fraction
from cube_check import boundary,coefficients,face,rank


def det(m):
    m=[list(map(Fraction,r)) for r in m]
    out=1
    for i in range(len(m)):
        j=next(j for j in range(i,len(m)) if m[j][i])
        if j!=i:
            m[i],m[j]=m[j],m[i]
            out=-out
        piv=m[i][i]
        out*=piv
        for j in range(i+1,len(m)):
            q=m[j][i]/piv
            m[j]=[a-q*b for a,b in zip(m[j],m[i])]
    return int(out)


def main():
    faces=[face(i,s) for i,s in product(range(3),range(2))]
    labels=[(i,j) for i,j in combinations(range(6),2) if i//2!=j//2]
    bends=[boundary([faces[i],faces[j]]) for i,j in labels]
    links=sorted({(a,b) for w in bends for a,b,_ in w})
    inc=[{(a,b):s for a,b,s in w} for w in bends]
    pairs=[pair for pair in combinations(links,2) if all(
        len({v[i] for e in pair for v in e})==2 for i in range(3))]
    mat=[[u.get(e,0)*u.get(f,0) for u in inc] for e,f in pairs]
    columns=[]
    for j,col in enumerate(zip(*mat)):
        if rank([c for _,c in columns]+[col])>len(columns):
            columns.append((j,col))
    pivots=[i for i,_ in columns]
    rows=[]
    for i,row in enumerate(mat):
        v=[row[j] for j in pivots]
        if rank([q for _,q in rows]+[v])>len(rows):
            rows.append((i,v))
    minor=det([v for _,v in rows])
    assert len(mat)==30 and len(pivots)==9 and minor
    nulls=[[(int(2*i in ids)-int(2*i+1 in ids)) for ids in labels] for i in range(3)]
    assert rank(nulls)==3 and all(sum(x*y for x,y in zip(row,h))==0 for h in nulls for row in mat)
    a=((0,0,0),(0,0,1))
    b=((0,0,0),(0,1,0))
    thirds=[((0,0,1),(1,0,1)),((0,1,0),(1,1,0)),((1,0,0),(1,0,1))]
    triples=[(a,b,e) for e in thirds]
    cs=[]
    for triple in triples:
        field={e:[int(e==t) for t in triple] for e in links}
        curved=[coefficients(w,field)[1] for w in bends]
        flat=[coefficients(boundary([f]),field)[1] for f in faces]
        cs.append([sum(x*y for x,y in zip(h,curved))-2*(flat[2*i]-flat[2*i+1])
                   for i,h in enumerate(nulls)])
    assert cs==[[1,1,0],[-1,0,-1],[0,-1,-1]] and abs(det(cs))==2
    witnesses=[pairs[i] for i,_ in rows]+triples
    N=6
    owned=0
    for axes in combinations(range(4),3):
        for base in product(range(N),repeat=4):
            for selected in witnesses:
                pts=[tuple((c+(u[axes.index(i)] if i in axes else 0))%N for i,c in enumerate(base))
                     for e in selected for u in e]
                recovered=[]
                for i in range(4):
                    s={v[i] for v in pts}
                    if len(s)==1:
                        assert i not in axes
                        recovered.append(next(iter(s)))
                    else:
                        assert i in axes and len(s)==2
                        recovered.append(next(x for x in s if (x+1)%N in s))
                assert tuple(recovered)==base
                owned+=1
    print(json.dumps(dict(period=N,bent_labels=labels,pivots=pivots,rows=[i for i,_ in rows],
          minor=minor,cubic_witnesses=cs,periodic_ownerships_checked=owned)))
if __name__=='__main__':
    main()
