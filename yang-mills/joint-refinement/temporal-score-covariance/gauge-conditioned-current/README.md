# Gauge-conditioned currents and an optimized physical comparison

**Author:** Kirtus Justus. Prepared with ChatGPT research assistance, 28 November 2026, America/Vancouver (29 November UTC). Finite-cutoff mathematical continuation by Director B4. The full isotropic, refinement-uniform estimate remains open.

The [earlier score identities](../identities.md#6-relation-to-the-chosen-endpoint-current) separated the orbit-effective score from the raw endpoint-current cost and left a specific construction step open. This note supplies that step: condition the **whole divergence current** on the gauge-invariant endpoint data. Its source remains unchanged, its exact cost decreases, and its endpoint variance is the orbit-effective score. One may then optimize over all equivariant fields with the prescribed divergence, rather than require the unweighted Poisson gradient.

Retaining the mixed endpoint term also gives a positive nonlocal field metric and an exact minimum within this conditioned-current family. A uniform bound on its source operator would yield the full-P₁ physical energy comparison.

These are proved finite-cutoff implications and variational identities. They do not supply a uniform Wilson score estimate. The [controls](optimized-current-controls.md) include a positive reversible kernel with a uniform physical gap but an unbounded optimized score budget, so the new sufficient criterion is not asserted to be necessary for physical mixing.

## 1. Setting

Use the ordinary finite spatial SU(2) Wilson slice, with unit-round link metrics, normalized Haar measure, actual positive Perron vacuum Ω and ν = Ω² dx. The temporal coupling is β; the spatial half-weight W is smooth, positive and gauge invariant. For the isotropic model, W has the usual spatial coupling β.

Let

$$
q(x,y)=\lambda^{-1}\Omega(x)W(x)
e^{\beta\sum_e x_e\cdot y_e}W(y)\Omega(y)
$$

be the reversible endpoint density. Both marginals are ν. Write S for its positive transfer on centered invariant scalar functions, and

$$
K_k=I-S^k,\qquad
\mathcal E_k(w)=\langle w,K_kw\rangle_\nu.
$$

At each fixed finite cutoff, K_k has a bounded inverse on this centered space. No cutoff-uniform bound is assumed.

The projection C is the agreed full-P₁ conditional expectation on that physical space. The argument only uses its orthogonal-projection property. It differentiates neither C nor a singular quotient and assumes no commutation of C with S.

Let B = −divν on equivariant tangent fields, with weak L² divergence. For a centered invariant source F, a feasible field satisfies BV = F. The standard choice ∇Lν⁻¹F, with Lν = B∇, is feasible; it is not the only choice.

## 2. A current with the effective score

Let G be the compact spatial gauge group and define

$$
\Lambda(x,y)=\int_G e^{\beta\sum_e x_e\cdot(g\cdot y)_e}\,dg,
\qquad
\bar q(x,y)=\int_G q(x,g\cdot y)\,dg.
$$

The density q̄ is invariant under separate endpoint gauge transformations. It has the same marginals and the same transfer S on invariant functions.

For a smooth equivariant feasible V, define the raw endpoint divergences b_x, b_y and current j = b_x − b_y using q. Define their barred counterparts using q̄. Under the auxiliary probability density q̃(x,g,y) = q(x,g·y),

$$
\boxed{\quad
\bar j(x,y)
=\mathbb E_{\widetilde q}[j(x,g\cdot y)\mid x,y].
\quad}
\tag{1}
$$

The y-endpoint identity uses equivariance of V and the isometry of the gauge action. Conditioning just selected ambient components would not establish (1).

Consequently,

$$
\frac12\mathbb E_{\bar q}\bar j^2
\le\frac12\mathbb E_q j^2,
\qquad
\mathbb E_{\bar q}[\bar j\mid X]=F(X).
\tag{2}
$$

Write H_eff for the orbit-effective score tensor defined in the [earlier identities](../identities.md), and set

$$
I_{\rm eff}(V)=
\mathbb E_\nu\langle V,H_{\rm eff}V\rangle.
$$

The squared x-endpoint divergence is exactly ||F||² + I_eff(V). Cauchy–Schwarz on the two endpoint divergences, followed by the physical clock inequality, gives

$$
\boxed{
\langle F,K_k^{-1}F\rangle_\nu
\le(1+1/k)\|F\|_\nu^2+\frac{2}{k}I_{\rm eff}(V).
}
\tag{3}
$$

No positivity claim about a mixed Hessian of log Λ is needed. This is a bound for the newly constructed current, not a substitution into the old raw mixed-Hessian formula. The [complete construction](construction.md) proves (1)–(3), identifies the exact conditional-variance losses, and extends the result to the weak divergence domain.

## 3. Optimize the field, retaining the full source quantifier

Define

$$
m_{\rm eff}(F)=
\inf_{\substack{V\in\operatorname{Dom}B\\BV=F}}
\mathbb E_\nu\langle V,H_{\rm eff}V\rangle,
\tag{4}
$$

where V is equivariant. Attainment is not assumed. Taking the infimum in (3) is valid because its left side does not depend on V.

The effective tensor can be singular. For ε > 0, put

$$
H_\epsilon=H_{\rm eff}+\epsilon I,\qquad
A_\epsilon=B H_\epsilon^{-1}\nabla
$$

as the operator defined by its closed form on centered invariant H¹ functions. Then

$$
m_\epsilon(F)=\langle F,A_\epsilon^{-1}F\rangle,\qquad
V_\epsilon=H_\epsilon^{-1}\nabla A_\epsilon^{-1}F,
\qquad
m_\epsilon(F)\downarrow m_{\rm eff}(F).
\tag{5}
$$

These statements concern the value of the optimization problem. They do not assume an inverse of H_eff, an L² limit of Vε, or a smooth quotient stratum. The [variational proof](optimization.md) gives the domains and proves operator-norm convergence of the inverse forms at each fixed cutoff. It also explains why that limit cannot automatically be exchanged with a supremum over refinements.

For each specified cutoff and lag k, define

$$
\Theta_{\rm eff}
=\frac1k\sup_{\substack{F=CF,\ \nu(F)=0\\\|F\|_\nu=1}}
m_{\rm eff}(F).
\tag{6}
$$

The entire full-P₁ unit sphere is part of this definition. Equations (3)–(6) imply

$$
\|K_k^{-1/2}C\|^2\le1+1/k+2\Theta_{\rm eff},
$$

$$
\boxed{
\mathcal E_k(w)\ge
\frac{\|Cw\|_\nu^2}{1+1/k+2\Theta_{\rm eff}}
\quad\text{for every centered invariant }w.
}
\tag{7}
$$

A uniform bound on Θ_eff along the required volume/refinement family, with the prescribed physical lag t = ka, is a sufficient missing Wilson estimate. A bound for one source, one graph, or one cutoff does not establish it.

## 4. Exact optimization of the full current

There is a stronger target than the score-only bound. Define the bounded selfadjoint mixed field operator by

$$
\langle V,\bar R W\rangle_\nu
=\mathbb E_{\bar q}
[\operatorname{Hess}_{xy}\log\Lambda(V(X),W(Y))],
\qquad
\bar M=H_{\rm eff}+\bar R.
$$

The [construction](construction.md#5-an-exact-positive-metric-for-the-barred-current) proves

$$
\mathscr C_{\bar q}(V)=\|BV\|_\nu^2+\langle V,\bar M V\rangle_\nu,
\qquad \bar M\succeq0.
\tag{8}
$$

The mixed operator R̄ has no assumed sign. Positivity of the sum follows from current duality and the positive physical transfer. It does not assume a uniform physical gap. The generally nonlocal metric M̄ is treated by the same regularized closed-form construction as (5).

Let Q_cur be its limiting source operator, so that

$$
m_{\rm cur}(F)=
\inf_{BV=F}\langle V,\bar M V\rangle_\nu
=\langle F,Q_{\rm cur}F\rangle_\nu,
\qquad
\Theta_{\rm cur}=\frac1k\|C Q_{\rm cur}C\|.
$$

The exact optimization within this current family and the clock give

$$
\boxed{
\langle F,K_k^{-1}F\rangle_\nu
\le\|F\|_\nu^2+\frac1k m_{\rm cur}(F),
\qquad
\mathcal E_k(w)\ge\frac{\|Cw\|_\nu^2}{1+\Theta_{\rm cur}}.
}
\tag{9}
$$

The full-P₁, volume, refinement and physical-lag quantifiers remain those stated above. The sufficient uniform bound on Θ_cur is open. Its relation to the simpler score budget is

$$
m_{\rm cur}(F)\le\|F\|_\nu^2+2m_{\rm eff}(F),
\qquad
\Theta_{\rm cur}\le1/k+2\Theta_{\rm eff}.
\tag{10}
$$

No reverse ordering of m_cur and m_eff is asserted.

### Relation to the raw gradient route

Pointwise data processing and admissibility of the old gradient imply

$$
m_{\rm eff}(F)
\le m_{\rm raw}(F)
\le I_{\rm raw}(\nabla L_\nu^{-1}F).
\tag{11}
$$

One also has m_eff(F) ≤ I_eff(∇Lν⁻¹F). Gauge conditioning removes latent alignment variation; field optimization permits divergence-free corrections. Neither comparison asserts strict improvement for the full Wilson model.

For β > 0 the raw score is strictly positive at each fixed cutoff. With the ambient componentwise unprojected transfer, define

$$
M_{\rm raw}=H_{\rm raw}+\beta T,\qquad
T=P_{\rm tan}(S_{\rm lift}\otimes I)P_{\rm tan},
\quad 0\preceq T\preceq I.
$$

Then

$$
0\preceq\bar M\preceq M_{\rm raw},
\qquad
\inf_{BV=F}\mathscr C_q(V)
=\|F\|_\nu^2+
\langle F,(B M_{\rm raw}^{-1}\nabla)^{-1}F\rangle_\nu.
\tag{12}
$$

This optimizes the raw vector-field-generated current. Both optimized families can still cost more than an unrestricted antisymmetric endpoint current. [Construction §6](construction.md#6-what-remains-beyond-optimization) identifies the excess as an exact nonnegative residual norm; the circle control makes it unbounded while the physical gap stays positive.

The [optimization note](optimization.md) also preserves the raw static-inverse floor and the physical-return floors. The raw lower bound does not pass to the effective tensor through these upper comparisons.

## 5. Open estimate and verification scope

The construction removes the previously missing justification for using the effective score in a **different** endpoint current. It does not prove Θ_eff is uniformly bounded. The earlier [conditional derivative criterion](../continuation-review/source-derivative-criterion.md) remains a sufficient route through the raw gradient budget; it does not become an assumption of this new route.

The supplied controls establish three distinctions: a solenoidal correction can lower a weighted score cost; even its optimum can greatly exceed the exact physical inverse cost; and a regularization limit at each cutoff need not commute with a family supremum. They are exact mathematical controls, not Wilson simulation data.

[Review and source coverage](review.md) identify the pinned G4 and A4 inputs, internal challenge scope and executed checks. Reviews share the same ChatGPT model family and runtime. No external referee acceptance, formal verification, new Wilson Monte Carlo, full isotropic uniformity, or Yang–Mills mass-gap result is claimed.
