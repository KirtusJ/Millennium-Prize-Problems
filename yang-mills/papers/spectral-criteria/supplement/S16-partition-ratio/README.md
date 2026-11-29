# S16: a criterion from partition functions alone

Programs and outputs for the appendix "A criterion from partition functions alone" of the paper, and for one remark at the end of the appendix on calibrations. Each program fixes its predicates in its docstring, refuses to overwrite its result file, and was rerun in a fresh directory with a byte-identical result. Failed versions are kept.

The docstrings refer to a working note by section and to its numbering. In the paper: G.1 is the lemma on the contraction of oscillation, G.2 and G.3 its two corollaries, G.5 the proposition on two partition functions, G.6 and G.7 the proposition on a chain with a bounded kernel.

| File | Content |
|---|---|
| `cutlemma.py`, `cutlemma_result.txt` | maximal correlation against `tanh(Δ/4)` on 30,120 finite instances; control and both predicates met. Command: `python3 cutlemma.py OUT` |
| `zratio.py`, `zratio_result.txt` | first version of the test of the proposition on two partition functions; predicate Z1 FAILED (a formula that loses the digits of a small quantity) |
| `zratio_v2.py`, `zratio_v2_result.txt` | second version; Z1 and the diagnosis predicate FAILED (the diagnosis was incomplete) |
| `zratio_v3.py`, `zratio_v3_result.txt` | third version, conclusion tested in polynomial form; all met. Command: `python3 zratio_v3.py OUT ../S14-nonabelian-toy` |
| `twod.py`, `twod_result.txt` | SU(2) Wilson theory in 1+1 dimensions along a refinement; all met. Command: `python3 twod.py OUT` (needs `mpmath` for a control) |
| `twod_bound.py`, `twod_bound_result.txt` | first version of the check of the bound in 1+1 dimensions; A0 FAILED (a lower bound for Bessel ratios had been recalled as the upper one) |
| `twod_bound_v2.py`, `twod_bound_v2_result.txt` | second version: both bounds for the Bessel ratios, the hand values and the comparison with the exact sums; all met. Command: `python3 twod_bound_v2.py OUT` |
| `freeratio.py`, `freeratio_result.txt` | the free field in 3+1 dimensions: the mode inequality and the bound on the thermal sum on ten lattices; all met. Command: `python3 freeratio.py OUT` |
| `chain.py`, `chain_result.txt` | first version of the test of the chain bounds; K1 FAILED (an absolute tolerance without a basis) |
| `chain_v2.py`, `chain_v2_result.txt` | second version; all met. Command: `python3 chain_v2.py OUT` |
| `rotor_slc.py`, `rotor_slc_result.txt` | curvature of the logarithm of the ground state of a compact rotor, computed directly; the expectation formally failed because the ground state underflows at the antipode |
| `rotor_slc_v2.py`, `rotor_slc_v2_result.txt` | the same from the exact Riccati identity; control met. Command: `python3 rotor_slc_v2.py OUT` |

The Lean file for the algebraic steps is `../S7-lean/PartitionRatio.lean`.
