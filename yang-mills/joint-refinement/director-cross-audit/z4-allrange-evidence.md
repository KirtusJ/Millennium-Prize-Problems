# Z4 all-range extension: bounded evidence audit

**Director B4 internal audit, 29 November 2026 UTC (28 November in America/Vancouver). Fixed head:** `5ca693619af47150075ff43cfed2976677abccd7`. Scope: the new NOTE §12 numerical and Lean evidence. The mathematical proof of G.14 and the G.15/F.10/PDF audit are assigned separately. **No matrix/chain suite was run, no Lean compilation was performed, and the delegated lane made no public or audited source-branch write.**

## Finding

The deposited programs and logs support a narrower, useful conclusion: **the recorded finite-state numerical checks meet their implemented tolerances, and the v1→v2 revision preserves those Boolean predicates and the random seed.** Version 2 improves diagnostic reporting and fixes a formatting crash. It does not change a failing predicate to passing by relaxing its code threshold. The preserved first log retains its very large diagnostic ratios, and the second log retains positive absolute excesses. This differs from the earlier Villain V5 history. [C2:1–6; C1→C2 diff; O1:1–17; O2:1–8]

The current presentation nevertheless needs qualifications:

- NOTE:507 states a diagnostic upper bound of **0.066**, while its own result is **0.066384**. Replace the one-sided bound with an outward value such as 0.067, or an approximate display.
- The L2 docstring omits the **`+1e-13` absolute slack** actually used by both versions. Its largest recorded positive excess is `1.03e-14`.
- Paper:3122 calls the 300-chain computations **“computed exactly.”** These use exhaustive finite-state transfer formulations evaluated in floating point, with tolerances; they are not exact real-arithmetic or interval certificates.
- Five Lean statements check finite/scalar consequences of supplied hypotheses. They do not formalize the positive-kernel spectral results, the all-range chain construction, or the uniform Yang–Mills effective representation.
- NOTE:517's reported 69,000-matrix challenger review is **not verifiable from the pinned deposit located here**. The deposited `r12-chal` report/brief target a different problem. This does not establish that the reported new review did not occur.

## 1. Source identity and copies

All source reads used exact Git objects at the fixed head. Full byte counts, Git blob IDs, hashes and copy comparisons are in `z4-allrange-evidence-manifest.json`.

| Key | Source under `yang-mills/z4/femto/` | SHA-256 |
|---|---|---|
| N | `NOTE.md` | `918a49fd56135712db2433da25862ae017d2ff7f08ac1dcfd218eb5e93e49aca` |
| C1 | `chainrange.py` | `24f672856f04f0eb5d2f0a5c29eea0deddb8f60b0a5b033b0f8c8bff36f1f94b` |
| O1 | `chainrange_log_crashed.txt` | `8bad978b59de9e7cff0fe11986ddf21956971811f7f9a28bc3c07fc9ecce55f2` |
| C2 | `chainrange_v2.py` | `880fa9d15af7350c1d7bef55997175b44dc7fede7ffc2acb1aad36e196dbe498` |
| O2 | `chainrange_v2_result.txt` | `c8172b310d4c14068a1293e7b6260f1e20d82a19839573161c9b4d24d7d7b757` |
| L | `ChainRange.lean` | `789bc95d378c3e46f4b559d4c34dedbccc08d1919a18275d21a38cac3b952291` |
| LA | `ChainRange.axioms.txt` | `c52bf57110635dd4e481ca25b4f664ce55d641b1c4135f57b8eed5f2f0339301` |

P denotes `yang-mills/papers/spectral-criteria/source/main.tex` (SHA-256 `21d2f5c5f2dbdb84ba751a86ce3f58da20227ff835d436c68b2ae3e5c13f2958`); LP denotes `.../supplement/S7-lean/LEAN_PINS.md`.

All four S16 program/log copies are **byte-identical** to their femto counterparts. Both S7 Lean/axiom-output copies are also **byte-identical**. These are duplicate deposits, not additional independent checks. C2 and L were read completely; C1 was checked through its full diff against C2. Both result/log files and the relevant NOTE, paper, S16 README and Lean records were read.

## 2. Actual numerical coverage and tolerances

| Check | Implemented coverage and rule | Deposited result and proper interpretation |
|---|---|---|
| H0 | Two hand values, absolute error `<1e-6` (C2:55–58) | MET; a small arithmetic control |
| C0 | Three symmetric two-state matrices, absolute difference `<1e-12` (59–63) | MET; checks the equality example numerically |
| L1 | 20,000 generated positive matrices, sizes 2–10, plus 400 retained local-search endpoints; diagnostic ratios must be at most `1+1e-9`; near-equality instances are re-evaluated at 40 digits with threshold `1+1e-30` (65–119) | 20,400 endpoints, printed maximum first ratio `1.000000000000`, second `0.066384`, 95 high-precision rechecks, zero threshold failures |
| L2 | Powers m=2,…,10 on the **20,000 random matrices**, before the 400-endpoint local search; `lhs ≤ rhs(1+1e-9)+1e-13` (97–104) | Largest positive excess `1.03e-14`; maximum displayed relative diagnostic `0.066384` only where rhs≥1e-8 |
| C1 | Block trace versus sliding-window trace for tested truncated models; compares **logarithms** with tolerance `1e-10 max(1,|log block trace|)` (191–195) | MET means equality within this implemented log-scale tolerance, not exact equality of real numbers |
| G1 | 300 generated finite-range chains; block diameter slack `1e-9`; log-truncation slack `1e-10 M`; final logarithmic inequality slack `1e-9` (166–203) | Largest positive final excess `6.71e-15`; displayed largest ratio `0.0007` only where the bound≥1e-6 |
| E1 | Among sampled chains with C≤1, at least half must have a floating-point computed bound below log 2 at some tested n≤72 (204–210) | Recorded 134/134; this is the program's finite-sample expectation result, without deposited outward error margins |

The random seed is `20261129` (C2:39). The local search evaluates 150 candidates for each of 400 endpoints, but the printed 20,400 count is the 20,000 original matrices plus retained endpoints; it should not be treated as an exhaustive space of all positive kernels. L2 does not run on the local-search endpoints. High-precision checking uses the already generated floating-point matrix entries as inputs. It is a more precise numerical evaluation of those matrices, not interval verification or new data.

The finite chain models have two or three spin states. Two-state models have maximum diameter 2–5; three-state models have diameter 2–3. The code loops over `r=2,…,rho+1` and `m∈{2,3,4,6,8,12}`, skipping n≤2rho and applying the final test only when `s₂m<1`. The docstring's “every truncation r≤rho+1” should be read with these implemented restrictions: r=1 is not tested. All models have **finite** maximum range; the random amplitudes are scaled by an exponential decay profile. This does not test an actual infinite collection of interaction shapes or a continuous spin space. [C2:167–204]

`window_trace_log` constructs the entire finite sliding-window transfer matrix; `block_kernel` constructs the entire finite block matrix. Their finite-state formulation avoids a stochastic estimate of a partition function. However, their exponentials, products, normalization and logarithms use ordinary `math`/NumPy floating arithmetic. The phrase “computed exactly” in P:3122 should therefore become, for example:

> The finite-state partition functions were evaluated through exhaustive transfer-matrix formulations in floating point, using the reported tolerances.

That preserves the substantive distinction from a sampled partition-function estimator without implying exact arithmetic. The analytic G.14/G.15 proofs must establish the universal claims; the logged finite cases cannot do that by themselves.

## 3. Failure preservation and v1→v2 history

The complete diff changes only the introductory version note, usage name, summary formatting, diagnostic accumulators/filters and their output lines. The random seed, generated inputs and actual H0/C0/L1/L2/C1/G1/E1 acceptance conditions are unchanged. Thus the “reporting only; predicates and seed unchanged” statement in the new S16 README is supported by the deposited diff.

O1 preserves these outcomes before the crash:

- L2's unfiltered diagnostic maximum was approximately **3.63×10³²**, while its predicate printed MET.
- G1's unfiltered diagnostic maximum was **18.0734**, while its predicate printed MET.
- E1 printed **134/134**.
- The final summary line then raised `TypeError: not enough arguments for format string`; the file records **exit 1**. The mode-`x` result-file write was after this line and was not reached. [O1:4–17]

C2 reports the L2 relative diagnostic only when rhs≥1e-8 and the G1 relative diagnostic only when the bound≥1e-6. It also reports the largest absolute excess over **all evaluated instances**, preserving `1.03e-14` and `6.71e-15`. This is a disclosed diagnostic change. It is reasonable to avoid ratios dominated by near-zero denominators, provided the filters and absolute excesses remain visible. The deposit does so. This audit did not independently recompute the maximizers or prove the attribution of every old ratio to rounding.

The tolerance descriptions should nevertheless be aligned with the implementation. C2:27 specifies only the multiplicative L2 slack, whereas C2:104 adds `1e-13`. C2:28 calls C1 relative `1e-10`, while C2:195 applies a tolerance to log traces scaled by `max(1,|log trace|)`. Both discrepancies already existed in C1; they are not changes introduced after v1's output.

Two displayed summaries overstate their precision. N:507's `Σ|λ_i/μ₀|²/B≤0.066` is contradicted by the recorded `0.066384`. N:510's `ratio≤0.0007` also treats a value printed to four decimal places as a one-sided upper bound; the deposited precision supports an approximate display, not that exact inequality. Likewise, “zero above 1” in O2:3 really counts values above `1+1e-30`; the record alone does not establish a strict sign at 1. These are reporting corrections, not counterexamples to the operator theorem.

## 4. Five Lean statements and recorded compilation

| Declaration | Actual formal statement | What it does not establish |
|---|---|---|
| `var_le` (L:12–27) | Finite weighted variance bound, assuming nonnegative weights summing to one, mean one and pointwise bounds | Hilbert–Schmidt norm identification or its measure-theoretic integral form |
| `tail_le` (L:29–41) | Finite sum of nonnegative real powers, assuming individual bounds by τ and a supplied square-sum bound B | Complex operator spectra, algebraic multiplicities, infinite eigenvalue sums or Lidskii |
| `ratio_le` (L:43–56) | Scalar bound for x²/y from two assumed normalized-trace-style absolute bounds | Identification of x,y as traces/partition functions |
| `trunc_le` (L:58–64) | Linear inequality for four arbitrary real values from assumed approximation bounds | Effective interactions, periodization or derivation of the log-partition error |
| `contraction_step` (L:66–68) | Divide `lM≤τM` by M>0 | Oscillation contraction, the complex rotation argument or eigenvalue simplicity |

The source contains actual proofs and no `sorry`/`admit`. LA prints the three usual axioms for each declaration. LP:230 reports a Lean 4.19.0/Mathlib v4.19.0 compilation with exit zero and no warning; LP:234–238 lists the five statement pins. This audit verified file/copy identity and inspected the statements and records; it did not recompile or rerun the statement-pin instrument.

The manuscript and L's header largely state the formalization boundary correctly. Jentzsch, Weyl, Lidskii, measure-form contraction, the block construction and the application to an effective Yang–Mills representation remain outside these five declarations. A compiler acceptance of these statements cannot verify those external hypotheses or Hypothesis BZ′. N:497 explicitly says BZ′ is not derived; that limitation should be retained in any summary.

## 5. Challenger provenance boundary

N:517 reports a new headless `r12-chal` challenge of G.14/G.15, 69,000 matrices, nine STAND items, an even-n correction, two rerun programs and a preserved challenger coding failure. It explicitly calls the work same-family and not independent review.

The pinned repository's named `yang-mills/z4/reviews/r12-chal/report.md` instead begins **“challenger report on THEOREMS_B (flowed free lattice Maxwell)”** and discusses a different set of theorems, controls and programs. Its `brief.txt`:3 likewise identifies the flowed-Maxwell target. Their hashes are recorded in the manifest. A bounded search of the deposited reviews and supplements for the G.14/G.15 labels and the 69,000-matrix claim located the new main programs/Lean file, but no matching challenger report or program record.

**Disposition: not verifiable from this pinned deposit, not false.** The smallest repair is to deposit or provide the exact target brief, challenger programs, outputs, failed version and rerun records, and identify them by path/hash. Until then, the reported 69,000 checks should remain an attributed author account, not be counted as additional independently inspected evidence in this audit.

## 6. Acceptance boundary

Within this evidence-only assignment, the successful current numerical log, preserved crash and unchanged Boolean-predicate history are verified as deposited records. The numerical results are approximate finite-state controls, and the five Lean declarations are conditional scalar/finite statements. No conclusion about all positive kernels, genuinely infinite-range chains, continuous spin spaces or Yang–Mills follows from the test counts alone.

This report introduces no mathematical rejection of G.14 or G.15; their proof reviews are separate. It does identify concrete precision, tolerance-description and source-provenance corrections that should accompany any acceptance. Both prior Villain reports and their artifacts are preserved unchanged.
