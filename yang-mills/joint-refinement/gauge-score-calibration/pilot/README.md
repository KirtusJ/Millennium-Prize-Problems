# Bounded finite-period covariance pilot

**Current stage: protocol locked; execution and held-out analysis pending.** No Wilson covariance outcome is claimed in this revision. The analytical statements and exact/continuous controls in the parent note are complete independently of this experiment.

The immutable original global manifest was fixed at 2026-11-28T23:54:55.819988Z, SHA-256 `0f097a573a7ebb55bd64ad48927c401e143de555c9e6885bd2e0780b24b27ebc`. The adjacent `planned-settings.json` is a portable projection of that manifest, retaining every setting and seed.

There are eight Wilson settings: spatial side 3, beta 1 or 3.5, time period 4 or 8, and identity or deterministic nearflat background of amplitude 0.1. Each has an independently seeded cold training chain, hot holdout A and cold holdout B. Budgets are fixed at 256 warmup sweeps, 512 retained draws, thinning 2, batch size 32 and one overrelaxation. Nine independent electric-product arrays use the same sample count and tangent dimension 243 at beta 0, 1 and 3.5.

The sampler passed 69 geometry/algebra controls. A separate predeclared gate passed 152 bounded-moment checks and eight unit-norm checks on 65,536 IID quaternions per tilt, at 0, 1, 1.999, 2, 2.001, 3.5, 8 and 24. Its Bernstein-based tolerances were fixed before draws. This checks implementation of the local conditional draws, not mixing of a Wilson chain.

The analysis selects directions only on training samples and evaluates paired independent held-out samples. It retains the untransported-coordinate wrong-law control, Ward discrepancies, direction-fixed period comparisons, start differences and descriptive dependence diagnostics. Same-ring forward/backward values are not independent copies. No confidence bound on the operator norm, equilibration certificate, effective-orbit estimate, dyadic-fibre estimate or vacuum-limit claim is authorized by this pilot.

The completed execution, code, numerical summaries and primary-array hashes will be added in a subsequent revision of this draft contribution. Failed predicates or executions, if any, will remain visible; the declared budget will not be tuned to its result.
