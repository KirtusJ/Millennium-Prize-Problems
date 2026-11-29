# Construction of the gauge-conditioned current

**Author:** Kirtus Justus, with ChatGPT research assistance. This proof extends the prescribed-divergence construction in G4's [one-step note](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/c4c8478e5489b827c7e6214de20068e5ef56fd18/yang-mills/joint-refinement/tree-coarse-decorrelation/one-step-current.md) and [raw-score note](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/c4c8478e5489b827c7e6214de20068e5ef56fd18/yang-mills/joint-refinement/tree-coarse-decorrelation/temporal-score.md). It supplies the additional construction left open in [B4's score identities §6](../identities.md#6-relation-to-the-chosen-endpoint-current).

## 1. Endpoint laws and field domain

Work on a fixed finite product of round SU(2) link manifolds M. Its compact gauge group G acts by isometries preserving Haar measure, the spatial half-weight W and the Perron vacuum Ω. Set ν = Ω² dx and

$$
q(x,y)=\lambda^{-1}\Omega(x)W(x)c(x,y)W(y)\Omega(y),
\qquad c(x,y)=e^{\beta\sum_e x_e\cdot y_e}.
\tag{1}
$$

The density is smooth, strictly positive, symmetric and invariant under simultaneous gauge transformations. Both marginals are ν. Its unprojected vacuum transfer S_lift is positive and selfadjoint: the exponential dot kernel is positive definite by its tensor-power expansion, and multiplication by positive endpoint weights preserves positivity. On invariant functions it is the physical transfer S.

At this fixed cutoff the top eigenvalue is simple and the centered norm is less than one. In particular K_k = I − Sᵏ has a bounded centered inverse. The conclusions below do not assume a bound uniform over cutoffs.

A field V is equivariant when V(g·x) = Dg_x V(x). Begin with smooth V and put

$$
B V=-\operatorname{div}_\nu V=F,\qquad \nu(F)=0.
$$

Then F is invariant. The extension to equivariant L² fields with weak L² divergence is given in §7. No curl-free condition is imposed.

Define

$$
\bar q(x,y)=\int_G q(x,g\cdot y)\,dg,
\qquad
\Lambda(x,y)=\int_G c(x,g\cdot y)\,dg.
\tag{2}
$$

Haar invariance and simultaneous invariance of q show that q̄ is separately gauge invariant. Replacing g by g⁻¹ and exchanging x and y shows that it is symmetric. Its two marginals are again ν. For every invariant f, changing variables y to g·y in the integral gives S̄f = Sf. On the full scalar space S̄ is the gauge-invariant compression of S_lift and remains positive.

All derivatives in this proof are on the original smooth manifold M. No quotient chart or constant orbit dimension is assumed.

## 2. Endpoint divergence does not require a gradient

For either endpoint law r = q or r = q̄, define

$$
b_x^r=-r^{-1}\operatorname{div}_x(rV(x)),\qquad
b_y^r=-r^{-1}\operatorname{div}_y(rV(y)),\qquad
j^r=b_x^r-b_y^r.
\tag{3}
$$

Here div without a ν subscript is divergence in Haar volume. Marginalization and integration by parts on the compact manifold give

$$
\mathbb E_r[b_x^r\mid X]=F(X),\qquad
\mathbb E_r[b_y^r\mid X]=0.
\tag{4}
$$

Symmetry makes jʳ antisymmetric. Consequently, for every smooth centered invariant w,

$$
\langle w,F\rangle_\nu
=\frac12\mathbb E_r[(w(X)-w(Y))j^r].
\tag{5}
$$

Write the x-endpoint conditional score as

$$
\sigma_r(x,y)=\nabla_x\log\frac{r(x,y)}{\nu(x)},
\qquad z_r(x,y)=\langle V(x),\sigma_r(x,y)\rangle.
$$

Its conditional mean at fixed x is zero. Expanding (3),

$$
b_x^r=F(X)-z_r,\qquad
\mathbb E_r[(b_x^r)^2]=\|F\|_\nu^2+I_r(V),
\quad
I_r(V)=\mathbb E_r z_r^2.
\tag{6}
$$

These equations depend on the divergence constraint, not on representing V as a gradient.

## 3. Condition the entire current

Introduce the probability density on M × G × M

$$
\widetilde q(x,g,y)=q(x,g\cdot y).
\tag{7}
$$

Its (x,y) marginal is q̄. The conditional gauge density is c(x,g·y)/Λ(x,y), since WΩ is invariant. On making the change z = g·y, the (x,z) marginal is q.

Differentiation under the compact group integral immediately gives

$$
\mathbb E_{\widetilde q}[b_x^q(x,g\cdot y)\mid x,y]
=b_x^{\bar q}(x,y).
\tag{8}
$$

For the other endpoint, equivariance is essential. Under the isometry y ↦ g·y, the push-forward of V(y) is V(g·y). Thus

$$
\operatorname{div}_y\!\left(q(x,g\cdot y)V(y)\right)
=
\left.\operatorname{div}_z\!\left(q(x,z)V(z)\right)\right|_{z=g\cdot y}.
$$

Averaging this identity gives the counterpart of (8) for b_y. Therefore

$$
\boxed{
j^{\bar q}(x,y)
=\mathbb E_{\widetilde q}[j^q(x,g\cdot y)\mid x,y].
}
\tag{9}
$$

This averages the whole antisymmetric current with the correct conditional gauge weight. It does not project each ambient quaternion component in the raw mixed term.

Define its squared cost by

$$
\mathscr C_r(V)=\frac12\mathbb E_r[(j^r)^2].
$$

Conditional variance gives the exact loss

$$
\boxed{
\mathscr C_q(V)-\mathscr C_{\bar q}(V)
=\frac12\mathbb E_{\bar q}
\operatorname{Var}_{\widetilde q}\!\left(j^q(x,g\cdot y)\mid x,y\right)
\ge0.
}
\tag{10}
$$

The barred current is invariant under separate endpoint gauge transformations. Hence its expectation, including its squared cost, is the same under q and q̄. Equation (4) nevertheless uses q̄ directly, avoiding any implicit change of conditional law.

## 4. The effective score and the clock

Conditional differentiation in (7) also yields

$$
\sigma_{\bar q}(x,y)
=\mathbb E_{\widetilde q}[\sigma_q(x,g\cdot y)\mid x,y].
\tag{11}
$$

For the raw law,

$$
\sigma_q(x,y)=\beta\Pi_x(y-m_x),\qquad m_x=\mathbb E_q[Y\mid X=x].
$$

The conditional gauge average in (11) is precisely the transfer-weighted orbit mean in the [earlier identities](../identities.md). Its covariance is H_eff. In particular,

$$
I_{\bar q}(V)=I_{\rm eff}(V),\qquad
I_q(V)=I_{\rm raw}(V),
$$

$$
I_{\rm raw}(V)-I_{\rm eff}(V)
=\mathbb E_{\bar q}\operatorname{Var}_{\widetilde q}
(z_q(x,g\cdot y)\mid x,y)\ge0.
\tag{12}
$$

Equation (6) and half of (a−b)² ≤ a²+b² give

$$
\mathscr C_{\bar q}(V)\le2(\|F\|_\nu^2+I_{\rm eff}(V)).
\tag{13}
$$

This estimate uses no sign for a mixed derivative of log Λ. By (5), Cauchy–Schwarz and inverse-energy duality,

$$
\langle F,K_1^{-1}F\rangle_\nu\le\mathscr C_{\bar q}(V).
\tag{14}
$$

The scalar inequality

$$
(1-s^k)^{-1}\le1-1/k+[k(1-s)]^{-1},
\qquad 0\le s<1,
$$

applies by spectral calculus to the positive physical S. Combining it with (13)–(14) proves

$$
\boxed{
\langle F,K_k^{-1}F\rangle_\nu
\le(1+1/k)\|F\|_\nu^2+\frac2k I_{\rm eff}(V).
}
\tag{15}
$$

The same proof with q gives the old raw-score bound for arbitrary equivariant feasible fields.

## 5. An exact, positive metric for the barred current

The effective score bound is convenient but loses some information about the mixed endpoint term. That term can also be retained.

On the equivariant tangent-field Hilbert space, define the bounded selfadjoint operator R̄ by

$$
\langle V,\bar R W\rangle_\nu
=
\mathbb E_{\bar q}\!
\left[\operatorname{Hess}_{xy}\log\Lambda
(V(X),W(Y))\right].
\tag{16}
$$

The smooth kernel and positive vacuum density on a compact manifold make this bilinear form bounded on L² fields. Reversibility and interchange of the mixed derivatives make it symmetric. Define

$$
\bar M=H_{\rm eff}+\bar R.
\tag{17}
$$

Double endpoint integration by parts in (3) gives

$$
\mathbb E_{\bar q}[b_x^{\bar q}b_y^{\bar q}]
=-\langle V,\bar R V\rangle_\nu,
\qquad
\boxed{
\mathscr C_{\bar q}(V)=\|BV\|_\nu^2+\langle V,\bar M V\rangle_\nu.
}
\tag{18}
$$

There is no sign assumption on R̄. The sum M̄ is nevertheless positive.

To see this without assuming a uniform inverse bound, use w = F = BV in (5). Since S is positive, E₁(F) ≤ ||F||². Cauchy–Schwarz then gives ||F||⁴ ≤ ||F||² C̄(V), so C̄(V) ≥ ||F||², including F = 0 directly. Equation (18) proves positivity on smooth equivariant fields. Their L² density and boundedness of M̄ extend it to the whole field space.

For the raw current, the mixed Hessian is β times the ambient dot pairing. Put

$$
T=P_{\rm tan}(S_{\rm lift}\otimes I_{4|E|})P_{\rm tan},
\qquad M_{\rm raw}=H_{\rm raw}+\beta T.
\tag{19}
$$

Here P_tan is orthogonal tangent projection in the ambient field space. Positivity and contractivity of S_lift give 0 ⪯ T ⪯ I. The gauge action commutes with this compression, so it preserves the equivariant field space. The raw cost is

$$
\mathscr C_q(V)=\|BV\|_\nu^2+\langle V,M_{\rm raw}V\rangle_\nu.
$$

Subtracting (18) and using (10), then extending by L² density, proves the operator comparison

$$
\boxed{0\preceq\bar M\preceq M_{\rm raw}.}
\tag{20}
$$

This is an operator inequality on fields; R̄ and M̄ are generally nonlocal. It is not a pointwise comparison of mixed Hessian tensors.

Let

$$
m_{\rm cur}(F)=\inf_{BV=F}\langle V,\bar M V\rangle_\nu.
\tag{21}
$$

The variational domain and regularized inverse formula are proved in [optimization.md](optimization.md). Equations (14), (18) and the clock imply the exact-family bound

$$
\boxed{
\langle F,K_k^{-1}F\rangle_\nu
\le\|F\|_\nu^2+\frac1k m_{\rm cur}(F).
}
\tag{22}
$$

Furthermore,

$$
m_{\rm cur}(F)\le m_{M_{\rm raw}}(F),\qquad
m_{\rm cur}(F)\le\|F\|_\nu^2+2m_{\rm eff}(F).
\tag{23}
$$

The second comparison follows by minimizing (13) after subtracting ||F||². No reverse ordering between m_cur and m_eff is asserted.

## 6. What remains beyond optimization

The optimum over vector fields need not be the optimum over all antisymmetric endpoint currents.

Let u = K₁⁻¹F and j_* = u(X)−u(Y), under q̄. Its conditional divergence is F and its cost is ⟨F,K₁⁻¹F⟩. For every feasible V, j̄(V)−j_* has zero conditional mean at either endpoint. It is therefore orthogonal in endpoint L² to every endpoint difference, including j_*. Hence

$$
\mathscr C_{\bar q}(V)
=\langle F,K_1^{-1}F\rangle_\nu
+\frac12\|j^{\bar q}(V)-j_*\|_{L^2(\bar q)}^2.
\tag{24}
$$

Taking the infimum,

$$
\boxed{
m_{\rm cur}(F)
=\langle F,(K_1^{-1}-I)F\rangle_\nu
+\frac12\inf_{BV=F}
\|j^{\bar q}(V)-j_*\|_{L^2(\bar q)}^2.
}
\tag{25}
$$

No minimizing vector field is needed for this equality of infima. The second term is a restriction cost of this current family. A divergent upper estimate can come from that restriction even if the physical inverse stays bounded.

The analogous score projection has the same scope. For the operator Jf = f(Y)−Sf(X) on physical functions, J*J = I−S². From (4) and (6), J*z_eff = SF. Therefore

$$
I_{\rm eff}(V)
=\langle F,S^2(I-S^2)^{-1}F\rangle_\nu
+\|z_{\rm eff}-J(I-S^2)^{-1}SF\|_{L^2(\bar q)}^2.
\tag{26}
$$

The residual has zero conditional mean at both endpoints. Equation (26) separates physical return from the selected-field score residual; it does not identify the static and physical spectra.

The circle control in [controls.md](optimized-current-controls.md) has a uniform positive physical gap but an unbounded minimum in (25). Thus even the exact optimized-current criterion is a sufficient route, not a characterization of physical mixing.

## 7. Weak fields, centering and retained sources

Let the field domain consist of equivariant V ∈ L²(ν;TM) with BV ∈ L²(ν) in the weak sense. Smooth equivariant fields are dense in its divergence graph norm. One can mollify the flux in local charts, use a smooth partition of unity and then average over the compact gauge group. The positive smooth density, compactness and isometric action preserve convergence of both V and its divergence.

At a fixed cutoff all raw and effective score operators are bounded. Thus if V_n → V and BV_n → F in L², then z(V_n), both endpoint divergences and their currents converge in the corresponding endpoint L² spaces. Equations (4)–(26) pass to the limit. The fixed-cutoff physical inverse is bounded; its use here asserts no uniform regularity or inverse bound.

For arbitrary centered invariant F ∈ L², the unweighted solution ∇Lν⁻¹F lies in this graph domain. Smooth approximating sources need not be retained by C: the current inequalities hold on the full centered invariant space before their compression to the retained space. This avoids assuming that C preserves smoothness. The source quantifier in the final physical comparison is the complete retained unit sphere, as in [A4's pinned strict-domain interface](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/7ba05d171f6005f27c3c71cff1648addc669b46a/yang-mills/joint-refinement/poisson-source-interface/INTERFACE.md).

The proofs were written for real fields and functions. Applying them to real and imaginary parts gives the corresponding Hermitian forms without an additional numerical factor.
