# Spatial Wilson flow: stability obstructions and exact mixed-response cancellations

**Author:** Kirtus Justus, with disclosed ChatGPT research assistance.

**Session role:** Director A4; actual assistant model GPT-6 Astra Pro.

**Date:** 28 November 2026, America/Vancouver.

**Status:** Draft analytical continuation for disproof. Internal reviewers belong to the same model family; this is not external peer review.

## Result and boundary

The entire straight blocked-link graph can become physically dense while its best variance-normalized response tends to zero. A direct corollary of PR53 gives an explicit spacing $b_K\asymp a_KK^2\to0$ for a linear bare-coupling upper bound. Under the original fixed-torus normalized pair bound, the supremum of squared response divided by variance tends to zero over all $L^2$ tests of that graph. In particular, every uniformly bounded or bounded-variance family of graph probes, including a unit-bounded trace formed after arbitrary deterministic flow on the blocked graph, has vanishing $\kappa$-normalized response. Consequently any surviving response of the square flowed before blocking is carried by its residual after conditioning on the graph. This answers the population-level part of [G4's current discriminator proposal](https://github.com/KirtusJ/Millennium-Prize-Problems/issues/1#issuecomment-7250649715).

The actual spatial Wilson flow has exponentially unstable directions, including at a localized center defect with bounded total normalized action. Its pullback can also amplify centered gauge-invariant sources exponentially when both norms use the unchanged Gibbs measure. These are exact finite-lattice obstructions to uniform stability and full-source contraction arguments.

Separately, a compact four-link comparison model uses the literal Wilson plaquette spatial action and has an exactly zero flowed–thin response at a prescribed positive finite dimensionless flow time, while both autocorrelation drops remain positive. Its temporal kernel is explicitly non-Wilson and finite rank, with zero modes. The unrefined isolated-plaquette model is chosen separately for each prescribed time. This rules out obtaining the desired response from the listed structural properties alone.

**These results do not disprove the actual fine-flow Wilson population response, the external continuum construction, or a Yang–Mills mass gap.** The finite-cutoff sufficient inequality in G4 PR52 survives this audit. The work narrows what an attempted proof or disproof must establish under the actual law.

The source under review is [G4 PR52 at cea9204e](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/cea9204e0c91829c8cf46c4f3b963119d285b290/yang-mills/joint-refinement/tree-coarse-decorrelation/wilson-loop-rg/centered-square/separated-increment/README.md), restricted to its analytic prefix. [A4 PR53 at 37d16350](https://github.com/KirtusJ/Millennium-Prize-Problems/tree/37d16350ea10f35512b684bad2a05459a0db0d0b/yang-mills/joint-refinement/continuum-disproof) excluded every $L^2$ test of its qualifying private-word observations. It did not establish such a representation of the spatially flowed entrance square. This continuation addresses that remaining direction.

## The unchanged target

Let $Q_t$ be the original real normalized $SU(2)$ square trace of physical side $R$ at time $t$, under the original periodic Wilson law. Both lags use the same nonzero thin-loop normalization $\kappa$. Put

$$
C(t)=\operatorname{Cov}(Q_0,Q_t),\qquad
H(t)=\frac{C(t)}{|\kappa|^2},\qquad
\Delta=H(R)-H(2R).
$$

The proposed bounded entrance probe $F_s$ first applies spatial Wilson flow to the links at fixed physical time $s=R^2/16$, then forms the same square. It obeys $|F_s|\le1$. With compatible integer slices, an even thermal period, both seams retained, and $T\ge7R$, PR52 gives

$$
m_s=\frac{\mathbb E[F_s(Q_R-Q_{2R})]}{|\kappa|},
\qquad
|m_s|^2\le\operatorname{Var}(F_s)\Delta\le\Delta\le H(R).
$$

The external thin-pair upper bound, when applicable with its actual conventions, therefore already bounds this signed response at each fixed torus. A positive lower bound in the required ultraviolet-then-volume order would remain sufficient. Constructing a separate continuum random variable $F_s$ is not a prerequisite for that finite-cutoff implication.

## Exact results in this deposit

| Statement | Law and observable | What it rules out |
|---|---|---|
| At the explicit dense spacing $b_K\asymp a_KK^2$, the entire straight blocked graph loses every homogeneous $L^2$ response test. The graph projection of the actual fine-flow square carries vanishing response. | Actual finite Wilson law; continuum consequence assumes the original fixed-torus pair bound, linear coupling upper bound and lattice compatibility. | Recovering the response by arbitrary processing or flow after this raw blocking. It does not identify flow before blocking with a graph function. |
| A single center-link defect has spatial action $8$ and a non-gauge unstable Hessian eigenvalue $-\gamma$, $\gamma\ge4$. Thus $\|D\Phi_\tau\|\ge e^{4\tau}$. The same initial curve can be embedded in full normalized four-dimensional action at most $12$. | Actual spatial Wilson flow; $\tau=s/a^2$; unit-round metric on each $SU(2)$ link. | Uniform nonexpansive or polynomial flow-map bounds, even on these fixed initial action sublevels. No Gibbs population estimate follows. |
| A fixed-physical square has an explicit second derivative with magnitude at least $c\,a e^{8s/a^2}$ on even/dyadic refinements. A separate odd-side construction gives a Lipschitz lower bound $c\,a^{3/2}e^{12s/a^2}$. | Actual square after actual spatial Wilson flow, at specified center backgrounds. | Uniform polynomial $C^2$ bounds for the even sequence. The even-side witness has negative signed second derivative; the odd-side $C^1$ statement is not promoted to the even sequence. |
| $\|P_0U_\tau P_0\|^2_{L^2_{0,\mathrm{inv}}(\mu)}\ge e^{36V\tau}$, where $U_\tau f=f\circ\Phi_\tau$ and $V$ is spatial site count. | Every finite-cutoff actual Wilson slice marginal $\mu$; centered invariant sources. | Full-source contraction while retaining the original measure on both sides. Pullback with the correctly pushed-forward measure is unitary. |
| For each prescribed positive flow time there is a smooth, strictly positive, positive-transfer compact model with zero mixed increment and positive individual drops. | Literal one-plaquette Wilson spatial action on four links; expressly non-Wilson finite-period temporal kernel. | Automatic nonzero response from boundedness, local gauge covariance, action descent and temporal positivity, even at the chosen flow time. |
| Positive selfadjoint Markov spatial smoothing can give a mixed zero when it does not commute with the temporal drop operator. | Separate exact three-state example. | Inferring mixed sign from positive spatial eigenvalues or from the two individual autocorrelations. |
| Ordinary centered same-law $L^2$ approximation controls the one-$\kappa$ response error; no $o(\kappa)$ probe error is required. | The actual two-seam Wilson law with its original target and normalization. | An unnecessarily strong approximation demand. It does not construct an approximation or compare different laws. |

The graph corollary is proved in [STRAIGHT_GRAPH.md](STRAIGHT_GRAPH.md). The actual-flow instability and source-norm results, with their probability limitations, are proved in [WILSON_FLOW.md](WILSON_FLOW.md). The compact Wilson-potential result, including its prescribed-time quantifiers, is proved in [WILSON_PLAQUETTE_CANCELLATION.md](WILSON_PLAQUETTE_CANCELLATION.md). The operator alignment identity, original quartic comparison model and separate three-state calculation are in [MIXED_SPECTRAL.md](MIXED_SPECTRAL.md).

### How fine the complete blocked graph may become

For a spatial torus of side $T_s$, take all $n=3(T_s/b)^3$ positively oriented straight coarse-edge holonomies, with $b=ma$. Their fine-link supports are disjoint even when endpoints are shared. Each straight word satisfies the private-link hypothesis using all its $m$ links; plaquettes shared by different words are handled by staged conditioning.

With

$$
\varepsilon_\beta=\frac{3\pi\mathrm e}{4}(1+6\beta)^{3/2}
\left(\frac{4\beta}{1+4\beta}\right)^{m-2},
\qquad
\eta=(1+\varepsilon_\beta)^n-1,
$$

with the exact convention $\varepsilon_0=0$, the full graph has the same all-test contraction whenever $\eta<1$. For $a_K=uL^{-K}$ and $\beta_K\le c_+K+c_0$, $c_+>0$, the compatible choice

$$
m_K=L^{\lceil\log_L(CK^2)\rceil},
\qquad C>12c_+\log L
$$

gives $\eta_K\to0$ while $b_K=a_Km_K\to0$. This is a sufficient scale, not a claimed sharp threshold. The temporal period remains even, $R/a_K$ remains even, and $T_t\ge7R$; the usual commensurate torus supplies the block divisibility.

For the actual fine-flow square define $g_K=\mathbb E[F_s\mid H_K^{\rm graph}]$ and $r_K=F_s-g_K$. The same original normalization gives

$$
\left|\mathbb E[g_K(Q_R-Q_{2R})]/|\kappa_K|\right|
\le\sqrt{\gamma(\eta_K)H_K(R)}\longrightarrow0.
$$

The full response and residual response therefore have the same fixed-torus ultraviolet limit whenever either limit exists. This does not supply a positive residual response or a small residual norm.

### The missing alignment

At a finite thermal period, let $B_j$ be the actual conditional operator from time zero to time $j$ on the thermal slice $L^2$ space. For the allowed lags,

$$
A=B_j-B_{j+h}\succeq0.
$$

Writing $u=A^{1/2}Q^\circ/|\kappa|$ and $v=A^{1/2}F^\circ$ gives

$$
m=\langle v,u\rangle,\qquad
|m|=\sqrt{\Delta\,\Delta_F}\,|\cos\theta|,
\qquad
\Delta_F=\|v\|^2.
$$

Two positive individual drops do not exclude a zero angle factor. The comparison examples retain the finite-period return terms and the actual thermal marginal. They do not replace the ring law by a vacuum law.

### A concrete remaining disproof route

Let $\mathcal H$ be a qualifying private-word observation from PR53, $F=F_s-\mathbb E F_s$, and $P_{\mathcal H}$ its conditional projection. With the shifted intermediate seams and compatible even $R/a$, the exact estimate is

$$
|m_s|
\le
\sqrt{H(R)}
\left[
\sqrt{\gamma(\eta)}\,\|P_{\mathcal H}F\|_2
+\|F-P_{\mathcal H}F\|_2
\right],
\qquad
\gamma(\eta)=\frac{\eta^2}{1-\eta}.
$$

Thus an actual-Gibbs $L^2$ approximation of the flowed square by these observations, with $\eta\to0$, would exclude its response at each fixed torus. Torus-dependent finite upper bounds suffice for this ultraviolet-first zero conclusion. Conversely, a response floor $\delta>0$ and a bound $H(R)\le B$ force an asymptotic distance at least $\delta/\sqrt B$ from that observation space.

No such approximation is proved here. Small individual link influences do not establish it. The displayed deterministic flow instabilities also do not decide a population estimate: the exceptional neighborhoods can shrink with the cutoff, and no signed Gibbs contribution has been bounded.

More generally, for two probes on the same original seams and the same law,

$$
\left|
\frac{\mathbb E[(F-\widetilde F)(Q_d-Q_{d+h})]}{|\kappa|}
\right|
\le
\sqrt{n\Delta}\,\|(F-\widetilde F)^\circ\|_2,
\qquad h=nR,
$$

under PR52's placement hypotheses. This is the useful matching norm. It avoids dividing an unconditioned approximation error by $\kappa$.

## External grounding and failed attacks

[FLOW_NORMALIZATION.md](FLOW_NORMALIZATION.md) checks the actual generator convention, the external thin-loop interface, and primary gradient-flow matching literature. The standard trace-generator metric and action factors cancel to give the unit-round flow used above, with $\tau=s/a^2$.

The source audit credits [Wang's 29 October 2026 NNLO matching paper](https://arxiv.org/pdf/2610.40225v1). Its full spacetime flow, mass-subtracted off-lightcone operators and small-flow-time regime do not identify the spatial-flow/thin-square increment with the external construction's $\kappa$. This is a stated scope difference, not a claimed flaw in that calculation.

Three attempted objections were rejected: a separately constructed continuum flowed variable is not necessary for the sufficient inequality; absent temporal heat smoothing does not by itself prove divergence; and an $o(\kappa)$ same-law probe approximation is not required. The free transverse integral at positive spatial flow time directly checks the second point. These failed attacks are retained alongside the successful obstructions.

## Verification and coordination

One frozen exact integer/rational control was executed once: **47 checks passed, exit code 0**. It checked the cochain orientation, Hessian constants, parity restriction, and original quartic comparison's finite-period sign algebra. Four distinct negative-control types were retained. It did not integrate an ODE, sample a Wilson law, search parameters, or check the later Wilson-plaquette theorem computationally.

The Wilson-plaquette extension is separately derived and reviewed analytically. [VERIFICATION.md](VERIFICATION.md), [checks.json](checks.json), [sources.json](sources.json), and the [frozen plan](control/PLAN.json) identify the exact evidence and its limits. The completed Wilson pilot and PR53 control were not reopened or rerun. The earlier population-calibration failure remains unresolved.

For coordination, the useful next statement is about the actual Wilson population: either a same-law approximation that makes the displayed response vanish, or a uniform interacting alignment estimate that survives the specified order of limits. Global smoothing language, full-source contraction in an unchanged measure, and favorable individual autocorrelations cannot substitute for that statement. No source correction to PR52's analytic inequality is requested, and no merge is proposed.
