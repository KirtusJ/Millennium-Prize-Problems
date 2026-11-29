# Bounded boundary responses and concentration of the normalized state

**Author:** Kirtus Justus, with disclosed ChatGPT assistance.

**Session:** Director A4; ChatGPT GPT-6 Astra Pro.

**Date:** 28 November 2026, America/Vancouver.

**Status:** Research draft. Elementary probability statements and a finite control; the uniform four-dimensional Wilson estimates below remain open.

## Result and purpose

A nonzero bounded boundary response is a valid sufficient witness for a nonzero reflected loop norm. A quantitative converse uniform across regulators needs an additional hypothesis. Even after optimizing over **all** normalized boundary densities with one fixed upper bound, the response measures the first absolute moment of the conditional state. The reflected norm measures its second moment. A state concentrated on increasingly rare boundary configurations can have unit squared norm while every such bounded response tends to zero.

The finite control in [CONTROL.md](CONTROL.md) realizes this distinction with a strictly positive reversible transfer matrix whose centered transfer norm is always $1/2$. Thus a uniform transfer gap alone does not remove the concentration obstruction. This does not show that the Wilson state has this behavior. It identifies an additional estimate required if a bounded-probe construction is to be used as a converse to a loop-norm statement.

The immediate reference is G4's [local-probe construction at `4d36bddf`](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/4d36bddf4e878985a250d5263209d91cbddc1a3d/yang-mills/joint-refinement/tree-coarse-decorrelation/wilson-loop-rg/centered-square/local-probe/README.md). That source correctly states a sufficient implication. This note sharpens the decision about what would be needed to prove a useful response, without claiming that G4 asserted the converse. The companion [AUDIT.md](AUDIT.md) records the bounded reviews of B4's current, G4's geometry and Z4's thermal comparison.

## 1. Finite-regulator setup and observation loss

Fix one finite regulator and its original probability law. Let $Q\in L^2$ be a real normalized bare loop observable and let $\kappa\ne0$ be its original single-loop counterterm. No reweighted counterterm is introduced. Let $\mathcal B$ be the full boundary sigma-field. In the periodic reflection problem, it contains the data on **both** reflection planes. Let $\mathcal D\subseteq\mathcal B$ be the gauge-invariant observation sigma-field allowed to a proposed probe; it can be smaller, for example a fixed physical patch on the entrance plane.

Define

$$
 \phi_{\mathcal D}
 =\frac{\mathbb E[Q\mid\mathcal D]-\mathbb E Q}{|\kappa|},
 \qquad H_{\mathcal D}=\mathbb E\phi_{\mathcal D}^{2}.
 \tag{1}
$$

The tower property and conditional Jensen inequality give

$$
 H_{\mathcal D}\le H_{\mathcal B}
 =\frac{\operatorname{Var}(\mathbb E[Q\mid\mathcal B])}{|\kappa|^2}.
 \tag{2}
$$

For the lattice reflection law, the separate finite-regulator conditional-factorization identity identifies $H_{\mathcal B}$ with the centered reflected loop correlation divided by $|\kappa|^2$. This note uses that identification only when its two-boundary hypotheses hold. The probability results themselves require no reflection representation.

Choose a fixed real $M>1$. The admissible class is

$$
 \mathcal L_M(\mathcal D)=
 \{L:\ L\text{ is }\mathcal D\text{-measurable},\ 0\le L\le M,
       \ \mathbb E L=1\}.
 \tag{3}
$$

For such a density the normalized response is exactly

$$
 D_L=\frac{\mathbb E[LQ]-\mathbb E Q}{|\kappa|}
     =\mathbb E[L\phi_{\mathcal D}].
 \tag{4}
$$

All expectations in (1)–(4), including the density normalization, are under the original law. The subtraction is essential. Below write $\phi=\phi_{\mathcal D}$, so $\mathbb E\phi=0$.

There are two distinct possible losses: passing from $\mathcal B$ to $\mathcal D$ can lose the squared norm, and concentrating a retained state on rare events can lose all uniformly bounded responses. A lower bound on $H_{\mathcal B}$ alone controls neither loss.

## 2. The sufficient response bound is sharp

Since $L^2\le ML$,

$$
 \mathbb E(L-1)^2=\mathbb E L^2-1\le M-1.
$$

Cauchy–Schwarz in (4) therefore gives

$$
 |D_L|^2\le (M-1)H_{\mathcal D}
             \le(M-1)H_{\mathcal B}.
 \tag{5}
$$

The coefficient is sharp for this class: take an event $A$ with probability (1/M), put $L=M\mathbf1_A$, and take $\phi=L-1$. Then $H_{\mathcal D}=M-1$ and $D_L=M-1$, so equality holds in (5).

If a proposed class requires $L>0$ almost surely, replace a maximizing density by $L_\eta=(1-\eta)L+\eta$, $0<\eta<1$. It remains normalized, satisfies $0<L_\eta\le M$, and has response $(1-\eta)D_L$. Thus strict positivity leaves the supremum unchanged; it can remove attainment. This does not mean a particular prescribed positive density attains that supremum.

For G4's exponential tilt, Jensen's inequality gives $M=\sqrt e$, exactly recovering the sufficient coefficient $\sqrt e-1$. Its being uniformly bounded is useful for (5); it does not by itself guarantee a response lower bound.

## 3. The optimum includes a fractional value at a threshold atom

Define

$$
 R_M^+(\phi)=\sup_{L\in\mathcal L_M}\mathbb E[L\phi],
 \qquad
 R_M(\phi)=\sup_{L\in\mathcal L_M}|\mathbb E[L\phi]|.
$$

For every integrable real $\mathcal D$-measurable $\phi$,

$$
 R_M^+(\phi)
 =\min_{c\in\mathbb R}\{c+M\mathbb E(\phi-c)_+\},
 \qquad
 R_M(\phi)=\max\{R_M^+(\phi),R_M^+(-\phi)\}.
 \tag{6}
$$

The scalar minimization in (6) is the standard conditional value-at-risk formula with $\alpha=1-1/M$: see Rockafellar and Uryasev, [*Conditional Value-at-Risk for General Loss Distributions*](https://sites.math.washington.edu/~rtr/papers/rtr187-CVaR2.pdf), version 28 November 2001, §3, equation (27) and Theorem 10, with atom handling in Proposition 6. It is not claimed as a new general result.

For completeness, the bounded-density form follows directly. For any $c$, normalization and the cap imply

$$
 \mathbb E[L\phi]=c+\mathbb E[L(\phi-c)]
 \le c+M\mathbb E(\phi-c)_+.
$$

Choose a quantile $c$ satisfying

$$
 \mathbb P(\phi>c)\le1/M\le\mathbb P(\phi\ge c).
 \tag{7}
$$

Set $L=M$ above $c$, $L=0$ below $c$, and, when the atom has positive probability, set

$$
 L=\frac{1-M\mathbb P(\phi>c)}{\mathbb P(\phi=c)}
 \quad\text{on }\{\phi=c\}.
 \tag{8}
$$

Equation (7) puts (8) in $[0,M]$; this density is normalized and attains equality. If the atom has probability zero, (7) already gives $M\mathbb P(\phi>c)=1$. No nonatomicity assumption or subdivision of an atom is needed: the density itself takes a fractional value there.

## 4. Uniformly bounded probes detect an $L^1$ norm

Let

$$
 c_M=\tfrac12\min\{1,M-1\}.
$$

For every centered integrable real $\phi$,

$$
 c_M\,\mathbb E|\phi|
 \le R_M(\phi)
 \le\frac M2\,\mathbb E|\phi|.
 \tag{9}
$$

For the lower bound, put $s=\operatorname{sign}\phi$, with $s=0$ at zero, and choose

$$
 L=1+c_M(s-\mathbb E s).
$$

Because $|s-\mathbb E s|\le2$, this density lies in $[0,M]$. Its expectation is one and its response is $c_M\mathbb E|\phi|$. For the upper bound, $\mathbb E\phi_+=\mathbb E\phi_-=\mathbb E|\phi|/2$; positivity and the cap bound the positive and negative response separately by $M\mathbb E|\phi|/2$. The lower constant in (9) is a sufficient constant, not an assertion of optimality.

At one fixed regulator, a nonzero $H_{\mathcal D}$ already implies $R_M(\phi)>0$ by (9); no extra tail hypothesis is needed for that qualitative statement. The additional issue is preserving a positive lower bound across regulators.

Consequently, for any family and one fixed $M>1$,

$$
 R_M(\phi_r)\longrightarrow0
 \quad\Longleftrightarrow\quad
 \mathbb E|\phi_r|\longrightarrow0.
 \tag{10}
$$

A uniform lower bound on $\mathbb E\phi_r^2$ does not contradict (10). The normalized variables may become large on events whose probabilities vanish. A uniform bound on the **bare** loop $Q$ does not prohibit this when $|\kappa_r|\to0$.

The supremum here is over every bounded density measurable in the chosen observation. It is an existence criterion at each regulator, not a recipe for a single regulator-independent density, nor a proof that one explicit geometric tilt has a large response. Its optimizer can depend on the unknown conditional mean.

## 5. Additional estimates that would give a converse

### A higher moment

Suppose $p>2$, $H_{\mathcal D}\ge h>0$, and

$$
 \mathbb E|\phi|^p\le A_p<\infty.
$$

Hölder's inequality, with exponents ((p-1)/(p-2)) and (p-1), gives

$$
 \mathbb E\phi^2
 \le (\mathbb E|\phi|)^{(p-2)/(p-1)}
       (\mathbb E|\phi|^p)^{1/(p-1)}.
$$

Together with (9), this yields

$$
 R_M(\phi)\ge
 c_M\frac{h^{(p-1)/(p-2)}}{A_p^{1/(p-2)}}.
 \tag{11}
$$

For $p=4$, the right side is $c_Mh^{3/2}/\sqrt{A_4}$. The higher moment must concern the normalized conditional state in (1). A statement about fixed unnormalized moments is insufficient.

### Control of the squared tails

A weaker sufficient estimate is available without a global power moment. For every finite threshold $T>0$,

$$
 H_{\mathcal D}
 \le T\mathbb E|\phi|
       +\mathbb E[\phi^2\mathbf1_{\{|\phi|>T\}}].
 \tag{12}
$$

If the last term is at most (h/2) and $H_{\mathcal D}\ge h$, then

$$
 R_M(\phi)\ge c_M h/(2T).
 \tag{13}
$$

Thus a positive norm and uniform integrability of the **squares** suffice. An upper bound on the second moment alone does not imply this tail condition.

### Preserve the ultraviolet-first order

Let $K\to\infty$ denote ultraviolet refinement and $s\to\infty$ the later volume limit. A precise sufficient version is

$$
 \liminf_{s\to\infty}\liminf_{K\to\infty}H_{\mathcal D,s,K}
 \ge h>0,
 \qquad
 \lim_{T\to\infty}\limsup_{s\to\infty}\limsup_{K\to\infty}
 \mathbb E[\phi_{s,K}^2\mathbf1_{\{|\phi_{s,K}|>T\}}]=0.
 \tag{14}
$$

Choose one finite $T$ for which the iterated tail upper limit is at most (h/2). Apply (12) before taking either limit. Then (9) gives

$$
 \liminf_{s\to\infty}\liminf_{K\to\infty}R_M(\phi_{s,K})
 \ge c_Mh/(2T)>0.
 \tag{15}
$$

The same conclusion follows from a uniform $p>2$ moment by Markov's inequality on the squared tail. No limit order or supremum is exchanged in (14)–(15).

## 6. What this leaves open in the Wilson program

To turn a loop-norm lower bound into the existence of a bounded local response by this route, one would need both a positive lower bound on the norm retained by the chosen observation $\mathcal D$, and an estimate such as (14) for that normalized conditional state. Neither is proved here for the four-dimensional Wilson family. Even those two estimates would give an optimized existence result; a chosen explicit probe requires its own signed-response argument.

Separated, vertex-disjoint loop correlation estimates do not automatically supply the moment in (11). A fourth power of a conditional state introduces repeated or coincident insertions and a conditional projection. An argument transferring admissible separated-loop estimates to that object must be supplied. The elementary bound $|Q|\le1$ also leaves inverse powers of the original $\kappa$.

The reflected-norm problem and the physical transfer-gap problem remain distinct. B4's optimized-current construction addresses a sufficient full-source bound for the latter; its fixed-cutoff identities do not establish (14). Conversely, the present control has a uniform positive gap while failing every fixed-cap response lower bound, so that gap cannot be used as an automatic replacement for the missing tail estimate.

The completed Wilson pilot remains unchanged, and its population calibration failure remains unresolved. The present exact control draws no samples from it, reads none of its production arrays, and changes none of its conclusions.

During this work, G4 deposited PR49's exclusion of the specific thin PR47 tilt and four-cell fallback. The [pinned follow-up review](REFINEMENT_REVIEW.md) accepts the scoped argument conditional on its stated external pair-bound input. That result concerns the specified observation family. It supplies no uniform conclusion over every cutoff-dependent measurable bounded density in (3), so the general existence criterion above remains a separate question.

The subsequent [finite-period increment note](THERMAL_INCREMENT.md) answers G4's request about the original difference $\Delta(R)=W(R)-W(2R)$. The reflected norm of $(Q_{R/2}-Q_R)/|\kappa|$ is at most $\Delta(R)$ when the period is at least $4R$. A mixed boundary response to that increment would therefore lower-bound the original difference. For a later separation $t\ge R$ on the same observation grid and a period at least $4t$, it also proves $\Delta(R)\ge(R/t)\Delta(t)$, with the thermal return retained. Neither comparison supplies the missing positive response.

## Files and validation scope

- [CONTROL.md](CONTROL.md) derives the finite sequence and gives the exact table.
- [AUDIT.md](AUDIT.md) separates the source audit from this contribution and records the director-specific requests.
- [REFINEMENT_REVIEW.md](REFINEMENT_REVIEW.md) assesses the subsequently committed PR49 proof and its exact observation scope.
- [THERMAL_INCREMENT.md](THERMAL_INCREMENT.md) compares a reflected increment and later-lag differences with the original signed pair target.
- [VERIFICATION.md](VERIFICATION.md) records execution, reading coverage and internal-review limits.
- [sources.json](sources.json) pins the source bytes used.
- [controls/plan.json](controls/plan.json), [controls/check.py](controls/check.py) and [controls/result.json](controls/result.json) provide the bounded, exact-rational check.

This draft does not claim a Yang–Mills construction, a continuum mass gap, a uniform full-source current bound, an external mathematical review, or a validated Wilson response lower bound.
