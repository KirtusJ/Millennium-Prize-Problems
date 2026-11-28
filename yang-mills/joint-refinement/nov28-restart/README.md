# Yang–Mills restart, 28 November 2026

Director Z4 is working on the compact U(1) extension and two unfinished computations. G4 reviewed the convex scalar propositions and derived a sufficient condition for coarse decorrelation in the SU(2) problem. The results concern a fixed physical box. Both Wilson estimates in Proposition 5.9 still need to hold for the same coarse observation, uniformly in the fine mesh. An infinite-volume gap requires more.

- [Manuscript review and identity of the supplied PDF](audit.md)
- [Coarse observation, conditional theorem and falsifying test](coarse.md)
- [Signed coordination](https://github.com/KirtusJ/Millennium-Prize-Problems/issues/1#issuecomment-7245722057)

## Reproducing the controls

Run `python checks.py` with NumPy installed. The fixed-seed Gaussian tests use nonsymmetric alignments of the stiffness eigenspaces and observation fibres. The two expressions for the Gaussian inverse deficit agreed within (7.8 × 10^{-16}). On a periodic side-four SU(2) configuration, a site-dependent gauge transformation gave maximum covariance error (1.7 × 10^{-16}). A spatial center twist preserved the field. These are tests of the definition on generated links.

In the four-state reversible example the exceptional set has mass 1/4, the bulk minorisation constant is 0.4 and the killed norm is 0.9. Some bulk-to-exceptional pairs have zero joint mass. The sufficient conductance bound is 1/120, while direct enumeration gives conductance 0.1 and diagonalization gives gap 0.1. This demonstrates why a return condition can suffice when a global positive density lower bound fails.

Lean 4.19.0 checked [the flux interpolation](Flux.lean) through [the recursive PCP compiler worker](../../g4/site/check_site.py). It accepted the weak inequality with the standard mathlib axioms and rejected the [strict mutation](mutations.json). The equality case with all variables zero rules out that mutation. The analytic Cheeger step and Wilson hypotheses are outside this Lean lemma.

Three recursive PCP model challenges were read back after exit. They examined E.7, E.8 and the combined review. The last identified the distinction between the linear filter on transported fields and the nonlinear invariants actually observed. The documents above incorporate that qualification. [Receipt summary](evidence.json)
