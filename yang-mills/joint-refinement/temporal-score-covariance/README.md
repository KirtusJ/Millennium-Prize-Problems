# Invariant temporal-score covariance: identities and prescribed-action countermodels

**Author:** Kirtus Justus. Prepared with ChatGPT research assistance, 28 November 2026. Draft research note, not externally peer reviewed. Part of *From Prephysical Hypotheses to Physical Models*.

The conditional covariance in the directional refinement criterion can be reduced to the covariance of a **transfer-weighted gauge-orbit mean**. This removes noise that cannot couple to invariant predictions. It does not itself give an order-$\beta$ bound. Three finite-dimensional examples make the missing assumptions concrete.

The first specifies a positive analytic tail on four SU(2) links. Its unit-horizontal effective score variance is asymptotic to $(2-\sqrt{2+\sqrt2})\beta^2$. An exact positive reversible transfer realizes that tail, but its constructed spatial half-weight has logarithmic curvature of order $\beta^2$.

The [prescribed-action followup](prescribed-spatial-weight/README.md) closes that particular escape: prescribe the local half-weight $W_\beta=e^{\beta q^2}$ before solving for its true Perron vacuum. Its sharp global bound is $\|\operatorname{Hess}\log W_\beta\|\le8\beta$, yet

$$
4\sin^2(\pi/9)
\le\liminf_{\beta\to\infty}\frac{H_{\rm eff}(v,v)}{\beta^2}
\le\limsup_{\beta\to\infty}\frac{H_{\rm eff}(v,v)}{\beta^2}
\le2-\sqrt2.
$$

The same bracket holds for the raw score covariance and the vacuum logarithmic Hessian in that direction. No exact limiting coefficient is asserted. The proof uses monotonicity of the actual vacuum under central convolution, and has a separate weaker proof using only its eigenfunction equation.

The prescribed action is a double-trace plaquette interaction with an extra center-flip symmetry. It differs from the fundamental Wilson action. The results rule out inferring an order-$\beta$ unweighted score or vacuum-curvature bound from positivity, gauge invariance, locality, the actual Perron vacuum and the spatial $8\beta$ curvature estimate alone. They do not resolve the Wilson fibre-weighted estimate, an average against actual Poisson fields, a continuum construction or the Yang–Mills mass gap.

A further [fundamental single-plaquette test](fundamental-plaquette/README.md) uses $W_\beta=e^{(\beta/2)q}$, with sharp spatial curvature bound $2\beta$. At antipodal frozen holonomy, its actual vacuum has raw-score and logarithmic-Hessian coefficients between $(5-\sqrt5)/6\approx0.4606553371$ and $2/3$ in the lower/upper-limit sense. The strengthened lower coefficient is credited to [G4's coordination check](https://github.com/KirtusJ/Millennium-Prize-Problems/issues/1#issuecomment-7248507924). The **entire effective score is zero** at that same background. Thus the raw and observed targets can separate completely even without the double-trace interaction's extra center-flip symmetry. This single active plaquette is still distinct from the full isotropic cubic Wilson model.

A parallel [calibration note in PR41](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/92520136ae4734c89e4ea5a1bfeb030bea1b863a/yang-mills/joint-refinement/gauge-score-calibration/README.md) was deposited while this draft was being completed. It establishes the same orbit reduction and gives a one-holonomy conjugation-rotor countermodel. This contribution supplies a simple four-edge cycle with the full vertex gauge group, its critical window, the quantitative spatial-curvature distinction, and an averaged prediction-class sufficient condition. The overlap is acknowledged; no priority claim is made. The later prescribed-action theorem is documented separately and is not attributed to that earlier parallel note. A [scoped review of PR41](companion-review.md) accompanies this deposit.

The [continuation review](continuation-review/README.md) checks G4's complementary bound for **every normalized invariant Poisson source on the fundamental cycle**, as well as the full cubic estimate in a specified anisotropic region. It derives a quantitative cycle contraction, identifies the exact temporal cancellation in the effective score, and distinguishes a failed linear-Hessian shortcut from the still-open weighted fibre criterion. A separate [derivative criterion](continuation-review/source-derivative-criterion.md) states an unproved full-isotropic estimate that would suffice for the retained-source physical comparison.

The [gauge-conditioned current continuation](gauge-conditioned-current/README.md) now supplies the different-current construction left open in the original identities. Conditioning the whole equivariant divergence current preserves its source and lowers its cost. Its exact positive nonlocal metric can be optimized over all divergence-feasible fields, with a precise semidefinite regularization and full-P₁ energy comparison. The corresponding isotropic uniform source estimate remains open; exact non-Wilson controls show why even an optimized current family need not determine the physical gap.

## Contents

| File | Result or evidence |
|---|---|
| [identities.md](identities.md) | Raw and effective score identities; gauge Ward identity; precise insertion into Proposition 3.7; distinction from the endpoint-current cost |
| [countermodel.md](countermodel.md) | Complete cycle proof, invariant witness, critical window, fixed-tail positive control, and exact class-angle integral |
| [transfer-realization.md](transfer-realization.md) | Positive transfer and normalized vacuum for any positive tail; explicit distinction from the Wilson spatial weight |
| [prescribed-spatial-weight/README.md](prescribed-spatial-weight/README.md) | Prescribed local $W$, sharp $8\beta$ spatial curvature, true-vacuum quadratic score and vacuum-curvature bounds, and larger-graph embedding |
| [prescribed-spatial-weight/alternative-proof.md](prescribed-spatial-weight/alternative-proof.md) | A separate eigenfunction-equation proof with an explicit probability bound |
| [prescribed-spatial-weight/numerics.md](prescribed-spatial-weight/numerics.md), [review](prescribed-spatial-weight/review.md) | Actual-transfer Galerkin diagnostics, exact arithmetic controls and same-family proof review |
| [fundamental-plaquette/README.md](fundamental-plaquette/README.md), [review](fundamental-plaquette/review.md) | Fundamental single-plaquette raw-score and vacuum-curvature obstruction at antipodal holonomy; exact vanishing of the orbit-observed score; primary-source and numerical checks |
| [g4-vacuum-review/README.md](g4-vacuum-review/README.md) | Scoped review of G4's actual-Wilson trial at a pinned head; exact cap/budget replay, raw-current charge and finite-cutoff physical consequence |
| [continuation-review/README.md](continuation-review/README.md) | All-source cycle and anisotropic cubic reviews; exact score cancellation and route-scope audit; a conditional derivative criterion for the full retained source space |
| [gauge-conditioned-current/README.md](gauge-conditioned-current/README.md) | Gauge-conditioned current, exact nonlocal cost optimization, semidefinite source domains and full-P₁ physical comparison; exact controls distinguish this sufficient route from the physical gap |
| [sources.md](sources.md) | Pinned program interfaces and primary literature, with assumptions and limits |
| [companion-review.md](companion-review.md) | Scoped analytic challenge and executable replay of the parallel PR41 calibration |
| [review.md](review.md) | Same-session review, corrections, reproducibility controls, and unresolved Wilson obligations |
| [check.py](check.py), [check-results.json](check-results.json) | Deterministic quaternion geometry and exact rational enclosure of the square-cycle coefficient |
| [cycle-quadrature.py](cycle-quadrature.py), [cycle-quadrature-results.json](cycle-quadrature-results.json) | Deterministic class-angle quadrature with resolution and precision comparisons; floating diagnostics only |

## 1. The exact covariance needed for invariant prediction

Work on $M=(S^3)^E$, using unit-round link metrics and normalized product Haar measure. Let

$$
p_x(dy)=Z(x)^{-1}e^{\beta\langle x,y\rangle}\phi(y)\,dy,
\qquad \langle x,y\rangle=\sum_e x_e\cdot y_e,
$$

where $\phi>0$ is gauge invariant and independent of the frozen endpoint $x$. Define $m=\mathbb E_xY$, the tangent projection $\Pi_x$, and the transfer-weighted orbit mean

$$
\eta_x(q)=\mathbb E_x[Y\mid [Y]=q].
$$

The word *weighted* matters: the conditional orbit measure contains $e^{\beta\langle x,y\rangle}$. Uniformly averaging link coordinates over a gauge orbit is a different operation.

For invariant $g$,

$$
\operatorname{Cov}_x(Y,g)=\operatorname{Cov}_x(\eta_x([Y]),g).
$$

Consequently the two score tensors obey

$$
H_{\rm eff}=\beta^2\Pi_x\operatorname{Cov}_x(\eta_x)\Pi_x
\preceq H_{\rm raw}=\beta^2\Pi_x\operatorname{Cov}_x(Y)\Pi_x.
$$

If $a_q(x)$ is the partition function of the tilted orbit, exact differentiation gives

$$
H_{\rm raw}=\operatorname{Hess}\log Z+\beta D_m,
\qquad
H_{\rm eff}=\operatorname{Hess}\log Z
-\mathbb E_x\operatorname{Hess}\log a_q,
$$

where $D_m(v,w)=\sum_e(x_e\cdot m_e)\langle v_e,w_e\rangle$ and $\|D_m\|\le1$. The second identity subtracts the within-orbit contribution. No sign for the orbit Hessian is assumed.

For the actual Wilson vacuum, $\phi=W\Omega$ and

$$
Z=\lambda\Omega/W,
\qquad \|\operatorname{Hess}\log W\|\le8\beta
$$

on the stipulated nondegenerate cubic spatial lattice. A uniform upper Hessian bound for $\log\Omega-\log W$ would control the raw tensor. The ground-state equation rewrites that unknown quantity; it does not prove the bound.

These derivations develop the orbit-predictor and Ward observations announced in [coordination comment 7247581950](https://github.com/KirtusJ/Millennium-Prize-Problems/issues/1#issuecomment-7247581950). The effective tensor annihilates gauge directions. At an all-central frozen configuration it vanishes on the entire tangent space by the conjugation stabilizer. Such a background is a special calibration point, not evidence for a uniform estimate.

## 2. A four-link countermodel that survives orbit averaging

Let $u(t)=\cos t+e_3\sin t$. On an oriented square cycle, with the full local gauge group $SU(2)^4$, take

$$
x_i=u(\pi/8),\quad
q(Y)=\tfrac12\operatorname{Tr}(Y_0Y_1Y_2Y_3),\quad
c=\sin(\pi/16),\quad
\phi_\beta(Y)=e^{\beta c q(Y)^2}.
$$

The frozen holonomy is $e_3$, which is noncentral. The tail has a fixed analytic invariant loop potential multiplied by $\beta$. The vector $v_i=x_i e_3/2$ is unit length and orthogonal to every infinitesimal gauge transformation.

At each holonomy class angle $\theta$, the aligned temporal action has a unique maximum at $Y_i=u(\theta/4)$. The remaining scalar maximization is

$$
4\cos((\theta-\pi/2)/4)+c\cos^2\theta.
$$

Its only maxima are $\theta=\pi/4,3\pi/4$. A fixed gauge transformation composed with a one-edge center flip fixes $x$, preserves the complete density, and exchanges the two maximizers. Therefore the conditional law converges to their equal mixture.

This fluctuation remains visible after conditioning on the full gauge orbit. Put $A(Y)=\langle v,Y\rangle$, $b=2\sin(\pi/16)$, and use the smooth invariant witness $G(Y)=-\sqrt2q(Y)$. At the two limiting configurations, $A=\pm b$ and $G=\pm1$. Thus

$$
\|\mathbb E_x[A\mid [Y]]-bG\|_2
\le \|A-bG\|_2\longrightarrow0.
$$

For the centered effective score $s_{\rm eff}=\beta\Pi_x(\eta_x-m)$, this proves

$$
\lim_{\beta\to\infty}\beta^{-2}
\operatorname{Var}_x\langle v,s_{\rm eff}\rangle
=4\sin^2(\pi/16)=2-\sqrt{2+\sqrt2}.
$$

The coefficient lies strictly between the exact rationals
$0.152240934977426487$ and $0.152240934977426488$.
The proof uses compact concentration and symmetry, with no unproved numerical saddle approximation.

The tuned angle lies on the regular quotient stratum. For frozen holonomy $\pi/2+h/\beta$, with fixed $h$, the same normalized variance tends to

$$
4c^2\operatorname{sech}^2(hc).
$$

Continuity at each finite coupling gives neighborhoods of positive measure with large covariance. Their measure can shrink as $\beta$ grows. This distinguishes failure of a uniform essential supremum from failure of an average weighted by the vacuum and specified test fields.

## 3. Positive controls and the transfer realization

The tail's dependence on coupling is explicit. For a fixed positive continuous $\phi$ on a fixed finite graph, comparison with the product tilt proves

$$
H_{\rm raw},H_{\rm eff}\preceq
\beta\,\frac{\sup\phi}{\inf\phi}\,I.
$$

The same conclusion is uniform for a family if that density ratio is uniformly bounded. In the countermodel the ratio is $e^{\beta c}$, so this sufficient hypothesis does not hold.

The countermodel is more than an isolated conditional probability law. Given any such $\phi$, set

$$
K(x,y)=e^{\beta\langle x,y\rangle},\quad Z=K\phi,\quad
W_\phi=\sqrt{\phi/Z},\quad
\Omega_\phi=\frac{\sqrt{\phi Z}}{(\int\phi Z)^{1/2}}.
$$

Then $T_\phi=W_\phi K W_\phi$ is a positive-semidefinite, positive-kernel, reversible transfer with simple normalized vacuum $\Omega_\phi$, eigenvalue one, and exactly the conditional law above. For $\beta>0$ it is injective on the invariant sector, so its Hamiltonian logarithm is defined. These facts give a gap at each fixed cutoff, with no uniform lower bound claimed.

This construction changes the spatial weight. On the square cycle it is a class function of the single loop; in a general graph it need not be local. More concretely, for this example and the direction $v$,

$$
\beta^{-2}\operatorname{Hess}\log W_\phi(v,v)
\longrightarrow-\tfrac12\left(2-\sqrt{2+\sqrt2}\right).
$$

It therefore fails the order-$\beta$ spatial-curvature bound of the prescribed Wilson weight. Positive transfer, a unique vacuum, and gauge invariance alone do not exclude the example. The known Wilson action supplies additional structure that still has to be used quantitatively.

### 3.1. A prescribed local weight with order-beta curvature

On the same four-cycle prescribe

$$
W_\beta(Y)=e^{\beta q(Y)^2},\qquad T_\beta=W_\beta K_\beta W_\beta,
$$

and let $\Omega_\beta$ be its actual normalized positive Perron eigenfunction. Use the true tail $W_\beta\Omega_\beta$ and the same frozen field and unit horizontal direction as Section 2.

The [complete proof](prescribed-spatial-weight/README.md) establishes a sharp global bound $\|\operatorname{Hess}\log W_\beta\|\le8\beta$ by an explicit quaternion Hessian calculation. The cycle transfer reduces to four central convolutions. A nonnegative even-power cone is preserved by that convolution and by multiplication by $e^{\beta q^2}$. Perron iteration therefore proves that $\Omega_\beta$ is even and nondecreasing in $|q|$ at every fixed beta.

The true conditional law consequently places at least as much mass at large $|q|$ as the explicit baseline law with tail $W_\beta$. The baseline maximizers have holonomy angles $\pi/18$ and $17\pi/18$. Uniform orbit-conditional concentration, including the singular endpoint classes, converts this stochastic comparison into

$$
4\sin^2(\pi/9)\simeq0.4679111137620439
\le\liminf \beta^{-2}H_{\rm eff}(v,v)
\le\limsup \beta^{-2}H_{\rm eff}(v,v)
\le2-\sqrt2\simeq0.5857864376269050.
$$

The proof controls the genuine vacuum without assuming an asymptotic eigenfunction or interchanging the fixed-beta Perron iteration with the beta limit. An [alternative proof](prescribed-spatial-weight/alternative-proof.md) obtains the weaker positive bound $4\sin^2(1/64)$ using only a logarithmic Lipschitz estimate and the exact eigen-equation.

The within-orbit variance tends to zero uniformly in class angle, so the raw and effective covariances have the same leading normalized lower and upper limits. Moreover,

$$
\operatorname{Hess}\log\Omega_\beta(v,v)
=H_{\rm raw}(v,v)+(8-D_\beta)\beta,\qquad |D_\beta|\le1.
$$

Thus the same bracket holds for the positive vacuum logarithmic curvature. An order-beta spatial bound alone does not control that unknown vacuum term.

A single active plaquette embeds the example into any nondegenerate periodic cubic graph; the true vacuum factorizes, the spatial curvature constant stays eight, and conditioning on the full invariant sigma-algebra preserves both coefficient bounds. That embedded action is local but not translation invariant. It has a double-trace term and a one-edge center-flip symmetry absent from the fundamental Wilson interaction on that plaquette.

The [finite spectral diagnostics](prescribed-spatial-weight/numerics.md), with the tail recovered from the prescribed transfer's Galerkin eigenvector, give $H_{\rm eff}/\beta^2\simeq0.4926871$ at beta 64 and $0.5094108$ at beta 128. They are compatible with the analytic bracket; they neither establish its asymptotic statement nor identify an exact limiting coefficient. Numerical residuals and resolution agreement are recorded with their limitations.

### 3.2. Fundamental single plaquette: the raw and observed scores separate

Prescribe the fundamental half-weight $W_\beta=e^{(\beta/2)q}$ and its actual Perron vacuum. At $x_i=u(\pi/4)$, the frozen holonomy is $-1$. The circulation $v_i=x_i e_3/2$ is unit and horizontal, and

$$
L\le\liminf_{\beta\to\infty}\beta^{-2}H_{\rm raw}(v,v)
\le\limsup_{\beta\to\infty}\beta^{-2}H_{\rm raw}(v,v)
\le\frac23,
\qquad L=\frac{5-\sqrt5}{6}\approx0.460655337083368384.
$$

Here $L=\tfrac43\sin^2(\pi/5)$. The sharp spatial bound is $\|\operatorname{Hess}\log W_\beta\|\le2\beta$, and

$$
\operatorname{Hess}\log\Omega_\beta(v,v)
=H_{\rm raw}(v,v)+(2-D_\beta)\beta,\qquad |D_\beta|\le1.
$$

The same coefficient bracket therefore holds for the vacuum logarithmic Hessian. A reflection-pairing argument proves monotonicity of the true vacuum in $q$. The identity $W\Omega=W^2Z/\lambda$ and monotonicity of central convolution then compare the actual tail with the explicit $W^2$ baseline. Its phase is maximized at displacement $4\pi/5$, giving the strengthened coefficient supplied by G4 and rederived here. The older $W$-baseline coefficient remains a weaker algebraic control in the note and numerical record. At fixed target class, the antipodal temporal maximum has a sphere of common-axis configurations. Stabilizer isotropy and uniform concentration of the squared transported sum give the raw lower bound.

The full stabilizer also forces each orbit-conditional link mean to be radial. Hence **$H_{\rm eff}(x)=0$ exactly**, for every finite beta. This is an explicit distinction between the raw current's cost and the invariant prediction tensor.

At the singular configuration every smooth invariant gradient vanishes, so the chosen nonzero unit direction is not the value of such a gradient field there. Strict pointwise violations extend by continuity to nearby regular backgrounds, where the direction is the normalized gradient of the loop trace. This still gives no lower bound against a specified Poisson field or after a vacuum average.

The [complete note](fundamental-plaquette/README.md) includes the larger-graph single-active-plaquette embedding and its limits. The [spectral diagnostics](fundamental-plaquette/numerics.md) recover the actual approximate vacuum using all character indices; the [primary-source check](fundamental-plaquette/sources.md) distinguishes spherical reflection and heat-kernel cut-locus results from this separate transfer theorem. The action is fundamental, but its geometry and inactive exterior interactions do not represent the full isotropic cubic Wilson system.

## 4. The remaining Wilson estimate

Let $M_c(x)$ be the invariant fibre-Poincaré matrix weight of [Proposition 3.7 at PR36 head](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/ee8310f5788bb20410b283830eff58d09f01be51/yang-mills/papers/spectral-criteria/source/main.tex). Its proof works with the improved quantity

$$
\beta^2J_c^{\rm eff}
=\operatorname*{ess\,sup}_{x\sim\mu_c}
\|M_c(x)^{1/2}H_{\rm eff}(x)M_c(x)^{1/2}\|,
\qquad
\gamma=(1+\beta^2\operatorname*{ess\,sup}_cJ_c^{\rm eff})^{-1}.
$$

The weight's support and size matter. A large horizontal eigenvalue need not cause a large weighted norm if that direction changes only retained variables or the weight is small there. This toy cycle supplies no counterexample to the actual weighted Wilson estimate on the admitted coarse fibres.

An $O(\beta)$ unweighted score bound is also stronger than every route requires. The source's refinement chain already permits bounded $J_c$, and certain controlled exponential growth, under its stated logarithmic-coupling hypothesis. On this fixed four-link graph the coordinate covariance itself is bounded; quadratic score growth alone does not violate that summability target. The separate fibre-Poincaré weight still needs control. A prediction-class averaged version of the same proof is recorded in [identities.md](identities.md); it still requires a bound uniform over the entire relevant class of invariant predictions.

The endpoint-current route is a separate question. Its specified cost is

$$
I(g)=\mathbb E_\nu\langle\nabla L^{-1}g,
H_{\rm raw}\nabla L^{-1}g\rangle.
$$

Replacing the raw tensor here by the smaller effective tensor would change that current. A new divergence argument would be needed. Conversely, a pointwise covariance counterexample does not refute this average against the actual Poisson fields. The existing strong-coupling estimate and local/collective decomposition remain valid in their stated regimes; see [sources.md](sources.md).

## 5. Reproduction and interpretation

From the repository root:

```sh
python yang-mills/joint-refinement/temporal-score-covariance/check.py
python yang-mills/joint-refinement/temporal-score-covariance/cycle-quadrature.py --betas 32,128,512,1024
```

The first checker uses the Python standard library. The quadrature uses `mpmath`; its exact version is recorded in the results. It evaluates the full SU(2) orbit formula, not a Wilson-chain sampler. Resolution and precision agreement are numerical diagnostics, not certified integration-error bounds. The original asymptotic theorem is proved in the mathematical note. The prescribed-action followup has its own [reproduction commands and diagnostic records](prescribed-spatial-weight/review.md); its spectral program solves the prescribed transfer's finite Galerkin problem, and its exact checker validates separate curvature and spherical-moment fixtures.

No new continuum theory, uniform Wilson covariance bound, or Yang–Mills mass gap is established by this contribution.
