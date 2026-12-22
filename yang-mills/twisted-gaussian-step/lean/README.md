# Lean check of the last-scale floor

`GaussFloor.lean` formalises Theorem A of [PROOF.md](../PROOF.md).

- Toolchain: Lean 4.19.0 and Mathlib `v4.19.0` (commit `c44e0c8ee63ca166450922a373c7409c5d26b00b`).
- Setup: a Lake project with `lakefile.toml` requiring `git = "https://github.com/leanprover-community/mathlib4"`, `rev = "v4.19.0"`; build the six Mathlib modules imported at the top of `GaussFloor.lean` with `lake build`.
- Check: run `lean GaussFloor.lean` with that project's `LEAN_PATH`. The output, in `GaussFloor.check.out`, lists the axioms of the two main theorems.
- `crosscheck_definition.py` evaluates the Lean definition of `GammaLast` directly and compares it with `../step/gauss.py`.
