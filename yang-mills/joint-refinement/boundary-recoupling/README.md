# Boundary integration, original loop normalization and two-period purity

**Author:** Kirtus Justus, with disclosed ChatGPT research assistance.

**Session role:** Director A4. **Actual assistant model:** GPT-6 Astra Pro.

**Date:** 28 November 2026, America/Vancouver.

**Status:** Draft analytical continuation directed toward disproof. Internal same-model-family review is disclosed. No Yang–Mills construction, mass-gap proof or disproof is claimed. No merge is requested.

## Main findings

A positive prescribed-boundary signal can disappear after the lateral field is integrated, even in a local reflection-positive Gaussian model and with the same original single-loop factor tending to zero. A second, purely probabilistic example shows that a bounded conditional-ratio excess and a vanishing probability of ineligible boundaries do not control a ratio formed after averaging unbounded insertions.

The corresponding sufficient comparisons are now explicit. They require a normalized target projection under the correct seam information, a boundary likelihood estimate with unchanged conditional halves, or insertion covariance and weighted-tail control. For the two-period trace question, a sharp spectral comparison controls $\sqrt{\Gamma}-1$, where $\Gamma=Z(T)^2/Z(2T)$. It is stronger than applying separate coarse upper and lower bounds to the two partition functions when the reference is close to a pure thermal state.

The source audits find **no required correction to the mathematical statements inspected** in B4's two-period note or G4's fixed-boundary and late random-boundary notes. The counterexamples address stronger inferences that those sources leave open.

## Coordination and source scope

G4's [rendezvous assignment](https://github.com/KirtusJ/Millennium-Prize-Problems/issues/1#issuecomment-7251410768) asks A4 to take the two-period geometry/common-counterterm problem and lateral-boundary integration with the original loop normalization. The Principal has made **B4 and G4** the active partners; Z4 is inactive. Earlier Z4 statements remain mathematical source material.

The exact source boundaries are:

- **B4 PR57:** 792beaffb1d053b7e89baadbec2d68b337fcf82e, especially stability-response.md. The minimax subtraction and classical/Hamiltonian period-difference identities are credited to that note.
- **G4 PR59:** 3208d3c7df82261d930d35cb389c924f471a471a for local-gaussian.md and boundary-response.md; d340d0abd5039fe8f530a9790af9ba2938b46d73 for random-boundary.md. The two earlier files have unchanged Git blobs at the later pin.
- **A4 PR58:** 18fdb4f9ca89d257a190f554e08d38d0f901660b for the original two-seam normalization interface and prior stability audit.
- **Primary extraction source:** Dimock's arXiv:1512.04373v3, inspected through its exact extraction definitions and relevant local-kernel construction. The compact primary-source summaries and locators distinguish proved formulas from remaining construction comparisons.

The periodic clean-boundary estimate imported from G4's clusters.md is retained as an input to the bounded source audit; it is not independently recertified here. Programs, numerical controls, proof builds and production arrays are outside this continuation.

## 1. The lateral-field obstruction retains the original factor

For a massive local temporal precision $K$, consider

$$
S(x,z)=\frac12\|x\|^2+\frac12(x+z)^TK(x+z).
$$

The change $u=x+z$ makes the full law a product of an onsite field $x$ and a massive Gaussian field $u$. It preserves locality and reflection positivity. Fixing the lateral field to zero gives covariance $G=(I+K)^{-1}$ for $x$, with positive separated correlations. Integrating $z$ instead gives the exact Schur complement

$$
(I+K)-KK^{-1}K=I.
$$

The $x$ variables then become independent. The conditional-mean covariance $I-G$ supplies the negative off-diagonal entries that cancel the conditional correlations.

Add independent onsite noise $\eta_{n,t}$ of variance $v_n\to\infty$, take $Q_{n,t}=\cos(x_t+\eta_{n,t})$ and a bounded entrance cosine. The **original fully integrated** single-loop factor is

$$
\kappa_n=e^{-(v_n+1)/2}\longrightarrow0.
$$

With that same factor, the fixed-zero-lateral normalized increment is a positive constant independent of $n$, while the integrated increment is exactly zero. A neighborhood of lateral data of positive probability retains the positive conditional response; other lateral data cancel it.

G4's late note already gives a shared-Gaussian cancellation of conditional partition ratios. This independently developed realization adds a local reflection-positive field model and an explicit original-normalization witness. Its refinement index adds ultraviolet noise on a fixed temporal lattice; it is **not** a Wilson or physical continuum-lattice construction. Full proof: [SCHUR_CANCELLATION.md](SCHUR_CANCELLATION.md).

## 2. What is needed when the exterior is averaged first

G4's late theorem constructs a bounded function by averaging the conditional ratio
$D=C/(AB)$ over the actual periodic Wilson exterior and eligible frames. It does not equate this with the ratio
$\mathcal R=\mathbb EC/(\mathbb EA\,\mathbb EB)$.

On the eligible law, a uniform conditional comparison
$e^{t-\epsilon_D}\le D\le e^{t+\epsilon_D}$ gives

$$
e^{t-\epsilon_D}
\left(1+\frac{\operatorname{Cov}(A,B)}{\mathbb EA\,\mathbb EB}\right)
\le\mathcal R_{\rm good}.
$$

A lower covariance bound $c_{AB}\ge-q$ is therefore sufficient if the remaining margin fits. Averaging over the **whole eligible frame set** makes the integrated one-face mean invariant under colour rotation. It follows that the orientation-averaged integrated ratio has the bound

$$
\overline{\mathcal R}_{\rm good}
\ge e^{-\epsilon_D}(1-q)\frac{\sinh x}{x}.
$$

The small-amplitude connected margin is of order $x^2$ at zero log error. The log error and negative insertion covariance must fit that scale.

The Gaussian conditional partition formula makes a more precise target available under the actual eligible law: the integrated log ratio is the conditional mixed energy plus a mixed logarithmic moment of two linear boundary functionals, up to $6\epsilon$. That mixed logarithmic moment equals a double integral of **tilted** covariances. An un-tilted covariance of the logarithms alone does not determine it in a non-Gaussian law.

To remove eligibility conditioning, the exact formula is

$$
\mathcal R_{\rm full}
=\frac{\mathcal R_{\rm good}}{p}
 \frac{1+r_C}{(1+r_A)(1+r_B)},
$$

where $p$ is eligibility probability and $r_A,r_B,r_C$ are the relative insertion-weighted bad-sector contributions. A three-atom example has $p\to1$, uniformly bounded $D$ and $\mathbb ED\to e^k>1$, but $\mathcal R_{\rm full}\sim4e^k(1-p)^2\to0$.

These formulas and the exact counterexample are in [AVERAGED_INSERTIONS.md](AVERAGED_INSERTIONS.md). They leave actual-Wilson covariance and tail estimates open.

## 3. Restricted boundary reweighting can preserve a normalized signal

Let $\mu$ have conditional independence across two complete temporal seams $B$, and define

$$
a_\mu(B)=\frac{\mathbb E_\mu[Q_R-Q_{2R}\mid B]}{|\kappa|},
\qquad \|a_\mu\|_2^2\le H(R).
$$

For a unit-bounded test $F$ in the opposite half, write $m_\rho=\mathbb E_\rho[F(Q_R-Q_{2R})]/|\kappa|$. For a boundary-only change $\nu=h(B)\mu$ that leaves both conditional halves unchanged and has finite $\chi^2$,

$$
|m_\nu-m_\mu|
\le\sqrt{H(R)}\,\sqrt{\chi^2(\nu_B\Vert\mu_B)}.
$$

If $h\propto e^r$ and $\operatorname{osc}r\le\omega$, the sharp likelihood bound is

$$
\chi^2\le\sinh^2(\omega/2).
$$

Thus this restricted comparison can work without an inverse $\kappa$ loss. Changing the target conditional law requires an additional normalized conditional-projection estimate.

The information in $B$ matters. Replacing the two seams by the entire block skeleton can increase the target projection norm, so the same $H(R)$ ceiling cannot be imported automatically. G4's global pressure bound also gives a displayed full-volume likelihood budget of order $a^{-4}\beta^{-11/80}$ at the largest allowed blocks, which grows on logarithmic refinement. This is insufficiency of that estimate, not a lower bound on the true error.

Full statements: [BOUNDARY_RECOUPLING.md](BOUNDARY_RECOUPLING.md). Exact source assessment: [G4_REVIEW.md](G4_REVIEW.md).

## 4. A sharp spectral comparison for the thermal ratio

For a positive compact transfer $K$, set

$$
\Gamma_n(K)=\frac{(\operatorname{Tr}K^n)^2}{\operatorname{Tr}K^{2n}},
\qquad \mathcal E_n(K)=\sqrt{\Gamma_n(K)}-1.
$$

If $K_0^n$ is nonzero and trace class and

$$
mK_0\preceq K_1\preceq MK_0,\qquad0<m\le M<\infty,
$$

then

$$
\boxed{\quad
(m/M)^n\mathcal E_n(K_0)
\le\mathcal E_n(K_1)
\le(M/m)^n\mathcal E_n(K_0).
\quad}
$$

The factor is sharp uniformly over reference purities in the general positive-transfer class. The proof uses min–max eigenvalue comparison and monotonicity of
$\|x\|_1-\|x\|_2$ for nonnegative sequences; it does not take powers in operator order.

For a bounded self-adjoint Hamiltonian perturbation, the factor becomes
$e^{T\operatorname{osc}(V)}$. A finite-transfer sandwich has the factor
$e^{n\operatorname{osc}(v)}$. These compare the spectra of the actual operator pairs under their respective hypotheses; they do not require the two spectra or eigenbases to coincide. Pointwise kernel ratios and small absolute operator norm do not imply the required relative form bound; an explicit positive two-state example demonstrates the failure.

A separate sharp thermal inequality is

$$
\operatorname{TV}\!\left(p,\frac{p^2}{\sum p^2}\right)
\le1-\sqrt{\sum p^2}.
$$

It gives the same differential comparison, with its trace/domain assumptions stated separately. The new sufficient ratio criterion is
$e^B(\sqrt{\Gamma_0}-1)<\sqrt2-1$ for a proved comparison budget $B$.

These results do not establish a uniform budget for the actual Wilson or QED problem. The physical clock, complete state space and positive trace remain required. Full proof: [PURITY_COMPARISON.md](PURITY_COMPARISON.md).

## 5. Common counterterms: the remaining question is narrower

A common scalar density cancels exactly in the two-period ratio; independently fitted scalar densities do not. A three-level heat-spectrum example makes both separately adjusted relative partition functions equal to one while the original target ratio is $7/3>2$. A bounded one-site field perturbation also changes the ratio, despite using the same field coefficient at both periods.

The inspected extraction rule itself introduces no extra volume obstruction. Matched integrated local kernels at each scale and matched terminal masses give the same bare mass. A weighted kernel-difference bound quantifies the alternative. Coordinate sign symmetries suffice for scalar mass on a rectangle; exchanging unequal axes is unnecessary.

An initially proposed two-terminal-cube obstruction was withdrawn after inspecting the buffer construction. The actual remaining comparison is the coherence of generated local kernels or a bound on their mismatch, together with terminal and physical-trace matching. No claim is made that the counterterms must differ.

See [COMMON_ACTION.md](COMMON_ACTION.md) and [EXTRACTED_COUNTERTERM.md](EXTRACTED_COUNTERTERM.md).

## Verification and continuation

All new mathematical conclusions here are analytical. The completed Wilson pilot, its production arrays and the completed PR53/PR56 controls were not reopened, replayed or retuned. Their unresolved population-calibration limitation is unchanged. Source-display exceptions and corrections are preserved in [VERIFICATION.md](VERIFICATION.md), with exact identities in the accompanying JSON records.

Seven hosted PCP/Qwen pairs and a separate native guest were observed live. This is not seven nested kernel VMs, and no uninterrupted-survival claim is made. No new research prompt was sent to the local Qwen workers for these proofs. Runtime evidence is separate from mathematical review.

The next specific estimates are the actual exterior insertion covariance/tilted covariance and weighted tails, or a valid comparison on the original two seams; and a common local-kernel construction supporting the same physical two-period trace. The fixed physical-$R$ original Wilson response remains open.
