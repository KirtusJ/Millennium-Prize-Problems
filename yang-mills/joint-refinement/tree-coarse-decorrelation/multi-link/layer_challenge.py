"""Adversarial check on the 16 interior pairs using four further lower-plane patterns."""
import argparse
import json
from pathlib import Path
from interior_pairs import Shape, run


def plane_pattern(key, layers):
    axis,x,y,z = key
    return -1 if axis==0 and z in layers and (x*y+y//2)%2 else 1


def outer_only(key):
    return plane_pattern(key,(0,))


def lower_pair(key):
    return plane_pattern(key,(0,1))


def shared_and_outer(key):
    return plane_pattern(key,(0,2))


def lower_three(key):
    return plane_pattern(key,(0,1,2))


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("library",type=Path)
    p.add_argument("output",type=Path)
    a = p.parse_args()
    if a.output.exists():
        p.error("Choose a fresh output")
    shape = Shape(2,a.library)
    result = {bg.__name__:run(shape,bg) for bg in (outer_only,lower_pair,shared_and_outer,lower_three)}
    with a.output.open("x",encoding="utf8") as handle:
        json.dump(result,handle,indent=2)
        handle.write("\n")
