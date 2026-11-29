# A. OpenAI / yang-mills-group, *OpenAI-YM-20261028*: audit of the formal statement

Pinned at `3456e5e75cf8d4cd558955a5c7638fba2d68f464` ("Import original October 28 OpenAI Yang-Mills submission", 5 November 2026). 9,508 files.

**Read:** `README.md`, `PublicWilson.lean`, `ChallengeSpec.lean`, `PublicTheory.lean` (the whole public statement).
**Not read:** the 9,458 proof modules. Nothing was built; the Lean check was not replayed (it needs Lean 4.32.0 and nine pinned repositories).
Earlier reading (handoff §1, 24 November): `YM/EveryPhase/Light.lean`, `Decay.lean`, `Extension.lean`.

The question audited is the one that matters for a Lean existence claim: **does the formal statement `JointExistence` say what the headline says?**

## The statement

For every compact matrix group with simple non-abelian real Lie algebra there is one Wilson family `C`. It is regular:
- `β/log(1/mesh)` tends to **some** positive slope;
- the insertions are continuous, gauge invariant, and supported on a fixed lattice stencil.

For every increasing volume sequence there is a subsequence and a `Hierarchy` with four properties:
1. **Convergence.** The mesh limit is taken at each suitable fixed volume, then the volume limit, of smeared separated moments. The limit is the unselected correlation, a mixture over "characters" (phases).
2. **Reconstruction.**
   - Wightman axioms W0–W3 hold for a selected phase.
   - The fields are faithful and some field is non-zero.
   - The analytic continuation from ordered imaginary times recovers the Euclidean correlations, and its boundary values are the Wightman functions.
   - The phase measure has full support.
3. **OPE** to all orders at separated points, with power-law coefficient bounds.
4. **Trace test.** A centred degree-4 field has `r⁸ log²(1/r) ⟨O(r/2) O(−r/2)⟩ → 3 dim g/π⁴`, and its two-point function is not eventually equal to a finite sum of mass-shell Wick profiles.

## Findings

| # | Kind | Location | Finding |
|---|---|---|---|
| A1 | consistent | `PublicTheory.lean`, W0–W3 | The Wightman axioms are encoded faithfully as far as I can check. The spectral representation uses the Euclidean pairing, which flips the sign of spatial momentum; the forward cone is symmetric under that flip, so the spectrum condition is equivalent. The group is the full proper orthochronous Poincaré group (det 1, preserves the Minkowski square and the forward cone), with the vacuum invariant. Temperedness is strong continuity in the test function, stronger than the weak form. The adjoint relation and local commutativity are present. Uniqueness of the translation-invariant vacuum is present. |
| A2 | consistent | `PublicWilson.lean`, `Converges` | The order of limits is honest: the mesh limit at fixed volume, then the volume limit along a subsequence. Only separated points are covered; contact terms are explicitly outside the claim. |
| A3 | **scope (disclosed)** | `ChallengeSpec.lean`, `TraceTest.excludes` | **The non-triviality guard excludes only finite sums of mass-shell Wick profiles.** A continuous-mass generalised free field can have any reflection-positive two-point function, including `~ 1/(r⁸ log² r)`, and the statement requires no connected higher-point function to be non-zero. So `JointExistence` does not by itself exclude a Gaussian (generalised-free) continuum. The README says "general exclusion of continuous-mass generalized free fields … outside scope". Interaction is plausible from the Wilson origin, but **the formal statement does not certify it.** |
| A4 | scope | `WilsonRegularity.running` | Any positive slope is allowed. The universal one-loop slope is not imposed. The trace test's `log²` behaviour indirectly rules out a wrong slope: with a larger slope the limit is free, `r^{−8}` without logarithms. That is an inference from physics, not part of the statement. |
| A5 | scope | `Hierarchy.Character`, `mixture`, `selected` | The Wilson limit is allowed to be a mixture of phases, and the axioms are asserted for one selected phase. A single-point phase space is allowed, so this is not a weakness by itself. |
| A6 | scope (stated) | README | No mass gap. The existence is subsequential in volume. Uniqueness over contact prescriptions is not claimed. |
| A7 | not checked | — | The proofs (100,168 declarations by their count) were not replayed. The gap between "compiles" and "means the right thing" is addressed above only for the public statement. |

## Against our framework

- Their lattice family is the one our Prop. 5.9 concerns: Wilson action, the slope of Remark 3.5, and mesh limits at fixed volume. Their reconstructed Hamiltonian is for the infinite-volume selected phase. Our (i)/(ii) concern the lattice transfer in a fixed box, uniformly in the mesh. A box gap, uniform in the mesh and then in the volume, would bear on their theory's spectrum. Their theorem says nothing about either.
- From the earlier reading (handoff §1): their low-energy statements are polynomial bounds (`light_bound`, `inverse_square`), not a gap. Our Section 8 already records this.
- A3 matters if anyone cites their result as "a non-trivial Yang–Mills theory exists". Formally it is "a Wightman theory with the stated Wilson origin, OPE and an asymptotically-free trace two-point function", with interaction not certified.
