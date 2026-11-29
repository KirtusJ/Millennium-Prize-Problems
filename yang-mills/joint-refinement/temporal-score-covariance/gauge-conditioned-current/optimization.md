# Variational domains, semidefinite costs and full-source comparison

**Author:** Kirtus Justus, with ChatGPT research assistance. This note proves the optimization used in the [current construction](construction.md). All inverses and compactness statements are initially at one fixed finite cutoff.

The least-energy principle is classical. [Doyle–Snell](https://math.dartmouth.edu/~doyle/docs/walks/walks.pdf) gives its orthogonal-energy proof for network flows; [Landim–Mariani–Seo](https://arxiv.org/pdf/1701.00985) gives continuum Dirichlet/Thomson principles under uniform ellipticity for a capacity problem. Neither reference supplies the degenerate, nonlocal, centered-source statement below by itself. We prove the needed form and limit statements explicitly.

## 1. Closed divergence on the original manifold

Let

$$
\mathscr H=L^2_{0,\mathrm{inv}}(\nu),\qquad
\mathscr X=L^2_{\mathrm{eq}}(\nu;TM),\qquad
\mathscr V=H^1_{0,\mathrm{inv}}(\nu).
$$

The subscripts specify centering and gauge invariance or equivariance. Define G = ∇ with domain V and B = G* = −divν, with weak domain

$$
\operatorname{Dom}B
=\{V\in\mathscr X:
\exists F\in\mathscr H,\
\langle V,\nabla u\rangle_\nu=\langle F,u\rangle_\nu
\text{ for every }u\in\mathscr V\}.
\tag{1}
$$

Gauge averaging a test function shows that this is the full weak-divergence condition, not just an invariant part of an arbitrary distribution.

The weighted Laplacian L = BG has a positive centered Poincaré constant and compact inverse at this finite compact cutoff. The constants may deteriorate under refinement. For every F ∈ H,

$$
V_F^{\rm grad}=\nabla L^{-1}F\in\operatorname{Dom}B,\qquad
BV_F^{\rm grad}=F,\qquad
\|V_F^{\rm grad}\|_\nu^2=\langle F,L^{-1}F\rangle_\nu.
\tag{2}
$$

The feasible set is the nonempty, weakly closed affine space

$$
\mathcal F_F=V_F^{\rm grad}+\ker B.
\tag{3}
$$

Closedness follows by passing to the limit in (1), with the right side fixed. Thus an L² limit of fields with divergence F cannot lose the constraint.

## 2. Coercive operator metrics, including nonlocal ones

Let M be a bounded selfadjoint operator on X satisfying

$$
0<mI\preceq M\preceq M_0I.
$$

It need not be a pointwise tensor. The form

$$
a_M(u,w)=\langle\nabla u,M^{-1}\nabla w\rangle_\nu,
\qquad u,w\in\mathscr V,
\tag{4}
$$

is closed and coercive because its norm is equivalent to the centered H¹ norm. Define A_M by this form. Its exact operator domain is

$$
\operatorname{Dom}A_M
=\{u\in\mathscr V:M^{-1}\nabla u\in\operatorname{Dom}B\},
\qquad A_Mu=B M^{-1}\nabla u.
\tag{5}
$$

For nonlocal M this is a form realization; no local elliptic H² or smoothness conclusion is asserted.

The coercive form problem has a unique solution u = A_M⁻¹F. Put

$$
V_{M,F}=M^{-1}\nabla A_M^{-1}F.
$$

Equation (5) gives BV_{M,F} = F. Any other feasible V is V_{M,F}+Z with BZ = 0, and

$$
\langle Z,MV_{M,F}\rangle_\nu
=\langle Z,\nabla u\rangle_\nu
=\langle BZ,u\rangle_\nu=0.
$$

Therefore

$$
\boxed{
\langle V,MV\rangle_\nu
=\langle F,A_M^{-1}F\rangle_\nu
+\|M^{1/2}(V-V_{M,F})\|_\nu^2.
}
\tag{6}
$$

This proves the global minimum and the unique optimizer. It is not an optimization restricted to one Fourier ansatz or one trial family.

For an equivariant metric defined on the full field space, gauge averaging preserves the constraint for invariant F and cannot increase its quadratic cost. The unique optimizer is consequently equivariant. This argument uses the smooth group action on the original manifold; it needs no free action or smooth quotient.

## 3. A semidefinite metric: values without a fictitious inverse

Let H be any bounded positive semidefinite selfadjoint operator on X, possibly nonlocal. The two main examples are the effective score H_eff and the exact current metric M̄ constructed in [construction §5](construction.md#5-an-exact-positive-metric-for-the-barred-current).

For ε > 0 set

$$
H_\epsilon=H+\epsilon I,\qquad
A_\epsilon=B H_\epsilon^{-1}\nabla,\qquad
Q_\epsilon=A_\epsilon^{-1},
\tag{7}
$$

where Aε always has the form domain and operator domain in (4)–(5). Define

$$
m_\epsilon(F)=\min_{V\in\mathcal F_F}
\left(\langle V,HV\rangle_\nu+\epsilon\|V\|_\nu^2\right)
=\langle F,Q_\epsilon F\rangle_\nu,
$$

$$
m_0(F)=\inf_{V\in\mathcal F_F}\langle V,HV\rangle_\nu.
\tag{8}
$$

The same L² divergence domain is used before and after regularization. As ε decreases,

$$
\boxed{m_\epsilon(F)\downarrow m_0(F).}
\tag{9}
$$

Indeed mε ≥ m₀. For any fixed feasible V, the limsup of mε is at most its unregularized cost. Taking the infimum over V proves the reverse inequality. This is a value limit; it needs no attaining field or convergence of optimizers.

Attainment of m₀ for a fixed F is equivalent to boundedness in L² of the regularized optimizers. If an optimizer exists, comparison in (8) bounds their norms by its norm. Conversely, a weakly convergent subsequence stays feasible by (1), and weak lower semicontinuity makes its limit optimal. When attained, regularized minimizers converge strongly to the unique optimizer of minimum ordinary L² norm. Without attainment their norms diverge. In either case,

$$
\epsilon\|V_{\epsilon,F}\|_\nu^2
\le m_\epsilon(F)-m_0(F)\longrightarrow0.
$$

A pointwise pseudoinverse of H generally gives the wrong source problem. In the exact two-dimensional control B = (1,1), H = diag(0,1), F = 1, the true minimum is zero while (B H⁺ B*)⁻¹ gives one. The zero-cost field direction carries the source. The [controls](optimized-current-controls.md) also give an infinite-dimensional nonattainment example.

## 4. Norm convergence at a fixed cutoff

For 0 < ε ≤ 1, insertion of the feasible field (2) gives

$$
0\preceq Q_\epsilon\preceq(\|H\|+1)L^{-1}.
\tag{10}
$$

The positive operators decrease as ε decreases. Their bounded quadratic forms have a positive limit Q₀, and (9) identifies

$$
m_0(F)=\langle F,Q_0F\rangle_\nu.
$$

They converge strongly: for Dε = Qε−Q₀ ≥ 0, a common norm bound gives ||DεF||² ≤ const.⟨F,DεF⟩ → 0.

Here convergence is actually in operator norm. The right side of (10) is compact. Choose a finite-rank spectral projection P of that compact upper bound with tail norm at most δ. Then

$$
\|PD_\epsilon P\|\longrightarrow0,\qquad
\|(I-P)D_\epsilon(I-P)\|\le\delta.
$$

Positivity bounds the cross block by the square root of the product of these two norms. Letting ε decrease and then δ decrease proves

$$
\boxed{\|Q_\epsilon-Q_0\|\longrightarrow0.}
\tag{11}
$$

This proof assumes no commutation of the operators. In a general Hilbert space, decreasing positive operators can converge strongly without norm convergence; compact domination is the additional input here.

The notation Q₀ is intentional. It may have a kernel and need not be the inverse of a densely defined operator on the whole source space. No symbol involving H⁺ is substituted for this limit.

For any fixed orthogonal projection C, (11) also proves

$$
\|C Q_0 C\|
=\lim_{\epsilon\downarrow0}\|C Q_\epsilon C\|
=\sup_{\substack{F=CF\\\|F\|_\nu=1}}\lim_{\epsilon\downarrow0}m_\epsilon(F).
\tag{12}
$$

For C = 0, the empty normalized-source supremum in (12) is defined to be zero. Thus the normalized source supremum and regularization limit commute at one fixed compact cutoff.

## 5. The required order across a refinement family

For a specified family of vacua νℓ, observations Cℓ and physical lags kℓ, the target is

$$
\sup_\ell\frac1{k_\ell}
\sup_{\substack{F=C_\ell F\\\|F\|_{\nu_\ell}=1}}
\lim_{\epsilon\downarrow0}m_{\ell,\epsilon}(F)<\infty.
\tag{13}
$$

There is no proved uniform compact domination or convergence rate in ℓ. Equation (12) does not exchange the ε limit with the outer supremum in (13).

For example, the scalar algebraic family Bℓ = 1/ℓ, Hℓ = 0 and F = 1 has

$$
m_{\ell,\epsilon}=\epsilon\ell^2,\qquad m_{\ell,0}=0.
$$

The supremum of the limits is zero, while the limit of the suprema is infinite. This is a non-Wilson control.

A bound at a common positive ε, uniform in ℓ and the full source sphere, is sufficient for (13), but can be stronger than needed. Fixed-cutoff norm convergence permits choosing εℓ separately after the relevant bounds are known; it does not provide a computable uniform scale. Near-minimizing vector fields suffice for the current inequalities even if their ordinary L² norms diverge as ε decreases.

## 6. Exact-current and effective-score endpoints

Apply the construction to H = M̄, the bounded positive nonlocal metric in [construction](construction.md). Let Q_cur be its limiting source operator. Then

$$
m_{\rm cur}(F)=\langle F,Q_{\rm cur}F\rangle_\nu,
\qquad
\inf_{BV=F}\mathscr C_{\bar q}(V)
=\|F\|_\nu^2+m_{\rm cur}(F),
$$

$$
K_k^{-1}\preceq I+\frac1k Q_{\rm cur}
\quad\text{on the centered invariant scalar space}.
\tag{14}
$$

For the full-P₁ projection C define

$$
\Theta_{\rm cur}=\frac1k\|C Q_{\rm cur}C\|.
$$

Compression of (14), followed by energy Cauchy–Schwarz, gives

$$
\boxed{
\|K_k^{-1/2}C\|^2\le1+\Theta_{\rm cur},
\qquad
\mathcal E_k(w)\ge\frac{\|Cw\|_\nu^2}{1+\Theta_{\rm cur}}.
}
\tag{15}
$$

Explicitly, test any centered invariant w against a unit retained F, bound |⟨w,F⟩| by E_k(w)¹ᐟ²⟨F,K_k⁻¹F⟩¹ᐟ², and take the supremum over the entire retained unit sphere. This proves the all-vector form C ⪯ (1+Θ_cur)K_k. It does not invert C K_k C, and it assumes no commutation or smoothness preservation by C.

For H = H_eff let the limiting operator be Q_eff and Θ_eff = ||C Q_eff C||/k. The score-only bound gives

$$
K_k^{-1}\preceq(1+1/k)I+\frac2k Q_{\rm eff},
\qquad
\Theta_{\rm cur}\le1/k+2\Theta_{\rm eff}.
\tag{16}
$$

The finite-cutoff strict domains and full-observation meaning are consistent with [A4's interface](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/7ba05d171f6005f27c3c71cff1648addc669b46a/yang-mills/joint-refinement/poisson-source-interface/INTERFACE.md). The bounded-factorization viewpoint has the classical precedent of [Douglas, Theorem 1](https://home.agh.edu.pl/~rudol/Operat/DouglasFactorizationLemma.pdf); its unbounded extension is not being invoked to suppress a domain condition.

The uniform bound for Θ_cur or Θ_eff in the actual isotropic family is **not proved** here.

## 7. Vertical fields and raw-current comparisons

Any equivariant L² field Z tangent to gauge orbits almost everywhere has BZ = 0 weakly. Its pairing with gradients of invariant H¹ functions vanishes; gauge averaging arbitrary test functions gives the full distributional statement.

Projection onto the orbit tangent spaces is a measurable equivariant contraction even when orbit dimensions change, for example as a limit of regularized projections built from the fundamental gauge fields. Removing a field's vertical component therefore preserves its divergence. H_eff annihilates vertical directions, so this removal leaves the effective-score cost unchanged. No horizontal coercivity or absence of additional null directions is asserted.

For β > 0 the raw score is coercive at a fixed cutoff. The strictly positive conditional density p_x(y) has a common Haar lower bound η > 0; hence

$$
\operatorname{Var}_{p_x}\!\left(\beta\sum_e v_e\cdot Y_e\right)
\ge\eta\,\operatorname{Var}_{\rm Haar}
\!\left(\beta\sum_e v_e\cdot Y_e\right)
=\frac{\eta\beta^2}{4}|v|^2.
\tag{17}
$$

This elementary η can deteriorate with volume and coupling. It is sufficient for the fixed-cutoff coercive realization of M_raw = H_raw+βT. At β = 0 the independent-endpoint case is handled directly, without inverting a zero metric.

On the periodic cubic spatial SU(2) lattice with N ≥ 5 and unit-round link metrics, the stronger one-link argument at isotropic coupling β in [G4's pinned score note](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/c4c8478e5489b827c7e6214de20068e5ef56fd18/yang-mills/joint-refinement/tree-coarse-decorrelation/temporal-score.md) applies pointwise to arbitrary tangent fields and gives an absolute cΓ > 0 with

$$
H_{\rm raw}(x)\succeq
\alpha_\beta I,\qquad
\alpha_\beta=\frac{c_\Gamma\beta^2}{13(1+6\beta)^2}.
\tag{18}
$$

Indeed the sum of single-link conditional variances is at most 13 times the full score variance, while each one-link staple covariance has the stated positive floor. This is a conditional-law assertion before any choice of V. Every feasible field has ordinary norm at least that of ∇L⁻¹F. Consequently,

$$
m_{\rm raw}(F)\ge\alpha_\beta\langle F,L^{-1}F\rangle_\nu.
\tag{19}
$$

Solenoidal optimization does not remove this raw static-inverse obstruction. The comparisons H_eff ⪯ H_raw and M̄ ⪯ M_raw do not transmit that lower bound to the effective metric. Its pointwise degeneracy, by itself, also does not decide any integrated retained-source bound.

Finally, the earlier derivative criterion necessarily requires

$$
\|CL^{-1}C\|\le\frac{C_*k}{2+18\beta},
$$

because D₂(u) = ||Hess u||²+2||∇u||². This condition is necessary for that particular sufficient criterion, not asserted necessary for the physical gap. Conversely, when the earlier derivative hypothesis holds, its bound A+2I_raw ≤ C_*kA and (16) give Θ_cur ≤ C_*, recovering exactly its physical coefficient (1+C_*)⁻¹. Thus the new construction is compatible with the earlier constants without importing that stronger derivative hypothesis.

## 8. Scope

The current family, the field metric, the weak domain, the source projection and the order of limits are all specified. What remains is a uniform bound on the corresponding source operator for the actual isotropic vacuum, followed by the separate coarse-return and continuum obligations. The [exact circle control](optimized-current-controls.md#6-a-genuine-circle-kernel-optimization-still-need-not-track-the-physical-gap) shows why even the optimized current family is not a characterization of the physical gap.
