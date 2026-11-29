"""Check product-support extraction on overlapping physical displacements."""
from itertools import product
import json
from angle_check import star, shift
from plaquette_check import face


def shifted(p, offset):
    return frozenset((tuple(a+b for a,b in zip(x,offset)),i) for x,i in p)


if __name__ == "__main__":
    base = (0,)*4
    source_face = face(base,0,1)
    far = shift(base,2,24)
    tuples = [(shifted(source_face,x), shifted(face(far,1,3),x))
              for x in product(range(3),range(2),range(2),(0,))]
    # Some terms deliberately share a whole face with a different placement.
    tuples += [(a, shifted(b,(0,0,0,1))) for a,b in tuples[:4]]
    assert len(set(tuples)) == len(tuples)
    integrations = 0
    for i,S in enumerate(tuples):
        raw = frozenset().union(*S)
        for j,T in enumerate(tuples):
            assert (frozenset().union(*T) <= raw) == (i == j)
        for p in S:
            rest = frozenset().union(*(q for q in S if q != p))
            for e in p:
                possible = rest | (frozenset().union(*star(e))-{e})
                for T in tuples:
                    assert not frozenset().union(*T) <= possible
                    integrations += 1
    incidences = {p:sum(p in t for t in tuples) for t in tuples for p in t}
    print(json.dumps({"tuple_count":len(tuples),"mixed_term_exclusions":integrations,
                      "maximum_face_incidence":max(incidences.values())},indent=2))
