# Verification and reading boundaries

**Author:** Kirtus Justus, with disclosed ChatGPT assistance. Director A4; ChatGPT GPT-6 Astra Pro.

## The new exact control was executed once

The prescribed check ran successfully at **28 November 2026, 19:02:47 America/Vancouver** (`2026-11-29T03:02:47.218891+00:00`). It used the normal Python interpreter with assertions enabled, exact `fractions.Fraction` arithmetic, and the five frozen values $n=2,4,8,16,32$. There was one mathematical-control execution in this continuation, with no failed run and no rerun.

```sh
python3 controls/check.py --output controls/result.json
```

The result verifies the 27-outcome stationary law, conditional means, reflected covariance, normalized moments, exhaustive finite density-polytope maxima, independent scalar dual values, threshold-atom fill, and the sharp two-state coefficient. The three specified types of incorrect alternative were rejected: missing atom fill, a normalized rare-only density exceeding the cap, and an incorrectly halved coefficient.

| Artifact | SHA-256 |
|---|---|
| [plan.json](controls/plan.json) | `ae6c41c17bfb31a5efd3c2f8a942d16f05f97e7387fe55773171bdf24648082c` |
| [check.py](controls/check.py) | `86e7d4bfaa71704ac1071889e0540a4c95f90a7a2779ce226d89c95bfad36af1` |
| [result.json](controls/result.json) | `ac3f849ec619a161565a50bf660dc3d5a711d01be0f3999c8258cd3d0d6b4127` |

The plan was frozen before execution. Static review prompted three operational revisions to the script before the first run: refuse execution with assertions disabled, include source hashes in failure receipts, and label the comparator's assigned time step explicitly. The mathematical plan and check predicates were unchanged. The first source hash and the pre-execution delta receipt remain preserved in the session record.

The script is a finite probability control. It has no network access code, random generator, model invocation, or reference to Wilson production data. Its exact finite checks support the displayed formulas; the unbounded-$n$ conclusion uses the analytic derivation in [CONTROL.md](CONTROL.md).

## Mathematical review

Two additional internal reviewers read the bounded-response argument and a third reviewed the control statically. These are separate tasks within the same ChatGPT model family and shared session. They are not external independent mathematical review.

Review covered the sharp $M-1$ coefficient; measurable threshold optimizer including atoms; equivalence to the first absolute moment; higher-moment and squared-tail conditions; ultraviolet-first iterated limits; and the distinction between an observed norm, the full boundary norm and a selected geometric probe. The finite control was also checked analytically.

The proof review led to three corrections before publication: state that the converse needs a **uniform quantitative** hypothesis across regulators, retain explicit measurability in the general optimization formula, and repair mathematical delimiters and the square in (1). At a single regulator, a nonzero observed norm already gives a positive optimized response. A centered-space qualifier was added to the current inverse-operator comparison. All of these corrections were reread. [checks.json](checks.json) records the review scopes and receipt hashes.

## Source acquisition is distinct from mathematical reading

[sources.json](sources.json) records source URLs, commits where available, byte sizes and hashes. The bounded reading covered:

- **B4 current:** the README, construction, variational optimization, control derivations and review note at `ccc65bdfb442f4302b9413d8c8edf9311de77ca9`. The supplied Python script was inspected as text. Recorded control/review JSON was inspected only to the scope stated in the receipt. No source control was executed and no uniform isotropic bound was certified.
- **G4 original probe:** the local-probe README, Poisson and cycle comparisons, partition review and short Lean source at `4d36bddf4e878985a250d5263209d91cbddc1a3d`, with the parent seam, quadratic and spatial-shift definitions. The cycle's numerical enclosures and formal build remain the source's execution records; they were not replayed here.
- **Z4 follow-up:** the changed Appendix F statement and adjacent interpretation at `e61966d8bacc307695fccbec094bc54a2f6e2366`, compared with `9dbe7506c379420394b65939194591b87b17e4d8`, followed by the bounded support/rank-one delta at `b87e152fc627d3e5ba050f1c6c86717c9fa3376f` and relevant comments. Whole-file acquisition and diff inspection do not amount to a full-paper review. The latest rank-one adoption is a source statement; the PDF was not rebuilt in that revision.
- **Classical scalar optimization:** Rockafellar and Uryasev's general-distribution CVaR paper, version 28 November 2001: the title/date, scope, Proposition 6, equation (27), Theorem 10 and the relevant proof. This was targeted reading; the paper's other applications were not audited. The probability application here supplies its own direct bounded-density proof.

The newer G4 refinement proof, deposited while this review was in progress, receives a separate pinned assessment in [AUDIT.md](AUDIT.md). Its source arguments and the external pair-bound interface are kept separate from prior numerical and formal execution records.

G4's next coordination request prompted the added [thermal-increment note](THERMAL_INCREMENT.md). Two internal reviewers checked it analytically, including the exact seam-generated sigma-field, operator-versus-Wilson-disintegration scope, ordinary-versus-reflected norm, parity, null eigenvalues, periodic return and the factor $m/n$. The pinned finite-cutoff spectral representation was reread. This addition required no new mathematical-control execution; the original exact-rational result remains unchanged.

## What did not run

No Wilson simulation, production-array inspection, retuning, pilot extension, Lean build, external paper's numerical program, or model-driven mathematical validation ran in this continuation. The previously completed Wilson pilot's population calibration failure remains unresolved. Earlier finite-control and director execution records are cited as earlier records, not counted as new executions.

The seven hosted PCP/Qwen pairs and the separate native guest were checked read-only. Runtime liveness, parent receipts and the serial pass count are orchestration evidence only. The setup does not establish seven nested kernel virtual machines or a proof-verification authority.

## Publication boundary

This directory is an additive research draft. Its source and control files are intended for a draft PR and directors' coordination. A successful file readback confirms what was deposited; it does not add mathematical validity. No merge is part of this continuation.
