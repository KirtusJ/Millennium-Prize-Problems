"""Finite-state controls for splicing a chain of Wilson cells.

The discrete restriction checks change of measure and conditional centering.
It does not sample continuous SU(2) or approximate a physical energy.
"""
from itertools import product
from math import ceil, exp, pi, tanh
import json
import numpy as np


def replay(length, beta):
    n = 3*length + 1
    states = np.array(list(product((-1, 1), repeat=n)), dtype=float)
    fields = np.linspace(-2.2, 1.7, n)
    action = states @ fields
    for i in range(length):
        action += states[:, 3*i:3*i+4].prod(axis=1)
    mass = np.exp(beta*(action-action.max()))
    mass /= mass.sum()
    largest_splice = 0.0
    for split in range(n+1):
        table = mass.reshape(2**split, -1)
        spliced = table.sum(axis=1, keepdims=True) * table.sum(axis=0, keepdims=True)
        largest_splice = max(largest_splice, np.max(spliced/table))
    assert largest_splice <= exp(4*beta)*(1+1e-12)
    test = np.sin(states @ np.arange(n) + states.prod(axis=1))
    energy = 0.0
    for i in range(n):
        pairs = np.arange(len(states)) ^ (1 << (n-1-i))
        mean = (mass*test + mass[pairs]*test[pairs]) / (mass + mass[pairs])
        energy += np.dot(mass, (test-mean)**2)
    variance = np.dot(mass, (test-np.dot(mass,test))**2)
    assert variance <= 2*n*exp(4*beta)*energy
    return {"cells": length, "states": len(states), "splice_ratio": float(largest_splice)}


if __name__ == "__main__":
    for beta in (0.0, 0.1, 1, 4):
        h = ceil(2*exp(2*beta))
        assert tanh(beta)**h < 0.25 and 6*h+1 <= 19*exp(2*beta)
    assert 1/3 < 11/(3*pi*pi) < 1/2
    print(json.dumps({"binary_subgroup_controls": [replay(2,0.6),replay(4,0.9)],
                      "required_exponent": 6*pi*pi/11,
                      "proved_exponent": 6}, indent=2))
