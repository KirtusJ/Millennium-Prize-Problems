"""Exact support checks and a binary subgroup check of score isolation."""
from collections import Counter
from itertools import product
from math import tanh
import json
import random

from angle_check import shift, star


def face(x, i, j):
    return frozenset(((x,i), (x,j), (shift(x,j),i), (shift(x,i),j)))


def binary_check():
    origin=(0,)*4
    targets=[face(origin,0,1),face(origin,0,2),face(shift(origin,1),0,1),
             face(shift(origin,3,-1),1,3)]
    coefficients=[1.3,-0.7,0.4,-1.9]
    active=set().union(*targets)
    stars={e:star(e) for e in active}
    links=sorted(set().union(*(set().union(*s) for s in stars.values())))
    randomizer=random.Random(52117)
    fields={e:randomizer.choice((-1,1)) for e in links}
    weights={e:randomizer.random()+0.2 for e in sorted(active)}
    def obs(p):
        result=1
        for e in p:
            result*=fields[e]
        return result
    def generator():
        result=0.0
        for p,b in zip(targets,coefficients):
            val=obs(p)
            for e in p:
                staple=fields[e]*sum(obs(t) for t in stars[e])
                result+=b*weights[e]*(val-val*fields[e]*tanh(1.27*staple))
        return result
    errors=[]
    for q,coef in zip(targets,coefficients):
        deriv=0.0
        for values in product((-1,1),repeat=4):
            fields.update(zip(sorted(q),values))
            deriv+=obs(q)*generator()/16
        wanted=coef*sum(weights[e] for e in q)
        errors.append(abs(deriv-wanted))
    assert max(errors)<1e-12
    return max(errors)


if __name__=="__main__":
    edge=((0,)*4,0)
    active=set().union(*star(edge))-{edge}
    faces={p for e in active for p in star(e)}
    assert len(active)==18 and all(not p<=active for p in faces)
    assert max(len(p&active) for p in faces)==3
    counts=Counter(a^b^c^d for a,b,c,d in product((1,2,3),repeat=4))
    assert [counts[i] for i in range(4)]==[21,20,20,20]
    print(json.dumps({"star_edges_without_center":len(active),"contained_plaquettes":0,
                      "quaternion_multiplicities":dict(sorted(counts.items())),
                      "overlapping_signed_face_error":binary_check()},indent=2))
