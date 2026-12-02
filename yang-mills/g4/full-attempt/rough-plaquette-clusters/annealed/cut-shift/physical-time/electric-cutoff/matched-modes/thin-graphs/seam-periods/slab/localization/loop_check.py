"""Enumerate mixed Wilson faces without allocating a spacetime volume."""
from angle_check import star, shift
from collections import Counter
import json


def rectangle(base, i, j, a, b):
    edges = set()
    for t in range(a):
        x = shift(base, i, t)
        edges.update(((x, i), (shift(x, j, b), i)))
    for t in range(b):
        x = shift(base, j, t)
        edges.update(((x, j), (shift(x, i, a), j)))
    return edges


def component_counts(edges):
    faces = {face for edge in edges for face in star(edge)}
    mixed = [p & edges for p in faces if len(p & edges) >= 2]
    incident = {e: [] for e in edges}
    for i, subset in enumerate(mixed):
        for e in subset:
            incident[e].append(i)
    remaining = set(edges)
    counts = Counter()
    while remaining:
        todo = [remaining.pop()]
        face_ids = set()
        while todo:
            for i in incident[todo.pop()]:
                if i in face_ids:
                    continue
                face_ids.add(i)
                extra = mixed[i] & remaining
                remaining.difference_update(extra)
                todo.extend(extra)
        counts[len(face_ids)] += 1
    return dict(sorted(counts.items()))


if __name__ == "__main__":
    rows = []
    for a, b, n in [(3, 3, 1), (4, 16, 2), (31, 47, 8)]:
        edges = set().union(*(rectangle((0, 0, 3*k, 0), 0, 1, a, b) for k in range(n)))
        counts = component_counts(edges)
        assert counts == {0: n*(2*(a+b)-8), 1: 4*n}
        rows.append({"sizes": [a,b], "loops": n, "links": len(edges), "blocks": counts})
    stair = {((0,0,0,0), 0), ((1,0,0,0), 1), ((1,1,0,0), 2)}
    assert component_counts(stair) == {2: 1}
    # Opposite sides at distance one invalidate the isolated-corner hypothesis.
    thin = component_counts(rectangle((0,0,0,0), 0, 1, 1, 9))
    assert thin == {1: 9}
    rows3 = {((x,y,0,0),0) for x in range(19) for y in range(3)}
    assert component_counts(rows3) == {2: 19}
    assert component_counts(rectangle((0,0,0,0),0,1,1,9) | {((0,y,0,0),0) for y in range(10)}) == {9: 1}
    print(json.dumps({"rectangles": rows, "staircase_mixed_faces": 2,
                      "width_one_components": thin}, indent=2))
