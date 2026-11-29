# Pinned Lean statements (rerun of 24 November 2026)

This table replaces an earlier one whose last column held the instrument's name instead of its result. Every row below was re-run with
`/home/user/pcp-os/PCP_OS_Rust/target/release/pcpos instrument mathematics.statement '<JSON>'`
(keys `source`, `theorem`, `pinned`). Binary SHA-256 `d7c33c865d7cf4dea569b6eadaca726455ef4aa997718ab97869259ffc07c388`;
`pcp-os` checkout at `92623fa`. Driver: `../attempt/reviews/mod-qa/scripts/run_pins.py`; full instrument output for every call:
`../attempt/reviews/mod-qa/lean/pins_run1.jsonl`.

What the instrument establishes: the text of the named theorem's statement, comments removed and white space
collapsed, has the pinned SHA-256, and three textual probes are clear (no `sorry`/`admit` before the next
declaration; the conclusion is not true by its form; no hypothesis is `False`). It reads text. It does not run
Lean, and it does not say that the statement means what the paper says.

## Sources

| File | Deposited path (under `yang-mills/z4/attempt/reviews/`) | SHA-256 of the file | Byte-identical to worker copy |
|---|---|---|---|
| `Inheritance.lean` | `refinement-inequality/Inheritance.lean` | `74e9337dd18a9095754967635c18817780679eed46c3d1e8f8ea5634114ddf2b` | yes (`/home/user/z4-workers/f2-lean/Inheritance.lean`; also `g2-fid/lean/Inheritance.lean`) |
| `haar.lean` | `haar.lean` | `47ff4a24b0fb9dae1d84b6592eb658113c9fd763ae4e7ce2a744586d3d0f2eec` | yes (`/home/user/z4-workers/b2-haar/haar.lean`; also `g2-fid/lean/haar.lean`) |

## Instrument results

| File | Theorem (qualified name) | SHA-256 of the statement (pinned) | Instrument against the pin | Exit | Probes (a) open proof, (b) trivial conclusion, (c) False hypothesis |
|---|---|---|---|---|---|
| `Inheritance.lean` | `F2Lean.xr_le` | `0fdb052bf308596533b146fa491ae971daa02e037164f97e1e483e47a554f689` | HOLDS: statement digest equals the pin | 0 | all three clear |
| `Inheritance.lean` | `F2Lean.scalar_step_pos` | `e5cfed59c66ec4c77d15ddb740ed16d8b925f7a744477334e61df79c889a7bf1` | HOLDS: statement digest equals the pin | 0 | all three clear |
| `Inheritance.lean` | `F2Lean.accum` | `82e3aec468ff1f9c3e627decfc5639310b05b5608892309a79bd28f80d3ad97e` | HOLDS: statement digest equals the pin | 0 | all three clear |
| `Inheritance.lean` | `F2Lean.accum_pos` | `48a390e90a72823659bca00a62aa500875bff64178e539b1646c35a7bf605d4d` | HOLDS: statement digest equals the pin | 0 | all three clear |
| `Inheritance.lean` | `F2Lean.gated_main` | `c4de12b0e8f8916ae29a8fefd8018af890603eafc526c1274bcc3958d4e39ad0` | HOLDS: statement digest equals the pin | 0 | all three clear |
| `Inheritance.lean` | `F2Lean.gated_main_norm` | `55ba27a55ad87f5f031a4744f3659d82a8e0c2eda6e57caedc0bc0e926ea59dd` | HOLDS: statement digest equals the pin | 0 | all three clear |
| `haar.lean` | `B2Haar.a_at_zero` | `7efdc3ccdd034f0663871ef3f39dc0c9ec235959da60ba5fdfd82932ea321d19` | HOLDS: statement digest equals the pin | 0 | all three clear |
| `haar.lean` | `B2Haar.b_at_zero` | `51529c746902205b1144bdf7276c8b0a1ab3f6ecda96d7be98d7cca321e3fee8` | HOLDS: statement digest equals the pin | 0 | all three clear |
| `haar.lean` | `B2Haar.c_second_pos` | `86778a4b73af427371e59ff0c89bbc235dcf1c5c0ea60d3f16c8de69b82a9dd9` | HOLDS: statement digest equals the pin | 0 | all three clear |
| `haar.lean` | `B2Haar.d_reduction` | `8e15b204073e6ece6bfd439688b430eb0fa8ad294153393b214ea79c84194fb9` | HOLDS: statement digest equals the pin | 0 | all three clear |
| `haar.lean` | `B2Haar.first_zero` | `b12b436494c538ba834cfcb9a2ffdd813feb611a2090022c4883b2897df4a3b5` | HOLDS: statement digest equals the pin | 0 | all three clear |

All 11 rows: hold, all probes clear.

## Controls on the instrument (expected outcome stated first)

| Control | Expected | Observed on all 11 rows |
|---|---|---|
| correct pin (justified acceptance) | exit 0, "THE PINNED STATEMENT" | 11 of 11 exit 0 |
| no pin (must not count as holding) | exit 1, "NOT PINNED ... this result does not hold", prints the digest | 11 of 11 exit 1; printed digest equals the pinned digest in 11 of 11 |
| wrong pin `000...0` (fault detection) | exit 1, rejection | 11 of 11 exit 1 |

Three controls of fixed form do not measure the instrument's sensitivity in general.

## Lean itself (run separately, on the deposited files)

Command: `export PATH=$HOME/.elan/bin:$PATH; cd /home/user/z4-lean && lake env lean <deposited path>`.
Toolchain `leanprover/lean4:v4.19.0` (Lean 4.19.0, commit 6caaee842e94), Mathlib `inputRev v4.19.0`
(rev `c44e0c8ee63ca166450922a373c7409c5d26b00b`). Outputs: `lean/Inheritance.out`, `lean/haar.out`,
`lean/*.err`, `lean/*.exit`.

| File | Exit code | `sorry` / `admit` / `axiom` / `native_decide` in the text | Errors | Warnings | `#print axioms` |
|---|---|---|---|---|---|
| `refinement-inequality/Inheritance.lean` | 0 (14 s) | none | none | none | 18 theorems, each `[propext, Classical.choice, Quot.sound]` |
| `haar.lean` | 0 (8 s) | none | none | 1: `haar.lean:29:44: unused variable hp` (in `b_at_zero`) | 12 theorems, each `[propext, Classical.choice, Quot.sound]` |

## What is pinned and what is not

- Pinned: 6 of the 18 theorems of `Inheritance.lean` and 5 of the 12 of `haar.lean`, the ones cited in the
  paper's section "Machine-checked parts". Not pinned: `scalar_step`, `exp_rpow_ratio`, `M_pos`, `accum_mul`,
  `S_quad`, `S_lower`, `S_eig_quad`, `S_norm_le`, `S_eig`, `B_step`, `P_step`, `pyth`, `reset_example` (the
  example of Remark 5.4, formalised but not mentioned in the paper); `c_w_lt`, `c_formulas_equal`,
  `c_second_at_zero`, `s_root`, `riccati_gives`, `B_crossing`, `B_sprime_lt`.
- The definitions `M` and `S` used by the pinned statements are not covered by a statement digest: a change to
  `def S` would leave the digest of `gated_main` unchanged. The file digests above do cover them, so a pin
  should be read together with the file digest.
- `gated_main` and `gated_main_norm` formalise the continuous form of Theorem 1.2 (as in the third draft:
  `S e lam (2*a)`, real `t`, `tau <= t`, a finite-dimensional real space with an eigenbasis). The fourth draft
  states Theorem 1.2 for a discrete step `A` with integers `m >= j >= 1`, and says the Lean statement is the
  special case `A = e^{-aH}` injective. The discrete proof of the fourth draft (the case `q = 0`, the spectral
  projection `E`) is not formalised.
- `b_at_zero` carries an unused hypothesis `hp : 0 < p` (Lean's linter warning). Nothing is wrong; the
  hypothesis can be dropped.
- `c_second_pos` assumes `w < 2`; the paper's proof supplies `w < 3/2` (`c_w_lt`). Consistent.
- This rerun is internal checking within one model family and one toolchain. It shows that the files compile
  and that the statements are the pinned ones. It does not show that the paper's proofs are correct.

## Added 24 November 2026: `Discrete.lean`

The refinement theorem in its discrete form, for an arbitrary symmetric contraction on a finite-dimensional real inner product space (kernel allowed, general lag `2k`). File SHA-256 `8706286bd607ea69005a8e3859726c190078fa4033a2ed72ae760c035d7e9c78`. Compiled with Lean 4.19.0 and Mathlib v4.19.0: exit 0, no `sorry`, no warning, `#print axioms` gives `[propext, Classical.choice, Quot.sound]` for all five declarations printed. Each statement below was run through the same instrument with its pin (exit 0, digest equals the pin, three probes clear) and with a wrong pin (exit 1). Written and run by the same model family that wrote the paper's proof; this is a machine check of the stated formal statement, not a review of whether that statement is the right one.

| File | Theorem | SHA-256 of the statement (pinned) | With pin | Wrong pin |
|---|---|---|---|---|
| `Discrete.lean` | `Discrete.refinement_fin` | `5af97e33c656ad19f48e05ab409eab58d49d5bb02bcefddacf2b455b589faefe` | exit 0 | exit 1 |
| `Discrete.lean` | `Discrete.refinement_norm` | `1b9e104c16cc89e3fdde0c79ec8f85f7c84d03dd2e4469e148c03bc7b5e795b6` | exit 0 | exit 1 |
| `Discrete.lean` | `Discrete.refinement_main` | `b8e952df34480c2fb532cd5f0e07e4080e5ad239e4bcc510ca53b88d4b1fcb9f` | exit 0 | exit 1 |
| `Discrete.lean` | `Discrete.pow_eq_Apow` | `d57faeeaa57896d810bbecbe01842c6a667305f272d5929376a711e2dd3bbaed` | exit 0 | exit 1 |
| `Discrete.lean` | `Discrete.Apow_norm_le` | `9e875e716958dc411048719d481debf1c2d7a926ba1380ea2413b8a571696c56` | exit 0 | exit 1 |

## Added 24 November 2026: `Hilbert.lean`

The refinement theorem (general lag `2k`) on every non-zero real inner product space, for a bounded symmetric positive operator of norm at most one. No spectral projection, no completeness, no dimension restriction; the proof uses approximate eigenvectors at the top of the spectrum and a Cauchy–Schwarz inequality for the forms of the powers. File SHA-256 `4cf810d6cbb7e359bf3a20672de899794c99d63b9f776c8aebb954e72d111472`. Lean 4.19.0, Mathlib v4.19.0: exit 0, no `sorry`, no warning; axioms printed in `Hilbert.axioms.txt` are `[propext, Classical.choice, Quot.sound]`. Each statement below: with its pin exit 0 and three probes clear; with a wrong pin exit 1. Written and run by the same model family that wrote the paper; a machine check of the formal statement, not a review of whether that statement is the right one. Complex scalars are not formalised.

| File | Theorem | SHA-256 of the statement (pinned) | With pin | Wrong pin |
|---|---|---|---|---|
| `Hilbert.lean` | `RefinementHilbert.refinement_hilbert` | `0f6e3b8ec02f629b977e62f60d5c3cbd88fe0b15a8ca629676a58c6fa621b11b` | exit 0 | exit 1 |
| `Hilbert.lean` | `RefinementHilbert.refinement_hilbert_norm` | `cdaf5b6ab399fb64c467e000515ff6d054c74eeeb1a3ae81ebda17c215e6f50e` | exit 0 | exit 1 |
| `Hilbert.lean` | `RefinementHilbert.exists_approx_eig` | `34d8c789672c0a7f8785f4d7a95756260fc966ace15a7a1b63d0c712e17039d8` | exit 0 | exit 1 |
| `Hilbert.lean` | `RefinementHilbert.proj_step` | `f14eaa8a4ffc4e0a753b73373e86708dfb1673016f317642aaff37b1dcd657bd` | exit 0 | exit 1 |
| `Hilbert.lean` | `RefinementHilbert.cs_form` | `dcc25a22971ae8070b4bb57e55240db1df593e9bb37de5aea8dce566d9cdecef` | exit 0 | exit 1 |
| `Hilbert.lean` | `RefinementHilbert.approx_pow` | `bff576fdf2c4630a93ec80e2fbf370db42b9b08b63b8d1ea0c19f8bb4d76e338` | exit 0 | exit 1 |

## Added 24 November 2026: `Gates.lean` and `Prediction.lean`

The algebra of the exceptional projection built from a gate (last sentence of the corollary on the return bound in the vacuum representation), and the Hilbert-space core of the conditional-prediction proposition. Both on real inner product spaces of any dimension. Lean 4.19.0, Mathlib v4.19.0: exit 0, no `sorry`, no warning, standard axioms (`*.axioms.txt`). With pin exit 0 and probes clear; wrong pin exit 1. The statement instrument does not read a `let` in a statement, so the projection is a definition (`Gates.gateB`), which the statement digest does not cover. Same-family work; the measure-theoretic identifications are not formalised.

| File | File SHA-256 | Theorem | SHA-256 of the statement (pinned) | With pin | Wrong pin |
|---|---|---|---|---|---|
| `Gates.lean` | `f858942e5f13c796c47e1e6760a00939c2fcde47162d92cd8d1b49b313176916` | `Gates.gate_projection` | `6048a80557cb70635ab7b418ac952747d3439c2345319d4d156a0dcdde8352cd` | exit 0 | exit 1 |
| `Prediction.lean` | `65abf6bce4e8028dc6faa5ffc1bcf7bb4c132577f276e635ab06580e072beec6` | `Prediction.conditional_prediction` | `8a1bc3c39afea200c2b3a90770243e8968d31068a0ad1b7283f8b985fae1a252` | exit 0 | exit 1 |

## Added 24 November 2026: `OneSeparation.lean`

The test at one time separation on finite-dimensional real spaces (symmetric `S`, `r ≤ 1`): no eigenvalue in `(r,1)` if and only if the quadratic inequality holds for every vector. File SHA-256 `a00fd234d6d26f650d1358005d2eee7b41b7492c919e0e881e953e2eca9d0af5`. Lean 4.19.0: exit 0, no `sorry`, no warning, standard axioms. Statement `OneSeparation.one_separation` pinned at `2f31cae1cfa1eedf47d806a0460f328953a508fb2d69457d590674d628a08e64`: with pin exit 0, wrong pin exit 1.

## Hilbert.lean extended (24 November 2026, later)

The file gained the form of the hypothesis used in the paper (`0 ≤ ⟪w, A w⟫ ≤ ⟪w, w⟫` implies norm at most one) and the theorem for complex inner product spaces, obtained from the real one through the real part of the inner product. New file SHA-256 `eb79240f1e080832be7387fbcf096dc44f1640ef2ffef0d5aa42d6ef14f26da5` (the digest given above for this file is superseded; the six statement pins above still hold against the new file, rechecked). Lean 4.19.0: exit 0, no `sorry`, no warning, standard axioms.

| Theorem | SHA-256 of the statement (pinned) | With pin | Wrong pin |
|---|---|---|---|
| `RefinementHilbert.refinement_complex` | `d2166dfd3c6ab9cf0d27b296c182208da2716d9bda51d507a546227c6d8bb326` | exit 0 | exit 1 |
| `RefinementHilbert.refinement_hilbert_form` | `aedefc7c7957300841a3a88607ea850d56c55eddd6fd704314ecd4873eca44c8` | exit 0 | exit 1 |
| `RefinementHilbert.norm_le_one_of_form` | `af9c9ec8d9174ab6a929b3313c436d416bdd77e04b3f3ba1ea0c62518692d153` | exit 0 | exit 1 |

## Added 24 November 2026: `SeparationHilbert.lean`

The test at one time separation on complex Hilbert spaces, by the continuous functional calculus of Mathlib: for bounded self-adjoint `S` and `r ≤ 1`, the real spectrum of `S` misses `(r,1)` if and only if the quadratic inequality holds on a dense set of vectors. File SHA-256 `b2abf603832590c2a7b8c0a95ae5877f8c3a47938f873c4cb0f5880ec6b8b54c`. Lean 4.19.0: exit 0, no `sorry`, no warning, standard axioms. Not formalised: the passage from the Hamiltonian to `S = e^{-τH}`.

| Theorem | SHA-256 of the statement (pinned) | With pin | Wrong pin |
|---|---|---|---|
| `SeparationHilbert.one_separation_hilbert` | `1bfc2882b1a8acdc5b4115a69e749ce8082e973bd63f3fc1e434a7ea69049f81` | exit 0 | exit 1 |
| `SeparationHilbert.one_separation_dense` | `e80ea0fe0171a66b3282b5c5bf1f2af319c16757ef7b4aca13496afeae680ceb` | exit 0 | exit 1 |

## Added 24 November 2026: `Criterion.lean`

The spectral criterion for a bounded self-adjoint operator `S` on a complex Hilbert space with real spectrum in `[0,1]`: the spectrum misses `(r,1)` if and only if, for every `v` in a set with dense span and every `ρ > r`, the differences `dd v n = re⟪S^n (v - S v), v⟫` are bounded by a constant times `ρ^n`. Proof by the continuous functional calculus and a tent function. File SHA-256 `70b78c50b6bd98b1dc3d1e0be34a337d9f815f97299db25e77161567843f6f4d`. Lean 4.19.0: exit 0, no `sorry`, no warning, standard axioms. The statements use the definition `Criterion.dd`, which a statement digest does not cover. Not formalised: the passage from the Hamiltonian to `S = e^{-τH}`, and the equivalence of the rate condition with the paper's `limsup` form.

| Theorem | SHA-256 of the statement (pinned) | With pin | Wrong pin |
|---|---|---|---|
| `Criterion.spectral_criterion` | `36868f7a4e3d9c2bfbff7554ea122aeba7b3c30438c5caa82d9c666e2c10ba4a` | exit 0 | exit 1 |
| `Criterion.gap_implies_rate` | `9ac6ac5862777a86ea9c694ec8b5cdc18a112a3f8c8190457e1b050606c38dca` | exit 0 | exit 1 |
| `Criterion.rate_implies_gap` | `be239f28454efeb60008b506efda200e9c7ca8f74f8baea61155eeb51a1bed3b` | exit 0 | exit 1 |

## Added 24 November 2026 (later): `Directional.lean`, and the digest tool

The algebraic steps of the directional sufficient form (Proposition 3.7): the scalar minimisation (`scalar_step`, with the case `z = 0` separately) and the weight bound `⟪b, M b⟫ ≤ J V` from the Cauchy–Schwarz inequality for covariances, stated without square roots of matrices (`weight_bound`; in finite dimension the range condition is proved, `mem_range_of_cs`, `weight_bound_fd`). File SHA-256 `2cc917b68adfbb40618610a4cd5455a0c4e7cb034e9dd0372aaa654a774bf7a7`. Lean 4.19.0, Mathlib v4.19.0, project recreated in a new container: exit 0, no `sorry`, no warning, standard axioms (`Directional.axioms.txt`). Not formalised: the conditional laws, the derivative of the conditional expectation, the weighted Poincaré inequality (a hypothesis of the proposition) and the integration over coarse fields.

The instrument used for the earlier pins was not available in this container. The digests below were computed with `statement_digest.py` in this folder (SHA-256 `25d3776b625bccd8badd30b7205c460fef0b7579c58eb683da3770826923f878`), which implements the same convention: the text between `theorem <name>` and the first `:=`, comments removed, white space collapsed. It does not run the instrument's three textual probes. Controls, answered first: it reproduces the recorded pins of `Prediction.conditional_prediction`, `Criterion.spectral_criterion`, `RefinementHilbert.refinement_complex`, `Discrete.refinement_fin`, `SeparationHilbert.one_separation_dense`, `B2Haar.first_zero` and `F2Lean.gated_main` (7 of 7, exit 0), and rejects the pin `000…0` for `Gates.gate_projection` (exit 1).

| Theorem | SHA-256 of the statement (pinned) | With pin | Wrong pin |
|---|---|---|---|
| `Directional.scalar_step` | `688387898c16e1e336f6c851f0513397fddf56a7aea98c39349b802069254379` | exit 0 | exit 1 |
| `Directional.weight_bound` | `74d798df47d01c87b258fe375fbbd72aed7d8d79b4e5289e4833cde84b53f8e5` | exit 0 | exit 1 |
| `Directional.weight_bound_fd` | `e93af8b676be1e2aae1abd10babc14f14719a282c70629499b63b4d0565780de` | exit 0 | exit 1 |

Not pinned: `scalar_step_zero`, `mem_range_of_cs`.

The seven earlier Mathlib files (`Criterion`, `Hilbert`, `Discrete`, `Gates`, `Prediction`, `SeparationHilbert`, `OneSeparation`) were recompiled in the same new project on this occasion: exit 0 each, no warning.

## Added 24 November 2026 (later): `WeightStep.lean`

The scalar step of the refinement step under a linear bound on the low-energy weight of the fine detail (Proposition 5.7): from `δ ≤ d (1 + (3 + K log(m/d))/m)`, `d > 0`, `m ≥ 1`, `K ≥ 0` to `(δ − K/(e m))/(1 + (3 + K log m)/m) ≤ d`, with the lemma `d log(1/d) ≤ 1/e`. File SHA-256 `114dd8112a73768e6076064a36fbc1276c497a19c78e3830728c7791f8eaa72c`. Lean 4.19.0, Mathlib v4.19.0: exit 0, no `sorry`, no warning, standard axioms (`WeightStep.axioms.txt`). Not formalised: the spectral integral and the comparison of `(I − A²)⁻¹` with `H⁻¹` that lead to the hypothesis. Digest by `statement_digest.py`.

| Theorem | SHA-256 of the statement (pinned) | With pin | Wrong pin |
|---|---|---|---|
| `WeightStep.explicit` | `0728771ecbfd4eeff22e8908e5cb8507678ab9814d3de09ee045defdc250deb0` | exit 0 | exit 1 |

Not pinned: `mul_neg_log_le`.

## Recompilation of all eleven files (24 November 2026, later)

In the project recreated in a new container (Lean 4.19.0, Mathlib v4.19.0): `Criterion`, `Hilbert`, `Discrete`, `Gates`, `Prediction`, `SeparationHilbert`, `OneSeparation`, `Directional`, `WeightStep`, `refinement-inequality/Inheritance` and `haar` each exit 0 with no `sorry`. `haar.lean` gives the one warning recorded above (an unused hypothesis); the others give none. The outputs of `Directional` and `WeightStep` are byte-identical to the deposited `*.axioms.txt`.

## `WeightStep.lean` extended (24 November 2026, later)

Proposition 5.7 now has a sharper statement and a direct proof (from a reviewer). The file gained the scalar step of that proof: `mul_exp_neg_le` (`y e^{-y} ≤ 1 − e^{-y}`) and `direct` (from `δ ≤ (1 − e^{-y}) + C (y/m) e^{-y}`, `m > 0`, `C ≥ 0`, to `δ/(1 + C/m) ≤ 1 − e^{-y}`). The two theorems of the earlier form are kept. New file SHA-256 `1f6d4097300271794a7d7cd1f298119f5f4a5eaa97fa9479c84f777902b5e446`. Lean 4.19.0, Mathlib v4.19.0: exit 0, no `sorry`, no warning, standard axioms. The pin of `WeightStep.explicit` recorded above still holds for the new file.

| Theorem | SHA-256 of the statement (pinned) | With pin | Wrong pin |
|---|---|---|---|
| `WeightStep.direct` | `bfdd4410038991996c009867fe26cabdf6c21649094c230981ef72704d75eb11` | exit 0 | exit 1 |

Totals: eleven files, 97 theorems, 38 pinned.

## PartitionRatio.lean (29 November 2026)

The algebra of the appendix "A criterion from partition functions alone": the two inequalities in the proof of the lemma on the contraction of oscillation (`tv_core`, `abs_chord`), and the proposition on two partition functions from its three spectral inputs (`ratio_two`, `ratio_two_solved`, `ratio_k`). File SHA-256 `1606ec9d4aec84f961a683907952adfc361ef71ed0a7dab4cca6d6327bfaf4cc`. Lean 4.19.0, Mathlib v4.19.0: exit 0, no `sorry`, no warning, axioms `propext`, `Classical.choice`, `Quot.sound`.

| Theorem | SHA-256 of the statement (pinned) | With pin | Wrong pin |
|---|---|---|---|
| `PartitionRatio.tv_core` | `4554f17502f006bde3800e8e866a92d1c86713589897d847e18afad6a8bc8aae` | exit 0 | exit 1 |
| `PartitionRatio.abs_chord` | `90a7e07b5fd98d4b4ed736b9e69ad0cd327d67e0bbd56426e862307d425b4ef0` | exit 0 | exit 1 |
| `PartitionRatio.ratio_two` | `56cebb35a5a540568bbf3cbfa52813f3685a25a2fb3cd508512ce63856f0c4a7` | exit 0 | exit 1 |
| `PartitionRatio.ratio_two_solved` | `9582e20647db43a2500e637d5b7993cff4fd42fc3bf1f04a04e56a168008907e` | exit 0 | exit 1 |
| `PartitionRatio.ratio_k` | `2ab24932185864d47aeff3a4d4b311d8bfaa0e4ee704ee398d82c52b18b1cd41` | exit 0 | exit 1 |

The elementary steps of the proposition on compact U(1) with the Villain action in 2+1 dimensions (Proposition F.9): the monopole tail (`sq_sub_one_ge`, `term_le`, `tail_le`, partial sums), the photon step (`log_coth_le`), the two-sided bound of the ratio (`ratio_sandwich`), and the monotonicity of the monopole term (`cube_exp_antitone`, `denom_antitone`). Not formalised: the monopole representation, the lattice-sum identity for the photons, and the concavity bound for arsinh. Lean 4.19.0, Mathlib v4.19.0; `lake env lean Villain.lean`, exit 0, no warning; axioms in `Villain.axioms.txt` (`propext`, `Classical.choice`, `Quot.sound`). Pins computed with `statement_digest.py`; a wrong pin gives exit 1 for each.

| Theorem | SHA-256 of the statement (pinned) | With pin | Wrong pin |
|---|---|---|---|
| `Villain.sq_sub_one_ge` | `271d80c7c4bb777d3ad3fabf9f3bc7e26f0eef8fcb50b4ffd46944e8bfa9c2b4` | exit 0 | exit 1 |
| `Villain.term_le` | `d4efc858924abd8ddfea0f987d0fc192ec4e7192647e7ca3c4257d6470825cb4` | exit 0 | exit 1 |
| `Villain.tail_le` | `36a293645a6f63e556fd16bd4bcda3233d577aca87faf8d8eee17782c8277d6f` | exit 0 | exit 1 |
| `Villain.log_coth_le` | `0d3d091617539bb2ddc3e6473f436cbb5378b36d11eff67806c2a3661d4e483b` | exit 0 | exit 1 |
| `Villain.ratio_sandwich` | `35c7e4373083f4b082bc4c6bf3aefbe34a963e67006d599915f824bb85996790` | exit 0 | exit 1 |
| `Villain.cube_exp_antitone` | `9aac66360b32a6d41545c9164aee65c462e6748d5dea9a1f768ad757fabc4ecf` | exit 0 | exit 1 |
| `Villain.denom_antitone` | `c7c155489dd8ce29f316cbbd9c53fd12cfb2453d54b972286b731529250e8373` | exit 0 | exit 1 |

Totals at this revision: thirteen files, 109 theorems, 50 pinned.

## Compact Villain refinement

The eight scalar declarations in `VillainRefinement.lean` compiled with Lean 4.19.0 and Mathlib v4.19.0. The compiler printed only the usual axioms and emitted no warnings. A doubled dispersion constant and an inflated charge cost each failed compilation. The analytic duality and transfer arguments are in Appendix F. [Replay instructions](REPLAY.md) · [Compiler and rational checks](../S16-partition-ratio/villain3_verification.json)

| Theorem | SHA-256 of the statement | Correct pin | Altered pin |
|---|---|---|---|
| `VillainRefinement.arsinh_chord` | `2289fc61d2d9f4e6946a1b5c88e757e6d6e7b894e8d6c83cc15a18a91517cbdd` | exit 0 | exit 1 |
| `VillainRefinement.sine_coordinate` | `c743a5040234da72d50c132280db55a711ea86b4237c179ca2f6648ee536613d` | exit 0 | exit 1 |
| `VillainRefinement.photon_mode` | `6fabf03e082604e2d96e11c152a99ba7c38fea18cb4ac2cb2f5acb64e1698605` | exit 0 | exit 1 |
| `VillainRefinement.photon_log` | `90c38af773efaf8b297b9b45b3ec007af2de18181645cc868c2473989f382c01` | exit 0 | exit 1 |
| `VillainRefinement.photon_shell_series` | `c34d7813f3d614b4da55cb836f0c532965078f3b865d4b9e4cee8eaa1ff203f1` | exit 0 | exit 1 |
| `VillainRefinement.shell_count` | `0e9b4cdefad699f0d55f2ab574132abd8449c0908403188a9ac9278dacb9fa86` | exit 0 | exit 1 |
| `VillainRefinement.charge_tail` | `f029fa17b0d8d16f3a9212dc214e70f41c844fbb8aa80442322e8d416888fe3c` | exit 0 | exit 1 |
| `VillainRefinement.monopole_tail` | `5e53367382b23e1f05f66184a92d5105eef7ac3c7b4021903604a29e2e3e0272` | exit 0 | exit 1 |

The algebra of Proposition F.10 (effective interactions of every range): the variance of a bounded variable with mean one in finite form (`var_le`), the tail of the trace (`tail_le`), the ratio of the block chain (`ratio_le`), the truncation step (`trunc_le`) and the last step of the contraction argument (`contraction_step`). Not formalised: Jentzsch's theorem, Weyl's inequality, Lidskii's theorem and the measure theory. Lean 4.19.0, Mathlib v4.19.0; `lake env lean ChainRange.lean`, exit 0, no warning; axioms in `ChainRange.axioms.txt` (`propext`, `Classical.choice`, `Quot.sound`). Pins computed with `statement_digest.py`; a wrong pin gives exit 1 for each.

| Theorem | SHA-256 of the statement (pinned) | With pin | Wrong pin |
|---|---|---|---|
| `ChainRange.var_le` | `2b9bc92b2ace520ee451b27329e31fccc496a733530c8824fdbbd24ed4de90c0` | exit 0 | exit 1 |
| `ChainRange.tail_le` | `97c7bbb1d55b1f13a40a08976861dab125e6a2fceaf4f24bdc75866d155b3b16` | exit 0 | exit 1 |
| `ChainRange.ratio_le` | `bdcd7a5549dca215d5c5cc505008ebcfd68f502f84e22a29ec4a5a234a069e04` | exit 0 | exit 1 |
| `ChainRange.trunc_le` | `204c2ffdc4929bd7901f5082ab1a82c02ae808c7d04050c9ca7ef955a775de0b` | exit 0 | exit 1 |
| `ChainRange.contraction_step` | `2b276638321c8728a1ec7b1e0cf395caf45d30d41d3b0256b05229c5a09a1ce6` | exit 0 | exit 1 |

The algebra of Proposition F.11 (stability with a small constant): the two-sided form (`ratio_shift`), the criterion below 2 (`criterion`) and the one-sided form (`one_sided`). Lean 4.19.0, Mathlib v4.19.0; `lake env lean Stability.lean`, exit 0, no warning; axioms in `Stability.axioms.txt` (`propext`, `Classical.choice`, `Quot.sound`). Pins computed with `statement_digest.py`; a wrong pin gives exit 1 for each.

| Theorem | SHA-256 of the statement (pinned) | With pin | Wrong pin |
|---|---|---|---|
| `Stability.ratio_shift` | `1bce5aff0f27f98d29925d3fbbace06a2d503a6b1752ca368ad439b02d5a1f28` | exit 0 | exit 1 |
| `Stability.criterion` | `f63222d4ab5c17cdd64f98cc9525c3b8a74fa4b27b93c76dd2fc221ae706500b` | exit 0 | exit 1 |
| `Stability.one_sided` | `e07385d95e5a4bcd2eb7b1552233f79a5760ae366ed30aeb855dd22af5521915` | exit 0 | exit 1 |

The algebra of Proposition F.12 (large fields in 2+1 dimensions): the identity between the ratio and its small-field part (`ratio_identity`), its two-sided consequence (`ratio_bounds`) and the arithmetic of the plaquette bound (`eight_rho`). Lean 4.19.0, Mathlib v4.19.0; `lake env lean LargeField.lean`, exit 0, no warning; axioms in `LargeField.axioms.txt`. Pins computed with `statement_digest.py`; a wrong pin gives exit 1 for each.

| Theorem | SHA-256 of the statement (pinned) | With pin | Wrong pin |
|---|---|---|---|
| `LargeField.ratio_identity` | `c526d8145e6f7806324a83b0e636af26766e225ae2672d3819a1c109646039de` | exit 0 | exit 1 |
| `LargeField.ratio_bounds` | `539319c2786b66ec60caa758eedb80ee1342f05abe0f159422984ed5d30cc287` | exit 0 | exit 1 |
| `LargeField.eight_rho` | `fcc814fab940de94e62f424fe06e6d8383ea488a4354e51f0b253f5630ba4d17` | exit 0 | exit 1 |

The seventeen proof files listed in Appendix C contain 129 theorem or lemma declarations. All 69 distinct statement digests in this inventory match their deposited sources. The count excludes auxiliary copies and the Lake configuration.
