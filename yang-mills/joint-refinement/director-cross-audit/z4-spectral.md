# Z4 spectral, thermal and positivity audit

**Historical baseline at 31373.** The later [spectral delta audit](z4-spectral-late-delta.md) supersedes the paper-level support and PDF findings at `bc2976805f8be2b8ea07900a60bae69e64bf4f85`. The slab and 1+1 numerical findings remain active. Read the [current synthesis](README.md) for final dispositions.

**Director B4 — internal same-family source audit, 29 November 2026 UTC.** This lane reviews PR36 at `31373a255e0e436d54ece84bdf55b96c0e13102f`. It does not claim external referee independence. The new Villain representation and Proposition F.9 are assigned to a separate lane; their presence and publication status are recorded here, not their mathematical validity.

## 1. Disposition

The corrected two-partition-function criterion, the oscillation/maximal-correlation bound, the fixed-lattice Wilson estimate, and the bounded-kernel conditional chain argument survive this audit within their stated scope. They do not establish a regulator-uniform four-dimensional Wilson gap: the required representation/comparison remains open in the source. Three concrete corrections remain in this lane: a false reversibility assertion in the working note, an omitted support condition in the inverse-cross-ratio interpretation, and upward rounding of a claimed numerical lower bound. The published PDF is also behind the current source.

| Item | Disposition at the pinned source | Scope and smallest correction |
|---|---|---|
| G.5 / F.1 spectral-radius hypothesis | Corrected and verified algebraically | `λ₀=||T||>0` is now explicit. Retain it; largest positive eigenvalue alone is insufficient. |
| F.1 rank-one endpoint | Corrected in current TeX | `R=0` is explicitly rank one; the logarithmic formula is restricted to `R>0`. Synchronize NOTE and PDF. |
| Inverse-cross-ratio expectation | Missing hypothesis; counterexample persists | Add the weighted-zero-support condition below, or restrict explicitly to strictly positive kernels with the needed trace/diagonal realization. The direct purity identity survives. |
| G.1–G.3 / F.3–F.5 | Verified within finite-kernel/transfer assumptions | Birkhoff constant and maximal-correlation argument are sound. NOTE's marginal-averaging sentence should use the multiplied inequality already used in the paper. |
| NOTE G.4 ordered slabs | Reversibility claim contradicted; subsequent use of Proposition 5.9 unsupported as written | Ordered nonoverlapping path blocks are Markov but generally nonreversible. The covariance/compression bound and exact singular-norm identity survive. Use a genuine slice Hamiltonian and a new, explicit comparison estimate. |
| G.6–G.7 / F.6 | Verified conditional implication | A uniformly bounded positive effective kernel plus sufficiently small multiplicative error gives the ratio bound. No four-dimensional Wilson construction of this representation is provided. |
| 1+1 SU(2), F.7 | Analytic ratio estimate survives with minor proof/numerical corrections | Tail increments are at least 3.5 for `k≥4`, not `k≥3`. `B=0.2847` certifies `0.248785…g²L`, so print a conservative lower bound such as `0.2487g²L`. |
| Free nonzero-momentum field, F.8 | Verified in the stated restricted model | Uniform ultraviolet thermal bound; zero modes are expressly omitted. No compact interacting inference follows. |
| Five `PartitionRatio.lean` declarations | Source/statement scope verified; compilation is a deposited claim, not rerun here | Five scalar algebra results, not the trace/kernel/continuum identifications. |
| S16 numerical evidence | Source/log correspondence examined; earlier failures preserved | Finite numerical support only. No broad suite reruns were needed for this audit. |
| Current PDF versus source | Packaging mismatch verified | PDF is 55 pages, last changed at `e61966d8…`; current TeX has the subsequent rank-one clause and F.9. No evidence of a failed build is inferred. |

Primary pinned sources: [femto NOTE](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/31373a255e0e436d54ece84bdf55b96c0e13102f/yang-mills/z4/femto/NOTE.md), [paper source](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/31373a255e0e436d54ece84bdf55b96c0e13102f/yang-mills/papers/spectral-criteria/source/main.tex), [S16](https://github.com/KirtusJ/Millennium-Prize-Problems/tree/31373a255e0e436d54ece84bdf55b96c0e13102f/yang-mills/papers/spectral-criteria/supplement/S16-partition-ratio), [Lean source](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/31373a255e0e436d54ece84bdf55b96c0e13102f/yang-mills/papers/spectral-criteria/supplement/S7-lean/PartitionRatio.lean). Line locators below refer to these exact blobs.

## 2. Pin and artifact record

The older note pin is `9321dccab3e0eee6057acd694bdaef3650fec517`; the later source pin is `b87e152fc627d3e5ba050f1c6c86717c9fa3376f`. Between `b87e152…` and the audited `31373a…`, `main.tex` is unchanged. The only NOTE change is the replacement of the Villain not-formalized paragraph by a report of its scalar Lean checks. Thus neither later commit repairs the inverse-cross-ratio or slab issue described here.

| Artifact | SHA-256 at the audit pin |
|---|---|
| `yang-mills/z4/femto/NOTE.md` | `0fb721581504b20bb9c47f25d41825562696b9e0f297e1b4aa88b2a4ea7de3a6` |
| `source/main.tex` | `8fc5a218e3840bacc8b62b672b953beec33178c08aac70d606fc48b82fddce9d` |
| `supplement/S7-lean/PartitionRatio.lean` | `1606ec9d4aec84f961a683907952adfc361ef71ed0a7dab4cca6d6327bfaf4cc` |
| `supplement/S7-lean/LEAN_PINS.md` | `2871601a2846afa49ca0f61f28f1ba002bd7ffd1271892b0f93bcb5684379d66` |
| `supplement/S16-partition-ratio/README.md` | `fdaccf6c9355ca705225b61f58ccea765213dccf96f6055f3f51b56040c26e99` |
| Deposited spectral-criteria PDF | `92b7562083865d64818fe9a6b1c3507bc4a6e1c7131824ead5d526bfa3747ce8` |

The PDF is 744,102 bytes and 55 pages. `pdfinfo` gives creation/modification time 28 November 2026, 19:38:27 MST, consistent with the last PDF commit `e61966d8bacc307695fccbec094bc54a2f6e2366` at 29 November 02:38:29 UTC. Extracted PDF text contains the norm hypothesis and the old `0.2489` coefficient, but no rank-one clause and no Proposition F.9. The current TeX was subsequently changed by `b87e152…`. A PR description still referring to 53 pages or a prior clean build is not an exact-head build certificate. This audit did not rebuild the paper or infer that compilation would fail.

Scratch snapshots and hashes are in `z4-spectral-source-manifest.json` and `z4-spectral-script-manifest.json`. The only new computations in this lane are the small controls in `z4-spectral-controls.py`, with output `z4-spectral-controls.json`: exact rational support/reversibility calculations and 80-digit Decimal checks of the printed numerical coefficient. Decimal arithmetic here is a high-precision diagnostic, not a formal interval certificate.

## 3. Spectral-radius and rank-one corrections: accepted

**Locators:** NOTE §6, lines 132–145; `main.tex` 2726–2751; older NOTE setting immediately before G.5 at `9321dcca…`.

The old setting called `λ₀` the largest eigenvalue, assumed it positive, and then asserted `|λᵢ|/λ₀≤1`. A self-adjoint operator can have a negative eigenvalue of larger modulus. The exact control `T=diag(1,−2)`, `n=2` gives `R=8/17<1`; using the old positive `λ₀=1` would compare the other modulus squared, 4, with the claimed bound 1/4. The current norm hypothesis removes this counterexample. This is an adopted correction, not an outstanding failure.

Under the corrected assumptions, with `aᵢ=|λᵢ|/λ₀≤1`,

$$
1+R_n=\frac{(1+S_n)^2}{1+S_{2n}},\qquad
S_{2n}\le S_n,\quad S_{2n}\le S_n^2.
$$

If `R<1`, the first inequality excludes `S≥1`, hence any second eigenvalue of modulus `λ₀`. The second gives `2S≤R(1+S²)`. On `0≤S<1`, solving the quadratic gives

$$
S\le b(R):=\frac{R}{1+\sqrt{1-R^2}}.
$$

The proof works for an arbitrary self-adjoint trace-class operator with the norm as a positive eigenvalue, provided `n` is even or the operator is positive semidefinite. Positive integral kernel and positive semidefinite operator are distinct properties; the source correctly permits even time powers when only self-adjointness is available.

For `R=0`, `S=0`: exactly one nonzero eigenvalue remains. The current paper separates that endpoint before taking a logarithm. The working note still displays the logarithmic division by `R` without the explicit exception, and the deposited PDF predates the endpoint patch. Those should be synchronized rather than reopening the repaired theorem.

The thermal interpretation is valid for the appropriate gauge-invariant transfer trace. The vacuum-energy factor cancels from `Z(t)²/Z(2t)`. A uniform bound below 2 at a fixed physical time yields a uniform **box** gap. The converse requires a uniform thermal trace at at least one reference time, as the source explicitly states; a uniform gap alone does not bound arbitrary growth in the number of low states.

## 4. Inverse cross-ratio: support condition still missing

**Locators:** NOTE §6 lines 157–162; `main.tex` 2770–2784. This confirms the previously raised support objection at the latest audited pin; it is not presented as an independently novel discovery.

Let `h=h_t` be a trace-compatible, positive semidefinite vacuum kernel, with reference probability `ν`. Write

$$
D=\int h(x,x)\,d\nu(x)=1+S_t,\qquad
B=\iint h(x,y)^2\,d\nu(x)d\nu(y)=1+S_{2t}.
$$

The two slices half a period apart on the torus have law

$$
d\pi_{2t}(x,y)=\frac{h(x,y)^2}{B}\,d\nu(x)d\nu(y).
$$

On the set `h≠0`, define `C=h(x,x)h(y,y)/h(x,y)²`. Direct integration yields the corrected formula

$$
\mathbb E_{\pi_{2t}} C
=\frac{D^2-W_0}{B}
=1+R_t-\frac{W_0}{B},\qquad
W_0=\iint_{\{h=0\}}h(x,x)h(y,y)\,d\nu(x)d\nu(y).
$$

Thus the stated equality requires **`W₀=0`**. Strict positivity of `h` is sufficient, but is stronger than necessary. Altering `C` on a `π`-null zero set does not restore the missing term. The abstract trace-class criterion itself neither supplies a kernel nor guarantees this support property. Finite Wilson kernels have additional positivity structure, which can justify a suitably restricted version; it should be stated where this interpretation is introduced.

### Exact countercontrol within `R<1`

Take the real symmetric kernel

$$
L=\begin{pmatrix}1&1&0\\1&4&1\\0&1&1\end{pmatrix}.
$$

Its leading principal minors are 1, 3, 2, so it is positive definite. It is nonnegative and irreducible; its Perron vector is strictly positive. Consequently its ground-state transform provides a legitimate reversible probability kernel with the same relevant ratios. Directly in the raw kernel,

$$
Z_1=6,\quad Z_2=22,\quad 1+R=\frac{18}{11}<2,
\quad \mathbb E_{L_{ij}^2/Z_2}\frac{L_{ii}L_{jj}}{L_{ij}^2}
=\frac{17}{11}.
$$

The missing mass is `1/11`, from ordered zero pairs `(1,3)` and `(3,1)`. All these quantities are calculated exactly with `Fraction` in the archived control. The example demonstrates the support issue even when the partition criterion's threshold is met.

### What survives

The direct fidelity/purity identity remains

$$
\mathbb E_{\rho_t\otimes\rho_t}
\frac{h(x,y)^2}{h(x,x)h(y,y)}=\frac{B}{D^2}=\frac1{1+R_t},
\quad d\rho_t=\frac{h(x,x)}D\,d\nu(x),
$$

with harmless definitions at zero diagonal weight. Positive semidefiniteness gives values in `[0,1]`. It does not require the omitted inverse-support hypothesis.

The source's corrected rare-pair warning is appropriate: a rare set can carry a fixed part of an expectation. An expectation under the torus-pair law must not be silently transferred to independent diagonal marginals. With the support assumption, the inverse expectation supplies exponential upper-tail control of `−log F` under `π`; a lower bound on the independent-law average of `F` gives different information. The note still carries an obsolete invocation of PATHS §14 in its first reading even though NOTE §10 withdraws that rough-plaquette argument. Remove that surviving invocation.

Minor terminology synchronization: the paper calls `log F` a free-energy cross term; NOTE uses `−log F`. With the convention `W=−log h`, the boundary-invariant excess is `W(x,y)−[W(x,x)+W(y,y)]/2=−(log F)/2`. State the sign and normalization convention. This does not affect the partition or fidelity identities.

## 5. Ordered slabs are not reversible

**Locators:** NOTE §3, lines 69–81. The error is confined to the working note. Appendix F does not reproduce this slab proposition; the main paper's Proposition 5.9 at lines 962–981 correctly assumes `H≥0` self-adjoint.

For a stationary reversible slice chain `X_j`, define an ordered length-`m` path block `Y_j=(X_{jm},…,X_{jm+m−1})`. The block process is Markov. Time reversal reverses both the block order and the internal order of each block; ordinary reversibility on the unchanged ordered-block states does not follow.

For the positive reversible two-state transition

$$
A=\begin{pmatrix}3/4&1/4\\1/4&3/4\end{pmatrix},\qquad \nu=(1/2,1/2),
$$

and `m=2`, list slab states as `(00,01,10,11)`. Their invariant distribution and transition are

$$
\mu=(3/8,1/8,1/8,3/8),\qquad
K=\frac1{16}
\begin{pmatrix}9&3&1&3\\3&1&3&9\\9&3&1&3\\3&1&3&9\end{pmatrix}.
$$

The stationary flux from `00` to `01` is `9/128`; the reverse flux is `3/128`. Detailed balance fails by `3/64`. All original slice probabilities are strictly positive and the slice transfer is positive semidefinite, so this failure cannot be dismissed as a negative-eigenvalue or reducibility exception.

### The exact identity that remains true

Let `J₀f=f(X₀)` and `J_{m−1}f=f(X_{m−1})` embed the slice `L²` space isometrically into the stationary path-block `L²` space. Markov conditioning gives

$$
K=J_{m-1}AJ_0^*,\qquad J_0^*J_{m-1}=A^{m-1},
\qquad K^n=J_{m-1}A^{(n-1)m+1}J_0^*.
$$

On the mean-zero spaces this proves

$$
\|K^n\|=\|A^{(n-1)m+1}\|.
$$

This is a singular/operator-norm statement; it needs no block reversibility. In the example the nonconstant singular value of `K` is `1/2`, whereas its nonzero nonconstant eigenvalue is `1/4`. More generally the nonzero spectra of `K` and `A^m` agree by the `UV`/`VU` identity. The archived rational computation verifies the displayed factorization for `m=2`, `n=1,2,3,4`; the general proof above is independent of those examples.

If a valid argument establishes `||K^n||≤1−δ`, then for `A=e^{-aH}` on the mean-zero slice space it gives the physical gap

$$
\gamma\ge\frac{-\log(1-\delta)}{a[(n-1)m+1]}.
$$

Thus the reversibility error does **not** refute every possible physical gap inference. It invalidates the particular invocation of a self-adjoint block Hamiltonian without constructing one.

The G.4 compression claim `||P K^n P||≤tanh(Δ_n/4)` also survives: it is a maximal-correlation statement about the observations. What does not follow is calling it the self-adjoint semigroup hypothesis of Proposition 5.9 and obtaining the displayed deficit from an unspecified `H̃`. Real eigenvalues of a blocked transfer, by themselves, do not fix the issue; changing the Hilbert inner product can also change the conditional-expectation projection.

### One explicit conditional repair on the actual slice Hamiltonian

This is a newly supplied sufficient condition, **not** a claim that the Wilson estimate has been proved. Suppose `A=e^{-aH}`, `H≥0` self-adjoint on the mean-zero slice space; let `P` be the same slab-observation projection as in G.4. Replace the undefined slab-energy assertion by the precise comparison, for every `f` in the form domain of `H`,

$$
\|(I-P)J_0f\|^2\le\kappa\langle f,Hf\rangle.
$$

Assume also the surviving compression bound `||P K^n P||≤τ<1`. Put `t=nma`, `δ=1−τ`, and `γ=inf σ(H)`. For any unit vector `f` in the slice spectral subspace of energies at most `u`, set `v=J₀f`. Then

$$
e^{-tu}\le\langle f,A^{nm}f\rangle
=\langle v,K^nv\rangle
\le\tau+2\|(I-P)v\|
\le\tau+2\sqrt{\kappa u}.
$$

The middle inequality expands the difference from `⟨Pv,KⁿPv⟩` into two terms and uses that `K` and `P` are contractions. Since `1−tu≤e^{-tu}`, let `u↓γ` to obtain

$$
t\gamma+2\sqrt{\kappa\gamma}\ge\delta,
\qquad
\boxed{\gamma\ge\frac{\delta^2}{(\sqrt{\kappa+t\delta}+\sqrt\kappa)^2}}.
$$

Here `t=nma` is the separation of the **first endpoints** used in the covariance; it differs from `a[(n−1)m+1]` in the full-block norm identity. Keeping these exponents separate is essential. This repair retains a regulator-uniform conclusion if the new energy comparison, `τ`, and physical time are uniform. None of those missing Wilson comparisons is supplied by the reversible-slice fact alone.

## 6. Birkhoff, maximal correlation, and the chain criterion

**Locators:** NOTE §§2,7; `main.tex` 2788–2894.

The oscillation proof derives the sharp total-variation bound from a likelihood ratio with range ratio at most `e^Δ`. Its final constant `tanh(Δ/4)` agrees with the classical positive-operator contraction. The original source was inspected: Garrett Birkhoff, *Extensions of Jentzsch's theorem*, Trans. AMS 85 (1957), 219–227, §4 Lemma 1, equation (9a), gives the projective contraction constant. [Original AMS PDF](https://www.ams.org/tran/1957-085-01/S0002-9947-1957-0087058-6/S0002-9947-1957-0087058-6.pdf). Hopf's 1963 primary abstract identifies the positive-kernel and σ-finite setting; the full Hopf proof was not obtained in this audit. [Primary abstract](https://iumj.s3-us-west-2.amazonaws.com/abstracts/12046_abs.pdf).

The source's maximal-correlation extension can be verified directly. For a joint density `h` relative to its product marginals, multiply before integrating:

$$
h(x,y)h(x',y')\le e^\Delta h(x,y')h(x',y).
$$

Integrating against the two marginal measures gives `h(x,y)≤e^Δ`; the reverse inequality gives `h≥e^{-Δ}`. NOTE's divided expression followed by an unqualified averaging instruction is too terse, because an unweighted average of a quotient need not factor. `main.tex` already uses the correct multiplied expression at 2814–2816.

The normalized conditional operator is Hilbert–Schmidt, its positive product with its adjoint is compact, and a nonzero maximal-correlation eigenfunction is bounded. Apply the oscillation estimate to both conditional directions to get `ρ²≤tanh²(Δ/4)`. The symmetric two-spin kernel attains `ρ=tanh J`, `Δ=4J`; this analytic example establishes sharpness. A numerical excess of order `10⁻¹⁶` does not itself prove attainment.

The finite Wilson estimate follows by bounding the temporal kernel between `e^{−βε_max n_links}` and 1 and canceling endpoint factors. It is exponentially weak in the number of spatial links. The paper expressly says it is useless along refinement; this audit does not promote it into a physical continuum gap.

For the chain proposition, use its bounded-operator interpretation, as suggested by its title. A bounded self-adjoint positive-kernel operator with finite projective diameter is compact here: putting `a=K1∈L²` and integrating the same cross-ratio inequality against the original probability measure bounds `k(x,y)` by a constant times `a(x)a(y)`. This supplies the Hilbert–Schmidt step and positive Perron eigenfunction, after which the stated ground-state transform applies. If unbounded self-adjoint integral operators were intended, the operator/domain/Perron assumptions would need to be added.

The centered Hilbert–Schmidt norm is the variance of `h`, with mean one and range `[e^{−Δ},e^Δ]`, so

$$
S_2\le(e^\Delta-1)(1-e^{-\Delta}),\qquad
S_n\le\tau^{n-2}S_2.
$$

Consequently the factorized representation in G.7/F.6 gives the displayed bound

$$
R_n\le (1+s_n)^2\frac{(1+\omega)^2}{1-\omega}-1.
$$

This algebra is sound. The condition `ω<1` by itself does not make the resulting upper bound eventually less than one. For this particular sufficient estimate, taking `n→∞` requires `ω<√5−2≈0.2360679`; the source already says the error must be small and requires the right side below one. This is a useful operational threshold, not a contradiction of the stated conditional theorem.

The open points remain those identified by the source: an anisotropic family of tori with fixed spatial box and varying time extent; a trace representation with controlled normalization; lower as well as upper density bounds including large fields; temporal tails and cross-cut locality; and regulator-uniform multiplicative errors. NOTE's proposed all-range extension explicitly leaves the self-adjoint/reflection realization unwritten. It cannot be promoted merely because a blocked operator has real eigenvalues.

## 7. Calibration cases: precise corrections and limits

### 7.1 The 1+1 SU(2) case

**Locators:** NOTE §8; `main.tex` 2896–2925; `twod_bound_v2.py` and both retained result files.

The corrected Amos upper bound is supported by the original paper, D. E. Amos, *Computation of modified Bessel functions and their ratios*, Math. Comp. 28 (1974), 239–251, equation (16), derived from the Riccati equation and positivity of the ratio derivative. [Original paper scan](https://electronicsandbooks.com/edt/manual/Magazine/M/Mathematics%20of%20Computation/1960-2002/pdf/1974_v028_n125/2005830.pdf). It is also explicitly identified, with its `ν≥0` domain and exact parameters, by Hornik and Grün's primary analysis, JMAA 408 (2013), §1. [Open primary article](https://pmc.ncbi.nlm.nih.gov/articles/PMC4047631/).

The initial test had genuinely recalled a lower bound as an upper bound. Its retained A0 failure is meaningful, and version 2 corrects the mathematical input rather than suppressing that history. The elementary weaker upper bound used in the subsequent summation follows from the corrected inequality.

The exact SU(2) character coefficient for the plaquette weight is `2I_{2j+1}(β)/β`. The source's `c_j=I_{2j+1}/I_1` is its vacuum-normalized version. The raw torus partition function therefore carries the factor `(2I_1(β)/β)^{N_sN_t}` multiplying the normalized representation sum. That factor cancels from the ratio. The paper should specify this normalization when writing `Z=Σc_j^{N_sN_t}` for the unnormalized displayed action; this does not spoil the ratio calculation. A primary check of the coefficient is Matsumoto (2022), equation (3.11), with analytic continuation of its argument to the Euclidean weight. [arXiv:2206.00865v3](https://arxiv.org/pdf/2206.00865). The torus absence of a representation-dimension factor follows from character orthogonality and Euler characteristic zero.

For the tail estimate,

$$
E_k(16)-E_{k-1}(16)=\frac{16(k+1/2)}{16+k+1/2}.
$$

At `k=3` this is `112/39≈2.87179`; at `k=4` it is `144/41≈3.51220`, and it increases thereafter. Thus the tail argument is repaired by starting the `3.5` lower bound at `k=4`. For example,

$$
\sum_{k\ge1}e^{-E_k(16)}
\le e^{-E_1}+e^{-E_2}+\frac{e^{-E_3}}{1-e^{-3.5}}
=0.2846481791476266\ldots<0.2847.
$$

The published ratio bound therefore survives. The numerical gap statement needs conservative rounding:

$$
B=0.2847\Longrightarrow R\le0.65045409,
\quad\frac14\log\frac{1+\sqrt{1-R^2}}R
=0.2487850345761647\ldots.
$$

The printed **at least `0.2489g²L`** is not implied by that displayed bound. Using the tighter three-term bound gives `0.2488524111458287…`, which still does not certify `0.2489`; rounding a lower bound to nearest can raise it. Proposed display repairs are `0.2487` with the declared `B`, or explicitly bound the three-term expression by `0.28465` and use `0.2488`. The archived decimal comparisons diagnose the error; they are not presented as a machine-verified interval enclosure. Keeping the exact logarithmic expression avoids any numerical certification issue. This is a defect in the printed numerical certificate, not a counterexample to the true 1+1 spectral gap.

The `twod_bound_v2` A1 assertion allows `B≤0.2847+10⁻⁴`; it is not by itself a certificate of the stricter printed constant. Its logged value is smaller, and the analytic tail repair above supplies the needed margin. Its so-called exact S calculation is a finite representation sum, not a certified infinite tail calculation; the independent analytic bound is what handles all representations.

### 7.2 Free nonzero-momentum field

**Locators:** NOTE §9; `main.tex` 2929–2951; `freeratio.py`.

The concavity/sine estimate and lattice geometric sum establish the claimed uniform thermal bound for the stated two transverse photon modes at each nonzero momentum. The paper correctly writes `sin(π|m_i|/N)`, whereas the NOTE/script prose omits the absolute-value qualification on the sine; the code squares the sine and uses the appropriate norm, so the intended estimate is clear. The source expressly excludes zero momentum and excludes interaction. Neither a Wilson measure comparison nor the missing compact low-energy degrees of freedom is certified by this calibration.

The sentence immediately before F.8 saying that 1+1 is the only refinement case established is stale after the new examples were appended; it should be scoped to that stage or removed. The Villain case's validity is not assessed in this lane.

## 8. Numerical and Lean evidence: preserve the actual scope

### S16 evidence ledger

| Record | What was read | What it supports, and the exception retained |
|---|---|---|
| `zratio.py`, `zratio_result.txt` | Initial direct ratio formula and failed Z1 log | Cancellation from subtracting 1 was not harmless at tiny residuals. Z2 was still reported met. |
| `zratio_v2.py`, `zratio_v2_result.txt` | Stable `expm1/log1p` change and failed diagnosis | Z1 and the assertion that all old violations had tiny S both failed. Do not erase this failed diagnosis. |
| `zratio_v3.py`, result | Entire program and seven-line log | 4,000 spectra, 1,000 with degenerate tops; 33,061 counted hypothesis cases met. The count contains separate `k=2` and general-k checks and is not 33,061 independent spectra. Tests use a well-conditioned polynomial inequality and stated floating tolerances. General-k numerical tests restrict `R<(k−1)/2`, narrower than the proven `R<k−1`. |
| Z2 ladder part | Construction and nine displayed lag results | A 981-state, cutoff-2 finite transfer calculation at β=1,2,3. A spectral formula applied to a full numerically diagonalized finite spectrum is a consistency control; it is not an untruncated gauge-theory theorem. |
| `chain.py`, result | Original source/log; K1 failure kept | Near rank-one quantities made ratios of roundoff to essentially zero misleading. The retained largest sharpness ratios above one must not be silently reported as passing. |
| `chain_v2.py`, result | Entire code and result | 3,000 finite symmetric positive kernels, dimensions 2–40, with an absolute floor `10⁻¹²` and relative `10⁻¹⁰`. Log reports K0/K1 met. It tests the exact-chain case, not the external RG representation or its error. The threshold justification is practical floating-point reasoning, not a rigorous roundoff enclosure. |
| `cutlemma.py`, result | Entire code and result | 30,120 finite instances including adversarial local search. Supports the independently inspected proof; finite sampling is not the proof. |
| `twod_bound` versions | Both logs and revised source | Actual wrong-sided Bessel bound failure retained; corrected source uses the proper bound. Printed gap output is rounded to four decimals, which must not be mistaken for a conservative lower-bound certificate. |
| `freeratio.py`, result | Entire source and ten-lattice log | Finite mode checks in the expressly zero-mode-excluded model; analytic estimates supply all-N reasoning. |

The version-3 ratio test retains 2,014 violations of the old formula, including 756 with `S≥10⁻¹⁵`. This matters: the initial explanation was incomplete. The source now discloses both cancellation and near-threshold square-root conditioning. The revised polynomial test is a mathematically equivalent, better-conditioned check given `0≤S<1`, not a proof for arbitrary trace-class operators by enumeration.

No S16 suite was rerun in this audit. The proof inspection and the small countercontrols resolved the concrete questions without another large numerical sweep. README's fresh-directory/byte-identical rerun statements remain author-deposited records; this report does not relabel them as new independent replications.

### Five Lean declarations

`PartitionRatio.lean` contains precisely `tv_core`, `abs_chord`, `ratio_two`, `ratio_two_solved`, and `ratio_k`. The complete 70-line source was read. There is no `sorry`, added axiom, or `native_decide` in that file. Its hash agrees with `LEAN_PINS.md` lines 189–199. That ledger reports Lean 4.19.0/Mathlib v4.19.0, successful compilation, and the standard axioms; it also distinguishes the text-digest instrument from Lean compilation.

These declarations accept real numbers and algebraic inequalities as hypotheses. They do not formalize the operator spectrum, the trace decomposition, positivity of a Wilson transfer operator, the kernel marginal identities, weighted support, the maximal-correlation compactness argument, the effective-chain representation, the two-dimensional character expansion, or a continuum construction. `ratio_two_solved` assumes `0<R<1`, consistent with the separate paper treatment of `R=0`. The paper's machine-checking section at lines 1960–1966 states this algebra-only scope accurately.

No standalone `PartitionRatio.axioms.txt` exists at the natural S7 path in the pinned tree; the source and the ledger are the deposited evidence inspected here. This is not a compilation-failure finding. No new Lean build was needed to decide the semantic scope or the omitted analytic hypotheses.

## 9. Required follow-through and stopping boundary

For this lane, the smallest useful patch is concrete: add the weighted support qualification and corrected expectation; replace the false slab reversibility/asserted Hamiltonian inference with a properly stated conditional slice argument; correct the SU(2) tail index and conservative printed coefficient; synchronize the working note's rank-one endpoint, obsolete PATHS invocation, and free-energy convention; and regenerate the PDF against the final source with an exact source/PDF manifest. A broad replay is not required to make these corrections reviewable.

The positive results should remain credited with the same scope discipline used for the other directors. A corrected spectral criterion is a valid criterion; an explicitly conditional RG route remains conditional; finite tests and scalar Lean checks are useful but do not close the analytic assumptions. No result audited in this lane supplies the missing four-dimensional Wilson estimates or an infinite-volume Yang–Mills mass-gap construction.

## External primary-source coverage

The linked primary sources above were retrieved by the specialist for the stated passages. Birkhoff’s original contraction, Amos’s Bessel-ratio bounds, the Hornik–Grün parameter ranges and Matsumoto’s character coefficient were inspected; only Hopf’s primary abstract was obtained. No new compiler run, exact-head paper build or external referee review is claimed by this audit.
