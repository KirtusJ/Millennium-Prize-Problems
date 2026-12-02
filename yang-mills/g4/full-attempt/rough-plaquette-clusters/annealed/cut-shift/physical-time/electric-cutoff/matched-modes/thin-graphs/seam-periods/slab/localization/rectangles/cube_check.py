"""Integer checks on the six faces, twelve bent loops, and first surviving order."""
from itertools import product, combinations
from fractions import Fraction
import json


def edge(a, b):
    return (a, b, 1) if a < b else (b, a, -1)


def face(axis, side):
    j, k = (axis + 1) % 3, (axis + 2) % 3
    vertices = []
    for u, v in [(0, 0), (1, 0), (1, 1), (0, 1)]:
        x = [0, 0, 0]
        x[axis], x[j], x[k] = side, u, v
        vertices.append(tuple(x))
    return vertices if side else vertices[::-1]


def boundary(faces):
    arrows = set()
    for cycle in faces:
        for a, b in zip(cycle, cycle[1:] + cycle[:1]):
            if (b, a) in arrows:
                arrows.remove((b, a))
            else:
                arrows.add((a, b))
    links = dict(arrows)
    vertex = min(links)
    word = []
    for _ in range(len(links)):
        nxt = links[vertex]
        word.append(edge(vertex, nxt))
        vertex = nxt
    assert vertex == min(links) and len(word) == len(arrows)
    return word


def cross(v, w):
    return [v[(i+1)%3]*w[(i+2)%3]-v[(i+2)%3]*w[(i+1)%3] for i in range(3)]


def coefficients(word, field):
    # Real part of the SU(2) trace uses the imaginary quaternion cross product.
    linear, quadratic = [0]*3, [0]*3
    for a, b, sign in word:
        v = [sign*x for x in field[a, b]]
        quadratic = [x+y for x,y in zip(quadratic, cross(linear,v))]
        linear = [x+y for x,y in zip(linear, v)]
    return (sum(x*x for x in linear), sum(x*y for x,y in zip(linear,quadratic)))


def rank(rows):
    pivots = {}
    for r in rows:
        r = list(map(Fraction,r))
        for i in sorted(pivots):
            factor = r[i]
            r = [x-factor*y for x,y in zip(r,pivots[i])]
        i = next((i for i,x in enumerate(r) if x),None)
        if i is not None:
            pivots[i] = [x/r[i] for x in r]
    return len(pivots)


def main():
    faces = [face(i,s) for i,s in product(range(3),range(2))]
    pairs = [(i,j) for i,j in combinations(range(6),2) if i//2 != j//2]
    source = [(i,) for i in range(6)] + pairs
    words = [boundary([faces[i] for i in ids]) for ids in source]
    links = sorted({(a,b) for word in words for a,b,_ in word})
    assert len(links)==12 and sorted(map(len,words))==[4]*6+[6]*12
    rows=[]
    for word in words:
        inc={(a,b):s for a,b,s in word}
        rows.append([inc.get(e,0)*inc.get(f,0) for e in links for f in links])
    assert rank(rows)==15
    def null(axis):
        lo, hi = 2*axis, 2*axis+1
        return [((1 if lo in ids else 0)-(1 if hi in ids else 0))*
                (-2 if len(ids)==1 else 1) for ids in source]
    nulls=[null(i) for i in range(3)]
    assert rank(nulls)==3
    for c in nulls:
        assert sum(x*x for x in c)==16
        assert all(sum(x*y for x,y in zip(c,col))==0 for col in zip(*rows))
    # A basis of cubic tests with only three nonzero, mutually orthogonal link axes.
    triples=[]
    for triple in combinations(links,3):
        field={e:[int(e==t) for t in triple] for e in links}
        coeff=[coefficients(word,field) for word in words]
        assert all(sum(x*y[0] for x,y in zip(c,coeff))==0 for c in nulls)
        triples.append([sum(x*y[1] for x,y in zip(c,coeff)) for c in nulls])
    cubic_rank=rank(triples)
    assert cubic_rank==3 and len(triples)==220
    print(json.dumps(dict(face_and_bent_loops=len(words),quadratic_rank=rank(rows),
          null_dimension=3,orthogonal_colour_triples=len(triples),cubic_rank=cubic_rank,
          nonzero_cubic_tests=sum(any(row) for row in triples),
          values=sorted({v for row in triples for v in row}))))
if __name__=='__main__':
    main()
