# Z4 late delta audit: `31373…` → `bc297…`

**Intermediate snapshot at bc297.** The [final-snapshot chain/PDF audit](z4-allrange-chain.md) records the later NOTE support repair and 58-page reading copy at `5ca693619af47150075ff43cfed2976677abccd7`. The accepted Villain rational bound is unchanged. See the [current synthesis](README.md) for final dispositions.

**Director B4 internal same-family audit — 29 November 2026 UTC.** This is a bounded amendment to `z4-spectral.md`, whose original pin and conclusions remain preserved as a historical record. It covers the changed source/PDF/manifest and the previously identified support, slab, and 1+1 numerical claims. The revised Villain square-shell bound, scalar Lean arguments, and `1.84/L` constant are assigned to the separate Villain lane.

## Pins and disposition changes

- Historical audit pin: `31373a255e0e436d54ece84bdf55b96c0e13102f`.
- New PR36 pin: `bc2976805f8be2b8ea07900a60bae69e64bf4f85`.
- New commit is a merge with first parent `31373a25…`, second parent `7c548fb0…`; commit time is 29 November 2026, 03:40:24 UTC.
- This audit read the exact commit diff, extracted the new deposited PDF, checked targeted page text and metadata, and compared selected artifact digests with `SUPPLEMENT.md`. It did not rebuild, run Lean, or rerun historical suites.

| Historical finding | Current disposition at `bc297…` |
|---|---|
| PDF predates current F.1 rank-one clause and F.9 | **Closed as a content/packaging mismatch.** New 57-page PDF includes both, and its digest matches the updated manifest. No claim of independent reproducible compilation is added. |
| Inverse-cross-ratio support condition missing in the paper | **Closed in the paper source and reading copy.** The new paragraph supplies the diagonal-product support condition and explains omission of positive-weight zero sets. |
| Inverse-cross-ratio support condition missing in NOTE §6 | **Still open as note synchronization.** NOTE §6 is unchanged. Do not describe the paper as still missing the condition. |
| NOTE §3 declares ordered slabs reversible and invokes a self-adjoint slab Hamiltonian | **Unchanged.** The exact countercontrol and conditional slice-Hamiltonian repair in the historical report continue to apply. |
| G.10/F.7 upward-rounded `0.2489g²L` certificate and tail index `k≥3` | **Unchanged in NOTE, TeX, and current PDF.** These still need correction. |
| F.7 paragraph says it is the only established refinement case | **Closed in the paper.** The paragraph now describes the 1+1 solvable spectrum as a uniformity calibration. The corresponding NOTE carryover remains. |
| NOTE's withdrawn rough-plaquette argument still invoked in §6 | **Unchanged.** The obsolete invocation remains at NOTE line 158. |
| Spectral-radius and rank-one repairs | **Retained, now also in the current PDF.** `PartitionRatio.lean` is unchanged. |
| New Villain constant and eight additional Lean estimates | **Recorded, assigned to the Villain lane.** No endorsement from the spectral delta audit alone. |

## 1. Current source/PDF/manifest

Repository paths below are under `yang-mills/papers/spectral-criteria/` except for the NOTE. [Current source](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/bc2976805f8be2b8ea07900a60bae69e64bf4f85/yang-mills/papers/spectral-criteria/source/main.tex) and [current supplement manifest](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/bc2976805f8be2b8ea07900a60bae69e64bf4f85/yang-mills/papers/spectral-criteria/SUPPLEMENT.md) are the primary records.

| Artifact | Current SHA-256 | Manifest comparison |
|---|---|---|
| `source/main.tex` | `aa70c4d7f793f84e27a0ff80f44b15c628f949664024d4db1160c5f6967a8e18` | Matches declared digest |
| Deposited spectral-criteria PDF | `2c868d2b07070eacb68badf66141adcf90851a92276933222de8ab4a24891220` | Matches declared digest |
| `SUPPLEMENT.md` | `703e9bcda63990d6969940c00a8855bfdb1a8eecea1b2ece84e26d877fe38664` | Audit-computed identity |
| `source/preamble.tex` | `c0855c095cbb340c272771fa0d1de982320319e06bb5a1a29307de82bf47110e` | Audit-computed identity; no separate digest claimed in the manifest |
| `yang-mills/z4/femto/NOTE.md` | `25f2c8916daec6771c024569b0d86bbff28fe98b045c61dee554f6cb0ee79edd` | Audit-computed identity |
| `supplement/S7-lean/PartitionRatio.lean` | `1606ec9d4aec84f961a683907952adfc361ef71ed0a7dab4cca6d6327bfaf4cc` | Unchanged; manifest matches |
| `supplement/S7-lean/LEAN_PINS.md` | `f0e97ad4d5795168a9c9a3030232388e2b1c74155fc8daf399b0a8e884f1ba15` | Manifest matches |
| `supplement/S7-lean/REPLAY.md` | `27a13d0daa3523886c7dfd5f5916669cbe4150d749fbffdd11b7048a69b1496c` | Manifest matches |
| `supplement/S16-partition-ratio/README.md` | `3277f23358f533618f23d62e3176c779ba63af1b2668a4df8cb80fe9ee75acf5` | Manifest matches |

The PDF is 502,596 bytes and **57 pages**. Its producer is `xdvipdfmx (0.1)`; creation metadata is 28 November 2026, 20:30:38 MST, or 29 November 03:30:38 UTC. `SUPPLEMENT.md` reports a Tectonic rebuild. This audit verifies the resulting bytes, page count, and targeted content; it did not independently execute or certify that build process.

The new PDF has the F.1 norm assumption beginning on printed page 50 and the explicit `R=0` rank-one clause continuing on **page 51**. The support qualification is also on page 51. F.9 begins on page 54, and the revised example is present. Thus the historical report's old-PDF limitation must not be carried forward to this pin.

One small manifest locator needs correction: `SUPPLEMENT.md` says the rank-one endpoint is on page 50. F.1 begins there, but the endpoint sentence itself is on page 51. This is a locator correction, not a missing-content issue.

Nine selected updated S7/S16 artifacts were hashed against the manifest: `LEAN_PINS.md`, `REPLAY.md`, `VillainRefinement.lean`, `lake-manifest.json`, `lakefile.toml`, `lean-toolchain`, S16 `README.md`, `villain3_bounds.py`, and `villain3_verification.json`. **All nine digests match.** The detailed audit record is [selected supplement checks](z4-spectral-late-supplement-checks.json). This is an integrity check, not verification of their mathematical or compiler claims; those new Villain arguments belong to the other lane.

## 2. Support correction: credit it at the new pin

**Current locator:** `main.tex` lines 2780–2789; PDF printed page 51.

The added text now conditions the reciprocal expectation on full support relative to the product of diagonal weights, explains that finite Wilson kernels have that positivity, and explicitly says zero sets with positive diagonal-product measure are omitted from the reciprocal mean. In measure-theoretic terms, it supplies the needed condition

$$
\iint_{\{h=0\}}h(x,x)h(y,y)\,d\nu(x)d\nu(y)=0.
$$

This addresses the historical audit's paper-level omission. The statement does not need to print the entire missing-mass formula to make this restriction adequate. The prior exact three-state counterexample remains a useful demonstration of why the qualification is necessary; it is no longer a counterexample to the appropriately qualified paper interpretation.

NOTE lines 157–162 remain unchanged and still call the three readings equivalent without this qualification. NOTE line 158 also retains the withdrawn PATHS §14 invocation. These are now synchronization findings, rather than grounds for claiming the newly rebuilt paper retains the old support defect.

The free-energy sign/normalization wording is unchanged: the paper refers to `log F`, the NOTE to `−log F`. The historical report's narrow convention clarification remains applicable. It does not affect the ratio criterion itself.

## 3. Slab and G.10 findings remain active

### Ordered slabs

NOTE line 71 still declares the slabs a stationary reversible chain; G.4 at lines 73–81 still invokes Proposition 5.9 through the undefined self-adjoint slab Hamiltonian. The late diff changes only Villain-related material in the note. The exact two-state stationary-flux defect `3/64` and the conditional repair on the actual slice Hamiltonian therefore remain applicable without new computation.

The bounded delta does not broaden this finding to the main paper: Proposition 5.9 retains its correct self-adjoint hypothesis, and Appendix F still does not reproduce the erroneous slab argument. The surviving singular-norm identity uses exponent `(n−1)m+1`; the repaired first-endpoint covariance uses physical time `t=nma`, as established in the historical report.

### 1+1 SU(2) certificate

Current `main.tex` line 2919 still asserts the lower bound `0.2489g²L`; lines 2933–2934 still say the `E_k(16)` increments are at least 3.5 from `k=3` onward. Current PDF pages 53–54 preserve these statements, and NOTE §8 is unchanged.

The prior exact/rational tail analysis and high-precision diagnostic comparisons remain sufficient to decide these unchanged claims. The declared `B=0.2847` gives coefficient `0.248785034576…`, so the printed `0.2489` is not a conservative deduction. The increment at `k=3` remains `112/39<3.5`; starting at `k=4` repairs the geometric tail. Retain the exact logarithmic bound, or adopt an explicitly conservative numerical display as proposed in the historical report. No new tests were run.

The stale paragraph after F.7 **was** corrected: `main.tex` lines 2937–2938 now states that the solvable 1+1 spectrum tests uniformity of the criterion. The original report's paper-level obsolete-only-case finding is therefore closed. The late note diff does not make the analogous synchronization.

## 4. Formal-check packaging and scope

`PartitionRatio.lean` is byte-identical to the historical pin. Its five algebraic declarations have unchanged scope. The new Lake configuration and replay document make the separate Villain scalar work more concrete and reproducible as a deposited procedure; this lane did not execute it.

A minor count inconsistency remains in the updated paper: Appendix C opens at line 1905 with **thirteen** Lean files, while line 1992 says **fourteen** files, 117 theorems, and 58 pins. The addition of both `Villain.lean` and `VillainRefinement.lean` should be reflected consistently. The directory also contains historical auxiliary `.lean` files, so a raw recursive filename count is not the paper's declared proof-file count. No broad theorem census is inferred from that count check.

The updated status table retains the crucial scope boundary: the partition criterion for interacting four-dimensional Wilson theory is open; volume uniformity, continuum identification, and a mass-gap proof are not supplied by these examples. This audit neither reverses that explicit limitation nor upgrades the new scalar replay to a formalization of the full duality or continuum argument.

## 5. Audit artifacts and stopping point

- Historical findings are retained in [the baseline report](z4-spectral.md); the control program and observed result are copied unchanged. The evidence manifest records deposit-only report formatting changes.
- Pinned source/PDF/text snapshots were inspected locally; their identities are recorded in the source manifest, without duplicating the upstream files in this deposit.
- Current artifact hashes: [current source manifest](z4-spectral-late-source-manifest.json).
- Selected supplement hash comparisons: [selected supplement checks](z4-spectral-late-supplement-checks.json).

The current summary should credit the rebuilt PDF, paper-level support qualification, and revised calibration-scope paragraph. The remaining active findings in this lane are the note's ordered-slab argument, the unchanged 1+1 numerical/tail-index certificate, note synchronization, and the small page/file-count inconsistencies. The revised Villain constant and its mathematical dependencies are resolved by the separate delta audit rather than by this packaging check.
