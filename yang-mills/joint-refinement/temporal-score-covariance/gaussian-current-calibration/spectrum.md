# The full Gaussian source spectrum and its invariant norm

**Author:** Kirtus Justus, with ChatGPT research assistance. This proof treats the noncompact Gaussian model directly. Compactness of the Wilson configuration manifold is not an assumption that can be transferred to this model.

## 1. Gaussian law, transfer and weak divergence

Let $\nu=N(0,I_d)$, let $0<q_i<1$, and let

$$
(Sf)(x)=
\mathbb E f\!\left((q_ix_i+\sqrt{1-q_i^2}\,\xi_i)_{i=1}^d\right).
$$

The stationary endpoint law is

$$
r(dx\,dy)=h(x,y)\,\nu(dx)\nu(dy),
$$

where the symmetric Mehler density is

$$
h(x,y)=
\prod_i(1-q_i^2)^{-1/2}
\exp\!\left[
\sum_i
\frac{2q_ix_iy_i-q_i^2(x_i^2+y_i^2)}
{2(1-q_i^2)}
\right].
\tag{1}
$$

Write $\psi_\alpha=\prod_i\mathrm{He}_{\alpha_i}/\sqrt{\alpha_i!}$ for the orthonormal probabilists' Hermite basis. The normalization is recorded in [NIST DLMF Table 18.3.1](https://dlmf.nist.gov/18.3#T1); [DLMF 18.18.28](https://dlmf.nist.gov/18.18.E28), after scaling its coordinates by $1/\sqrt2$, gives (1). DLMF §18.18(i) also states L² convergence of Hermite expansions.

Gaussian conditioning of the generating function

$$
\mathcal E_t(x)=e^{t\cdot x-|t|^2/2}
$$

gives $S\mathcal E_t=\mathcal E_{(q_it_i)}$. Comparing coefficients proves

$$
S\psi_\alpha=\lambda_\alpha\psi_\alpha,\qquad
\lambda_\alpha=\prod_iq_i^{\alpha_i}.
\tag{2}
$$

All q values are strictly between zero and one. Consequently S is a positive selfadjoint Markov contraction, and its centered norm is $q_*=\max_iq_i<1$.

Define the closed gradient G on Gaussian H¹ and its adjoint B on vector fields. On polynomials,

$$
G_i\psi_\alpha=\sqrt{\alpha_i}\psi_{\alpha-e_i},
\qquad
B_i=x_i-\partial_i,\qquad
B_i\psi_\beta=\sqrt{\beta_i+1}\psi_{\beta+e_i}.
\tag{3}
$$

The adjoint identity follows by Gaussian integration by parts. The closed scalar operator $L=BG$ is the number operator: $L\psi_\alpha=|\alpha|\psi_\alpha$.

For a field $V_i=\sum_\beta v_{i,\beta}\psi_\beta$, its exact divergence domain is

$$
\operatorname{Dom}B=
\left\{V\in L^2(\nu;\mathbb R^d):
\sum_{\alpha\ne0}
\left|\sum_{i:\alpha_i>0}
\sqrt{\alpha_i}v_{i,\alpha-e_i}\right|^2<\infty\right\}.
\tag{4}
$$

The sum inside the absolute value is the coefficient of BV. Testing first against Hermite polynomials and then against the H¹ closure proves equivalence with weak divergence.

Truncating each field to total Hermite degree at most n gives convergence of both V and BV. This is a polynomial core for the divergence graph norm, including fields with cancellations between component divergences. Truncation by total degree also commutes with every orthogonal color action below.

Every centered $F=\sum_{\alpha\ne0}f_\alpha\psi_\alpha$ is feasible: the field $GL^{-1}F$ has coefficients

$$
v_{i,\alpha-e_i}=\frac{\sqrt{\alpha_i}}{|\alpha|}f_\alpha,
\qquad
\|GL^{-1}F\|^2
=\sum_{\alpha\ne0}\frac{|f_\alpha|^2}{|\alpha|}
\le\|F\|^2.
\tag{5}
$$

These formulas establish the required noncompact domain without a boundary condition at infinity being silently omitted.

## 2. The raw current metric

For a polynomial field with BV = F, define the conditional score and endpoint divergences by

$$
\sigma_i(x,y)=\partial_{x_i}\log h(x,y)
=\frac{q_i}{1-q_i^2}(y_i-q_ix_i),
$$

$$
z_V(x,y)=V(x)\cdot\sigma(x,y),\qquad
b_x=F(x)-z_V(x,y),\qquad
b_y=F(y)-z_V(y,x),\qquad j_V=b_x-b_y.
\tag{6}
$$

Equivalently these are negative endpoint divergences of the joint Lebesgue density. Conditional Gaussian moments give

$$
\mathbb E_r(z_V\mid X)=0,\qquad
\mathbb E_r z_V^2
=\sum_i\frac{q_i^2}{1-q_i^2}\|V_i\|^2.
\tag{7}
$$

Polynomial integration by parts at both endpoints is legitimate because the nondegenerate joint Gaussian has Gaussian tails. Since
$\partial_{x_i}\partial_{y_j}\log h
=\delta_{ij}q_i/(1-q_i^2)$, it gives

$$
\mathbb E_r(b_xb_y)
=-\sum_i\frac{q_i}{1-q_i^2}\langle V_i,SV_i\rangle.
$$

Therefore

$$
\boxed{
\frac12\mathbb E_rj_V^2
=\|BV\|^2+\langle V,M_{\rm raw}V\rangle,
\qquad
(M_{\rm raw}V)_i
=\frac{q_i^2}{1-q_i^2}V_i
+\frac{q_i}{1-q_i^2}SV_i.
}
\tag{8}
$$

In this vector metric, S acts on each full unprojected scalar component of the field. Those components need not be invariant.

At this fixed finite set of modes,

$$
0<\min_i\frac{q_i^2}{1-q_i^2}\,I
\preceq M_{\rm raw}
\preceq\frac{q_*}{1-q_*}\,I.
\tag{9}
$$

The lower constant is not assumed uniform as modes are added. Equation (7) makes $V\mapsto z_V$ a bounded map into the endpoint L² space. Thus (6)–(8), the conditional-mean identities and current duality extend by the graph core to all of Dom B.

In particular,

$$
\mathbb E_r(j_V\mid X)=F,\qquad
\langle w,F\rangle
=\frac12\mathbb E_r[(w(X)-w(Y))j_V].
\tag{10}
$$

For $K=I-S$ on the centered space, the optimal unrestricted antisymmetric current is

$$
j_*=(K^{-1}F)(X)-(K^{-1}F)(Y).
$$

Its cost is $\langle F,K^{-1}F\rangle$. A feasible current differs from it by a flow with zero conditional mean at either endpoint, so

$$
\frac12\|j_V\|_{L^2(r)}^2
=\langle F,K^{-1}F\rangle
+\frac12\|j_V-j_*\|_{L^2(r)}^2.
\tag{11}
$$

This is an orthogonal decomposition; it does not assert that the vector-field current family contains every flow.

## 3. Exact minimization over every feasible field

For a fixed nonzero multi-index $\alpha$, the field coefficients carrying its source are $v_{i,\alpha-e_i}$, and their divergence constraint is

$$
\sum_i\sqrt{\alpha_i}\,v_{i,\alpha-e_i}=f_\alpha.
$$

The corresponding metric weights are

$$
c_{i,\alpha}
=\frac{q_i^2+q_i\lambda_{\alpha-e_i}}{1-q_i^2}
=\frac{q_i^2+\lambda_\alpha}{1-q_i^2},
\qquad \alpha_i>0.
\tag{12}
$$

Every field coefficient belongs to exactly one such source block. There are no omitted components or cross-block costs. Weighted Cauchy–Schwarz gives

$$
\sum_i c_{i,\alpha}|v_{i,\alpha-e_i}|^2
\ge
\frac{|f_\alpha|^2}{\sum_i\alpha_i/c_{i,\alpha}}
=d_\alpha|f_\alpha|^2,
$$

with equality exactly at

$$
v^*_{i,\alpha-e_i}
=\frac{d_\alpha\sqrt{\alpha_i}}{c_{i,\alpha}}f_\alpha,
\qquad
d_\alpha=
\left(\sum_i\frac{\alpha_i}{c_{i,\alpha}}\right)^{-1}.
\tag{13}
$$

The assembled coefficients are an L² field: their M-weighted norm is bounded by the cost of (5), and (9) is coercive at this cutoff. They satisfy BV = F coefficient by coefficient, hence lie in (4). Summing the block inequalities proves the global minimum

$$
\boxed{
\inf_{BV=F}\langle V,M_{\rm raw}V\rangle
=\sum_{\alpha\ne0}d_\alpha|f_\alpha|^2
=\langle F,\mathcal Q_{\rm raw}F\rangle.
}
\tag{14}
$$

For an arbitrary feasible V, subtracting (13) gives the exact weighted Pythagorean remainder. Thus optimization has included every divergence-free correction, not only gradients or a trial polynomial ansatz.

There is also the bound

$$
0<d_\alpha
\le\frac{q_*}{(1-q_*)|\alpha|}.
\tag{15}
$$

In finite dimension every Hermite degree has finite multiplicity. Hence $\mathcal Q_{\rm raw}$ is compact. This statement is at a fixed cutoff; it is not a claim of a common compact operator across refinements.

## 4. Global color invariance and conditioning

Now take $d=3m$, with equal q values within each color triplet, and let $G=\mathrm{SO}(3)$ act simultaneously on all triplets. The transfer, gradient, divergence and raw metric commute with the appropriate scalar and vector actions. A group average preserves the divergence constraint for invariant F and cannot increase the raw cost. The unique raw optimizer is therefore equivariant.

A centered invariant scalar function has no degree-zero or degree-one component. Every remaining component has Hermite degree at least two. Odd degrees are not all excluded: a determinant of three color vectors is an invariant degree-three source.

For $n=|\alpha|\ge2$,

$$
\lambda_\alpha\le q_*^n\le q_*^2,\qquad
c_{i,\alpha}\le\frac{2q_*^2}{1-q_*^2},
$$

so

$$
d_\alpha
\le\frac{2q_*^2}{n(1-q_*^2)}
\le\frac{q_*^2}{1-q_*^2}.
\tag{16}
$$

The invariant unit source $F_*=(|x_*|^2-3)/\sqrt6$ of a triplet with q = q* is in degree two and attains equality. Thus

$$
\|\mathcal Q_{\rm raw}\|_{0,\rm inv}
=\frac{q_*^2}{1-q_*^2}.
\tag{17}
$$

### A bounded conditioned metric on a noncompact space

Define

$$
\bar h(x,y)=\int_Gh(x,gy)\,dg,\qquad
\bar r=\bar h\,\nu\otimes\nu.
$$

For an equivariant polynomial field, average the whole current using the conditional rotation density $h(x,gy)/\bar h(x,y)$:

$$
\bar j_V(x,y)
=\frac{\int_Gh(x,gy)j_V(x,gy)\,dg}{\bar h(x,y)}.
\tag{18}
$$

The denominator is smooth and strictly positive. Equivariance gives the y-endpoint divergence transformation; the source is still BV and the transfer on invariant functions is still S. Conditional variance gives

$$
\frac12\|\bar j_V\|_{L^2(\bar r)}^2
\le\frac12\|j_V\|_{L^2(r)}^2.
\tag{19}
$$

Define on equivariant polynomial fields the quadratic form

$$
\bar m(V)=
\frac12\|\bar j_V\|_{L^2(\bar r)}^2-\|BV\|^2.
$$

Current duality with $w=BV$ and positivity of S imply $\bar m(V)\ge0$, since
$\langle BV,(I-S)BV\rangle\le\|BV\|^2$. Equation (19) gives

$$
0\le\bar m(V)\le\langle V,M_{\rm raw}V\rangle.
\tag{20}
$$

Polarization therefore extends this quadratic form to a bounded positive operator $\bar M$ on the entire equivariant field L² space:

$$
0\preceq\bar M\preceq M_{\rm raw}.
$$

No pointwise bound on a mixed Hessian of $\log\bar h$ is needed. The graph core and conditional-expectation contraction extend the conditioned current, source identity and cost equality to every equivariant field in Dom B.

The source minimum for $\bar M$ is a bounded quadratic form even if an optimizer does not exist. One can add $\epsilon I$, solve the coercive problem on centered invariant Gaussian H¹, and let $\epsilon\downarrow0$. The limiting value equals the infimum over the same divergence domain: each fixed feasible field bounds the limsup, while the unregularized infimum bounds every regularized value from below. A common bound from (5) produces a bounded positive source operator $\mathcal Q_{\rm cond}$.

The unrestricted-current decomposition (11) and (20) give

$$
\boxed{
S(I-S)^{-1}
\preceq\mathcal Q_{\rm cond}
\preceq\mathcal Q_{\rm raw}
\quad\text{on }L^2_{0,\rm inv}(\nu).
}
\tag{21}
$$

The transfer norm on this invariant space is $q_*^2$: degree at least two gives the upper bound, and $SF_*=q_*^2F_*$ attains it. Hence the two ends of (21) have norm $q_*^2/(1-q_*^2)$. This proves

$$
\boxed{
\|\mathcal Q_{\rm cond}\|_{0,\rm inv}
=\|\mathcal Q_{\rm raw}\|_{0,\rm inv}
=\frac{q_*^2}{1-q_*^2}.
}
\tag{22}
$$

The proof bounds every cutoff's full source operator directly. It makes no exchange of a regularization limit with a supremum over cutoffs.

## 5. First and second chaoses: equality of individual costs

For $\alpha=e_i$, (13) gives $d_\alpha=q_i/(1-q_i)$. For $\alpha=2e_i$, it gives $d_\alpha=q_i^2/(1-q_i^2)$.

For distinct i and j, the degree-two denominator simplifies exactly:

$$
\frac{1-q_i^2}{q_i(q_i+q_j)}
+\frac{1-q_j^2}{q_j(q_i+q_j)}
=\frac{1-q_iq_j}{q_iq_j}.
$$

Therefore, on every source of degree one or two,

$$
\mathcal Q_{\rm raw}=S(I-S)^{-1}.
\tag{23}
$$

By (11), the minimizing raw current equals the additive optimal endpoint flow in L². When F is invariant, that flow is separately invariant in its two endpoints, so conditioning leaves it unchanged. Equivalently, the positive-operator sandwich (21) forces equality on the invariant degree-two space.

An instructive mixed-frequency example is

$$
F=\frac{x_r\cdot x_s}{\sqrt3},\qquad q_r\ne q_s.
$$

Its optimal field has components

$$
V_r=a\,x_s/\sqrt3,\qquad
V_s=(1-a)\,x_r/\sqrt3,
$$

$$
a=\frac{q_s(1-q_r^2)}
{(q_r+q_s)(1-q_rq_s)}.
\tag{24}
$$

It is equivariant. Its cross derivatives are unequal when $a\ne1/2$, so it is not a gradient. Nevertheless its current equals

$$
\frac{F(X)-F(Y)}{1-q_rq_s},
$$

and its excess cost is $q_rq_s/(1-q_rq_s)$. This is an exact example where allowing divergence-free corrections removes a gradient restriction.

Equality on these low chaoses does not extend to every invariant source. The quartic control in [controls.md](controls.md) gives strict inequalities in both parts of (21).

## 6. Retained sources

Let C be any orthogonal projection on the centered invariant scalar space. It may be a conditional expectation onto the full chosen observation and need not commute with S or preserve polynomials. From current duality and (22),

$$
\|K^{-1/2}C\|^2
=\|CK^{-1}C\|
\le1+\|C\mathcal Q_{\rm cond}C\|
\le\frac1{1-q_*^2}.
\tag{25}
$$

Consequently, for every centered invariant w,

$$
\boxed{
\langle w,(I-S)w\rangle
\ge(1-q_*^2)\|Cw\|^2.
}
\tag{26}
$$

This follows by writing
$\|Cw\|^2=\langle K^{-1/2}Cw,K^{1/2}w\rangle$
and applying (25). It holds on the complete source and test-function spaces.

Let $E_*$ be the space of centered invariant quadratics involving only q* triplets. The number in (22) is the exact compressed source norm if and only if

$$
\operatorname{Ran}C\cap E_*\ne\{0\}.
$$

Here retention means $CF=F$ for a nonzero witness in $E_*$; merely having $CF\ne0$ is insufficient. Necessity holds at a fixed cutoff: $\mathcal Q_{\rm cond}$ is compact because it is positive and dominated by the compact $\mathcal Q_{\rm raw}$. A nonzero compression attaining the norm in (22) therefore has a unit maximizing vector in Ran C. Equality in the upper sandwich forces that vector into the maximal eigenspace of $\mathcal Q_{\rm raw}$. By (16), degrees at least three have a strictly smaller eigenvalue; by (23), the maximal degree-two space is exactly $E_*$. On that space the two source operators agree, proving sufficiency as well.

In particular, retaining a slowest radius is sufficient. An arbitrary C need not retain it, and its norm can be strictly smaller. Equality of the full-space norms does not justify equality for every retained projection.

## 7. Scope of the calibration

This proof uses the actual jointly Gaussian endpoint law and the complete global SO(3) invariant space. It does not infer either from a Gaussian one-time marginal or from linear correlations alone. It also does not turn a one-lag compression into a physical semigroup.

The older [Gaussian orbit benchmark](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/045b1826186265a06a9b121f2eef0947175ca1c2/yang-mills/joint-refinement/gaussian-orbit-observation/README.md) already gives the sharp free invariant transfer norm and countercontrols for both mistakes. The present result computes and calibrates the new vector-field current operator against that known spectrum.

The [physical-clock note](physical-clock.md) specifies how the q values are obtained from the pinned S11 lattice model. The [review record](review.md) distinguishes analytic proof, finite arithmetic checks, source normalization and the still-open Wilson problem.
