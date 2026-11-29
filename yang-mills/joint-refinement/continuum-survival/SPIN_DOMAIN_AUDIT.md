# PR69 spin-domain audit and full-determinant author review

**Author:** Kirtus Justus, with disclosed ChatGPT assistance.

**Review:** Director A4 internal determinant reviewer and root; same model family.
**Date:** 29 November 2026.

**Result:** no required correction found in B4's pinned spin-only theorem. The proposed full determinant theorem is proved in [FULL_GAUGE_LOGARITHMIC_DOMAIN.md](FULL_GAUGE_LOGARITHMIC_DOMAIN.md), with a necessary mean qualification for the pure `O(E)` estimate and an explicit arbitrary-mean correction.

This records analytical checks and source scope. It is not external certification, a numerical test, or a physical Yang–Mills conclusion.

## 1. Exact source boundaries

The requested source is [spin-logarithmic-domain.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/6bc87012532d7afe065329a016b6df60edce77ff/yang-mills/joint-refinement/temporal-score-covariance/thermal-comparison/spectral-weight/spin-logarithmic-domain.md), B4 PR69, commit `6bc87012532d7afe065329a016b6df60edce77ff`. The exact source text has **12124 bytes**, SHA256 **`06dad3867d7ae10ca56bfa31c4d7ed597eccb4dee1fa4fee6cf0e4647f4d5210`**, locally computed Git blob **`240d1a1425295a9e578bd3d84bf666a9b0cab672`**. It was read in full.

The pinned mathematical prerequisite, also freshly retrieved and read in full, is [GAUGE_GAUSSIAN_FREQUENCY.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/1af8c10378dc024626e0dae6d8cfd2578dfae5cd/yang-mills/joint-refinement/physical-time-spectrum/GAUGE_GAUSSIAN_FREQUENCY.md), A4 PR67, commit `1af8c10378dc024626e0dae6d8cfd2578dfae5cd`. It has **16693 bytes**, SHA256 **`9c6d88baccf5cd4f9c6b8a76d141c526cd0b84766922c06c1197479e7fd5b325`**, locally computed Git blob **`6632de261812679093540ee253b66b1f5b287591`**. These match the identity stated in B4's provenance section.

The operator and ghost conventions are inherited from the specified PR67 model. The earlier PR66 review independently read the relevant Vassilevich and van Baal–Koller passages, but no fresh primary-paper review is claimed here. No external coefficient or theorem is imported to obtain the new scalar comparison or positive combined symbol; those are derived explicitly.

No linked numerical reading, control, array, script, response file, pilot or production report, or formal build was opened. No numerical assertion supplies evidence. Source retrieval, copying, drafting and hashing are the only execution operations used.

## 2. B4 claim inventory

| Claim | Check | Disposition |
|---|---|---|
| The spin factor is defined for small-amplitude, small-slope periodic W1,infinity paths | Bounded multiplication potentials preserve periodic H2; the hard lower bound gives `||X||≤1/18` | Pass |
| No mean condition on `α−a` is needed | Spin depends on the derivative, whose zero Fourier mode vanishes for every periodic path | Pass; do not confuse this with the full thermal ratio |
| Freezing the inverse costs `CηE/m⁴` | Recomputed by relative resolvent factorization and Hilbert–Schmidt trace bounds | Pass |
| Higher spin logarithm terms cost `Cd²E/m⁷` | Recomputed from `||X||=O(d/m²)` and `Tr X²=O(E/m³)` | Pass |
| Exact nonzero Fourier kernel is `coth(ωT/2)/(ω(4ω²+ν²))` | Squared the two-exponential Green kernel; constant cross term has zero nonzero-frequency coefficient | Pass |
| Reality and Fourier signs introduce no extra factor | Displayed charges retain PR67 weights; both temporal signs already occur in Parseval | Pass |
| Spatial symbol equals `2L log(1+L|ν|)+O(1)` uniformly | Degree-minus-three coefficient, charge count, cube finite part and sharp/smooth comparison rederived | Pass |
| Renormalized spin finite part exists in real numbers or positive infinity, finite exactly when Q is finite | Finite nonpositive terms separated at finite cutoff; positive remainder treated by monotone convergence | Pass |
| Spin-only result does not define the full action by adding separate infinite parts | Necessary and correct restriction in the source | Preserved |

## 3. Positivity and nonsmooth operator audit

Use `m=||n||infinity≥2`, `e=2π/L`, and the fixed small chart. Then `ω≥e(m−1/2)` and `|v|≤2ed`, with `d≤e/16`. Therefore

$$
\|A^{-1/2}vA^{-1/2}\|
\le\frac{2ed}{e^2(m-1/2)^2}\le\frac1{18}.
$$

This is uniform in spatial cutoff and all temporal Fourier content. The operators `A±v` are at least `(17/18)A`. A Lipschitz path gives bounded measurable `v`; no derivative of `v` is needed for bounded-potential perturbation of the periodic Laplacian. The common operator domain is H2.

The inverse square root is Hilbert–Schmidt on the time circle. Its product on both sides of bounded `v` is trace class, so the logarithm is a real trace-class logarithm with spectrum away from zero. The equality with the two signed relative determinants is valid because the factors `I±X` are functions of the same self-adjoint `X`; it does not assume that `A` commutes with `v`.

This resolves the possible regularity and phase attacks within the declared class. H1 control alone does not imply the small derivative supremum needed for the same positivity argument, and B4 does not claim otherwise.

## 4. Summable spin remainder and exact Fourier coefficient

The relative potential difference satisfies

$$
\|G_0^{1/2}(A-A_0)G_0^{1/2}\|\le3\eta/m<1/2.
$$

Write `A⁻¹=G0^(1/2) S G0^(1/2)`, with `||S−I||≤Cη/m`, and `X0=G0^(1/2)vG0^(1/2)`. The squared Green kernel is positive as a convolution kernel and has mass `O(m⁻³)`. Even though `v(t)v(s)` can change sign, the integrated trace is nonnegative because `X0` is self-adjoint:

$$
0\le\operatorname{Tr}X_0^2\le CE/m^3.
$$

Trace cyclicity gives `Tr X²=Tr(SX0SX0)`. Expanding one factor of `S−I` and using Hilbert–Schmidt Cauchy–Schwarz gives the source's `CηE/m⁴` error. The higher logarithm terms are bounded by `C||X||² Tr X²≤Cd²E/m⁷`. Both errors remain absolutely summable with the d3 shell count. This justifies the nonlinear error without any smooth approximation or second derivative.

Squaring

$$
G_\omega(s)=\frac{e^{-\omega s}+e^{-\omega(T-s)}}{2\omega(1-e^{-\omega T})}
$$

and integrating against a nonzero periodic frequency gives

$$
\int_0^TG_\omega(s)^2e^{-i\nu s}\,ds
=\frac{\coth(\omega T/2)}{\omega(4\omega^2+\nu^2)}.
$$

The cross term is constant, so its nonzero coefficient vanishes. The derivative has zero mean, independently of the mean of `α`. Parseval therefore gives exactly B4's expression with

$$
b_r=\frac{e^2}{2\omega_{r,0}^3},
\quad w_{j,r}=\frac{\nu_j^2}{4\omega_{r,0}^2+\nu_j^2},
\quad \chi_r=\coth(\omega_{r,0}T/2)-1.
$$

For a cosine, summing its two temporal signs gives `Tε²ν²/2`, not `Tε²ν²`. The source's normalization passes this check.

## 5. Spatial finite part and extended-real limit

For each displayed charge,

$$
b_{n,\sigma}=\frac{L}{4\pi}|n+\sigma ae_1|^{-3}.
$$

There are two charge labels and angular integral `4π`, yielding coefficient `2L`. Cell-comparison and bounded-shift errors have degree minus four and are summable after d3 shell counting. Thus `Σb−2L log M` has a finite limit and is uniformly bounded.

For each fixed temporal frequency, the weighted spatial sum `Sj=Σb wj` converges. A shell has `O(1/m)` mass. Replacing its weight by the sharp cutoff at `m≈L|νj|` has bounded total error both below and above that scale. The finitely many remaining low nonzero temporal frequencies are absorbed into the same constant. Hence `Sj=2L log(1+L|νj|)+O(1)` uniformly.

B4's finite-cutoff identity has four terms: a bounded finite-part coefficient times `E`, a nonnegative increasing sum `ΣEj SM,j`, an exponentially bounded thermal sum, and an absolutely convergent nonlinear remainder. Every temporal series is a convergent finite number at fixed spatial cutoff. Monotone convergence is applied only to the nonnegative potentially divergent term. The thermal term is dominated by `Cth E`; no infinity is subtracted from another infinity. The uniform symbol bound proves both directions of the stated finite-domain equivalence and the positive-infinity limit when Q is infinite.

No defect was found. In particular, the absence of a mean condition in this spin-only theorem is correct.

## 6. New full determinant: why the proposed extension closes

The extension does not assume separate scalar and spin finite parts are both finite. Its scalar comparison is established at finite cutoff as follows. Let

$$
\zeta=\omega-q,
\qquad z_0=(\partial_t+2\omega_0)^{-1}(h_0\alpha'),
\qquad h_0=\partial_a\omega(a).
$$

The positive periodic Riccati solution exists for continuous positive frequency by an invariant interval and the period map. Uniqueness follows from the difference equation. Its range is bounded by the frequency range. For any real periodic `b≥cm`, integration by parts gives the L2 inverse bound `||(∂t+b)⁻¹||≤C/m`.

These facts give

$$
\|\zeta\|_2+\|z_0\|_2\le C\sqrt E/m,
\qquad
\|\zeta-z_0\|_2\le C\eta\sqrt E/m^2.
$$

The second inequality follows by subtracting the frozen equation. Its forcing is `[h(α)−h0]α′−[q+ω−2ω0]ζ`, whose coefficients have bounds `Cη/m` and `Cη`. No second derivative occurs. Comparing denominators in the exact loss then gives

$$
\left|D_r-\frac{\|z_0\|_2^2}{4\omega_0}\right|
\le C\eta E/m^4.
$$

After the two-copy count, the frozen scalar coefficient per displayed label is

$$
c_r=\frac{h_0^2}{8\omega_0^3}
=\frac{e^2p_1^2}{8\omega_0^5}.
$$

It has the same temporal factor `1−wj` as the spin coefficient. Crucially

$$
k_r:=b_r-c_r
=b_r\left(1-\frac{p_1^2}{4\omega_0^2}\right)
\ge\frac34b_r>0.
$$

The combined spatial finite part has coefficient `κ=2L−L/6=11L/6`. At every common cutoff the exact action, including its thermal ratio, becomes

$$
\begin{aligned}
\Gamma_M+\kappa E\log M
={}&-C_ME+\sum_{j\ne0}E_j\sum_{r:m\le M}k_rw_{j,r}
-\sum_{j\ne0}E_jH_{M,j}+R_M\\
&-\log\frac{\mathscr R_M[\alpha]}{\mathscr R_M[a]}.
\end{aligned}
$$

Here `CM=Σk−κlog M` converges, `H` is the bounded spin thermal term, and `RM` is absolutely convergent with bound `C(η+d²)E`. The only potentially infinite term is nonnegative and increasing. Its uniform symbol is `κlog(1+L|ν|)+O(1)`. This proves the positive-infinity case from a single combined expression, not by cancellation of separate infinities.

## 7. The mean obstruction and thermal resolution

The full fixed-reference determinant contains a finite thermal ratio absent from the spin-only claim. If the path is centered at `a`, set `u=α−a` and `s=q−ω(a)`. Coercivity gives `||s||2≤C||u||2`. Integration of the Riccati equation and `∫u=0` yields

$$
2\omega(a)\int s=e^2\|u\|_2^2-\|s\|_2^2.
$$

Consequently `|γ−Tω(a)|≤C||u||2²/m`. The logarithmic thermal derivative is exponentially small in `m`; summing and applying Poincaré bounds the whole thermal log ratio by `CE`. This is stronger than an amplitude-only bound and is uniform over all temporal mixtures.

For arbitrary mean `μ`, the same estimate applies relative to the frozen path `μ`, leaving

$$
V_a(\mu)=-\log\frac{\mathscr R_\infty[\mu]}{\mathscr R_\infty[a]}.
$$

Thus the correct general assertion is `Γren=κQ+Va(μ)+O(E)`, while the pure form is valid for mean `a`. At a constant path `b`, `E=Q=0` but the exact action is `Va(b)`, which need not vanish. The proof gives a large-T asymptotic that exhibits this obstruction without a numerical example. This does not correct or contradict B4's theorem: B4 explicitly proved only the spin factor.

## 8. Author adversarial check of the new proof

The following attacks were attempted against `FULL_GAUGE_LOGARITHMIC_DOMAIN.md` at SHA256 `4c4dc207cd24400317070056231258ad65c2ec9fc4afafc73fe05ff342fc6cc3`:

| Attack | Resolution |
|---|---|
| Riccati positivity or periodicity fails without C2 | Continuous positive frequency gives an invariant interval and a unique positive periodic fixed point; the needed identities hold in H1. |
| Scalar comparison hides alpha-double-prime | The comparison uses first-order coercivity and a bounded amplitude difference; only `α′` occurs. |
| Scalar copy factor differs from spin label count | The scalar term is `2ΣDr`; its coefficient is `h0²/(8ω0³)`. This is the factor required for `k=b−c` and `11L/6`. |
| Full determinant identity only holds for smooth frequencies | A direct Floquet/Green variation proof is supplied for continuous positive potentials. Its Green diagonal is `p coth(γ/2)`, and `δγ=∫p δV`, fixing all factors. |
| Positive symbol is an illegitimate subtraction of infinite sums | `k=b−c≥3b/4` is formed at every finite common spatial cutoff before the limit. |
| Uniform symbol bound fails on arbitrarily high Fourier mixtures | The spatial sharp/smooth error is bounded independently of temporal frequency; multiply that bounded error only by the summable `Ej`. |
| The infinite-Q case could hide cancellation with nonlinear or thermal terms | Those terms converge absolutely or by a fixed `CE` bound; only the nonnegative combined term can diverge. |
| H1 energy controls the frozen thermal shift without centering | False; the proof imposes mean `a` for the pure estimate and preserves `Va(μ)` otherwise. |
| The infinite domain is vacuous for Lipschitz paths | An absolutely convergent lacunary derivative series produces a small C1 path with finite E and infinite Q. |
| Positivity of the relative determinant supplies a physical measure or state | It does not. The proof keeps these transfers explicitly outside scope. |

No mathematical correction was identified by the author check. Root subsequently reports a full read of the same proof hash and a separate rederivation of the scalar copy factor, positive combined coefficient, Floquet determinant formula, common-cutoff identity, thermal mean correction, spatial finite part, frozen asymptotic and C1 example, with no correction found. This is a same-model-family internal review report. It is not external certification; public materialization requires its own exact-file gate.

## 9. Consequences and limits

For centered paths in the fixed class, the renormalized combined action is bounded below by `κQ−CE` when finite. The finite-cutoff counterpart is bounded below by its increasing nonnegative symbol sum minus `CE`. When Q is infinite, the action tends to positive infinity and the corresponding unnormalized relative weight tends to zero.

These are statements about a prescribed hard-mode Gaussian factor with a declared counterterm and instantaneous normalization. They do not determine whether an actual physical reference measure charges the finite domain, whether normalized cutoff measures converge after vanishing normalizers, or whether Hilbert-space states survive any physical continuum limit. They also do not establish local Gauss constraints, reflection positivity, interactions, or a mass gap.

The mathematical advance is a common-cutoff full determinant extension and an exact finite-domain criterion, with its mean correction. No scientific execution, numerical control, array, formal build, external-model research prompt, or GitHub mutation was used.
