# Z4 Villain late-head delta audit

**Intermediate snapshot at bc297.** The [final-snapshot chain/PDF audit](z4-allrange-chain.md) records the later NOTE support repair and 58-page reading copy at `5ca693619af47150075ff43cfed2976677abccd7`. The accepted Villain rational bound is unchanged. See the [current synthesis](README.md) for final dispositions.

**Director B4 internal audit, 29 November 2026 UTC (28 November in America/Vancouver).** Baseline: `31373a255e0e436d54ece84bdf55b96c0e13102f`. New head: `bc2976805f8be2b8ea07900a60bae69e64bf4f85`, a merge with parents `31373a255e0e436d54ece84bdf55b96c0e13102f` and `7c548fb0e3b8b6aa2aa03b925ddc6391324cbf9a`.

## Result

**The new square-shell estimate and its exact rational numerical certificate pass this bounded audit.** At γ=2π, τ=2 and every N≥96, the new argument establishes `1+R<21/20` and a fixed-box gap greater than `46/(25L)=1.84/L`. The supplied certificate ran with assertions enabled, exited zero, and reproduced the deposited rational result. Its computed upper majorant is no larger than **1.048968**, after rounding upward to six decimal places. This is a genuine strengthening that resolves the current theorem's former inward-rounded numerical example. It is not merely a change of tolerance. [P:2979–2980,3012–3018; B:24–50; fresh replay record]

The original lane report is preserved as history for pin31373. Its pre-deposit SHA-256 is `951324af6d736d1c9931a7e63c841312709611d06d6ad2e2d4ab814578ecf01e`; the [formatted baseline deposit](z4-villain.md) adds a version notice and link/formatting corrections. The evidence manifest records both original and deposited hashes. Its derivation of the duality and normalization continues to apply. Its findings must now be separated into repaired and surviving items:

| Baseline finding | Status at bc297680 |
|---|---|
| Inward-rounded `1.1117` / `1.441` certificate | **Resolved for the current theorem.** Replaced by a stronger rationally enclosed shell bound; old decimal output is retained as history. |
| Wrong monotonicity wording for the denominator | **Resolved.** NOTE:374 now says the positive denominator increases. |
| Lowest flux energy described as a finite-cutoff exact energy | **Repaired in the paper, still present in NOTE.** P:3031 says “limiting lowest flux energy”; N:369 still says “lowest energies there,” and N:418 still calls π/L the “true gap.” |
| NOTE says V0–V7 were never changed after version 1 | **Still contradicted.** N:376 is unchanged; the preserved v1→v2 V5 tolerance increase remains. |
| Truncated old numerical sums called exact | **Still overstated.** P:3048 retains “computed exactly.” The new rational certificate does not retroactively make the old multidimensional sums exact. |
| arsinh, sine and square-shell analytic steps not Lean formalized | **Partly resolved with real additional coverage.** Eight new scalar statements cover the chord bounds, a conditional mode bound, series algebra and full monopole monotonicity. |
| Whole torus representation/proposition machine verified | **Still not established.** The new source and record explicitly leave duality, determinants and transfer identification as manuscript arguments. |

This audit is a same-family internal source review plus one replay of the author's rational certificate. It is not external replication. No earlier broad numerical suite was rerun, no audited source-branch file was edited, and this delegated lane took no public action.

## 1. Sources and exact artifacts

All locators in this report are at the new head. The full source manifest is `z4-villain-late-source-manifest.json`.

| Key | Path | SHA-256 |
|---|---|---|
| N | `yang-mills/z4/femto/NOTE.md` | `25f2c8916daec6771c024569b0d86bbff28fe98b045c61dee554f6cb0ee79edd` |
| P | `yang-mills/papers/spectral-criteria/source/main.tex` | `aa70c4d7f793f84e27a0ff80f44b15c628f949664024d4db1160c5f6967a8e18` |
| B | `yang-mills/papers/spectral-criteria/supplement/S16-partition-ratio/villain3_bounds.py` | `f846ec6af2946f8bd9f8b90dbaaeb2beb1edd2a70e740c4f93af9c4c213a1db4` |
| V | `yang-mills/papers/spectral-criteria/supplement/S16-partition-ratio/villain3_verification.json` | `7379c440a9843147a352d99adc390e4b4acd9dce143891875e3c7474a479fa86` |
| L | `yang-mills/papers/spectral-criteria/supplement/S7-lean/VillainRefinement.lean` | `6cd53f5de4e7dcb6020e953cbb0485a766e2df389f6a57789fab179f9c37039e` |
| LP | `yang-mills/papers/spectral-criteria/supplement/S7-lean/LEAN_PINS.md` | `f0e97ad4d5795168a9c9a3030232388e2b1c74155fc8daf399b0a8e884f1ba15` |

All 56 lines of B, all 124 lines of L and the deposited verification record were read. The source diff, revised NOTE and revised paper proof were inspected. The exact source B was copied unchanged to `z4-villain-late-bounds.py` for the one replay. The raw JSON result is `z4-villain-late-bounds-result.json`; runtime, arguments, source hash, stdout, stderr and exit code are in `z4-villain-late-replay-record.json`.

The new PDF's build and source agreement are handled by the separate spectral/PDF audit. This report does not infer PDF content from its changed byte count or the author's build record.

## 2. Independent check of the stronger analytic bound

### Square momentum shells, including Nyquist points

Choose one principal signed representative for each coordinate of `(Z/NZ)²`, with absolute value at most N/2 and only one representative of a Nyquist coordinate on an even grid. For every nonzero momentum put `k=max(|p₁|,|p₂|)≥1`. Its shell is contained in the integer square shell

$$
\{p\in\mathbb Z^2:\max(|p_1|,|p_2|)=k\},
$$

whose cardinality is `(2k+1)²−(2k−1)²=8k`. Selecting only one of the two signed Nyquist representatives can only decrease this count; it does not add degeneracy. [P:3012–3013; L:74–75]

For a coordinate attaining k, set

$$
r=\sqrt{\sin^2(\pi p_1/N)+\sin^2(\pi p_2/N)}.
$$

Then `sin(πk/N)≤r≤√2`. The sine and arsinh chord bounds imply

$$
n\omega_p=2\tau N\operatorname{arsinh}r
\ge c\tau k,\qquad c=4\operatorname{arsinh}(\sqrt2)/\sqrt2.
$$

This is precisely the intended substitution into L's `photon_mode`; its hypotheses hold on the actual momentum set. With `x=e^{-cτ}` and `y_p=e^{-nω_p}`,

$$
\log\coth(n\omega_p/2)
\le\frac{2y_p}{1-y_p}
\le\frac{2x^k}{1-x}.
$$

Summing by shells and extending the finite shell set to all positive integers gives

$$
\log\prod_{p\ne0}\coth(n\omega_p/2)
\le\frac{16}{1-x}\sum_{k\ge1}kx^k
=\frac{16x}{(1-x)^3}.
\tag{1}
$$

Thus the new photon bound is valid uniformly in N. It is substantially smaller at τ=2 than the earlier estimate based on the full `q^{|p|₁}` sum. The count of lattice momenta is a manuscript argument; Lean verifies the square-size identity and the infinite-series algebra rather than the finite momentum-set injection itself. [P:3012–3015; L:65–75]

### Flux and monopole bounds

At γ=2π and τ=2, the already audited flux factor is

$$
F=\frac{\sigma(2\pi)^6}{\sigma(4\pi)^3},
\qquad\sigma(z)=\sum_{e\in\mathbb Z}e^{-ze^2}.
$$

Let `v=e^{-2π}`. The integer inequality `k²−1≥3(k−1)` for k≥1 gives

$$
\sigma(2\pi)\le1+\frac{2v}{1-v^3},\qquad
\sigma(4\pi)\ge1.
$$

Therefore `F≤(1+2v/(1−v³))⁶`, as asserted. This deliberately discards the beneficial denominator and remains an upper bound. [P:3016; B:38; L:77–81]

The monopole logarithmic remainder at these parameters is

$$
M(N)=\frac{8N^3e^{-\pi N/12}}{1-e^{-\pi N/4}}.
$$

It is nonincreasing once `3≤πN/12`, so for N≥96,

$$
M(N)\le M(96)=\frac{8\cdot96^3v^4}{1-v^{12}}.
\tag{2}
$$

The new Lean `monopole_tail` includes the denominator rather than proving only numerator monotonicity. B:41 checks a strict sufficient condition using a rational lower bound for π. Both `v↦v/(1−v³)` and `v↦v⁴/(1−v¹²)` increase on `(0,1)`, so substituting an upper bound for v has the required direction. [P:3016–3017; B:39–41; L:83–114]

Combining (1), (2) and the original partition sandwich yields

$$
1+R\le
\exp\!\left(\frac{16x}{(1-x)^3}+\frac{8\cdot96^3v^4}{1-v^{12}}\right)
\left(1+\frac{2v}{1-v^3}\right)^6.
\tag{3}
$$

The old finite-torus representation, shifted flux factors and determinant cancellation are unchanged by the delta. Equation (3) uses the same previously audited model-dependent ingredients.

## 3. Exact rational certificate: argument and observed replay

The certificate does not evaluate π, square roots, logarithms or exponentials in binary floating point. All bounds and comparisons are `fractions.Fraction` arithmetic. The program refuses optimized execution with assertions disabled. [B:1–56]

For rational a≥0 and degree d with a<d+2, the exponential helper returns

$$
S_d(a)\le e^a\le
S_d(a)+\frac{a^{d+1}/(d+1)!}{1-a/(d+2)}.
$$

The upper bound follows because successive terms in the omitted tail have ratios at most `a/(d+2)`. The default d=48 satisfies the asserted condition for every use here. The arctangent helper takes an even number of terms of the alternating series and adds the first omitted positive term for its upper bound. [B:6–21]

The only transcendental identity entered as a mathematical fact is Machin's formula `π=16atan(1/5)−4atan(1/239)`. It can be checked directly here: if α=atan(1/5), then `tan(2α)=5/12` and `tan(4α)=120/119`; subtracting atan(1/239) gives tangent exactly one, with the angle in `(0,π/2)`. Hence `4α−atan(1/239)=π/4`. This supplies the identity needed by the rational alternating-series enclosure, without importing a numerical π approximation.

The ensuing bounds have the correct directions:

1. The Machin lower enclosure proves `π>3.14`.
2. The rationals `1.4142<√2` and `1.7320<√3` are checked by squaring. An upper exponential enclosure proves `exp(1.146)<1.4142+1.7320`, hence `log(√2+√3)>1.146`.
3. Since `cτ=4√2log(√2+√3)` when τ=2, a lower exponential sum proves `exp(cτ)>640`, giving `x<1/640`.
4. A lower exponential sum at 6.28 proves `exp(2π)>530`, giving `v<1/530`.
5. Substituting these rational upper bounds into (3), then using the upper exponential helper, proves the majorant strictly less than `21/20`.
6. For y=3.68, the code bounds `cosh y=(exp y+exp(−y))/2` from above by `(high+1/low)/2<20`. The reciprocal is taken from the lower exponential bound, which is the correct direction. [B:24–47]

Since `R<1/20`, the gap inequality from the partition-ratio proposition gives

$$
\Delta L\ge\tfrac12\operatorname{arcosh}(1/R)
>\tfrac12\operatorname{arcosh}(20)
>3.68/2=46/25.
$$

The strictness comes from the certified strict upper bound on R and `cosh(3.68)<20`; it is not a rounded point estimate.

### Fresh observed result

The exact deposited script was executed once under Python 3.12.14, with assertions enabled. Exit code **0**; stderr empty. Its JSON output matched V:50–56:

```json
{
  "exp_minus_c_tau_upper": "1/640",
  "exp_minus_2pi_upper": "1/530",
  "uniform_one_plus_R_upper": "21/20",
  "uniform_gap_times_L_lower": "46/25",
  "rational_upper_rounded_up_1e6": 1048968
}
```

The final integer is an exact ceiling of one million times the rational upper majorant, so it supports an outward display of **1.048968**. It lies below 1.05 with ample rational margin. This replay validates the implemented rational certificate; the preceding source inspection and derivation supply the bridge from that certificate to the finite-torus theorem. It is not a replay of `villain3_v3.py`, a measurement of the exact R, or a fresh computation of the spectrum.

## 4. Eight additional Lean statements: exact scope

| Statement | Hypotheses and conclusion checked in the source | Remaining model identification |
|---|---|---|
| `arsinh_chord` (L:14–29) | For `0≤r≤b`, b>0, `(r/b)arsinh b≤arsinh r`; proves concavity from the derivative | Substitute b=√2 and the momentum norm r |
| `sine_coordinate` (L:31–38) | For N>0 and `0≤p≤N/2`, `2p≤N sin(πp/N)` | Choose an absolute principal momentum coordinate |
| `photon_mode` (L:40–54) | Given the previous coordinate conditions, τ≥0, `0≤r≤√2` and `sin(πp/N)≤r`, obtains the desired `cτp≤2τN arsinh r` | The code does not define the actual lattice dispersion or momentum set |
| `photon_log` (L:56–63) | For `0≤x<1`, `log((1+x)/(1−x))≤2x/(1−x)` | Substitute `x=e^{-nω}` |
| `photon_shell_series` (L:65–72) | For `0≤x<1`, the weighted infinite geometric series equals `16x/(1−x)³` | Finite photon product comparison and shell counting are still combined in prose |
| `shell_count` (L:74–75) | Natural-number polynomial identity for successive signed squares | No formal finite grid, Nyquist identification or cardinality inequality appears |
| `charge_tail` (L:77–81) | Integer cost bound indexed as `1+3k≤(k+1)²` for k∈N | Relate to the theta tail, as in the older file/manuscript |
| `monopole_tail` (L:83–114) | For c>0, `3≤cx`, x≤y, proves monotonicity of `x³e^{-cx}/(1−e^{-3cx})` | Substitute c=π/12 and N≥96 |

These statements are relevant and their hypotheses have been matched to the new manuscript proof. They add real coverage over the prior seven-lemma file. They do not certify the torus topology, the monopole/flux representation, the determinant identity, or the transfer-to-trace construction. The new manuscript expressly supplies the latter construction through positive temporal Fourier coefficients, positive spatial half-weights and gauge projection; its per-time-slice normalization cancels from the ratio. [P:3019–3023; V:2; S7 REPLAY:19–21]

The source contains no `sorry`/`admit`; the deposited record reports Lean 4.19.0 with Mathlib commit `c44e0c8ee63ca166450922a373c7409c5d26b00b`, zero compilation exit and the printed axiom lists. `shell_count` uses only `propext`; the other seven lists contain the three usual axioms. The source SHA-256 agrees with V:6. I inspected these records but did not independently recompile Lean during this bounded delta audit.

V records two altered statements rejected by the compiler: doubled photon constant and inflated charge cost. These are meaningful negative controls—the second gives the false inequality 5≤4 at k=1—but their recorded hashes/exits are internal evidence, not an independently rerun compiler experiment here. The verification JSON itself labels its model challenge as same-family internal review. [V:17–48,57–64; LP:215–230]

## 5. Surviving corrections and current acceptance boundary

The new result should be accepted as a stronger **fixed-box compact U(1) calibration** within the already audited manuscript derivation. The numerical concern from pin31373 is resolved at this head, and it should not continue to be presented as a failure of the current theorem. The denominator wording is also corrected. The paper's new “limiting” qualification is a substantive repair and should receive credit. [P:2979–2980,3012–3031; N:374]

The following small edits still remain warranted:

- **N:376:** replace the immutable V0–V7 history with the accurate per-version account; retain V5's 25-fold tolerance increase, the additional V1 coupling and the failed logs.
- **N:369 and N:418:** apply the paper's limiting/main-term qualification to the flux energies and “true gap” comparison. The stronger lower bound does not prove the finite-N exact gap equals π/L.
- **P:3048:** replace “computed exactly” for the old finite truncations with their actual numerical scope. Exact arithmetic in the new one-point enclosure does not change the old evidence's truncation status.
- **P:2988:** use second homology for the integer chain-cycle argument, as detailed in the initial audit. This is terminological rather than a failure of the result.
- **P:1905 versus P:1992:** the machine-checked-parts introduction says thirteen files, while its later total and LP:230 say fourteen. This is a small current-count inconsistency for the broader source/PDF audit, not a defect in the eight new inequalities.

The assertion that the full fixed-γ continuum field theory is compact free Maxwell remains broader than the partition-function convergence proved in this appendix. The initial report's recommendation to specify observable embeddings or cite a matching continuum theorem still applies. No new argument for the four-dimensional nonabelian problem or a volume-uniform mass gap is supplied by this delta.

### Saved delta artifacts

The following artifacts are deposited beside this report:

- `z4-villain-late-delta.md`: this report.
- `z4-villain-late-source-manifest.json`: exact source hashes and merge parents.
- `z4-villain-late-bounds.py`: unchanged copy of the reviewed rational program.
- `z4-villain-late-bounds-result.json`: raw successful output.
- `z4-villain-late-replay-record.json`: source pin, runtime, arguments, exit and streams.

The baseline report retains its mathematical findings and observed controls. Deposit-only formatting and provenance changes are recorded in the evidence manifest.
