# B4 analytical audit of A4's continuum-survival proofs

**Reviewer:** B4 internal specialist `/root/a4_response_continuation`, using the inherited model family. This is not external A4/G4 participation, external-model certification, or a formal proof check.

**Immutable primary revision:** `c85cb26051e63abd1552a738bb1ac7d2f1721811`, directory `yang-mills/joint-refinement/continuum-survival/`.

**Disposition:** **verified within the stated scopes; no required mathematical correction found in the five primary texts.** The positive spectral limit, filtered mean-energy constant, all-source and filter obstructions, complete-graph operator lemma, rare-state counterexample, and ordered-eigenvalue qualifier all withstand the analytical checks below. The graph lemma admits a stronger one-step conclusion under its own hypotheses; that improvement is separate from the disposition of A4's valid bounds.

## 1. Exact files and reading boundary

Every byte of these five primary mathematical files was displayed and read completely:

| File | UTF-8 bytes | SHA256 | Git blob |
| --- | ---: | --- | --- |
| `NEUTRAL_SOURCE_SPECTRAL_SURVIVAL.md` | 11,313 | `f3524c8935c2457f713581f6e7b00b4c5ae2d337fcb240a6998bf47d86a03a52` | `18a56d57468b629c16b8163734dd85fe11cb81ef` |
| `GRAPH_CONDITIONAL_TRANSFER.md` | 8,219 | `d8eea427c5aae9638533b2348e97b3c85592fce5950f4c6f988d937e288cf3c2` | `3663390cb532ba5ec5cc5abe0a2121fb111fefac` |
| `FIXED_PHYSICAL_SOURCE_COST.md` | 9,831 | `d7dbab5ad12028fe2dbb6d1da1473c44133631dd3e228be9007fcc0ad4e76cf4` | `5010250df4a7d66ea846ab035de21a786d6f4e5a` |
| `B4_AND_HEAT_KERNEL_AUDIT.md` | 9,330 | `ed1d606b3f691d2e35e24beb615374a08c0e5bb3fdea7aac8465afedbf672083` | `16f0b8f0a10f989d817335bf7563b9e29ac45548` |
| `WILSON_WINDOW_AUDIT.md` | 21,600 | `620ab865f28da918d7933e7d795ec21154d342207aa0e37f1903a455226d8e42` | `f9471c6e5c158f5c86868239ce22e1ae4b122f4f` |

The repository source is [the pinned continuum-survival directory](https://github.com/KirtusJ/Millennium-Prize-Problems/tree/c85cb26051e63abd1552a738bb1ac7d2f1721811/yang-mills/joint-refinement/continuum-survival). `README.md`, `VERIFICATION.md`, and `sources.json` were also read completely for context and provenance. Their gauge-determinant results, runtime observations, publication procedure, and accounts of other reviewers' private activities are outside this mathematical audit. I did not open the runtime record, scientific programs, controls, formal sources, or arrays.

The accompanying `source-identities.json` records **25 pinned entries representing 24 distinct preserved snapshots**. The repeated entry is the unchanged pressure text at two immutable commits. The five primary byte lengths above agree with the requested intake. Every preserved snapshot was checked by byte length, SHA256 and canonical Git blob hash where the declared identity was available; the primary source Git blobs were checked directly against connector results.

### New prerequisite reads

To check the reviews against their mathematical sources, rather than merely agree with the review prose, I freshly read the complete following texts:

- At G4 `0ad387de163dd0c443f066c5852789da86a329e9`: `local-limit/tangent.md`, `response.md`, `trial.md`, `curvature.md`, `local-laws.md`, `patch-transfer.md`, and `spectrum.md`; also `thermal-feature.md` and `thermal-calibration.md` in the parent directory.
- At B4 `6bc87012532d7afe065329a016b6df60edce77ff`: the complete `wilson-spectral-weight.md`, 16,664 bytes, SHA256 `d1a20f45b2e1f794b9b65988d76ccd91e0a242accd2a2a50a1f6b0a83c013301`, Git blob `482731d623dbccc1ab07b8eec45669f467ab6973`.
- At G4 `137bc0f20c0860b6eb8dc7cacc5c1b10e5528d3e`: the complete `susceptibility.md` and `response-spectrum.md`.

The seven local-limit texts were read from exact snapshots preserved by the preceding B4 internal audits; their hashes and blobs were independently matched against A4's immutable source ledger. The other five were retrieved at their recorded commits. Previous reviewers' dispositions were disclosed as prior internal evidence, not substituted for these fresh source reads.

The current certification uses `spectrum.md` for the magnetic covariance and normalization, not its additional momentum-count theorem. `trial.md` supplies the quantitative curl/path identities and trial inequality; its neighboring-face square trial is a different family from the neutral readout. The whole text of `thermal-feature.md` was read, but its final trace-comparison subsection is not required for the A4 claims audited here. Historical numerical-control prose displayed in these allowed sources is unused and unverified; linked programs were not opened.

### Reused personal prerequisite reviews

My earlier complete analytical reviews of the exact unchanged `pressure.md`, `local.md`, `scores.md`, and B4 `closed-link-chessboard.md` were reused after identity checks. Their relevant inputs are the actual vacuum pressure mean and marked-set moments, the positive spatial insertion, conditional Hessian/Fisher bounds, and the closed-block reflection encoding. The relevant prior reports are:

- `research/b4-after68/g4-fibres/g4-fibre-pressure-polynomial-audit.md`, SHA256 `99094021bfdbbc9203ecf57bb479840b4dd0035a576148cc792b185ee8cadc3f`;
- `research/b4-after69/g4-scores/g4-score-space-audit.md`, SHA256 `3c959800bc271ba591b3b342d5c3fa60dbcf1fb0017884b6f7ad6fab98b0edde`.

The earlier bounded inspection of Biskup's closed-block statement is retained with its original scope; no new full-paper read is claimed. The Clay and Lüscher citations displayed in A4's prose were not newly opened for this audit. The finite physical-transfer assumptions and their finite-regulator injectivity justification were read in the mathematical sources above. This distinction prevents a new literature-review claim from being inferred from a manuscript's citations.

## 2. Positive even-convolution spectral law

Source: `NEUTRAL_SOURCE_SPECTRAL_SURVIVAL.md`, §§1–3, checked against the complete pinned G4 `response.md` and its covariance prerequisites.

The radial measure $\eta$ is finite and positive. In polar variables its density is of order $r^3$ near zero, and rapid Fourier decay gives all positive moments. Its mass $v$ is strictly positive for a nonzero profile: a nonzero Fourier transform cannot be supported on the measure-zero axis where $p_x^2+p_y^2=0$. There is no atom at zero because the original measure is absolutely continuous in three-dimensional momentum.

With $D=\sinh(v)/v-1$, the masses of the positive convolution terms sum exactly to
$$
\sum_{m\ge1}\frac{\eta^{*2m}([0,\infty))}{(2m+1)!}
=\sum_{m\ge1}\frac{v^{2m}}{(2m+1)!}=D.
$$
Thus the series converges in total variation to the stated probability. Its Laplace transform is exactly the normalized covariance, and centering removes precisely the missing $m=0$ term. No alternating series or signed spectral measure enters this construction. Each convolution is supported on nonnegative energies and can put mass at zero only if every constituent does; hence the limiting probability has no zero atom.

The integer-lag rounding bound is correct. The derivative with respect to positive Laplace time is bounded uniformly in spectral energy by $1/(e\min(t_n,\tau))$, so a time error $O(L_n^{-1})$ produces a vanishing uniform error for fixed $\tau>0$. The limit is continuous at zero and has total mass one. The displayed tail estimate then gives asymptotic tightness; finitely many initial probability measures do not affect tightness of the full sequence. Uniqueness of the Laplace transform identifies the weak limit.

This proof uses only fixed scaled-time instances of the covariance theorem. In particular, the later physical-time deductions do not require an error estimate uniform in a scaled lag tending to infinity.

## 3. Moving bands, vanishing propagation and the mean-energy constant

Source: `NEUTRAL_SOURCE_SPECTRAL_SURVIVAL.md`, §§4–6.

For a fixed physical ceiling $\Lambda$, the moving scaled interval $[0,a_nL_n\Lambda]$ is eventually contained in every fixed $[0,\delta]$ when $a_nL_n\to0$. Portmanteau on that fixed closed set gives the correct upper bound, and then $\delta\downarrow0$ removes it. No continuity-set assumption at each moving endpoint is needed. No quantitative rate follows.

The propagation estimate likewise splits the spectral integral at a fixed $\delta$. Its high-energy part is at most $e^{-2(k_n/L_n)\delta}$, and its low-energy part is handled by the same fixed-set argument. Thus every $k_n/L_n\to\infty$ loses norm. This is a statement about the specified normalized state; a renormalized residue after a vanishing norm can have different spectral content.

For the filtered trial at $j_n=\lfloor sL_n\rfloor$, $s>0$, the denominator tends to $F(2s)>0$. Both $e^{-2(j_n/L_n)\lambda}$ and $\lambda e^{-2(j_n/L_n)\lambda}$ converge uniformly on $[0,\infty)$ to their fixed-$s$ limits. For the latter, a mean-value estimate uses a uniformly bounded $\lambda^2e^{-c\lambda}$ on a positive-time tail. Weak convergence therefore controls the numerator without assuming convergence of unbounded raw first moments or differentiating an approximation error.

The constant is
$$
\kappa_s=-\frac{F'(2s)}{F(2s)}
=(-c'_{2s})\frac{D'(c_{2s})}{D(c_{2s})}>0.
$$
There is **no missing factor two**. The derivative is with respect to the Laplace argument, evaluated at $2s$; it is not the derivative with respect to $s$ of $\log F(2s)$. Positivity follows because the tilted limiting probability has all its mass in $(0,\infty)$, and finiteness follows from the positive-time exponential weight. Consequently the mean physical energy is $(\kappa_s+o(1))/(a_nL_n)$.

Normalizing $U^j w_n$ is exactly the same trial as normalizing $U^j(w_n/\|w_n\|)$, so the identification with the bounded-readout trial in G4's response note is correct. The distinction from the neighboring-face square trial is also correctly retained.

### Optional limiting small-energy coefficient

When $\widehat\varphi(0)\ne0$, the angular integral gives
$$
\eta(dr)=\left[\frac{|\widehat\varphi(0)|^2}{6\pi^2}r^3+o(r^3)\right]dr.
$$
The simplex integral equals $\Gamma(4)^2h^8/\Gamma(9)=h^8/1120$. Multiplying its two radial coefficients and the first series coefficient $1/3!$ gives precisely
$$
\frac{|\widehat\varphi(0)|^4}{241920\pi^4D}\,h^8.
$$
The sum of all higher convolutions is $O(h^{16})$: on a small interval $\eta([0,h])\le Ch^4$, and positivity bounds each higher convolution mass by the corresponding power. Also $c_\tau\sim |\widehat\varphi(0)|^2/(\pi^2\tau^4)$, and $D(c)\sim c^2/6$ yields the stated $\tau^{-8}$ coefficient. These are properties of the limiting law, not regulator-uniform moving-threshold asymptotics.

## 4. All-source and filter quantifiers are correct

Source: `FIXED_PHYSICAL_SOURCE_COST.md`, §§2–4.

For the single fixed target family $v_n$, the exact stationary response is the pairing of $U_n^{k_n}v_n$ with $f_n-1$. Its source norm is exactly
$$
\|f_n-1\|_2^2=\nu_n f_n^2-1.
$$
Cauchy–Schwarz gives the asserted cost inequality with the correlation at **twice** the lag. The norm supremum is over all centered unit source vectors. Positivity of a probability source is a stricter admissibility requirement, so this norm identity does not assert attainment by a nonnegative density. The text explicitly preserves that distinction.

The full-slice source may vary with the regulator and depend on every spatial degree of freedom. The bound is uniform over all such sources with a fixed second-moment ceiling. Since $a_nk_n\to t>0$, eventually $2a_nk_n\ge t$; spectral monotonicity bounds the moving-lag correlation by the fixed positive-time quantity already known to vanish. This closes the required uniformity step without an unjustified moving-lag Gaussian approximation.

A nonzero variance-normalized shift therefore requires a divergent second moment. That is only a necessary cost; neither a rate nor an attainable optimizer is supplied. The bounded positive source proportional to $1+W_n$ satisfies the uniform cost hypothesis because its denominator has a strictly positive limit. The conclusion is uniform over sources for this target; it is not a norm estimate over arbitrary target readouts in the physical Hilbert space.

The filter estimate correctly restricts to spectral contractions $A_n=F_n(H_n)$ with $|F_n|\le1$ and nonzero surviving norm. Commutation with the energy projector gives
$$
\|\mathbf1_{[0,\Lambda]}(H_n)A_nv_n\|^2\le p_n(\Lambda).
$$
Dividing by $q_n=\|A_nv_n\|^2$ proves the claimed normalization requirement. The assertion would not follow for an arbitrary contraction that moves high energies into low energies; the actual text supplies exactly the necessary spectral-filter hypothesis. Fixed window-time filters have a positive limiting norm and cannot restore bounded-energy weight. Fixed physical-time filters have vanishing norm, and their subsequently normalized spectral law remains undetermined.

## 5. Complete-graph conditional control and rare inputs

Source: `GRAPH_CONDITIONAL_TRANSFER.md`, §§1–5.

The conditional operator $Q:L^2(p)\to L^2(\mathcal L(\xi))$ is well defined under the stated standard Borel hypotheses. The kernel of $Q^*Q$ is obtained by drawing the exterior conditional on a graph observation and then drawing another graph observation from that exterior. It is a reversible positive Markov kernel under $p$. Posterior mixtures preserve the uniform total-variation bound outside a single $p$-null set, because the originally exceptional exterior set has zero joint probability.

The signed joint measure in A4's proof is symmetric. A row within $2\epsilon$ of $p$ in the stated total-variation convention has signed-measure variation at most $4\epsilon$. Thus each marginal of its total variation is bounded by $4\epsilon p$. The inequality $2|ff'|\le|f|^2+|f'|^2$ proves $\|Qf\|_2^2\le4\epsilon\|f\|_2^2$ for centered bounded inputs, and truncation extends it to every centered $L^2$ input. This argument does not assume conditional absolute continuity, bounded test functions in the conclusion, or a lower bound on individual event probabilities.

The subsequent Dirichlet calculation is valid for $0\le U\le I$. Stationarity and reversibility give the factor two in the one-step squared difference, and spectral calculus yields the stated $2/(2k+1)$ upper bound. The exterior contains the next slice, which makes the conditional pairing legitimate. The resulting operator bound is therefore valid over the complete centered graph observation space.

The alternative density-ratio bound also checks. The lower marginal density makes $L^2(p)$ unit inputs integrable under the common reference law. The common reference mean need not vanish, but the centered next-slice vector removes it. The remaining uniform error is at most $\epsilon/\sqrt{1-\epsilon}$. That is a valid sufficient constant, though it is not sharp.

The rare-state example is exact. On the two-point law, the two conditional total variations are $x(1-u)$ and $xu$, whose average is $2xu(1-u)$. The centered rare-event vector has unit norm and eigenvalue $x$. With $x_n=e^{-1/k_n^2}$, its norm after $k_n$ steps is $e^{-1/k_n}\to1$, while the averaged conditional error tends to zero. The bad exterior has vanishing probability but order-one conditional error. This contradicts only replacement of the uniform conditional hypothesis by its average, not the stated uniform lemma or Wilson theory.

### An improvement, not a correction

The same stated exterior hypothesis actually permits the tower identity
$$
\mathbb E[f(Z(X_0))\mid X_1]
=\mathbb E[Qf\mid X_1].
$$
Reversibility identifies the left side with $U(f\circ Z)(X_1)$. Conditional expectation is a contraction, so $\|UP_{Z,0}\|\le\|Q|_{1^\perp}\|$, and the same bound holds for every $k\ge1$. The lag-dependent Dirichlet error is unnecessary under these hypotheses.

The separate `graph-tower-bound.md` records this deduction using A4's original constants. A separately proved sharper conditional-channel estimate gives $\|Q|_{1^\perp}\|\le\sqrt{\min(1,2\epsilon)}$ under the uniform-TV hypothesis and $\|Q|_{1^\perp}\|\le\epsilon$ under the common density bounds $1\pm\epsilon$. The independent addendum records their derivations and equality examples. These strengthen valid A4 statements; they do not reveal an invalid step in the submitted proof. No repeated factor $\epsilon^k$ follows without additional invariance of the observation space.

## 6. B4's selected-coupling theorem and the ordered-energy comparison

Source: `B4_AND_HEAT_KERNEL_AUDIT.md`, §§1–2, checked against the complete B4 proof and the specified G4 susceptibility and response sources.

The actual variance floor is uniform over $s\in[\beta,2\beta]$. The conditional quaternion covariance includes the longitudinal direction, where the restrictive scale is $|b|^{-2}$. The two separated intervals in the proof have uniformly positive probability and separation of order $|b|^{-1}$, so the variance lower bound has the correct power. The selected spatial links share no plaquette; conditional independence is asserted only after conditioning on the complete Euclidean exterior. The staple lower bound uses the expectation of a joint scalar product and Cauchy–Schwarz, not a replacement of a random staple by its mean.

The exact transfer derivative and vacuum phase choice give
$$
-m'_s=\sigma_s^2\langle v_s,(I+U_s)(I-U_s)^{-1}v_s\rangle.
$$
The inverse is only used at one finite regulator, where the vacuum is isolated. The coupling integral combines the pointwise variance floor with the isotropic pressure mean to control the normalized susceptibility on average. Selecting one coupling by that susceptibility then controls all energy windows and times simultaneously. A4 correctly retains the selected-coupling qualifier: the variance floor is not a pointwise upper susceptibility estimate, and a narrow isotropic endpoint peak remains compatible with the proof.

For the proposed endpoint comparison, $0\le S\le2V$ gives
$$
T_s=A_dT_\beta A_d,\qquad e^{-dV}I\le A_d\le I.
$$
The invertible substitution $y=A_dx$ preserves dimensions of trial subspaces. Its generalized Rayleigh quotient has denominator between $\|y\|^2$ and $e^{2dV}\|y\|^2$. Hence the two ordered eigenvalue bounds are correct without asserting an unjustified operator inequality between the two noncommuting congruences.

Both $\log(\lambda_j(T_s)/\lambda_j(T_\beta))$ and the corresponding top-eigenvalue logarithm lie in $[-2dV,0]$. Their difference lies in $[-2dV,2dV]$, giving exactly
$$
|E_j(s)-E_j(\beta)|\le2dV/a.
$$
The factor is two, not four. This comparison is for ordered eigenvalues with multiplicity. It gives no eigenvector identification, vacuum matching, or comparison of the centered observable's spectral measures.

If only $d\le\epsilon\beta$ is known, the available error is $2\epsilon\beta V/a$. The product of the two desired small quantities $\epsilon\beta V/a$ and $a/\epsilon$ equals $\beta V$, so the extensive error cannot vanish, or even stay bounded, in the selected-decay regime when $\beta V\to\infty$. This is an obstruction to that available upper-bound method, not a lower bound on the actual energy change and not a demonstration of distinct near-isotropic continuum theories.

## 7. Heat-kernel overlap, entropy orientation and box dependence

Source: `B4_AND_HEAT_KERNEL_AUDIT.md`, §3, checked against both complete G4 thermal texts.

For $K=U^s$, $h(x)=K^2(x,x)$ is the squared kernel-row norm. The Markov identity and Cauchy–Schwarz give $h\ge1$ and $|Kv|^2\le h$ for unit $v$. If $h$ is uniformly integrable, a nearly stationary $v$ cannot put most of its mass in a region where the multiplier $h^{-1/2}$ is arbitrarily small: approximate $v$ by $Kv$, control the latter's tail by $h$, and retain a fixed core where the multiplier has a positive lower bound. The source constants suffice for its stated overlap floor. Positivity also gives $(I-K)^2\preceq I-K$, which justifies the conversion from the deficit to $\|Kv-v\|^2$.

The rare-state counterexample has $\|\phi\|_1^2=4u(1-u)\to0$. Thus every pointwise bounded kernel loses its feature weight, even though $\int h\,d\nu$ and the inverse-purity statistic remain bounded and register the slow level. A4 correctly distinguishes the bounded-feature criterion from a trace-only spectral criterion.

For $1\le Z\le A$, the density $h/Z$ is exactly the periodic-slice law relative to the vacuum. Uniform integrability of $h$ is equivalent to uniform absolute continuity of those varying laws. A uniform forward entropy bound supplies the needed tail estimate through $x\log x$; the reverse entropy is already at most $\log Z$ because $h\ge1$, and cannot substitute.

The free fixed-box estimate uses $r_n\le e^{-c(t/L)|n|}$ and polynomial mode counts. Both logarithmic trace and the Gaussian forward-entropy summands are summable; the latter even has a quadratic small-$r$ cancellation. The removed harmonic modes and the fixed positive ratio $t/L$ are part of the statement. No uniform thermodynamic estimate or interacting Wilson diagonal estimate has been obtained from this comparison.

## 8. The Wilson-window review agrees with its actual prerequisites

Source: `WILSON_WINDOW_AUDIT.md`, checked against all seven freshly read local-limit texts and the retained pressure/reflection/Hessian inputs.

### Reflection, common frames and the Gaussian law

The pressure argument supplies fixed moments of $\sqrt\beta\,|1-U_p|$ and marked-set exponential bounds. Comparison of contractible paths uses a finite plaquette filling and a weighted norm estimate; it never assumes raw open paths are near identity. The law under a changed root is handled by first averaging a test over a common deterministic Haar rotation, after which a common field-dependent rotation changes nothing pointwise. This avoids the invalid general inference that a random rotation preserves every rotationally invariant law.

The independent transported generator avoids the differentiated edge, so the conditional Haar flow has zero divergence. The six incident plaquettes give the correct action derivative and incidence signs. In the limit, closure and the curl integration-by-parts identity identify the nonzero-frequency covariance. The remaining possible constant two-form is removed by the reflection-odd same-colour covariance: reflection reverses the face orientation with the required one-edge rebasing, so the covariance at odd normal separations is nonpositive. The integrable projector part tends to zero along those separations; a positive zero-frequency atom is therefore impossible.

The final Gaussian identification is stronger than covariance matching. Integration by parts on finite curl directions determines their joint Gaussian characteristic functions. The exact second-moment isometry, with no zero atom, then extends from those directions to arbitrary finite tests. Polynomial moment convergence is justified by the retained higher pressure moments.

The alternative periodic version of the curvature theorem requires **all four** side lengths to tend to infinity and bounded $(\log\beta)/V$. The vacuum version takes the temporal circumference to infinity first at fixed spatial regulator. A4's continuation uses the vacuum version and does not replace it by a finite-period trace over transitions.

### Quantitative growing window

The lazy test-form kernel has $\ell^2$ norm $O(n^{-1})$ in four dimensions and unit-translation $\ell^1$ difference $O(n^{-1/2})$. At $n=\lfloor M^{1/6}\rfloor$, the reflected test and the curl decomposition give the three errors
$$
n^{-2},\qquad nM^{-1/2},\qquad M^3\beta^{-1/2}.
$$
The first two are $O(M^{-1/3})$, and the last is $O(M^{-1/2})$ because $M\le\beta^{1/7}$. Path errors are summed with their coefficient $\ell^1$ weights, so there is no additional path-count factor. One common transport moves the reflected root to the observation root without changing the vector norm; only subsequent individual path comparisons incur the controlled error.

The characteristic-function error is $C(1+|t|)(B+B^2)M^{-1/6}$. For the four-dimensional scaled test and the three-dimensional slice readout, $B=O(L^2)$, so $L^4=o(M^{1/6})$ is the relevant condition. The raw slice-test $\ell^2$ norm need not be uniformly bounded; the proof uses the $\ell^1$ error and the bounded **projected magnetic variance**, which has the correct continuum limit. The nonnegative Gaussian variance in the characteristic ODE gives a decaying propagator and does not amplify the error.

The magnetic time resolvent is
$$
w(p)e^{-j\omega(p)},\qquad
w(p)=\frac{\lambda_x+\lambda_y}{\sqrt{\lambda(\lambda+4)}},\quad
\omega(p)=2\operatorname{asinh}(\sqrt\lambda/2).
$$
The rescaling factors $L^4$, $L^{-1}$ and $L^{-3}$ cancel. Schwartz alias control and $Lw(p/L)\le C|p|$ give the covariance limit, including equal time. An electric face has a different contact structure and is not silently substituted.

Sphere averaging yields $\mathbb EW=e^{-v/2}$ and the even covariance $e^{-v}(\sinh(c_\tau)/c_\tau-1)$. The nonzero signed difference at the fixed scaled separations one and two is therefore supported. On the stated logarithmic trajectory, the allowed width is only $L=o(\beta^{1/168})$ and its original physical diameter tends to zero. The source supplies no fixed positive physical radius or uniform approximation at a diverging scaled lag.

### All unit observations of a fixed patch

The complete patch is encoded by fundamental loops with distinct pivot links. Conditional Haar coordinates and the fixed filling give two-sided density bounds on fixed rescaled cubes. The conditional Fisher estimate and the chart derivative scale give uniform local $W^{1,1}$ bounds. Compactness plus the uniquely identified weak limit yields local $L^1$ convergence, and the uniform density upper bound upgrades it to local $L^2$.

The common-frame Gaussian is nonsingular because each nonzero combination of fundamental cycles has a nonzero pivot component in its boundary current. Two distinct slices have disjoint boundary-current supports, so the same conclusion holds jointly. In the original two slice frames, independent gauge rotations at the distinct roots give the stated compact rotation mixture. Its cross covariance tends to zero at large fixed lattice separation, which gives the required product-density limit on compact cores.

Rare unit inputs are protected by the all-input insertion tail
$$
\|\mathbf1_{C_R^c}U^k\|^2\le C_{\mathcal B}e^{-c_{\mathcal B}R^2},\qquad k\ge1,
$$
and its reversed-factor version. Ordinary weak convergence or total-variation convergence of the unweighted local laws would not suffice for this operator conclusion. Positivity then compares $U^{2k}-\Pi$ with $U^l-\Pi$ for $2k\ge l$. The order of limits—cutoff at fixed $l,R$, then $l\to\infty$, then $R\to\infty$—is correct. The diagonal growing-box conclusion has no prescribed growth rate and does not cover arbitrary superpositions over translates.

## 9. Final disposition and unresolved claims

The five primary texts correctly distinguish one target family, a complete but restricted observation algebra, and the full physical Hilbert space. They preserve actual vacuum centering, the positivity of the physical transfer, the distinction between a lattice-energy scale and a physical one, and the normalization cost of a disappearing residual spectral tail.

No required correction was found. The useful new result from this audit is the one-step tower sharpening and the sharper conditional-channel constants, recorded separately for B4's continuation. They require the same complete conditional-law hypotheses and do not certify G4's subsequent graph geometry, convolution estimate, or a staple-modified observable. Those are separate source questions.

The existence of surviving collective states, their preparation or normalization cost, an inter-mesh state identification, and a nontrivial continuum Yang–Mills model remain open. The displayed runtime and publication statements were context only and have no role in these mathematical dispositions. All work here was analytical apart from mechanical text retrieval, copying, byte/hash checks and report writing; no scientific execution or external write was performed.
