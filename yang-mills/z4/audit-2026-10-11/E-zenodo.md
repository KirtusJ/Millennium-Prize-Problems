# E. Zenodo record 24091352: audit notes

E. Oulad Brahim, *When is 4D-Yang-Mills-Theorie possible; The Mass Gap of Four-Dimensional SU(N) Yang–Mills Theory: A Construction, Its Reduction to a Single Non-Analytic Input, and a Scheme for Its Closure*. Record published 9 November 2026. Files: a 93-page monograph (`ym_monograph_2026-07-07.pdf`), 25 Lean files and a 13 MB archive.

**Read:**
- the record description;
- the monograph's §§7.3–8.2 (centre grading, the Feshbach reduction, the clustering rate as gap, the factorisation);
- the Lean files `MillenniumYangMills.lean`, `MillenniumSynthesisClosure.lean`, `BalabanRG1.lean`, `OsterwalderSchraderReconstruction.lean`, `BalabanConstructivePipeline.lean` and `UnconditionalInfiniteLatticeLimit.lean`. These were searched for `sorry` and axioms, and the hypothesis structures were read.

**Not read:** the rest of the monograph, the other Lean files, the archive. Nothing was built.

## Findings

| # | Kind | Location | Finding |
|---|---|---|---|
| E1 | **defect (presentation)** | `MillenniumSynthesisClosure.lean`, `unconditional_yang_mills_su{2,3,n}_mass_gap` | Theorems named "Unconditional … Mass Gap" take as hypotheses `h_os : OSReconstructionGapHypothesis` and `B_hier : BalabanConstructiveHierarchy`. The latter is a structure whose **fields include OS4 clustering with an exponential rate `C·exp(−mass_rate·scale)`** and an asymptotic-freedom limit (`BalabanConstructivePipeline.lean`, around lines 1185–1245). The gap is effectively assumed. "Unconditional" is false as a description. The theorems are conditional implications. |
| E2 | gap | `MillenniumYangMills.lean` | The headline existence and mass-gap theorems (`HasMassGap` for G, SU(N), SU(2), SU(3), and the spectral-gap clause) end in `sorry`: 7 occurrences, with 3 more in `OsterwalderSchraderReconstruction.lean` and 1 in `BalabanRG1.lean`. |
| E3 | **defect (mathematics)** | monograph §8.1 and Cor. 7.8 | The mass gap is defined as the clustering rate of the two-point function of a **centre-charged** gauge-invariant field, "which by Corollary 7.8 coincides with the continuum limit of the centre-charged gap". But local gauge-invariant fields have N-ality 0. Centre-charged states in a box are winding flux states, with energy of order `σL`. The mass gap is the bottom of the spectrum on the **whole** vacuum complement, and its lightest state (the glueball) is centre-even. Cor. 7.8 bridges the two by asserting "the string tension is positive if and only if there is a mass gap, and the gap is a definite multiple of the square root of the tension". Neither direction is a theorem. |
| E4 | defect (minor) | monograph §7.3 | The centre grading is implemented by multiplying the temporal bonds crossing a time slice by a centre element. That is the symmetry acting on Polyakov loops in the time direction, not a grading of the spatial Hilbert space by N-ality. The N-ality grading of spatial states comes from spatial winding. |
| E5 | scope (stated) | record description | The record says the gap is reduced to inputs ("uniform non-percolation, rotational invariance restoration, limit uniqueness") and that the OS axioms are verified "conditional on identified inputs". That is consistent with E1, but not with the Lean theorem names. |

## Against our framework

Nothing usable for (i) or (ii). The correct part of §7 is block diagonality of `H` under a symmetry (Prop. 7.7). It is elementary and matches what our SU(2) ladder uses (centre-flip sectors, S14). The incorrect part (E3) is the identification that would have made the reduction meaningful.
