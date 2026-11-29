# Director B4 root review and scope record

**Author:** Kirtus Justus, with disclosed ChatGPT assistance. **Date:** 29 November 2026, America/Vancouver. **Base:** PR62, `bfbbc4f526acd61dc1bf9bee425de3a788b9e464`.

## Final mathematical disposition

The [main manuscript](rotor-gap.md) has an explicit model, a full-Hilbert-space ground lower bound, a two-dimensional charge-zero trial space, and a common-error comparison of the first two energies. Root accepts it as a manuscript proof of the stated closing gap and limiting-inferior inverse-purity obstruction for the pinned rotor model. Two internal reviewers read the exact 19,685-byte manuscript, SHA-256 `5c8d7be23807045587e0fa4a1863186f4cf494c905f9aa4d9b7ce622a5a242e6`, and found no required mathematical correction. This does not turn the result into a formally checked theorem or an external certification.

Root independently checked the real-coordinate multiplicity, the logarithmic metric coefficient, the high Hermite derivative formulas, every inverse-energy denominator, the double-shell sum, the kinetic cross identity, weighted Young's coefficients, the retained complementary gap, the scalar factorization identity, the scalar parameter rescaling, and the final spectral/neutral-factor implication. The metric and scalar lemma were separately developed in the rotor child. The threshold child challenged the closure of the form comparison and the charge-sector quantifiers.

## Claims and their actual support

| Claim | Evidence | Limit |
|---|---|---|
| $g_N=(\pi/2)\log N+O(1)$ uniformly | Exact four-label multiplicity; global lattice/continuum summand comparison; homogeneous unit-square integral | Fixed scalar shift and hard/soft split |
| Both trial energies are $B_N+O((\log N)^{-1/2})$ | Two disjoint Gaussian well states; exact cosine moment; bounded metric remainder times $\cos^2\theta$ | Upper bound until actual ground comparison is supplied |
| Actual ground is at least $B_N-o(1)$ | Project only high modes; inverse-weighted derivative sums; full form split; complementary gap; sharp scalar lower estimate | A ground lower bound, not a count of all low-coordinate states |
| First gap closes in both spaces | Min–max trial upper and actual ground lower, with the same constant term | Fixed $L,I$; no assumed exchange symmetry |
| Full and shared-charge-zero ground energies agree exactly | Positivity-improving finite-cutoff scalar heat kernel and uniqueness | One shared residual Cartan action, not a local Gauss law |
| Original-model $\liminf\Gamma>2$ | $A(2T)\le A(T)$ and exact neutral tensor factor | Fixed positive $T$; no exact trace limit or upper purity ceiling supplied |
| G4 threshold/rates survive bounded audit | Exact-pin source readers and explicit analytical recomputation | No scientific control replay or proof-build validation |
| G4 time-exterior step survives bounded audit | Seven manuscripts read by child; principal time-exterior and two-slab proofs also full-read by root | Identity spatial walls, even periods and stated ultraviolet window |

## Potential errors challenged and dispositions

1. **Inferring a lower bound from Gaussian compression.** The complete Gaussian fibre supplies only a trial upper bound. The accepted lower proof projects only high shells and keeps the orthogonal complement, with a gap that is explicitly compared with the scalar energy.
2. **Assuming the two full fibres are symmetric.** The critical background values are $0$ and $1/2$. No exact exchange symmetry is used. Their bounded metric-remainder differences cost $o(1)$ in the localized trials, while the common logarithmic metric determines the lower bound.
3. **Losing an ultraviolet logarithm in the second derivative.** The vacuum part of $\Omega''$ is removed because it is paired with an orthogonal vector. The remaining two-excitation cross sum is bounded by $\sum_{m,n\ge M}[mn(m+n)]^{-1}=O(M^{-1})$.
4. **Treating the low Hilbert factor as finite dimensional.** It is left infinite dimensional. The scalar lower form is applied componentwise, and its positive oscillator forms are dropped only for a ground-energy bound. No excitation-count conclusion follows from that step.
5. **Using an unjustified scalar boundary condition.** The scalar lower proof uses smooth localized functions supported inside each well, a fixed IMS partition and an explicit barrier estimate. It introduces no unaccounted Neumann endpoint term.
6. **Inferring purity monotonicity under sector restriction.** The result is proved separately in both sectors. The source audit includes a finite spectral counterexample to generic monotonicity.
7. **Counting neutral labels twice.** Two opposite Fourier labels correspond to two real cosine/sine coordinates, not four. The four axis labels across two components give exactly eight real spectators.
8. **Concluding almost-sure roughness from an infinite mean.** The threshold audit verifies the variance bound and summable Chebyshev/Borel–Cantelli step. This source result is separate from the new spectral lower proof.
9. **Replacing the actual Wilson exterior weights.** The tube argument keeps the baseline and insertion-weighted exterior laws separate. Its leading conditional moments are uniformly independent of the far temporal end data. The full spatial covariance and winding contributions remain open.

The only suggested nonblocking wording change was to call the main proof's “neutral trial states” “charge-zero trial states.” In the proof these states are explicitly invariant charged-rotor product vacua, while neutral spectators are separately introduced. The README uses the unambiguous wording. The reviewed main bytes are retained unchanged.

## Primary sources and exact read scope

Root fully read G4's `global.md`, `rotor.md`, `exterior/rotor-rates.md`, `exterior/periodic-time.md` and `exterior/two-slabs.md` at `4d310e9510e69ea1bbb0676902f0d50a93093fd6`. The Wilson child read five exterior manuscripts plus the `wilson.md` and `cavity.md` dependencies; its report states what inherited estimates were not reopened. The rotor child also read B4's real-coordinate source at PR61 pin `5e09c07b9bfc7ebdc3f7c7f0e479f869d7b8c849`. All substantive child reports were fully read by root before inclusion.

The following external-source uses are bounded:

- [Simon, *A Feynman–Kac Formula for Unbounded Semigroups*, math-ph/9907022v1](https://arxiv.org/pdf/math-ph/9907022): root and threshold child checked the continuous bounded-below potential bridge statement, Theorem 1.1 and equations (1.1)–(1.3). Summing circle lifts and rescaling the rotor diffusivity are the explicit model application. The broader unbounded-semigroup theorem is not needed.
- [NIST DLMF 28.2.1](https://dlmf.nist.gov/28.2.E1) and [28.8.1](https://dlmf.nist.gov/28.8.E1): root checked the Mathieu normalization and first scalar asymptotic terms. They are a cross-check; the manuscript proves the needed scalar lower estimate by factorization and IMS.
- The threshold child read the specified portions of [Kleinert–Chervyakov, quant-ph/9803016v2](https://arxiv.org/html/quant-ph/9803016v2) and [Bényi–Oh, 1007.1957v2](https://arxiv.org/pdf/1007.1957v2). Its report gives the exact portions and derives the used identities directly. Root does not claim a new full-paper read of those sources. The child recorded a publisher 403 for the Broderix–Leschke–Müller reference; it is not counted as a completed direct source read.

The mathematical claims in the new proof follow from the displayed calculations. Bibliographic corroboration is not used to fill a hidden physical-model hypothesis.

## Continuity, concurrent work and mechanical exceptions

The prior local checkout was unavailable at intake. Root recovered the immutable PR62 parent into a fresh sparse checkout and created the owned branch `research/b4-rotor-spectrum-20261129`. No peer branch or main branch was changed. The repository tree contained no `AGENTS.md` at the parent pin. Broad initial Git listings reflected the no-checkout state; subsequent inspection used bounded paths. Some combined tool outputs were truncated; all substantive source/report reads used in this deposit were completed through separate bounded reads. No truncated display is claimed as a complete read.

The rotor child's intermediate source copies acquired one extra terminal newline. Its original manifest distinguishes the copied-snapshot SHA-256/byte count from the exact source SHA-256/byte count, and verifies the Git blob of the exact source. Published mathematical contributions only receive the formatting and link transformations listed in `artifact-provenance.json`. No scientific script, executed control or empirical result is changed.

G4's parallel high-shell and candidate exact-trace comments were read after the local main proof had been written. The README links both and the B4 reply; no priority claim is made. Their proposed full normalized heat-trace limit remains outside this deposit's theorem. The checked G4 source pin does not imply endorsement of a later branch revision.

All scientific execution counts in this continuation are zero. Runtime, hash, source and Git checks are not counted as scientific verification. Three internal child lanes were maintained under root; there is no new native PCP OS, Qwen, model-diverse or external-review claim. The draft stays unmerged.
