# Conditional temporal scores on a product of SU(2) links

**Author:** Kirtus Justus. Prepared with ChatGPT research assistance, 28 November 2026. See [review and verification](review.md). These are finite-dimensional identities and conditional implications. No uniform weak-coupling Wilson covariance estimate, continuum construction, or mass gap is proved here.

## Source and normalization

The conventions and interface are fixed by these inspected sources:

1. [`one-step-current.md`](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/80579d87e2510bbadf197b3ac0eafad450303cbe/yang-mills/joint-refinement/tree-coarse-decorrelation/one-step-current.md) and [`temporal-score.md`](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/80579d87e2510bbadf197b3ac0eafad450303cbe/yang-mills/joint-refinement/tree-coarse-decorrelation/temporal-score.md), PR37 head `80579d87e2510bbadf197b3ac0eafad450303cbe`.
2. [`spectral-criteria/source/main.tex`](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/ee8310f5788bb20410b283830eff58d09f01be51/yang-mills/papers/spectral-criteria/source/main.tex), PR36 head `ee8310f5788bb20410b283830eff58d09f01be51`: the conditional-prediction proposition; Remark “An exact form and a sufficient form”; the full directional proposition and proof (`p:dir`, Proposition 3.7); and the following gauge-direction remark.
3. [Coordination comment 7247581950](https://github.com/KirtusJ/Millennium-Prize-Problems/issues/1#issuecomment-7247581950). The orbit-predictor reduction, central-background warning, and Ward identity below develop this announced observation, rather than claiming their first proposal here. Source pinning and the external literature are recorded in [sources.md](sources.md).

Let $E$ be the spatial positive links and $d=|E|$. Use
$M=(S^3)^E\subset\mathbb R^{4d}$, the unit round metric on every sphere, and normalized product Haar measure $dy$. Thus $\mathrm{Ric}=2G$ and a unit-speed great circle has acceleration $-x_e$. For the Wilson normalization, $N\ge5$, $d=3N^3$, and $c_p=\operatorname{ReTr}U_p/2$.

Fix $\beta>0$ and a positive integrable gauge-invariant function $\phi(y)$, independent of $x$. Define

$$
 Z(x)=\int_M e^{\beta\langle x,y\rangle}\phi(y)\,dy,
 \qquad p_x(dy)=Z(x)^{-1}e^{\beta\langle x,y\rangle}\phi(y)\,dy,
$$
$$
 m(x)=\mathbb E_xY,\qquad C(x)=\operatorname{Cov}_x(Y),
 \qquad \Pi_x=\operatorname{diag}_e(I_4-x_ex_e^T).
$$

All covariances are in real ambient quaternion coordinates. Tangent covariances always display the projection. Compactness permits differentiation in $x$ under the integral even if $\phi$ is merely integrable. Smoothness of the actual Wilson vacuum presents no additional issue. At $\beta=0$, all score tensors below vanish; formulas dividing by $\beta$ are understood separately.

## 1. Raw score and intrinsic Hessian

For $v\in T_xM$, differentiating a normalized expectation gives

$$
 D_v\mathbb E_x f(Y)=\beta\operatorname{Cov}_x(v\cdot Y,f(Y)). \tag{1}
$$

The tangent likelihood score and its covariance are

$$
 s_x(y)=\nabla_x\log p_x(y)=\beta\Pi_x(y-m),
 \qquad H_{\rm raw}(x)=\mathbb E_x[s_x\otimes s_x]
 =\beta^2\Pi_xC(x)\Pi_x. \tag{2}
$$

Extend $Z$ to ambient arguments $z\in\mathbb R^{4d}$ by the same integral. The ambient gradient and Hessian of $\log Z$ are $\beta m$ and $\beta^2C$. Restricting back to the product of spheres adds the second-fundamental-form term. Explicitly, define the tangent bilinear form

$$
 D_m(v,w)=\sum_e(x_e\cdot m_e)\langle v_e,w_e\rangle.
$$

Then

$$
 \operatorname{Hess}_M\log Z(v,w)
 =\beta^2\operatorname{Cov}_x(v\cdot Y,w\cdot Y)-\beta D_m(v,w),
$$
$$
 \boxed{\ H_{\rm raw}=\operatorname{Hess}_M\log Z+\beta D_m.\ } \tag{3}
$$

For example, along the product geodesic with initial velocity $v$, the second derivative of $\beta\langle x(t),y\rangle$ is $-\beta\sum_e|v_e|^2x_e\cdot y_e$. This establishes the sign and the factor in (3), without a coordinate convention for Christoffel symbols. Polarization gives the bilinear version. Equivalently,

$$
 \operatorname{Hess}_M\log p_x(y)(v,w)
 =-\beta\sum_e(x_e\cdot y_e)\langle v_e,w_e\rangle
   -\operatorname{Hess}_M\log Z(v,w),
$$
so $\mathbb E_x\operatorname{Hess}\log p_x=-H_{\rm raw}$, as required by normalized likelihood differentiation.

Since $|m_e|\le1$, $-G\preceq D_m\preceq G$. Consequently a volume-uniform bound

$$
 \operatorname{Hess}\log Z\preceq K\beta G \tag{4}
$$

implies $H_{\rm raw}\preceq(K+1)\beta G$. Conversely $H_{\rm raw}\preceq K\beta G$ implies $\operatorname{Hess}\log Z\preceq(K+1)\beta G$. Thus an upper intrinsic Hessian estimate and an $O(\beta)$ tangent score covariance estimate are equivalent up to one additive unit in the coefficient. Positivity of covariance supplies only the opposite inequality $\operatorname{Hess}\log Z\succeq-\beta D_m$; it supplies no upper bound. No positivity of $D_m$ is assumed.

The trivial estimate is $H_{\rm raw}\preceq\beta^2dG$, from $(\sum_e|v_e|)^2\le d|v|^2$. Bounds on individual link variances do not eliminate this volume factor: cross-link correlations must also be controlled.

## 2. What the actual vacuum must supply

In the pinned source the unprojected transfer is

$$
 T(x,y)=W(x)e^{\beta\langle x,y\rangle}W(y),
 \qquad W(x)=\exp\left[\frac\beta2\sum_pc_p(x)\right].
$$

Its positive normalized ground state $\Omega$ is gauge invariant, $T\Omega=\lambda\Omega$, and $\nu(dx)=\Omega(x)^2dx$. Here $\phi=W\Omega$, so the eigenfunction equation gives

$$
 Z(x)=\lambda\Omega(x)/W(x),
$$
$$
 \boxed{\ H_{\rm raw}
 =\operatorname{Hess}(\log\Omega-\log W)+\beta D_m
 =\tfrac12\operatorname{Hess}\log\nu-\operatorname{Hess}\log W+\beta D_m.\ } \tag{5}
$$

The last $\log\nu$ means the log density relative to product Haar. The ground-state equation is an exact rewriting of the unknown covariance, not an upper bound for it.

The spatial half-weight does have a simple volume-independent estimate:

$$
 -8\beta G\preceq\operatorname{Hess}\log W\preceq8\beta G. \tag{6}
$$

Indeed the second derivative of a plaquette trace along a product geodesic has absolute value at most $(\sum_{e\in p}|v_e|)^2\le4\sum_{e\in p}|v_e|^2$. Quaternion inversion is linear and orthogonal, so reversed factors obey the same estimate. Each spatial link belongs to four plaquettes, and $\log W$ has the factor $\beta/2$. This is precisely the bound used in the pinned current note; its count assumes the nondegenerate lattice geometry stipulated there.

For example, either of the following **additional, unproved weak-coupling inputs** would suffice:

- $\operatorname{Hess}(\log\Omega-\log W)\preceq K\beta G$, directly giving $H_{\rm raw}\preceq(K+1)\beta G$.
- $\operatorname{Hess}\log\nu\preceq K\beta G$, giving $H_{\rm raw}\preceq(K/2+9)\beta G$ by (6).

A different sufficient input is a conditional Poincaré inequality for the actual $p_x$, with constant $A/\beta$, uniformly in the relevant $x$ and volumes. Applied to $F_v(Y)=v\cdot Y$, whose product-sphere gradient has squared norm at most $|v|^2$, this gives $H_{\rm raw}\preceq A\beta G$. This is a condition on the next-slice law given $x$, distinct from the coarse-fibre Poincaré inequality on the present slice in Proposition 3.7. Neither condition has been established here. A static Poincaré inequality by itself does not imply a pointwise upper Hessian bound.

## 3. Orbit conditioning removes unused score noise

Let $\mathcal K=SU(2)^{\text{vertices}}$ act orthogonally on the ambient link coordinates by endpoint multiplication. Let $Q=M/\mathcal K$, $q=[y]$, and let $\tau_q$ be the invariant probability on the compact orbit $q$. Disintegration of the invariant measure $\phi(y)dy$ gives $\tau_q\,\rho(dq)$; the finite measure $\rho$ need not be normalized. Stabilizers cause no ambiguity in the invariant orbit probability.

Define the orbit partition and tilted orbit mean by

$$
 a_q(x)=\int_q e^{\beta\langle x,y\rangle}\tau_q(dy),\qquad
 \eta_x(q)=\frac{\int_qy\,e^{\beta\langle x,y\rangle}\tau_q(dy)}{a_q(x)}.
$$

Thus $Z=\int a_q\,\rho(dq)$, the conditional law of $q$ is $a_q\rho/Z$, and $\eta_x(q)=\mathbb E_x[Y\mid q]$. This is the **transfer-weighted** orbit mean; uniform averaging of $Y$ over its orbit would give the wrong object.

For every invariant $f$,

$$
 \operatorname{Cov}_x(Y,f(Y))=\operatorname{Cov}_x(\eta_x(q),f(q)). \tag{7}
$$

Let $C_q(x)=\operatorname{Cov}_x(Y\mid q)$ and $C_{\rm eff}(x)=\operatorname{Cov}_x(\eta_x(q))$. Total covariance gives the exact orientation

$$
 C=\mathbb E_x C_q+C_{\rm eff},\qquad0\preceq C_{\rm eff}\preceq C. \tag{8}
$$

The orbit-observation score and its Fisher tensor are therefore

$$
 s_{\rm eff}(x,q)=\nabla\log(a_q/Z)=\beta\Pi_x(\eta_x(q)-m),
$$
$$
 H_{\rm eff}=\beta^2\Pi_xC_{\rm eff}\Pi_x
 \preceq H_{\rm raw}. \tag{9}
$$

Apply (3) within an orbit, with $D_{\eta}(v,w)=\sum_e(x_e\cdot\eta_e)\langle v_e,w_e\rangle$:

$$
 \operatorname{Hess}\log a_q=\beta^2\Pi_xC_q\Pi_x-\beta D_{\eta}.
$$

Averaging, subtracting from (3), and using $\mathbb E_x\eta=m$ yields

$$
 \boxed{\ H_{\rm eff}
 =\operatorname{Hess}\log Z-\mathbb E_x[\operatorname{Hess}\log a_q].\ } \tag{10}
$$

For the vacuum, replace $\log Z$ with $\log\Omega-\log W+\log\lambda$. The derivatives inside the expectation are evaluated at the same $x$; one is **not** differentiating that expectation without accounting for its varying probability law. Equation (10) is exactly the Hessian-of-a-log-mixture identity, with the nonnegative covariance of the component scores as its remainder.

An upper bound on this **difference** of Hessians is enough for invariant prediction and may be substantially weaker than (4). An upper bound on $\operatorname{Hess}\log Z$ alone cannot be inserted in (10) while discarding the second term: the orbit Hessian has no assumed sign. Bounding the raw tensor by (3) does, however, bound the effective one by (9).

## 4. Gauge Ward identity and central backgrounds

Write $G_\xi$ for a skew ambient generator of the gauge action. Gauge invariance gives $Z(gx)=Z(x)$ and $m(gx)=gm(x)$. Differentiation of the latter, combined with $D_vm=\beta Cv$, proves

$$
 \boxed{\ \beta C(G_\xi x)=G_\xi m.\ } \tag{11}
$$

This is an ambient vector identity. It fixes covariance applied to gauge-orbit tangent vectors, rather than its entire operator norm. No positive curvature or useful bound on horizontal directions follows from it.

Each $a_q$ is itself invariant under $x\mapsto gx$. Consequently

$$
 (G_\xi x)\cdot\eta_x(q)=0,\qquad
 (G_\xi x)\cdot m=0,
$$
and $H_{\rm eff}(G_\xi x)=0$. The effective score is horizontal even when the raw score contains gauge-orbit noise.

At a background whose every link is $\pm1$, simultaneous global conjugation stabilizes $x$. It preserves each tilted orbit law, hence fixes $\eta_x(q)$. A quaternion fixed by all conjugations is real. The link tangent space at $\pm1$ is imaginary, so

$$
 \Pi_x\eta_x(q)=0,\qquad H_{\rm eff}(x)=0. \tag{12}
$$

Only the **tangent** effective covariance vanishes. Its ambient radial covariance need not vanish, and neither does the raw tangent covariance. At the all-identity slice, if the law also has the spatial symmetries that make $m_e=m_0\,1$ for every link, (11) becomes $C(G_\xi x)=(m_0/\beta)G_\xi x$. This exact longitudinal eigenvalue is a useful sampler check, not control of the remaining spectrum. Equation (12) concerns first derivatives of invariant predictions at a singular orbit; it implies neither a mass gap nor independence of the next orbit.

## 5. Exact insertion into the directional proposition

Use the notation of Proposition 3.7: $\mu_c$ is the present-slice law conditioned on coarse field $c$, and $M_c(x)\succeq0$ vanishes on vectors normal to the coarse fibre $\mathcal X_c$. It is a matrix weight in a Poincaré inequality for invariant functions, not a covariance. The proof uses invariant $g=Af$ and the vector $b_x=\operatorname{Cov}_x(Y,g(Y))$.

By (7), the covariance Cauchy–Schwarz step is valid with $C_{\rm eff}$ in place of $C$. Therefore the same proof gives

$$
 J_c^{\rm eff}=\operatorname*{ess\,sup}_{x\sim\mu_c}
 \|C_{\rm eff}^{1/2}M_c(x)C_{\rm eff}^{1/2}\|,
 \qquad
 \gamma=\left(1+\beta^2\operatorname*{ess\,sup}_{c\in\mathcal G}J_c^{\rm eff}\right)^{-1}. \tag{13}
$$

Because $M_c$ is supported on the tangent fibre, $\Pi_xM_c=M_c=M_c\Pi_x$. Equality of the nonzero spectra of the two matrix products gives the normalization

$$
 \beta^2J_c^{\rm eff}
 =\operatorname*{ess\,sup}_{x\sim\mu_c}
 \|M_c(x)^{1/2}H_{\rm eff}(x)M_c(x)^{1/2}\|. \tag{14}
$$

This handles both normal directions and all powers of $\beta$. In particular, if $H_{\rm eff}\preceq K\beta G$ and $M_c\preceq P_c I$, then $\gamma\ge(1+K\beta\operatorname*{ess\,sup}P_c)^{-1}$. A fibre Poincaré constant $P_c\le A/\beta$ would make this a positive uniform constant. The source also explains that a constant rate is stronger than necessary: suitable polynomial or controlled exponential losses can still satisfy its refinement summability condition.

The quantifiers matter. For (13), the estimate must hold essentially uniformly in $x$ under each relevant $\mu_c$, and essentially uniformly over the admitted coarse fields, with the needed control under refinement. An empirical average over vacuum fields, a single central background, or a finite collection of generic backgrounds does not establish this condition.

### An averaged sufficient form over the prediction class

There is a weaker sufficient hypothesis that avoids the pointwise supremum in $x$. Retain the invariant fibre Poincaré inequality and suppose, for almost every admitted $c$, a number $K_c\ge0$ satisfies

$$
\beta^2\mathbb E_{\mu_c}\langle b_g(x),M_c(x)b_g(x)\rangle
\le K_c\,\mathbb E_{\mu_c}\operatorname{Var}_x(g(Y)),
\qquad b_g(x)=\operatorname{Cov}_x(\eta_x([Y]),g(Y)), \tag{14a}
$$

for every invariant $g$ in the range of the physical step $A$, with the finite forms and measurability used in the source proof. Quantifying over all invariant $g$ is also sufficient. The number $K_c$ must be independent of $g$.

Then the same conclusion holds with

$$
\gamma=(1+\operatorname*{ess\,sup}_{c\in\mathcal G}K_c)^{-1}. \tag{14b}
$$

Indeed the proof sets $g=Af$ and $h=Ag$. The fibre Poincaré inequality and (14a) give $V_h\le K_cW$, where $W=\mathbb E_{\mu_c}\operatorname{Var}_x g$. The conditional squared prediction error is at least $V_f+V_h+W-2\sqrt{V_fV_h}$; minimization over $V_h\ge0$ gives $V_f/(1+K_c)$, including $K_c=0$ directly. Integrating over the admitted coarse fields proves (14b).

The pointwise bound (13) implies (14a) with $K_c=\beta^2J_c^{\rm eff}$. The converse is not assumed. An average against a single chosen test or unrelated tangent fields does not establish (14a): the entire prediction class is part of its quantifier. No estimate (14a) with useful Wilson constants is proved here.

## 6. Relation to the chosen endpoint current

The pinned temporal-score note defines $Lu=g$, $V=\nabla u$, and

$$
 I(g)=\mathbb E_\nu\operatorname{Var}_x(\beta V(x)\cdot Y)
     =\mathbb E_\nu\langle V,H_{\rm raw}V\rangle,
 \qquad \mathbb E_\nu|V|^2=\langle g,L^{-1}g\rangle. \tag{15}
$$

If the raw estimate $H_{\rm raw}\preceq K\beta G$ held, then

$$
 I(g)\le K\beta\langle g,L^{-1}g\rangle. \tag{16}
$$

For this route one would still need a retained-source static inverse estimate of order $k/\beta$ to obtain $I(g)\lesssim k\|g\|^2$ at physical lag $t=ka$. An estimate of $H_{\rm eff}$ alone is not (16): it removes a conditional-variance term that is present in the stated current cost. A different current and its divergence identities are now constructed in the [gauge-conditioned current continuation](gauge-conditioned-current/construction.md): conditioning the whole equivariant endpoint current preserves the source and lowers its cost. That construction permits an effective-score bound for the new current; it does not change the raw cost in (15). The replacement in Proposition 3.7 alone does not perform this additional construction.

Conversely, (15) needs only the appropriate **vacuum-weighted average against the specific Poisson fields**. A pointwise supremum on all tangent vectors is stronger. Failure of that stronger bound does not by itself refute the averaged estimate or the physical mass gap.

## Scope of these identities

- Gauge invariance, Ward identities, and the vacuum eigenfunction equation do not supply the missing upper Hessian or covariance estimate. This note does not assert such an estimate for arbitrary invariant $\phi$.
- The gauge-projected conditional law in untransported next-link coordinates is a different observation. On the simple graph considered in the coordination comment, its exact $I/4$ ambient covariance does not replace the aligned law in (1).
- A finite periodic ring generally gives an $x$-dependent tail $\phi_x(y)$. Its normalized score includes $\nabla_x\log\phi_x(y)-\mathbb E_x\nabla_x\log\phi_x(Y)$ in addition to (2). The fixed-tail derivative identities cannot be applied to that full ring score without this term. The orbit integration Ward identity can remain valid at fixed $x$ if the tail is invariant in $y$.
- The product-sphere identities and matrix argument are analytic derivations, not independently machine-checked theorems. Source comparison verified the conventions and the exact proof step in which the effective covariance can be inserted. No numerical experiment or model consultation is represented as a Wilson proof.
