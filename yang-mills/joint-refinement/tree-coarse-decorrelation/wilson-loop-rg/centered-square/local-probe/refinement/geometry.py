"""Unoriented fine-link supports of translated square words and their connectors."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations_with_replacement, permutations, product
import json


def segment(start, axis, displacement):
    links = []
    at = list(start)
    step = 1 if displacement >= 0 else -1
    for _ in range(abs(displacement)):
        if step < 0:
            at[axis] -= 1
        links.append((*at,axis))
        if step > 0:
            at[axis] += 1
    return frozenset(links), tuple(at)


class Geometry:
    def __init__(self, m, order, marks):
        self.m = m
        self.order = order
        self.first, self.second = [axis for axis in order if axis != 2]
        self.connectors = {}
        self.edges = {}
        self.sides = {}
        for mark in marks:
            at = (0,0,0)
            path = set()
            for axis in order:
                part,at = segment(at,axis,mark[axis])
                path.update(part)
            assert at == mark
            self.connectors[mark] = path
            faces = {}
            for moving, fixed in ((0,1),(1,0)):
                for far in (False,True):
                    at = list(mark)
                    at[fixed] += m*far
                    side,_ = segment(at,moving,m)
                    faces[fixed,far] = side
            self.sides[mark] = faces
            self.edges[mark] = set.union(set(),*faces.values())
            assert len(self.edges[mark]) == 4*m

    def check_free(self, chosen, mark, active):
        assert active and active <= self.edges[mark]
        for other in chosen:
            assert active.isdisjoint(self.connectors[other]), (chosen,mark,"connector")
            if other != mark:
                assert active.isdisjoint(self.edges[other]), (chosen,mark,"other loop")

    def side(self, chosen, mark, axis, far):
        active = self.sides[mark][axis,far]
        assert len(active)==self.m
        self.check_free(chosen,mark,active)

    def pair(self, chosen, a, b):
        # Both occurrences in one layer; other marked layers may have connectors.
        assert a[2]==b[2]
        first, second = self.first, self.second
        if a==b:
            self.side(chosen,a,first,True)
        elif a[first]!=b[first]:
            winner=max((a,b),key=lambda v:v[first])
            self.side(chosen,winner,first,True)
        else:
            bottom, top=sorted((a,b),key=lambda v:v[second])
            if top[second]+self.m != 0:
                self.side(chosen,top,second,True)
            else:
                self.side(chosen,bottom,second,False)

    def inspect(self, chosen):
        layers=defaultdict(list)
        for mark in chosen:
            layers[mark[2]].append(mark)
        singletons=0
        for level,items in layers.items():
            if level==0:
                continue
            for axis in (self.first,self.second):
                counts=Counter(mark[axis]%self.m for mark in items)
                for mark in items:
                    if counts[mark[axis]%self.m]==1:
                        far=axis==self.first or mark[axis]+self.m!=0
                        self.side(chosen,mark,axis,far)
                        singletons+=1
            if len(items)==2:
                self.pair(chosen,*items)
        return singletons

    def haar_eliminate(self, marks):
        # At beta=0 a single unshared edge suffices. Choose one on an outer row.
        remaining=set(marks)
        while remaining:
            layer=min(v[2] for v in remaining)
            plane=[v for v in remaining if v[2]==layer]
            second=self.second
            top=max(v[second] for v in plane)
            use_upper=top+self.m!=0
            row=top if use_upper else min(v[second] for v in plane)
            last=max((v for v in plane if v[second]==row),key=lambda v:v[self.first])
            edge=max(self.sides[last][second,use_upper],key=lambda e:e[self.first])
            self.check_free(remaining,last,{edge})
            remaining.remove(last)


def checked_geometry():
    pairs=tuples=singles=haar_steps=0
    for m,order in product((1,2,3,4),permutations(range(3))):
        marks=list(product((-m,1,m+1),(-m,0,m,m+1),(-m,0,m)))
        geom=Geometry(m,order,marks)
        for a,b in combinations_with_replacement(marks,2):
            if a[2]==b[2]:
                geom.pair((a,b),a,b)
            else:
                target=a if a[2]!=0 else b
                geom.side((a,b),target,geom.first,True)
            pairs+=1
        geom.haar_eliminate(marks)
        haar_steps+=len(marks)
        if m==2:
            restricted=marks[::3]+marks[1::9]+marks[2::9]
            for chosen in combinations_with_replacement(restricted,4):
                singles+=geom.inspect(chosen)
                tuples+=1
    # Four nearby translated squares can all lack a private COMPLETE side.
    rectangle=list(product((0,1),(0,1),(1,)))
    geom=Geometry(3,(0,1,2),rectangle)
    for mark in rectangle:
        others=set.union(set(),*(geom.edges[v] for v in rectangle if v!=mark))
        assert all(side & others for side in geom.sides[mark].values())
    geom.haar_eliminate(rectangle)
    return dict(orders=6, two_mark_cases=pairs, four_mark_cases=tuples,
                singleton_sides_checked=singles, haar_distinct_mark_eliminations=haar_steps,
                four_distinct_with_no_private_full_side=True)


def fourth_order_count():
    # Unit weights on an m by m by m block in nonroot layers.
    # A 4-tuple of x residues with no singleton has one of m all-equal
    # choices or 3*m*(m-1) choices with two pairs. y has the same count.
    rows=[]
    for m in (2,3,4,8,32,128):
        axis=m+3*m*(m-1)
        if m<=8:
            direct=sum(1 for v in product(range(m),repeat=4) if min(Counter(v).values())>=2)
            assert direct==axis
        normalized=Fraction(m*axis**2,m**6)
        assert normalized==Fraction(9,m)-Fraction(12,m*m)+Fraction(4,m**3)
        wick_mass=3*Fraction(m-1,m)/16
        # A single Haar coordinate has second moment 1/4 and fourth moment 1/8.
        haar=Fraction(3,16)-Fraction(1,16*m**3)
        rows.append(dict(m=m, same_layer_bound=str(normalized),
                         distinct_layer_wick_weight=str(wick_mass), exact_haar_fourth=str(haar)))
    return rows


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    print(json.dumps(dict(geometry=checked_geometry(), fourth_order=fourth_order_count()),indent=2))
