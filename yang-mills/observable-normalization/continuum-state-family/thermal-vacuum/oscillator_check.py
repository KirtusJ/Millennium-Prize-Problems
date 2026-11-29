#!/usr/bin/env python3
"""A finite Fock-space control of the filtered scalar Gram calculation.

Two degenerate nonzero modes; occupation truncation 12. This checks the
normalization and whole-energy-block pinching, not Yang--Mills or a continuum
theorem. The omitted geometric occupation tail is recorded separately.
"""
from pathlib import Path
import json
import numpy as np


def evaluate(L, occupation=12):
    V = L**3
    omega = 2*np.pi/L
    a, tau = 0.3, 0.5
    t1, t2 = a+tau, a+2*tau
    shift, width, period = 2.0, 4.0, float(L)
    assert period >= 2*width+2
    small = np.diag(np.sqrt(np.arange(1, occupation)), 1)
    ident = np.eye(occupation)
    annih = np.kron(small, ident)+np.kron(ident, small)
    number = np.add.outer(np.arange(occupation), np.arange(occupation)).ravel()
    energy = omega*number
    bm = np.exp(-t1*omega)-np.exp(-t2*omega)
    bp = np.exp(t1*omega)-np.exp(t2*omega)
    positive_time = (bm*annih+bp*annih.T)/np.sqrt(2*V*omega)
    G = positive_time@positive_time.T
    # Shift the whole reflected pair into the positive slab, then attach
    # empty transfer segments. No inverse transfer appears.
    X = np.exp(-(width-shift)*energy)[:, None]*G*np.exp(-shift*energy)[None, :]
    boltzmann = np.exp(-period*energy)
    z = float(np.sum(boltzmann))
    mu = float(np.sum(np.diag(G)*boltzmann)/z)
    nu = float(G[0, 0])
    Y = X-mu*np.diag(np.exp(-width*energy))
    mask = number[:, None] == number[None, :]
    pinched = Y*mask
    weight = np.exp(-(period-2*width)*energy)
    gram = lambda A: float(np.sum(np.sum(A*A, axis=0)*weight)/z)
    C, D = gram(Y), gram(pinched)
    q = np.exp(-period*omega)
    n = q/(1-q)
    coefficient = (bm*bm+bp*bp)/(2*V*omega)
    expected_delta = 2*coefficient*n
    expected_D = 4*coefficient**2*n*(1+n)
    delta = mu-nu
    relative_delta = abs(delta/expected_delta-1)
    relative_D = abs(D/expected_D-1)
    assert relative_delta < 1e-10
    assert relative_D < 1e-10
    assert delta*delta <= (z-1)*D*(1+1e-11)
    assert D <= C*(1+1e-11)
    return {
        "L":L, "modes":2, "occupation_cutoff":occupation,
        "z":z, "thermal_minus_vacuum":delta, "pinched_covariance":D,
        "full_centered_covariance":C,
        "delta_formula_relative_error":relative_delta,
        "D_formula_relative_error":relative_D,
        "delta_squared_over_pinched_bound":delta*delta/((z-1)*D),
        "omitted_probability_bound_two_modes":float(2*q**occupation),
    }


if __name__ == "__main__":
    report = {
        "scope":"Finite two-mode free scalar check, float64; analytical continuum proof is separate.",
        "results":[evaluate(L) for L in [16,32,64]],
        "all_declared_checks_passed":True,
        "not_a_wilson_simulation":True,
    }
    path=Path(__file__).with_name("oscillator_results.json")
    path.write_text(json.dumps(report,indent=2)+"\n")
    print(json.dumps(report,indent=2))
