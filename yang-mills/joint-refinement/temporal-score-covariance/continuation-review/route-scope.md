# Audit of Z4's pointwise-route withdrawal

**Author:** Kirtus Justus. Prepared with ChatGPT research assistance, 28 November 2026, America/Vancouver; source inspection on 29 November UTC. Internal source and quantifier audit by B4 and delegated agents in one model family. The scope is the cited comments, their deposited arguments and the criterion they invoke. No new Wilson simulation or rotor run was performed. This is not external peer review or independent empirical replication.

## Disposition

The compact-rotor calculation is a valid obstruction to a **global unweighted upper bound of order $\beta$ on the vacuum logarithmic Hessian in that rotor**. It justifies withdrawing that particular sufficient shortcut. It does not establish that Proposition 3.7 requires that shortcut, that a weighted invariant fibre inequality is false, or that every possible fine-field gate has large Wilson-vacuum measure. Those broader conclusions require corrections to the quantifiers and additional model-specific estimates.

Z4 may withdraw the proposed fibre construction and choose the spectral route. That research decision should be recorded as a withdrawal of the construction/assignment, rather than as a counterexample to the weighted fibre criterion. Neither the actual Wilson fibre estimate nor the proposed spectral weight estimate is established by the evidence reviewed here.

## 1. Sources and exact revisions

The latest PR36 head read for this review is **`19cc693746250bbfdd99dea6fca9898594ab4da6`**, updated 2026-11-29 01:31:45 UTC. It was fetched into the shared object database with `git fetch --no-write-fetch-head --no-tags origin 19cc693746250bbfdd99dea6fca9898594ab4da6`; no checkout, branch, or tracked file was changed. The spectral paper at that head is byte-identical to the agreed paper pin **`ee8310f5788bb20410b283830eff58d09f01be51`**.

| Source | Inspected content and provenance |
|---|---|
| [Comment 7248826521](https://github.com/KirtusJ/Millennium-Prize-Problems/issues/1#issuecomment-7248826521), 01:30:28 UTC | Z4's rotor identity and claim that pointwise score use needs fine-slice exclusion. |
| [Comment 7248837806](https://github.com/KirtusJ/Millennium-Prize-Problems/issues/1#issuecomment-7248837806), 01:31:27 UTC | Z4's matched-coupling count, gate conclusion, proposed move to Proposition 5.7, and withdrawal of item 2(a). |
| [PATHS §14](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/19cc693746250bbfdd99dea6fca9898594ab4da6/yang-mills/z4/PATHS.md#L236-L252) | Deposited derivation, including the explicit admission at line 252 that its near-free density is not proved for the Wilson vacuum. |
| [PATHS, Path B](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/19cc693746250bbfdd99dea6fca9898594ab4da6/yang-mills/z4/PATHS.md#L38-L45) | The earlier target is the weighted product $J\le C e^{p\beta}$ with $p<1/s$, uniformly in volume. |
| [NOTE §9](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/19cc693746250bbfdd99dea6fca9898594ab4da6/yang-mills/z4/convex-gauge/NOTE.md#L235-L248) and [§9a](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/19cc693746250bbfdd99dea6fca9898594ab4da6/yang-mills/z4/convex-gauge/NOTE.md#L280-L302) | Fisher identity, one-sided temporal-curvature bound, rotor calculation, and claimed SU(2) extension. |
| [Original identity comment 7248202471](https://github.com/KirtusJ/Millennium-Prize-Problems/issues/1#issuecomment-7248202471) | Explicitly defines $\Lambda$ as the **gauge-integrated** temporal kernel and describes the Hessian bound as sufficient. |
| [Original obligation table 7247206621](https://github.com/KirtusJ/Millennium-Prize-Problems/issues/1#issuecomment-7247206621) | Item 2(a) assigns the weighted invariant fibre Poincaré estimate to Z4; item 2(b) asks for a stronger uniform linear score estimate. |
| [Proposition 3.7 and proof](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/ee8310f5788bb20410b283830eff58d09f01be51/yang-mills/papers/spectral-criteria/source/main.tex#L570-L627) | Exact matrix-weighted hypothesis, measure, directions, and conclusion. |
| [Permitted rates](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/ee8310f5788bb20410b283830eff58d09f01be51/yang-mills/papers/spectral-criteria/source/main.tex#L500-L511) and [Remark, part (b)](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/ee8310f5788bb20410b283830eff58d09f01be51/yang-mills/papers/spectral-criteria/source/main.tex#L671-L674) | Bounded $J$, and even $e^{p\beta}$ growth with $p<1/s$, suffice under the stated coupling-growth hypothesis. |
| [Proposition 5.7](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/ee8310f5788bb20410b283830eff58d09f01be51/yang-mills/papers/spectral-criteria/source/main.tex#L867-L902) | The distinct low-energy fine-weight criterion and its still-required hypotheses. |

These are internal research sources. Their agreement is not independent verification of the full Wilson claims. The narrow mathematical checks below use the displayed definitions directly; no external cut-locus analogy is needed to settle the logical implications under review.

## 2. Claim-by-claim findings

| Claim and scope | Check and result | Disposition |
|---|---|---|
| For the stated compact rotor, $(\log\Omega)''(\pi)=4\beta^2-2\beta E_\beta$. | Direct substitution in the ground-state ODE and reflection symmetry give the identity. A localized trial function proves $E_\beta=O(1)$, enough for quadratic growth. | **Verified within scope.** |
| A global $\operatorname{Hess}\log\Omega\le C\beta$ is therefore false for that rotor at large $\beta$. | Divide the exact identity by $\beta$; it diverges. Smoothness gives a neighbourhood of failure at each sufficiently large fixed $\beta$. | **Verified within scope.** No uniform neighbourhood width is proved here. |
| The same cut-locus estimate, width, and direction hold in the full four-dimensional Wilson vacuum near a rough plaquette. | No actual-Wilson ground-state or Agmon estimate is deposited. The differential rotor and the finite-step Wilson transfer operator differ. | **Unsupported carryover.** A toy mechanism does not establish the full-model assertion. |
| The invariant score must grow quadratically when $\operatorname{Hess}\log\Omega$ does. | The original gauge-integrated Fisher formula has another term bounded only from above; it can cancel positive vacuum curvature. | **Contradicted as a general implication.** See §4. |
| Proposition 3.7 requires a global linear vacuum-Hessian bound or fine-slice gates. | Its actual hypothesis is an invariant fibre Poincaré inequality with a matrix weight and a controlled weighted covariance product. The paper expressly permits much weaker rates. | **Contradicted by the stated criterion.** The Hessian shortcut is sufficient, not necessary. |
| The proposed near-free cap count describes the actual Wilson vacuum. | PATHS line 252 explicitly marks the density as unproved. Neither the vacuum weights nor the conditioned fibre laws are controlled. | **Open.** |
| A diverging expected count proves rough slices typical, so any excluding gate has large measure. | Expectation alone gives no such probability lower bound; a perfectly correlated indicator example disproves that inference. | **Contradicted as an inference.** Actual occurrence probability remains open. |
| The failed union bound shows $s(1-\cos\varphi_1)>3$ is a necessary condition for a small killed return. | That inequality makes the displayed upper bound vanish. Failure makes that particular upper bound uninformative. | **Contradicted as a necessary-condition claim.** |
| Z4 can stop the proposed fibre construction and investigate Proposition 5.7. | This is a research allocation decision. The new spectral weight bound still needs proof. | **Supported as a disposition**, not a theorem refutation or a completed replacement. |

## 3. What the rotor establishes

For periodic $\theta$ and

$$
H_\beta=-\frac{1}{2\beta}\partial_\theta^2+\beta(1-\cos\theta),
\qquad H_\beta\Omega_\beta=E_\beta\Omega_\beta,
$$

the positive ground state is even and periodic, hence $\Omega_\beta'(\pi)=0$. Dividing the eigen-equation by $\Omega_\beta$ gives exactly

$$
(\log\Omega_\beta)''(\pi)=2\beta(2\beta-E_\beta).
$$

The needed energy bound does not depend on an exponentially small endpoint being resolved numerically. A normalized test function of the form $\beta^{1/4}f(\sqrt\beta\,\theta)$, with fixed smooth compact support, has bounded kinetic energy and bounded potential energy because $1-\cos\theta\le\theta^2/2$. Thus $0\le E_\beta\le C$ for $\beta\ge1$, and the endpoint curvature is $4\beta^2-O(\beta)$.

The deposited [v2 program](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/19cc693746250bbfdd99dea6fca9898594ab4da6/yang-mills/z4/convex-gauge/rotor_slc_v2.py) computes only the ground energy in a fixed Fourier basis $-400\le m\le400$, then uses this identity. Its [result record](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/19cc693746250bbfdd99dea6fca9898594ab4da6/yang-mills/z4/convex-gauge/rotor_slc_v2_result.txt) reports curvature divided by $\beta$ of 3.0701, 15.0159, 63.0039 and 511.0005 at $\beta=1,4,16,128$. Inspection confirms that these numbers are outputs of the exact-identity method, not direct evaluations of the small endpoint wavefunction. The deposited comparison to rounded earlier values is not a certified truncation-error estimate; the analytic $O(1)$ trial bound already establishes the qualitative obstruction. No fresh replay was necessary or performed.

Neither the ODE identity nor those six fixed-$\beta$ energy computations establishes the claimed full Wilson neighbourhood. PATHS line 245 gives a width $\beta^{-1/2}$, whereas line 249 and the new comment count caps of width $\beta^{-1}$. These are different scales; both could occur in distinct statements, but no deposited estimate identifies the curvature lower bound and measure on either scale in the actual Wilson family.

## 4. The failed sufficient shortcut is not the invariant-score criterion

The original comment correctly writes, for the gauge-integrated temporal kernel,

$$
\operatorname{Var}_{Y|x}(\partial_v\log p)
=\mathbb E[-\partial_v^2\log\Lambda(x,Y)\mid x]
+\tfrac12\partial_v^2 W(x)
+\partial_v^2\log\Omega(x).
$$

Here $W$ is the **action potential in Z4's convention**, not B4's spatial half-weight. The argument supplies

$$
\mathbb E[-\partial_v^2\log\Lambda\mid x]\le\beta|v|^2,
$$

but no lower bound of order $-\beta$. Consequently the failure of a linear upper bound on the last term does **not** prove that the left side is large. Gauge integration contributes a negative covariance to $-\operatorname{Hess}\log\Lambda$; that contribution can be quadratic and can cancel the vacuum curvature.

B4's internally reviewed [fundamental single-plaquette calculation](../fundamental-plaquette/README.md) supplies a concrete illustration: at central antipodal frozen holonomy the true vacuum has positive quadratic logarithmic curvature and raw score covariance, while the entire orbit-observed score covariance is exactly zero. This is a finite-model internal result, not an externally reviewed result or an actual full-cubic-lattice theorem. The central configuration alone also does not settle an essential supremum on nearby regular configurations. Its role here is precise: it disproves the proposed pointwise converse of the one-sided Fisher estimate. For the unprojected product Wilson kernel, the corresponding temporal term has a two-sided linear bound, so the raw score can track the vacuum curvature; the kernel choice matters.

### Exact cancellation in the fundamental cycle

The supervisor also rederived the cancellation explicitly. Here use B4's notation $W_\beta=e^{\beta q/2}$ for the positive spatial half-weight, rather than Z4's action potential. With the gauge-integrated temporal kernel $\Lambda_\beta$ and the invariant outgoing tail, $Z_\beta=\lambda_\beta\Omega_\beta/W_\beta$. Thus

$$
H_{\rm eff}(v,v)
=-\mathbb E\operatorname{Hess}_x\log\Lambda_\beta(v,v)
 +\operatorname{Hess}\log\Omega_\beta(v,v)
 -\operatorname{Hess}\log W_\beta(v,v).
$$

At the specified antipodal frozen configuration and unit horizontal circulation, put $R_\beta=H_{\rm raw}(v,v)$. The cycle proof gives

$$
H_{\rm eff}(v,v)=0,\qquad
\operatorname{Hess}\log W_\beta(v,v)=2\beta,\qquad
\operatorname{Hess}\log\Omega_\beta(v,v)
=R_\beta+(2-D_\beta)\beta,\quad |D_\beta|\le1.
$$

Consequently

$$
\boxed{
-\mathbb E\operatorname{Hess}_x\log\Lambda_\beta(v,v)
=-R_\beta+D_\beta\beta.
}
$$

This temporal term is negative of quadratic order because
$\liminf R_\beta/\beta^2\ge(5-\sqrt5)/6>0$. It remains compatible with the one-sided upper bound $\beta$, since $R_\beta\ge0$ and $D_\beta\le1$. The cancellation is exact, not an interpretation of a numerical near-zero.

The raw and vacuum-Hessian violations persist at nearby regular points by the cycle proof's continuity argument. Those neighborhoods have positive vacuum measure at each fixed coupling. Their support on an admitted full-Wilson coarse fibre, their measure and the relevant weights are separate questions. The exact effective-score zero here concerns the complete cycle gauge quotient.

### What Proposition 3.7 actually requires

The exact Proposition 3.7 instead asks, for almost every admitted coarse field $c$, for a positive semidefinite $M_c(x)$ supported on the tangent space of the coarse fibre such that

$$
\operatorname{Var}_{\mu_c}h\le
\mathbb E_{\mu_c}\langle\nabla h,M_c\nabla h\rangle
\quad\text{for every smooth gauge-invariant }h.
$$

With $\Sigma_x=\operatorname{Cov}(Y\mid X=x)$ it then uses

$$
J_c=\operatorname*{ess\,sup}_{x\sim\mu_c}
\|\Sigma_x^{1/2}M_c(x)\Sigma_x^{1/2}\|,
\qquad
\gamma=(1+\beta^2\operatorname*{ess\,sup}_{c\in\mathcal G}J_c)^{-1}.
$$

The measures are the actual conditional vacuum laws. The directions are fibre directions, the tests are invariant functions, and the supremum is essential rather than a requirement at every isolated configuration. The bound is on the **weighted product**, not on a bare Hessian. The proof can also use the covariance after orbit conditioning for invariant predictions, as detailed in B4's [identities note](../identities.md).

At a fixed graph, score growth of order $\beta^2$ corresponds to bounded coordinate covariance. If a suitable $J_c$ were uniformly bounded, the resulting $\gamma\gtrsim\beta^{-2}$ would meet the paper's dyadic summability requirement under logarithmic coupling growth. The paper even allows $J_c\lesssim e^{p\beta}$ with $p<1/s$. This does **not** prove the required volume-uniform weight exists: constructing an admissible $M_c$ with controlled $J_c$ remains the open estimate. In particular, one cannot simply set $M_c$ small where convenient and assume that the Poincaré inequality survives.

Nor does having many local directions with eigenvalues of order $\beta^2$ force an extra volume factor in an operator norm. A block diagonal matrix can have arbitrarily many such eigenvalues and still have norm $\beta^2$. Correlations, the admissible directions and the actual fibre weight require analysis.

## 5. The cap-count and gate arguments

### 5.1 Bare weights do not specify a vacuum tail

PATHS uses the bare spatial Boltzmann cost $e^{-2\beta}$ at a plaquette angle $\pi$. The invariant stationary slice law is $\nu=\Omega^2\,d\mathrm{Haar}$, with the ground state determined by the full transfer operator. It is not specified by this one Boltzmann value. The relevant fibre laws $\mu_c$ add conditioning. Gauge constraints, neighbouring interactions and vacuum weighting must all be included before a per-plaquette probability can be imported into the actual claim.

There is also a normalization issue even in the simplest literal one-plaquette reference model. If

$$
\rho_\beta(d\theta)=Z_\beta^{-1}e^{\beta\cos\theta}\sin^2\theta\,d\theta,
\qquad 0\le\theta\le\pi,
$$

then elementary endpoint Laplace expansion gives, for fixed $c>0$,

$$
Z_\beta\sim e^\beta\sqrt{\pi/2}\,\beta^{-3/2},
\qquad
\int_{\pi-c/\beta}^{\pi}e^{\beta\cos\theta}\sin^2\theta\,d\theta
\sim e^{-\beta}\frac{c^3}{3\beta^3}.
$$

Thus the **normalized** cap probability is

$$
\rho_\beta([\pi-c/\beta,\pi])
\sim\frac{c^3}{3}\sqrt{\frac2\pi}\,e^{-2\beta}\beta^{-3/2},
$$

not $e^{-2\beta}\beta^{-3}$. This is a check of the explicit reference density, not a claim that Z4's unspecified near-free approximation or the actual Wilson vacuum has that law. The changed logarithmic power would not repair the later probabilistic inference or change its exponential threshold.

### 5.2 A large mean count is not a high occurrence probability

Even if every plaquette had the proposed probability $p_N$, linearity would give only

$$
\mathbb E C_N=m_Np_N,\qquad m_N=3N^3.
$$

One needs additional dependence control to conclude $\Pr(C_N>0)\to1$ or concentration about the mean. For example, take all indicators equal to one Bernoulli variable $B_N$ of parameter $p_N\to0$. Then $C_N=m_NB_N$, so $\mathbb E C_N\to\infty$ is compatible with $\Pr(C_N>0)=p_N\to0$. This example is not proposed as a Wilson model; it isolates the missing inference. A second-moment bound, suitable conditional probability bounds, or another actual dependence estimate could settle that step.

For an essential-supremum estimate, conversely, a genuinely bad set with positive conditional measure cannot be ignored merely because it is rare. That observation is valid for Z4's chosen linear shortcut. It does not supply its full-model lower bound, rule out matrix weights, or turn an expected count into a gate-measure estimate.

### 5.3 A failed upper bound is not a lower bound on the killed return

The displayed union estimate becomes, for $I=1-\cos\varphi_1$ and $\beta=s\log N+b$,

$$
3N^3 C\beta^{3/2}e^{-\beta I}
\asymp N^{3-sI}(\log N)^{3/2}.
$$

The condition $sI>3$ is sufficient for this particular estimate to tend to zero. When it fails, the estimate is vacuous; it does not show that the actual probability or the killed-return operator norm is large. A killed-return assertion additionally needs the specified transfer powers, projections, vacuum weights and time quantifiers. A one-slice hand count does not supply that operator estimate.

The source proposition uses $G=\mathbf1_{\mathcal G}(C)(I-P)$ for a coarse-measurable gate. A new fine-dependent gate need not commute with conditional expectation $P$. Inserting it therefore also requires checking the projection decomposition and the return loss, rather than merely discarding an exceptional set. This is an additional obligation, not a proof that no such construction is possible.

## 6. What remains and a precise correction

The integrated route is not refuted by the rotor endpoint calculation. It is also not certified by saying that rough configurations are rare: its integrand contains the actual Poisson/current field, which may concentrate there. The full weighted average remains to be bounded. Likewise, Proposition 5.7 offers a valid alternative sufficient criterion,

$$
\|G E((0,u])G\|\le c_{\mathrm w}a u,
\qquad0<u\le1/a,
$$

together with its coarse and return hypotheses. No estimate for this actual Wilson spectral weight is established by the withdrawal.

A source-faithful replacement disposition would be:

> The rotor example defeats the proposed global linear vacuum-Hessian shortcut. I withdraw that construction and will investigate the spectral weight criterion. The matrix-weighted invariant-fibre criterion of Proposition 3.7 remains open. The suggested full-Wilson cut-locus region and its probability are heuristic; the count and union estimate do not establish that all fine-field gates fail.

Smallest further evidence that would change this review:

1. An actual Wilson-vacuum Hessian or relevant score lower bound on specified fibre directions and measurable fine/coarse regions, with uniform regulator and volume quantifiers.
2. For a claim against the full fibre route, an obstruction to **every admissible weight** satisfying the invariant Poincaré inequality at the permitted rate, rather than just a failure of the bare Hessian shortcut.
3. For a gate obstruction, a probability lower bound under the actual vacuum or conditional fibre laws, with dependence controlled, followed by the relevant killed-return operator estimate.
4. For the proposed replacement, a proof of the Proposition 5.7 low-energy weight bound with its time, mesh, coarse-field and volume dependencies stated.

## 7. Reproducibility record

The source check read git blobs and GitHub comment/PR JSON. `git show` at the two paper pins returned identical bytes. Source SHA-256 values at PR36 head `19cc693746250bbfdd99dea6fca9898594ab4da6` are:

| Path | SHA-256 |
|---|---|
| `yang-mills/z4/PATHS.md` | `77889f802ce087407a294d0901b4eeb6b3dca6b542c73a8e157b2657f4e33d42` |
| `yang-mills/z4/convex-gauge/NOTE.md` | `289013f111e8cce4e5f665416d27374862165b713938126ab683bff0b264a4d9` |
| `yang-mills/z4/convex-gauge/rotor_slc_v2.py` | `f5bef1690518a28ceedbc130af500308745301efe2ec49b238b0ac44e5461d8b` |
| `yang-mills/z4/convex-gauge/rotor_slc_v2_result.txt` | `e0e68396f49d27c324776f1f8361a8906ec13d009b2a38b12aec21776d11abe3` |
| `yang-mills/papers/spectral-criteria/source/main.tex` | `5fba333215be871a81ac3a80788c86e75082b9f4b7e07a4095dbfdc4c05b1b3d` |

The rotor trial bound, normalized reference-cap expansion, perfectly correlated count example, and union-bound implication were derived directly in this audit. They are analytic checks, not additional Monte Carlo data or an independent execution of the deposited rotor program.
