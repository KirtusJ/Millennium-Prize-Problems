# Reproduction and scope

Run from this folder in a checkout of the contribution. Use fresh output locations; the calculation programs deliberately refuse to overwrite existing outputs.

## Exact Q8 comparator

Python's standard library suffices:

```sh
python -B q8-invariant-score-control.py --out /tmp/a4-q8-fresh-results.json
```

The result should have 67 successful exact checks, zero unexpected failures and one expected rejection of the flat-orbit-mean mutation. Compare the mathematical fields with `q8-invariant-score-results.json`. The recorded absolute `predicates_path` changes with the checkout location; this field is not a mathematical output. Code and predicate hashes must match when the files are unchanged.

The coordinator also replayed the original program with the original predicate path in a fresh output file: that replay was byte-identical, SHA-256 `e2b661f62766799cd03f35a1b492cafc86a33c7405470bae7c16af61f5168d2a`.

## Continuous controls

These use Python and `mpmath` (execution version recorded in `continuous/results.json`). Copy only the inputs and program into a fresh directory:

```sh
mkdir /tmp/a4-continuous-fresh
cp continuous/run_controls.py continuous/predicates.json continuous/analysis.json /tmp/a4-continuous-fresh/
python -B /tmp/a4-continuous-fresh/run_controls.py
```

The fresh `results.json` should have `all_fixed_predicates_met: true`. Compare all scientific fields after excluding `started_at_utc`, `completed_at_utc` and `elapsed_seconds`; the root replay reproduced them exactly. The original result SHA-256 is `874a580d8e28be82f4c6abad02005048f7f8c3c882dd411428e7518116cb919d`.

The CSV files are convenience views. The full JSON retains both integration orders, precision comparisons, the separate Haar branch, all finite control values, and exact sample-rank fractions. High-precision agreement is not an interval enclosure, and the asymptotic counterexample is established by the analytical argument rather than a numerical extrapolation.

## Wilson pilot

Consult [the pilot record](pilot/README.md) for its current execution status and complete reproduction instructions. Its randomized outputs, when complete, are finite-period diagnostics. Reproducing them does not validate stationarity, identify a vacuum, bound an operator norm uniformly, or supply the weighted fibre inequality.

## Analytic proof scope

The main README proves the orbit-covariance replacement, the finite-graph coordinate identity, the Ward relation, the product-sphere Hessian identity and the normalized finite-cutoff tail limit. The Q8 calculation is a structural comparator; it is not a finite discretization claimed to prove those continuous statements. None of the programs formalizes the interacting Wilson uniform estimates or the Yang–Mills mass gap.
