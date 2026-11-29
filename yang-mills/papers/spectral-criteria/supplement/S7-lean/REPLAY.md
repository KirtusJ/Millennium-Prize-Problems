# Replaying Proposition F.9

The proof source, toolchain version, dependency revisions, statement pins and negative-control results are in this directory and S16. The compiler and compiled Mathlib dependencies can be shared by multiple worktrees. Lean 4.19.0 and Mathlib commit `c44e0c8ee63ca166450922a373c7409c5d26b00b` were used for this replay.

With that version of Mathlib already built, change to its project directory and run the following command with the absolute path to this repository file.

```sh
lake env lean /path/to/S7-lean/VillainRefinement.lean
```

For a fresh environment with elan, run these commands from the directory containing this README. The lock file pins every dependency. The cache request names the imported modules to limit download size.

```sh
lake exe cache get Mathlib.Analysis.SpecialFunctions.Arsinh Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds Mathlib.Analysis.Convex.Deriv Mathlib.Analysis.SpecificLimits.Normed Mathlib.Tactic.FieldSimp Mathlib.Tactic.Linarith Mathlib.Tactic.Positivity Mathlib.Tactic.Ring
lake env lean VillainRefinement.lean
python ../S16-partition-ratio/villain3_bounds.py
```

The standalone Lake replay used the committed configuration with the pinned dependencies supplied from an existing cache. All eight declarations compiled. Lake's declarations also allow `lake build VillainRefinement` when building compiled output is desired. Older S7 proofs that import all of Mathlib require a larger set of dependencies. Historical checks are recorded in [the statement pins](LEAN_PINS.md).

The [S16 record](../S16-partition-ratio/villain3_verification.json) identifies the two altered statements rejected by Lean and the constants certified by exact rational arithmetic. The paper supplies the finite-lattice Villain duality, the transfer interpretation and the passage from these scalar bounds to the proposition.
