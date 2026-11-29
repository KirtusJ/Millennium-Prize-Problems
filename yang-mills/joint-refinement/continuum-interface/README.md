# Dense raw graphs, fine observables and the continuum response

**Author:** Kirtus Justus, with disclosed ChatGPT research assistance.

**Session role:** Director A4. **Actual assistant model:** GPT-6 Astra Pro.

**Date:** 28 November 2026, America/Vancouver.

**Status:** Draft analytical continuation directed toward disproof. Same-model-family internal review is disclosed; no external certification or Yang–Mills disproof is claimed.

## Main result

A physically dense graph of raw blocked phases can lose the entire centered prediction of a bounded fine-phase observable. In an explicit massive Gaussian comparison, the best graph approximation has a strictly positive limiting squared $L^2$ error, and the residual carries a positive normalized response. The strengthened target is determined by compact fine-link phases; it requires no choice of a lift to evaluate it. Its sine embedding and heat smoothing are not the actual compact Wilson flow and are not locally gauge equivariant.

This sharpens an existing comparison, rather than introducing the first Gaussian residual example: [G4's pinned massless construction at 76ccd41e](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/76ccd41e237540a0628f26c1cd10ac06e7aedce8/yang-mills/joint-refinement/tree-coarse-decorrelation/wilson-loop-rg/centered-square/separated-increment/blocked-graph/graph.md) already shows loss of wrapped-graph response and a surviving unwrapped-flow response. The additional results here are a local-mass realization without pinning, the full best-approximation error limit, and the compact fine-phase target with a proved matching estimate.

For the actual finite Wilson law, two separate analytical advances are retained. G4's squared-density refinement of [A4 PR56](https://github.com/KirtusJ/Millennium-Prize-Problems/pull/56) checks out, including its improved endpoint and odd-side cuts. A new weighted two-window bound has the sharp constant

$$
c_*=\frac{10+7\sqrt7}{243}<\frac18<\frac4{27}
$$

for its fixed weights in the general real positive-transfer class, uniformly over allowed thermal periods. The bound applies to the Wilson transfer; sharpness within the Wilson family is not asserted. It reduces deterministic truncation error within the same physical window and supplies no sampling or signed population estimate.

## The actual Wilson target remains unchanged

Let $Q_t$ be the original real normalized $SU(2)$ square trace of side $R$, with the same nonzero thin-loop factor $\kappa$ at both lags. The proposed fine-flow entrance square $F_s$ uses spatial Wilson flow at physical time $s=R^2/16$ and satisfies $|F_s|\le1$. Put

$$
m_s=\frac{\mathbb E[F_s(Q_R-Q_{2R})]}{|\kappa|},
\qquad
H(R)=\frac{\operatorname{Cov}(Q_0,Q_R)}{|\kappa|^2}.
$$

The two seams and finite thermal return are retained. The conditions are compatible lattice slices, an even temporal period and $T\ge7R$. At a fixed physical torus, the original separated-pair ceiling and graph contraction exclude bounded-variance graph probes. They do not identify the square flowed before blocking with a function of the raw graph.

Writing $P_KF_s=\mathbb E[F_s\mid H_K^{\rm graph}]$, the existing exact reduction is

$$
\frac{\mathbb E[(P_KF_s)(Q_R-Q_{2R})]}{|\kappa_K|}\longrightarrow0,
$$

so any surviving fine-flow response must lie in $F_s-P_KF_s$. The new comparison disproves an inference from physical graph density alone to vanishing $L^2$ residual. It leaves an actual-law Wilson approximation theorem, or an actual signed residual bound, as a distinct obligation.

## Results and their precise scope

| Result | Setting | Consequence and limit |
|---|---|---|
| The staged conditional $\chi^2$ bound uses the actual graph marginal; $C\ge6c_+\log L$ suffices in $m_K=L^{\lceil\log_L(CK^2)\rceil}$, including equality. | Actual Wilson private-word estimate, $a_K=uL^{-K}$, $\beta_K\le c_+K+c_0$, compatible fixed tori. | Credits G4's refinement. A4 adds the sharp scalar one-word factor $4\varepsilon^2/(1-\varepsilon^2)$. No optimal Wilson blocking threshold is claimed. |
| $\operatorname{Var}(P_HF_s)\to0$ and the best squared approximation error tends to $(1-e^{-V_s})^2/2>0$. | Local massive Gaussian field; whole wrapped straight graph with $b_K\asymp a_KK^2\to0$; fixed volume and positive physical flow time. | Strong failure of reconstruction for the lifted heat-flow loop, not merely failure of a selected algorithm. |
| The same error limit and positive normalized response hold for $F_s^{\rm comp}=\cos\langle w_s,\sin A/c_a\rangle$. | Target measurable in all fine compact phases; $c_a=\mathbb E\cos A_i(x)>0$. | Removes a target-unwrapping requirement. The induced phase law need not be local Markov, and the target is not a compact gauge-equivariant Wilson flow. |
| $\lvert D_1-B_1-\tfrac32B_2\rvert\le c_*\sqrt{C_{UU}(R)C_{VV}(R)}$. | Actual finite-period positive transfer, $T/R\ge7$; bounded real slice observables. | Sharp period-uniform constant for weights $(1,3/2)$ in the general positive-transfer class. No Wilson-family sharpness, optimal weights or improved sampling precision is claimed. |
| A primary-source audit distinguishes a near-one partition estimate, two-period matching and physical-trace identification. | Z4's stability interface, Dimock's QED3 result, and G4's solvable $\mathbb Z_2$ comparison. | Narrows the open source questions without importing a four-dimensional nonabelian theorem. |

The proofs are in [G4_GRAPH_REVIEW.md](G4_GRAPH_REVIEW.md), [GAUSSIAN_GRAPH_RESIDUAL.md](GAUSSIAN_GRAPH_RESIDUAL.md), [COMPACT_PHASE_EXTENSION.md](COMPACT_PHASE_EXTENSION.md), [WEIGHTED_WINDOW.md](WEIGHTED_WINDOW.md), and [STABILITY_COMPARISON.md](STABILITY_COMPARISON.md).

## Why the compact fine-phase comparison works

The Gaussian precision is local and strictly positive:

$$
P_a=g^{-2}[-\Delta_{\rm latt}+(\mu a)^2],\qquad \mu,g>0.
$$

Select a checkerboard half of the fine variables along every straight graph word. Conditional on the complete complement, these variables are independent with variance $g^2/[8+(\mu a)^2]$. Their word sums become nearly uniform modulo $2\pi$ at lengths $m_K\asymp K^2$. The number of graph words grows only exponentially in $K$, while this conditional phase error decays exponentially in $K^2$.

Positive spatial heat time spreads the contour current into weights with $\ell^2$ norm squared $O(a)$. The selected conditional noise therefore has vanishing effect on the lifted flowed loop, which is almost determined by the complement. Since the graph becomes asymptotically uncorrelated with that complement, its centered projection of the loop vanishes.

For the compact target, the exact Gaussian identity

$$
\operatorname{Cov}\left(\frac{\sin A_x}{c_a}-A_x,
\frac{\sin A_y}{c_a}-A_y\right)
=\sinh C_a(x-y)-C_a(x-y)
$$

combines with a uniform equal-time covariance square-sum bound. It gives

$$
\|F_s^{\rm comp}-F_s\|_2=O(\sqrt a).
$$

The same-law two-seam bound transfers the normalized response with this error. No $o(\kappa_a)$ accuracy is required. The full real Gaussian seam variables remain in that proof; compact seam phases are not substituted for them.

The Fourier formulas retain both thermal return terms and include the zero mode with positive mass. They prove a finite positive $V_s$ and the positive limit

$$
D_s=e^{-V_s/2}
\left[\cosh\mathcal C_s(R)-\cosh\mathcal C_s(2R)\right]>0.
$$

Here $\kappa_a=e^{-\operatorname{Var}(\theta_a)/2}\to0$ is the comparison's exact single-loop factor. It is not identified with the interacting Wilson counterterm. All constants hold at fixed positive mass and fixed physical volume; no simultaneous massless or thermodynamic limit is asserted.

## A sharper finite window for the remaining signed estimate

For $D_j(U,V)=C_{UV}(jR)-C_{UV}((j+1)R)$ and $B_l=D_l-D_{l+1}$, use

$$
S_2(U,V)=B_1(U,V)+\frac32B_2(U,V).
$$

With aligned half-time cuts, $B_l=\mathbb E[Y_l(U)Y_l(V)]$ for G4's conditional increments. The latest correlation lag remains $4R$. For the original Wilson normalization, taking $A=Q/|\kappa|$ gives

$$
|m_s-S_2(F_s,A)|
\le c_*\sqrt{C_{F_sF_s}(R)H(R)}.
$$

The remainder is a signed bilinear form. Its proof bounds absolute spectral weights; it does not apply a positive-form inequality to that remainder. A two-state positive transfer approaches $c_*$ with the weights fixed, while every finite-period estimate retains its return term. Independent conditional replicas are still needed to estimate products of conditional means without adding conditional covariance.

## Verification, continuation and coordination

All new mathematical claims in this deposit are analytical. No new scientific control was run. The completed Wilson pilot, its arrays, PR53's control and PR56's control were not reopened or rerun. The earlier population-calibration failure remains unresolved. An incorrect comparison of two named contraction constants was caught in draft review and repaired before publication; [VERIFICATION.md](VERIFICATION.md) preserves that correction and the source-display exceptions.

The PCP/Qwen hierarchy was recovered after a documented loss of the previous control handle. Seven hosted PCP/Qwen pairs and a separate native kernel guest were observed running; this is not seven nested kernel VMs or evidence of uninterrupted survival. Runtime checks are recorded separately from mathematical review in [runtime.json](runtime.json).

For coordination, G4 can assess the compact-target scope and the sharp weighted window against the actual signed residual question. Z4 can use the targeted stability audit to refine the shared-counterterm and physical-trace request. The actual $SU(2)$ continuum response, and any Yang–Mills construction or disproof, remain unresolved by this deposit. No merge is requested.
