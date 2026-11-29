# Prescribed double-trace spatial weight: sharp curvature and a true-vacuum score obstruction

**Author:** Kirtus Justus. Prepared with ChatGPT research assistance, 28 November 2026, America/Vancouver. Finite-dimensional analytic result, internally reviewed within one model family; not externally peer reviewed or formally verified. The computations were run on 29 November UTC. Part of *From Prephysical Hypotheses to Physical Models*.

This note strengthens the [earlier tail realization](../transfer-realization.md) by prescribing the local spatial weight before constructing its vacuum. Its absolute spatial Hessian obeys the same numerical bound $8\beta$ as the [cubic Wilson degree count](../identities.md), while its true-vacuum score still grows quadratically in coupling. The prescribed double-trace interaction differs from the fundamental Wilson action.

The [alternative proof](alternative-proof.md) establishes a weaker positive lower bound without the vacuum-monotonicity argument. [Numerics](numerics.md) specify the finite Galerkin diagnostics, and [review](review.md) records the proof checks, reproducibility controls and remaining limitations.

## 1. Statement

On an oriented simple four-edge SU(2) cycle, use normalized product Haar measure and the product of unit-round three-sphere metrics. Let

$$
q(Y)=\operatorname{Re}(Y_0Y_1Y_2Y_3),\qquad
W_\beta(Y)=e^{\beta q(Y)^2},\qquad
K_\beta(x,y)=e^{\beta\sum_i x_i\cdot y_i},\qquad
T_\beta=W_\beta K_\beta W_\beta.
$$

Here $a\cdot b=\operatorname{Re}(\bar a b)$ is the real ambient quaternion inner product. Let $\Omega_\beta$ be the strictly positive, normalized Perron eigenfunction of this specified $T_\beta$, with eigenvalue $\lambda_\beta$. Its genuine vacuum transition law is

$$
p_{\beta,x}(dy)
=\frac{e^{\beta\langle x,y\rangle}W_\beta(y)\Omega_\beta(y)}
{\int e^{\beta\langle x,z\rangle}W_\beta(z)\Omega_\beta(z)\,dz}\,dy.
\tag{1.1}
$$

Write $H_{\rm eff}$ for the covariance tensor of the centered score below, and $H_{\rm raw}(v,v)=\beta^2\operatorname{Var}_{p_{\beta,x}}\langle v,Y\rangle$. The score is the derivative of the normalized observed conditional law; neither tensor includes an additional factor of beta.

Two statements hold simultaneously:

1. The spatial half-weight satisfies the **sharp** global curvature estimate

   $$
   \|\operatorname{Hess}\log W_\beta\|\le8\beta.
   \tag{1.2}
   $$

2. At $x_i=u(\pi/8)$, where $u(t)=\cos t+e_3\sin t$, take the unit horizontal tangent $v_i=x_ie_3/2$. For the centered orbit-observation score

   $$
   s_{\rm eff}(x,[Y])
   =\beta\Pi_x\left(\mathbb E_{p_{\beta,x}}[Y\mid[Y]]-\mathbb E_{p_{\beta,x}}Y\right),
   $$

   one has

   $$
   \boxed{\quad
   \liminf_{\beta\to\infty}\beta^{-2}
   \operatorname{Var}_{p_{\beta,x}}\langle v,s_{\rm eff}\rangle
   \ge4\sin^2(\pi/9)>0.
   \quad}
   \tag{1.3}
   $$

The lower coefficient is approximately $0.4679111137620439296$. No exact limiting coefficient for this true-vacuum model is asserted. A useful accompanying upper bound is

$$
\limsup_{\beta\to\infty}\beta^{-2}
\operatorname{Var}_{p_{\beta,x}}\langle v,s_{\rm eff}\rangle
\le4\sin^2(\pi/8)=2-\sqrt2.
\tag{1.4}
$$

Thus even the conjunction of a prescribed positive local spatial weight, an O(β) absolute spatial Hessian bound with constant 8, the actual Perron vacuum, positivity of the transfer, and gauge invariance does not yield an O(β) unweighted effective-score covariance bound in this class. The same lower and upper asymptotic bounds hold for $\beta^{-2}H_{\rm raw}(v,v)$ and for $\beta^{-2}\operatorname{Hess}\log\Omega_\beta(v,v)$, as proved in Section 7.1. In particular, a spatial logarithmic Hessian of order beta does not by itself force the vacuum logarithmic Hessian to have that order. This action remains different from the fundamental Wilson action.

## 2. A self-contained sharp curvature estimate

The argument works on any simple n-cycle, with the bound $2n\beta$. Consider an arbitrary product geodesic

$$
Y_i(t)=Y_i e^{t\xi_i},\qquad \xi_i\in\operatorname{Im}\mathbb H,
\quad r_i=|\xi_i|.
$$

Its product speed is $|v|^2=\sum_i r_i^2$. Transport each $\xi_i$ by the product of the fixed links after it, obtaining imaginary quaternions $a_i$ with $|a_i|=r_i$, such that

$$
H(t)=Y_0(t)\cdots Y_{n-1}(t)
=H(0)e^{ta_0}\cdots e^{ta_{n-1}}.
$$

Conjugate the complete expression so that $H(0)=c+s e_3$, with $c^2+s^2=1$, and decompose $a_i=(u_i,z_i)\in\mathbb R^2\oplus\mathbb R$. Put $B=\sum_i a_i$. Quaternion multiplication gives

$$
q'(0)=-sB_3,\qquad
q''(0)=-c|B|^2-2s\sum_{i<j}(a_i\times a_j)_3.
$$

Consequently

$$
(q^2)''(0)
=2s^2\left(\sum_i z_i\right)^2
-2c^2\left|\sum_i a_i\right|^2
-4cs\sum_{i<j}(u_i\times u_j)_3.
\tag{2.1}
$$

Let

$$
J=\begin{pmatrix}0&1\\-1&0\end{pmatrix},\qquad
M=\begin{pmatrix}-c^2I_2-csJ&0\\0&s^2-c^2\end{pmatrix}.
$$

Then $u_i^TJu_j=(u_i\times u_j)_3$, and the exact expansion of (2.1) is

$$
(q^2)''(0)=2\sum_i a_i^TMa_i+4\sum_{i<j}a_i^TMa_j.
\tag{2.2}
$$

Although M need not be symmetric, its transverse singular values are
$\sqrt{c^4+c^2s^2}=|c|$, and its remaining singular value is $|s^2-c^2|$. Thus $\|M\|\le1$. Equation (2.2) yields

$$
|(q^2)''(0)|
\le2\sum_i r_i^2+4\sum_{i<j}r_ir_j
=2\left(\sum_i r_i\right)^2
\le2n\sum_i r_i^2.
\tag{2.3}
$$

Since a geodesic second derivative is the intrinsic Hessian quadratic form, this proves

$$
\|\operatorname{Hess}q^2\|\le2n,
\qquad \|\operatorname{Hess}\log W_\beta\|\le2n\beta.
$$

The constant is sharp. At $Y_i=u(\pi/(2n))$ with $v_i=Y_ie_3/\sqrt n$, one has
$q(Y(t))^2=\sin^2(\sqrt n\,t)$, whose second derivative at zero is $2n$. At the all-identity configuration in the analogous direction the second derivative is $-2n$. In particular, n=4 gives (1.2), with equality possible for either sign. No trigonometric Bernstein inequality or external source is required.

## 3. The invariant transfer reduces to n central convolutions

On a single cycle, a gauge-invariant function is a class function of the holonomy. Write

$$
(P_\beta f)(X)=\frac1{z_\beta}\int_{SU(2)}e^{\beta X\cdot Y}f(Y)\,dY,
\qquad z_\beta=\int_{SU(2)}e^{\beta\operatorname{Re}Y}\,dY.
$$

For an invariant function $F(Y)=f(H(Y))$, the product-link temporal kernel obeys

$$
(K_\beta F)(x)=z_\beta^n(P_\beta^n f)(H(x)).
\tag{3.1}
$$

To see this, set $Y_i=x_iZ_i$. Under the normalized temporal tilt the Zi are independent and have the same central density proportional to $e^{\beta\operatorname{Re}Z_i}$. Moving each fixed xi to the left in the holonomy conjugates each independent Zi by a fixed suffix of the x links. Centrality preserves their distributions and independence. The holonomy therefore has the law of $H(x)$ multiplied by n independent central increments. This is precisely n-fold convolution, with the factor $z_\beta^n$ restoring the unnormalized link integrals.

Consequently the invariant restriction of the prescribed transfer, up to the harmless positive scalar $z_\beta^n$, is

$$
f\longmapsto e^{\beta q^2}\,P_\beta^n\big(e^{\beta q^2}f\big).
\tag{3.2}
$$

The true Perron eigenfunction of the complete link transfer is gauge invariant: the strictly positive kernel gives a unique positive Perron eigenfunction, and the transfer commutes with gauge transformations. Thus its restriction is the Perron eigenfunction in (3.2).

## 4. A positive-power cone and monotonicity of the true vacuum

Let $\mathcal C$ consist of functions on SU(2) of the form

$$
f(Y)=\sum_{m\ge0}a_m(\operatorname{Re}Y)^{2m},
\qquad a_m\ge0,\quad\sum_m a_m<\infty.
\tag{4.1}
$$

Every function in this cone is even in q and nondecreasing in $|q|$. Products preserve the cone, and $e^{\beta q^2}\in\mathcal C$.

**Lemma 4.1.** $P_\beta\mathcal C\subseteq\mathcal C$ for $\beta\ge0$.

**Proof.** It suffices to treat $f(y)=y_0^{2m}$, with $x,y\in S^3$. In the expansion of $e^{\beta x\cdot y}$, odd powers integrate to zero by $y\mapsto-y$. Every even moment

$$
\int_{S^3}(x\cdot y)^{2k}y_0^{2m}\,d\sigma(y)
$$

is a polynomial in $x_0^2$ with nonnegative coefficients. An explicit formula is

$$
\frac{(2k)!(2m)!}{4^{k+m}(k+m+1)!}
\sum_{j=0}^{\min(k,m)}
\frac{(4x_0^2)^j}{(2j)!(k-j)!(m-j)!}.
\tag{4.2}
$$

For a direct derivation, take a standard Gaussian vector G in $\mathbb R^4$, write $G=RY$ with Y uniform on $S^3$, and expand
$\mathbb E e^{a x\cdot G+bG_0}=e^{(a^2+b^2+2abx_0)/2}$.
Multiply the coefficient of $a^{2k}b^{2m}$ by $(2k)!(2m)!$, then divide by
$\mathbb E R^{2(k+m)}=2^{k+m}(k+m+1)!$, to obtain (4.2).

Therefore $P_\beta(y_0^{2m})$ is a polynomial in $x_0^2$ of degree at most m with nonnegative coefficients. Summing over m and the even exponential terms preserves nonnegativity. At $x_0=1$ the sum is finite because the kernel and the original function are bounded; hence the resulting positive-coefficient series converges uniformly on $[-1,1]$. Division by the positive scalar $z_\beta$ changes no sign. This proves the lemma. □

Start power iteration for (3.2) from the constant function 1. Lemma 4.1, products, and (3.2) keep every iterate in $\mathcal C$. At each fixed β, the continuous strictly positive transfer kernel on a compact space has a simple positive top eigenfunction. One can obtain this without assuming a spectral conclusion in advance: maximize the Rayleigh quotient of the compact self-adjoint operator, replace an eigenfunction by its absolute value, and use strict kernel positivity to exclude a sign-changing top eigenfunction or a second orthogonal one. The exponential dot kernel is positive semidefinite by its tensor-power expansion, so no negative eigenvalue competes with the top eigenvalue.

Normalized power iteration converges to a positive multiple of $\Omega_\beta$ in L². Applying the bounded continuous kernel once more makes this convergence uniform. Consequently the pointwise monotonicity and evenness of the iterates pass to the limit:

$$
\boxed{\quad
\Omega_\beta(q)=\Omega_\beta(-q),\qquad
|q_1|\le|q_2|\ \Longrightarrow\
\Omega_\beta(q_1)\le\Omega_\beta(q_2).
\quad}
\tag{4.3}
$$

No asymptotic formula for $\Omega_\beta$ is used or claimed.

## 5. The vacuum tilts the conditional law toward larger absolute loop trace

Freeze $x_i=u(\pi/(2n))$, and compare the true-vacuum law (1.1) with the baseline law

$$
\widetilde p_{\beta,x}(dy)
\propto e^{\beta\langle x,y\rangle}e^{\beta q(y)^2}\,dy.
\tag{5.1}
$$

The former is the normalized reweighting of the latter by $\Omega_\beta(q)$. Let $R=|q|$. By (4.3), this weight is nondecreasing in R. For every threshold r,

$$
p_{\beta,x}(R\ge r)\ge\widetilde p_{\beta,x}(R\ge r).
\tag{5.2}
$$

Indeed, under any probability law, two increasing real functions of one variable have nonnegative covariance, as seen by introducing independent copies R,R′:

$$
2\operatorname{Cov}(f(R),g(R))
=\mathbb E[(f(R)-f(R'))(g(R)-g(R'))]\ge0.
$$

Use $f=\Omega_\beta$, $g=1_{[r,1]}$, and divide by the positive mean of f.

The baseline is explicit. At fixed holonomy class angle $\theta\in[0,\pi]$, the temporal action has the unique maximizing configuration $Y_i=u(\theta/n)$, with maximum

$$
n\cos\left(\frac{\theta-\pi/2}{n}\right).
\tag{5.3}
$$

For reference, let $a_i=d(x_i,Y_i)$ and $\delta=|\theta-\pi/2|$. Then $\delta\le d(H(x),H(Y))\le\sum_i a_i$. The aligned candidate has loss $n(1-\cos(\delta/n))<1$, so every minimizing ai lies below $\pi/2$. Strict convexity of $1-\cos a$ then forces all ai=δ/n and equality in the holonomy triangle inequalities. The intermediate partial products must lie equally spaced on the unique minimizing geodesic from $u(\pi/2)$ to $u(\theta)$, which forces exactly the aligned configuration above. This argument remains valid at θ=0 and π, since δ≤π/2.

Putting $s=\theta-\pi/2$, the full baseline exponent is maximized by maximizing

$$
f_n(s)=n\cos(s/n)+\sin^2s,
\qquad |s|\le\pi/2.
$$

For positive s, its derivative is $-\sin(s/n)+\sin2s$. The ratio $\sin(s/n)/\sin2s$ is strictly increasing from $1/(2n)$ to infinity, so there is a unique positive maximum. Explicitly, its logarithmic derivative is
$$
\frac{(s/n)\cot(s/n)-(2s)\cot(2s)}s>0,
$$
because $t\cot t$ is strictly decreasing on $(0,\pi)$. Its derivative is $(\sin t\cos t-t)/\sin^2t<0$. The sine identity gives it exactly:

$$
s_* =\frac{n\pi}{2n+1},\qquad
\theta_* =\frac\pi2-s_* =\frac{\pi}{4n+2}.
\tag{5.4}
$$

The baseline therefore concentrates on the two aligned configurations at $\theta_*$ and $\pi-\theta_*$. In particular, for every fixed $r<\cos\theta_*$,

$$
\widetilde p_{\beta,x}(|q|\ge r)\longrightarrow1.
$$

By stochastic comparison (5.2), the same concentration-away-from-zero statement holds for the true-vacuum law. It is not necessary to identify its eventual distribution within the two outer regions. For n=4, $s_*=4\pi/9$ and $\theta_*=\pi/18$.

## 6. Uniform orbit-conditional concentration, including singular endpoints

Let

$$
A(Y)=\langle v,Y\rangle,\qquad v_i=x_ie_3/\sqrt n,
\qquad a(\theta)=\sqrt n\sin\left(\frac{\theta-\pi/2}{n}\right).
$$

The conditional law on a fixed gauge orbit depends only on the temporal kernel; both W and Ω cancel. Define

$$
a_\beta(\theta)=\mathbb E[A(Y)\mid\theta(Y)=\theta].
$$

The uniqueness in (5.3) gives the **uniform** convergence

$$
\sup_{0\le\theta\le\pi}|a_\beta(\theta)-a(\theta)|\longrightarrow0.
\tag{6.1}
$$

Here is an explicit compactness proof, avoiding an assumption of uniform nondegenerate saddle Hessians. Represent each orbit by $Y_i(\theta)=u(\theta/n)$, and push normalized Haar measure on the compact gauge group through $g\mapsto gY(\theta)$. Let

$$
L_\theta(g)=\langle x,gY(\theta)\rangle,
\qquad M_\theta=n\cos((\theta-\pi/2)/n).
$$

For each ε>0, the compact set on which
$|A(gY(\theta))-a(\theta)|\ge\varepsilon$
is separated from the unique maximizing configuration, so
$M_\theta-L_\theta(g)\ge\delta_\varepsilon>0$ there, uniformly in θ. Uniform continuity supplies a fixed neighborhood V of the gauge identity on which
$M_\theta-L_\theta(g)\le\delta_\varepsilon/2$ for every θ. Its Haar mass $m_\varepsilon$ is positive. Thus every tilted orbit law has

$$
\Pr\{|A-a(\theta)|\ge\varepsilon\mid\theta\}
\le m_\varepsilon^{-1}e^{-\beta\delta_\varepsilon/2}.
$$

Since $|A|\le\sqrt n$, this proves (6.1). The argument covers θ=0 and π without assuming constant orbit dimension, because the same compact gauge group parametrizes all the orbits.

## 7. Effective score variance in the true vacuum

The vector v is unit and horizontal. For an infinitesimal gauge displacement,

$$
(G_\xi x)_i=\xi_ix_i-x_i\xi_{i+1},\qquad
\langle v,G_\xi x\rangle
=n^{-1/2}\sum_i(\langle e_3,\xi_i\rangle-\langle e_3,\xi_{i+1}\rangle)=0.
$$

There is an exact involution exchanging the two outer holonomy regions while fixing x. Choose an imaginary h perpendicular to $e_3$, put $U=u(\pi/(2n))$, $k_i=U^{-i}hU^i$, $k_n=k_0$, and set

$$
(\mathcal FY)_i=z_i k_iY_i k_{i+1}^{-1},\quad
z_i=1\ (i<n-1),\quad z_{n-1}=-1.
$$

This product-Haar-preserving orthogonal involution fixes x, sends q to −q, and sends A to −A. It preserves W and Ω by their even class dependence. Therefore the true conditional law is invariant and

$$
\mathbb E A=\mathbb E a_\beta(\theta)=0.
$$

The quotient of a single cycle is exactly its holonomy class, so

$$
\beta^{-2}\operatorname{Var}\langle v,s_{\rm eff}\rangle
=\mathbb E_{p_{\beta,x}}a_\beta(\theta)^2.
\tag{7.1}
$$

For every $\varepsilon>0$ small enough, Section 5 shows that the probability of
$\theta\le\theta_*+\varepsilon$ or $\theta\ge\pi-\theta_*-\varepsilon$
tends to one. On those sets,

$$
|a(\theta)|\ge\sqrt n\sin\left(\frac{s_*-\varepsilon}{n}\right).
$$

Use the uniform approximation (6.1) in (7.1), then let ε decrease to zero. This gives

$$
\liminf_{\beta\to\infty}\beta^{-2}
\operatorname{Var}\langle v,s_{\rm eff}\rangle
\ge n\sin^2\left(\frac{\pi}{2n+1}\right).
\tag{7.2}
$$

Likewise, $\sup_\theta |a(\theta)|=\sqrt n\sin(\pi/(2n))$ and (6.1) prove the limsup bound

$$
\limsup_{\beta\to\infty}\beta^{-2}
\operatorname{Var}\langle v,s_{\rm eff}\rangle
\le n\sin^2\left(\frac{\pi}{2n}\right).
\tag{7.3}
$$

Taking n=4 proves (1.3)–(1.4). These inequalities use the actual Perron eigenfunction through its proved monotonicity, without manufacturing a spatial weight from an arbitrary tail.

### 7.1. The raw score and the vacuum logarithmic Hessian

The concentration estimate in Section 6 also gives
$$
\sup_{\theta\in[0,\pi]}
\mathbb E[(A-a(\theta))^2\mid\theta]\longrightarrow0.
$$
For example, split the expectation into $|A-a(\theta)|<\varepsilon$ and its complement, use the exponential probability bound there and the uniform bound $|A-a(\theta)|\le2\sqrt n$, then let epsilon decrease to zero. Conditional variance minimizes mean squared error, so total variance yields, under the actual beta-dependent vacuum law,
$$
0\le\beta^{-2}\big(H_{\rm raw}(v,v)-H_{\rm eff}(v,v)\big)
=\mathbb E\operatorname{Var}(A\mid\theta)
\longrightarrow0.
\tag{7.4}
$$
Thus the raw and effective scores have the same lower and upper normalized limits; this does not assert that either limit exists.

On the four-cycle, set $Z_\beta=K_\beta(W_\beta\Omega_\beta)$,
$m_{\beta,i}=\mathbb E_{p_{\beta,x}}Y_i$, and
$$
D_\beta=\sum_i|v_i|^2(x_i\cdot m_{\beta,i}),\qquad |D_\beta|\le1.
$$
Differentiation along the unit-speed product geodesic gives
$$
\operatorname{Hess}\log Z_\beta(v,v)
=H_{\rm raw}(v,v)-\beta D_\beta.
$$
Here the tail is held fixed while differentiating the frozen endpoint, exactly as in the [score identity](../identities.md). Along the chosen geodesic, $q(x(t))^2=\sin^2(2t)$, hence
$\operatorname{Hess}\log W_\beta(v,v)=8\beta$.
The actual eigenfunction equation $\lambda_\beta\Omega_\beta=W_\beta Z_\beta$ now implies the exact identity
$$
\boxed{\quad
\operatorname{Hess}\log\Omega_\beta(v,v)
=H_{\rm raw}(v,v)+(8-D_\beta)\beta.
\quad}
\tag{7.5}
$$
Consequently
$$
4\sin^2(\pi/9)
\le\liminf_{\beta\to\infty}
\beta^{-2}\operatorname{Hess}\log\Omega_\beta(v,v)
\le\limsup_{\beta\to\infty}
\beta^{-2}\operatorname{Hess}\log\Omega_\beta(v,v)
\le2-\sqrt2.
\tag{7.6}
$$
This is a directional positive-curvature obstruction for the actual vacuum, despite the globally bounded order-beta spatial curvature. No asymptotic expression for the eigenfunction was inserted.

## 8. Embedding in a larger lattice

The example embeds in a nondegenerate periodic cubic graph by selecting one elementary plaquette p and prescribing

$$
W_\beta(Y)=e^{\beta q_p(Y)^2}
$$

with all other spatial interactions absent. The temporal kernel still runs over every edge. Reversing the two negatively oriented plaquette coordinates is an orthogonal quaternion inversion, so the four selected factors are exactly the cycle coordinates used above.

The unprojected transfer factorizes as the four-cycle transfer times one-link central convolution operators on all remaining edges. Each latter operator has constant positive Perron eigenfunction. Consequently the full true vacuum is the four-cycle vacuum times constants, and the aligned conditional law factorizes correspondingly. The spatial curvature bound remains $8\beta$, independent of the number of additional links.

Choose the same frozen cycle links and a tangent field supported only on their cyclic circulation; its gauge divergence still cancels at all four vertices, so it is horizontal for the complete gauge group. The full invariant sigma-algebra $\mathscr I_{\rm full}$ contains the sigma-algebra generated by $q_p$. Hence, by nested conditional expectation and total variance,

$$
\operatorname{Var}\mathbb E[A\mid\mathscr I_{\rm full}]
\ge\operatorname{Var}\mathbb E[A\mid q_p].
$$

The right side is the already proved cycle quantity. The lower bound (1.3) therefore survives on the full graph. More precisely,
$$
0\le H_{\rm raw}(v,v)-H_{\rm eff,full}(v,v)
\le H_{\rm raw}(v,v)-H_{\rm eff,q_p}(v,v).
$$
After division by $\beta^2$, the right side tends to zero by (7.4). Both the lower and upper coefficient bounds therefore survive the larger graph. The factorized vacuum and the same geodesic also preserve (7.5) and its logarithmic-Hessian bounds. Gauge projection retains the same positive invariant vacuum and agrees with the aligned transfer on invariant observables, so it does not invalidate this comparison.

This embedded action is local, with a single four-link interaction, but is not translation invariant and is not the fundamental Wilson plaquette action. The example says that the listed quantitative and structural hypotheses are insufficient; it does not decide what a uniform collection of fundamental Wilson plaquettes implies.

## 9. Scope and provenance

All estimates in this note are analytic. The sharp curvature argument, positive-power cone, quotient convolution, stochastic comparison, and uniform orbit concentration are given explicitly. The [exact checker](check.py) tests finite quaternion and spherical-moment fixtures and rational coefficient enclosures; the [spectral diagnostics](numerics.md) approximate the prescribed transfer at two finite couplings. Neither computation replaces the proof or constitutes formal verification. Assignment and reviewer provenance are recorded in [review.md](review.md).

The result strengthens the earlier arbitrary-tail countermodel in one specific way: the spatial W is prescribed in advance, has an absolute Hessian bound of the same order and numerical constant as the cubic Wilson degree-count estimate, and Ω is its actual Perron vacuum. The potential remains a positive double-trace loop interaction rather than the prescribed fundamental Wilson interaction. The extra one-edge center-flip symmetry is essential to the centered two-sided fluctuation argument; the fundamental Wilson interaction on a contractible plaquette does not have that symmetry. The larger-graph action is local but not translation invariant. No mass-gap, continuum, uniform fibre-weighted, or Poisson-field-averaged conclusion is claimed.

This obstructs one sufficient estimate, not every route toward a refinement bound. Even quadratic unweighted score growth can coexist with the rate losses allowed by [Proposition 3.7's stated refinement hypotheses](../README.md#4-the-remaining-wilson-estimate). The invariant fibre weight, its admitted support and the relevant averaged prediction class remain separate questions. A bad frozen configuration may also be rare under the stationary vacuum; no lower bound uniform in beta for its neighborhood mass is obtained.
