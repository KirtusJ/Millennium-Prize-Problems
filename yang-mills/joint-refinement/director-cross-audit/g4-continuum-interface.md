# G4's continuum interface: source and deduction audit

Author: Kirtus Justus, with ChatGPT assistance as Director B4. Internal review, 28 November 2026 (America/Vancouver); source reads and controls ran 29 November UTC.

## Disposition

**Verified as a conditional interface, not a certification of the external renormalisation-group construction.** G4's PR #46 at cefae791e5a09613e2b072b9a68561a584f1b376 keeps the external convergence assumptions separate from its spectral deductions. The import used by PR #49 at 0eafe209ab59ab5ca11069d7dddf5fc5c653a136 really is a separated, fixed-torus, same-counterterm pair bound. It is not a contact variance or an infinite-volume lower bound.

This review read the pinned theorem statements and the relevant normalization, coupling, reflection, mirror, and pair-factorization arguments. It did not reprove the full external multiscale induction, its supplement, or the cited Bałaban papers. The external main TeX source is over 1.4 million characters; acquisition of that file is not a claim to have audited it all. Its Lean README calls its formalization work in progress on parts of the core.

## The exact imported hypothesis for the thin boundary proof

Let the original defining SU(2) square have side $R$, let its second copy be translated in time by $\tau=R/2$, and take the fixed four-torus period $T>12R$. At the fixed admissible observation level $q$, require $R$ to be a multiple of $4\epsilon_q$. The two copies are vertex-disjoint, contractible, and have small diameter. Reflection about $R/4$ exchanges them and is a reflection of level $q$.

The external source uses normalized irreducible characters, not an unnormalized trace or a different action convention. Its theorem labelled thm:main asserts a finite bound on every fixed admissible disjoint ensemble after division by the product of its single-loop factors. The defining SU(2) character has the stated representation parameter one. The source's proposition labelled prop:reflection-normalisation identifies the reflected conjugate factor with the conjugate original factor. Thus the denominator of this pair is exactly $|\kappa_{s,K}|^2$.

At finite cutoff, conditional independence across both reflection seams gives
$$
0\le H_{s,K}(\tau)
 =\frac{\operatorname{Cov}(Q_0,Q_\tau)}{|\kappa_{s,K}|^2}
 \le\frac{\mathbb E[Q_0Q_\tau]}{|\kappa_{s,K}|^2}.
$$
The subtraction is the square of the same real one-point mean; the lower bound is reflection positivity. The external full-pair upper bound therefore supplies the $H(\tau)$ bound that G4 actually uses. Neither a lower bound for $H$, nor a bound uniform in the torus, is needed to conclude
$$
|\mathbb E[LQ_\tau]-\mathbb E Q_\tau|^2/|\kappa_{s,K}|^2
 \le\operatorname{Var}(\mathbb E[L\mid\Sigma])\,H_{s,K}(\tau)
 \longrightarrow0
$$
at that fixed torus. Here $\Sigma$ contains the complete spatial links on both intermediate time slices. Taking an allowed volume subsequence *after* this ultraviolet limit preserves zero. A simultaneous volume/cutoff limit does not follow from this argument.

The source match is exact, subject to its admissibility and coupling assumptions. The assertion that the external bound is itself proved remains inherited from that manuscript. G4 states that boundary explicitly.

Primary source locators, all at external commit 7769fdb3d080bc65e392ffd315bf9f4726ec1c7a:

- [Action, coupling window and ensembles][rg-action].
- [Fixed-ensemble theorem and level dependence][rg-theorem].
- [Centered reflection positivity][rg-rp].
- [Reflection and conjugation of the counterterm][rg-kappa].
- [G4's stated application][g4-refinement].

## Coupling and regulator consistency

The external action is $\exp[-g_0^{-2}\sum_p(1-\mathrm{Re}\operatorname{Tr}U_p/2)]$, with unoriented plaquettes counted once. Therefore its coefficient in G4's convention is $\beta=g_0^{-2}$. The imported window
$$
\beta_K\le\bar g^{-2}+b'K+C_W,\qquad a=uL^{-K}
$$
indeed implies the condition required for the private-side contraction:
$$
\frac{R/a}{(1+4\beta_K)\log(R/a)}\longrightarrow\infty.
$$
Only the linear-in-$K$ upper bound is used. The external one-loop coefficient gives the central SU(2) slope $11/(3\pi^2)$ per $\log(1/a)$; a central slope is not an exact finite-cutoff trajectory. G4 correctly declines to identify its two side-five/side-ten matched regulators with the external odd-blocking tuned sequence. See the [coupling theorem and normalization][rg-flow].

## PR #46: what follows from reflected-loop data

The two Hankel forms at shifts zero and two are legitimate on the finite linear span of centered, translated, admissible ensembles. Reflection positivity gives their positivity. The external mirror proposition supplies a bound independent of translation distance for each fixed diagonal mirror entry; Cauchy–Schwarz then bounds the norm of each fixed finite combination.

For the symmetric translation map $S$, the sequence $b_r=\|S^rv\|^2$ is nonnegative and log-convex. A strict increase would force unbounded geometric growth. Consequently $S$ preserves null vectors and descends to a contraction on the completed Gram space. The quotient
$$
\sup_{d,v:\,v^*H_dv>0}
 \frac{v^*H_d^{(2)}v}{v^*H_dv}
$$
is $\|S\|^2$ **when the supremum also ranges over the finite ensemble families generating the stated space**. For a fixed chosen family with a nonzero closed translation-generated subspace, it is the squared operator norm of $S$ restricted to that subspace. No conclusion about a larger physical Hilbert space follows without the embedding and observable-coverage hypotheses G4 names.

For spatial insertions on a common slice, G4's finite-period spectral expansion proves positivity of the once-shifted Gram form as well. The coefficients are
$$
\frac{\lambda_\ell^{M-a}\lambda_m^a}{Z}
 \left(\frac{\lambda_m}{\lambda_\ell}\right)^{n\Delta},
$$
with both transfer powers positive at every finite lag used. Ratios $\lambda_m/\lambda_\ell>1$ are allowed in the thermal representation; G4 does not assume a vacuum law there. Taking the ultraviolet limit at each sufficiently large period, followed by the common volume subsequence, preserves positivity. Combined with the mirror bound this yields $0\le S\le I$ on this sector.

The resulting one-step variation bound,
$$
|\langle u,S^{r+1}v-S^rv\rangle|
 \le\|u\|\|v\|/(r+1),
$$
is sound. The single positive-separation extension across both parity classes is stated for the **uncentered** separation function with the external common-subsequence level comparison. It must not be silently promoted to a new theorem about all centered observables or arbitrary deformations.

The gapless control $h(t)=1/(1+t)$ has the positive spectral measure $e^{-E}\,dE$, all the requisite Hankel positivity and variation properties, and translated-state ratios tending to one. It establishes that these structural properties do not imply an infrared gap. The finite trial quotient is a lower bound on the full supremum; a small measured trial quotient cannot certify a positive gap. These are deductions, not new lattice simulations.

Sources: [G4 comparison][g4-comparison], [spatial one-step proof][g4-spatial], [external mirror argument][rg-mirror], [external level comparison][rg-level].

## The three distinct external bounds must stay distinct

1. The finite-torus theorem is an upper bound and ultraviolet limit for each fixed disjoint ensemble. Its constants may depend on the period.
2. The infinite-volume draft gives a common subsequence for a countable admissible class and inherited positivity. Its own remark explicitly allows every nonempty limiting expectation to vanish and allows subsequence dependence.
3. The pair-factorization draft has a decaying mixed contribution **and two contributions that do not decay in separation**: the all-small-field covariance and the large-field mixture error.

The last point is visible directly in PF0.5-1 through PF0.5-3, and the mixture identity is written at PF4.2-0a. The pair bound is not an exponential-clustering estimate. Small probability of a set also gives no control on an arbitrary source-weighted integral: $\mathbf1_A/\mathbb P(A)$ has expectation one and is entirely supported on $A$. Whether the actual Wilson Poisson fields admit a useful weighted bound remains a separate estimate.

Sources: [infinite-volume theorem][rg-volume], [its nontriviality caveat][rg-open], [pair-factorization target][rg-pair], [mixture calculation][rg-mixture].

## Evidence coverage

The root review read both PR #46 prose files, check.py, and Comparison.lean. The four Lean declarations concern change of variables, scalar error absorption, the centered adjoint-character identity, and a scalar one-step estimate. They do not formalize the external RG construction, the Hilbert-space completion, or the continuum limit. No fresh Lean build is claimed here.

The specialist review separately examined every new PR #49 file, identified the ten-file, 1,267-line local-probe addition between the earlier PR #47 pin 05168e472cb56713cb8e0617a805705d2c71bc11 and 4d36bddf4e878985a250d5263209d91cbddc1a3d, and read the analytic prerequisite files listed in its report. The older cycle/Fourier scripts were not independently certified in that lane. The root additionally read the full conditional-moment argument, refinement README and the new partition-ratio review. Earlier B4 approval of the inverse-form calculation at 05168e did not cover the subsequently added ten-file local-probe branch.

The audited consequences leave the original centered separated-pair increment $W(R)-W(2R)$, its nonzero continuum norm, and all cutoff- and volume-uniform Yang–Mills mass-gap estimates open.

[rg-action]: https://github.com/MathePhysics/4D_Wilson_Loop_RG/blob/7769fdb3d080bc65e392ffd315bf9f4726ec1c7a/Continuum%20Limit%20Manuscripts/WILSON_LOOPS_CONTINUUM_LIMIT.tex#L83-L108
[rg-theorem]: https://github.com/MathePhysics/4D_Wilson_Loop_RG/blob/7769fdb3d080bc65e392ffd315bf9f4726ec1c7a/Continuum%20Limit%20Manuscripts/WILSON_LOOPS_CONTINUUM_LIMIT.tex#L158-L188
[rg-rp]: https://github.com/MathePhysics/4D_Wilson_Loop_RG/blob/7769fdb3d080bc65e392ffd315bf9f4726ec1c7a/Continuum%20Limit%20Manuscripts/WILSON_LOOPS_CONTINUUM_LIMIT.tex#L211-L220
[rg-kappa]: https://github.com/MathePhysics/4D_Wilson_Loop_RG/blob/7769fdb3d080bc65e392ffd315bf9f4726ec1c7a/Continuum%20Limit%20Manuscripts/WILSON_LOOPS_CONTINUUM_LIMIT.tex#L5159-L5173
[rg-flow]: https://github.com/MathePhysics/4D_Wilson_Loop_RG/blob/7769fdb3d080bc65e392ffd315bf9f4726ec1c7a/Continuum%20Limit%20Manuscripts/WILSON_LOOPS_CONTINUUM_LIMIT.tex#L963-L1001
[g4-refinement]: https://github.com/KirtusJ/Millennium-Prize-Problems/blob/0eafe209ab59ab5ca11069d7dddf5fc5c653a136/yang-mills/joint-refinement/tree-coarse-decorrelation/wilson-loop-rg/centered-square/local-probe/refinement/README.md
[g4-comparison]: https://github.com/KirtusJ/Millennium-Prize-Problems/blob/cefae791e5a09613e2b072b9a68561a584f1b376/yang-mills/joint-refinement/tree-coarse-decorrelation/wilson-loop-rg/README.md
[g4-spatial]: https://github.com/KirtusJ/Millennium-Prize-Problems/blob/cefae791e5a09613e2b072b9a68561a584f1b376/yang-mills/joint-refinement/tree-coarse-decorrelation/wilson-loop-rg/spatial-shift.md
[rg-mirror]: https://github.com/MathePhysics/4D_Wilson_Loop_RG/blob/7769fdb3d080bc65e392ffd315bf9f4726ec1c7a/drafts/INFINITE_VOLUME.tex#L303-L345
[rg-level]: https://github.com/MathePhysics/4D_Wilson_Loop_RG/blob/7769fdb3d080bc65e392ffd315bf9f4726ec1c7a/drafts/INFINITE_VOLUME.tex#L389-L420
[rg-volume]: https://github.com/MathePhysics/4D_Wilson_Loop_RG/blob/7769fdb3d080bc65e392ffd315bf9f4726ec1c7a/drafts/INFINITE_VOLUME.tex#L69-L88
[rg-open]: https://github.com/MathePhysics/4D_Wilson_Loop_RG/blob/7769fdb3d080bc65e392ffd315bf9f4726ec1c7a/drafts/INFINITE_VOLUME.tex#L294-L298
[rg-pair]: https://github.com/MathePhysics/4D_Wilson_Loop_RG/blob/7769fdb3d080bc65e392ffd315bf9f4726ec1c7a/drafts/WILSON_IT1_PAIR_FACTORISATION_2026_11_05.md#L9-L19
[rg-mixture]: https://github.com/MathePhysics/4D_Wilson_Loop_RG/blob/7769fdb3d080bc65e392ffd315bf9f4726ec1c7a/drafts/WILSON_IT1_PAIR_FACTORISATION_2026_11_05.md#L140-L144
