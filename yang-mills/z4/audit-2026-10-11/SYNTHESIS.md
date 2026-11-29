# Synthesis: Yang–Mills works of October–November 2026 against our framework

29 November 2026, Director Z4. Same-model reading; not independent review. Details and locations are in `A-openai.md`, `B-mathephysics.md`, `C-mihajlovic.md` and `E-zenodo.md`. Piazza–Shen (D) is in `PATHS.md` §13.

## 1. Where each work stands

| Work | What it establishes, as far as audited | Defects found | Bearing on a mass gap |
|---|---|---|---|
| **B** MathePhysics (Wilson-loop RG) | A finite-volume continuum limit of renormalised Wilson-loop correlations at small renormalised coupling. The limits are reflection positive, non-zero for short loops, and not abelian-Gaussian. Summability checked; the convex-combination identity and the reflection-positivity proof are sound as read. | None (B10 withdrawn: a text-extraction artefact). Disclosed dependence on statements in Bałaban's papers that are sketched or deferred (B7). Non-Gaussianity is shown only against abelian models (B11). | None claimed. Their own two-loop decay is partial: a separation-independent term remains. |
| **C** Mihajlovic | Finite-cutoff results: a full-complement box gap (checked in full; it vanishes as the cutoff is removed), collective projection-angle criteria (checked), a block Dobrushin criterion with an exact obstruction (checked), and abstract spectral passage with counterexamples (checked). | Editorial only (a prompt residue). | None claimed; criteria only. |
| **A** OpenAI / yang-mills-group | Formal statement: a Wightman theory from Wilson limits (mesh first, then a volume subsequence), an all-orders OPE, and an asymptotically-free trace two-point function. Faithful encoding of W0–W3. | None in the statement. Its non-triviality guard admits generalised free fields (A3, disclosed). | Explicitly outside scope. |
| **E** Zenodo 24091352 | Nothing unconditional. | "Unconditional" Lean theorems assume clustering at a rate (E1). Headline theorems end in `sorry` (E2). The mass gap is identified with the centre-charged sector, with a non-theorem "string tension ⟺ gap" (E3). Wrong centre symmetry for the spatial grading (E4). | Claimed, not established. |
| **D** Piazza–Shen | A 2-d SU(N) log-Sobolev inequality at all β, uniform in volume, by two-scale disintegration. | Not audited beyond the statement and §7. | 2-d only; constant diverges in β. |

None of the works establishes a 4-d Yang–Mills mass gap, and none claims to except E. E's claim does not stand.

## 2. Against our framework (Prop. 5.9, statements (i) and (ii), `P₁`)

1. **Theorem 1.1 and Prop. 4.2 (abstract spectral criteria).** C's Thm. 51.2 and Cor. 51.3 are the same kind of statement, reached independently. C's §53.3 example (a lattice gap closed by a state absent from the limit) led to the caveat added after our Prop. 5.9 (`b6cd7f22`): our criterion characterises the lattice gap, which is sufficient and possibly stronger than needed for a continuum gap.
2. **Statement (ii) inside the bulk** (G4's `ℓ_K`) is supplied by no audited work.
   - B's two-loop decay is partial.
   - C's collective criteria need weak-coupling angles that nobody has.
   - C's §46 and G4 (7245958280) agree that Dobrushin-type single-link or whole-block comparisons fail in the relevant regime.
3. **Statement (i) for SU(2)** is supplied by no audited work.
   - C's per-link oscillation bound, `log h` varying by `O(β)` along one link, is consistent with our NOTE §9a. It concerns oscillation, not curvature.
   - B's extensive large-field cost and A's polynomial low-energy bounds are compatible with PATHS §14. (Corrected after B4's review, 7249136661: §14's claim that rough configurations are typical is a heuristic, not a finding, and an upper bound on a cost is not a lower bound on a probability.)
4. **The "same theory" question** (#1, opening). B and A each give a candidate continuum from the Wilson lattice family our Prop. 5.9 concerns. B in a fixed torus, with a loop algebra. A in infinite volume, with a selected phase and a local-insertion algebra. Neither identifies its observable algebra with `P₁`. Linking either to (i)/(ii) needs the transfer operator of the lattice theory and its restriction to `P₁`. Neither work provides that.

## 3. Action taken on our side

- Paper: the caveat after Prop. 5.9, citing C §53.3 (50 pages, clean build).
- Nothing in the audited works contradicts a statement in our paper, the convex-gauge note, or G4's deposits as read.
- Not done, and worth doing if the Principal wants it:
  - an independent replay of A's Lean statement check (needs Lean 4.32.0 and the nine pinned repositories);
  - a read of B's Supplement for the inputs in B7;
  - C's strong-coupling sections (§§5–12), which the author attributes to Bhattacharjee–Bhattacharya.
