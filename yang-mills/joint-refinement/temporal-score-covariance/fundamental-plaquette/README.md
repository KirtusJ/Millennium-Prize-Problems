# Fundamental single-plaquette weight: a raw-score obstruction at an antipodal background

**Author:** Kirtus Justus. Prepared with ChatGPT research assistance, 28 November 2026, America/Vancouver. Finite-dimensional analytic result, internally reviewed within one model family; not externally peer reviewed or formally verified. The associated calculations were run on 29 November UTC. Part of *From Prephysical Hypotheses to Physical Models*.

This note tests the pointwise raw-score and vacuum-curvature premise using a fundamental plaquette half-weight. It complements the [prescribed double-trace result](../prescribed-spatial-weight/README.md), which had a nonzero orbit-observed score. Here the antipodal stabilizer removes the complete orbit-observed score, while raw fluctuations and the vacuum logarithmic Hessian remain quadratic in coupling.

The [numerical derivation](numerics.md) computes the prescribed transfer's approximate Perron vacuum. The [review](review.md) separates analytic proof, finite exact controls and floating diagnostics. [Primary sources](sources.md) supply the reflection framework and cut-locus context; the proof below does not identify this transfer with a heat semigroup.

## 1. Statement and scope

On the oriented simple four-edge SU(2) cycle, use normalized product Haar measure, unit-round link metrics, and the ambient real quaternion inner product
$a\cdot b=\operatorname{Re}(\bar a b)$. Set

$$
q(Y)=\operatorname{Re}(Y_0Y_1Y_2Y_3),\qquad
W_\beta(Y)=e^{(\beta/2)q(Y)},\qquad
K_\beta(x,y)=e^{\beta\sum_i x_i\cdot y_i},\qquad
T_\beta=W_\beta K_\beta W_\beta,
$$

with $\beta>0$. Let $\Omega_\beta$ be the strictly positive normalized Perron eigenfunction of this prescribed transfer, with eigenvalue $\lambda_\beta$. Its aligned vacuum conditional law is

$$
p_{\beta,x}(dy)
=Z_\beta(x)^{-1}e^{\beta\langle x,y\rangle}W_\beta(y)\Omega_\beta(y)\,dy,
\qquad Z_\beta=K_\beta(W_\beta\Omega_\beta).
\tag{1.1}
$$

Write $u(t)=\cos t+e_3\sin t$, and freeze

$$
x_i=U=u(\pi/4),\qquad H(x)=U^4=-1,\qquad
v_i=Ue_3/2.
\tag{1.2}
$$

The vector v is unit and horizontal. Let $H_{\rm raw}$ be the covariance of the centered aligned tangent score, and let $H_{\rm eff}$ be the covariance after observing only the next gauge orbit. Thus

$$
H_{\rm raw}(v,v)=\beta^2\operatorname{Var}_{p_{\beta,x}}A,
\qquad A(Y)=\langle v,Y\rangle.
$$

Define

$$
L=\frac43\sin^2(\pi/5)=\frac{5-\sqrt5}{6}
\approx0.460655337083368384.
\tag{1.3}
$$

This sharper coefficient was supplied by [G4's coordination check](https://github.com/KirtusJ/Millennium-Prize-Problems/issues/1#issuecomment-7248507924) and was rederived during this note's internal review. Section 6.1 proves it by comparing the actual tail with $W_\beta^2$. The original comparison with $W_\beta$ remains in Section 6 as a weaker control. The [exact checker](check.py) verifies that L is the unique root of $9L^2-15L+5=0$ in $(0,2/3)$ and encloses it between $460655337083368383/10^{18}$ and $460655337083368384/10^{18}$.

Then

$$
\boxed{\quad
L
\le\liminf_{\beta\to\infty}\beta^{-2}H_{\rm raw}(v,v)
\le\limsup_{\beta\to\infty}\beta^{-2}H_{\rm raw}(v,v)
\le\frac23.
\quad}
\tag{1.4}
$$

In contrast, the **entire effective tangent tensor** vanishes exactly at this frozen background:

$$
\boxed{H_{\rm eff}(x)=0\quad\text{for every finite }\beta.}
\tag{1.5}
$$

The spatial curvature satisfies the sharp global estimate

$$
\|\operatorname{Hess}\log W_\beta\|\le2\beta,
\tag{1.6}
$$

and in the chosen direction

$$
\operatorname{Hess}\log\Omega_\beta(v,v)
=H_{\rm raw}(v,v)+(2-D_\beta)\beta,
\qquad |D_\beta|\le1.
\tag{1.7}
$$

Consequently the bracket (1.4) also holds for
$\beta^{-2}\operatorname{Hess}\log\Omega_\beta(v,v)$.

This is a fundamental single-plaquette half-weight in the [program's normalization](../identities.md), without the extra one-edge center-flip symmetry of the double-trace example. It obstructs a raw-score or vacuum-logarithmic-Hessian estimate obtained from only the listed structures. It does **not** obstruct the orbit-observation score bound: at this background that score is exactly zero. The model is not the full isotropic Wilson action on a three-dimensional spatial lattice, and no mass-gap or continuum conclusion follows.

## 2. The actual vacuum is nondecreasing in the plaquette trace

The continuous strictly positive kernel of $T_\beta$ is compact and self-adjoint. The tensor-power expansion of the exponential dot kernel proves positive semidefiniteness. A top eigenfunction can be taken nonnegative by replacing it by its absolute value in the Rayleigh quotient; strict kernel positivity then makes it positive. A second orthogonal top eigenfunction would change sign and violate maximality after taking its absolute value. Thus the positive Perron eigenfunction is simple. Gauge symmetry of the transfer makes it gauge invariant.

On a single cycle, the holonomy conjugacy class is the complete gauge-orbit invariant, so $\Omega_\beta$ is a function of $q=\operatorname{Re}H$. Let

$$
(P_\beta f)(X)=z_\beta^{-1}\int_{SU(2)}e^{\beta X\cdot Y}f(Y)\,dY,
\qquad z_\beta=\int e^{\beta\operatorname{Re}Y}\,dY.
$$

For $F(Y)=f(H(Y))$, the product-link kernel is exactly

$$
(K_\beta F)(x)=z_\beta^4(P_\beta^4f)(H(x)).
\tag{2.1}
$$

Indeed, under the normalized temporal tilt write $Y_i=x_iZ_i$, where the Zi are independent central increments. Moving the fixed links to the left conjugates each increment by a fixed suffix. Centrality and independence are preserved, and the resulting holonomy is $H(x)$ times four independent central increments.

### Reflection lemma

If a bounded function $f(Y)=f_0(Y_0)$ is nondecreasing in the real coordinate $Y_0=\operatorname{Re}Y$, then $P_\beta f$ is also nondecreasing in that coordinate for $\beta\ge0$.

To prove this, rotational symmetry in the three imaginary coordinates first shows that $P_\beta f$ depends only on $x_0$. Choose unit vectors x,x′ with $x'_0>x_0$, and put

$$
n=\frac{x'-x}{|x'-x|},\qquad
Ry=y-2(n\cdot y)n.
$$

Then $n_0>0$, and the orthogonal reflection R exchanges x and x′. On the hemisphere $n\cdot y>0$,

$$
y_0-(Ry)_0=2n_0(n\cdot y)>0,
\qquad (x'-x)\cdot y>0.
$$

Pairing y with Ry in the integral gives the exact difference

$$
z_\beta[(P_\beta f)(x')-(P_\beta f)(x)]
=\int_{n\cdot y>0}
[f_0(y_0)-f_0((Ry)_0)]
[e^{\beta x'\cdot y}-e^{\beta x\cdot y}]\,d\sigma(y)
\ge0.
\tag{2.2}
$$

The invariant transfer is, up to the positive scalar $z_\beta^4$,

$$
f\longmapsto e^{(\beta/2)q}P_\beta^4(e^{(\beta/2)q}f).
$$

It preserves positive nondecreasing functions of q, since multiplication by the positive increasing half-weight does so. Its power iterates starting from 1 are therefore nondecreasing. At fixed β, normalized Perron iteration converges in L² to a positive multiple of $\Omega_\beta$; applying the bounded continuous kernel once more makes convergence uniform. Monotonicity passes to the limit:

$$
\boxed{q_1\le q_2\quad\Longrightarrow\quad
\Omega_\beta(q_1)\le\Omega_\beta(q_2).}
\tag{2.3}
$$

This does not require or assert a convergence rate uniform in β.

## 3. Antipodal orbital alignment: the complete equality case

For a target orbit with holonomy angle $\theta\in[0,\pi]$, set

$$
\delta=\pi-\theta\in[0,\pi].
$$

Because the frozen holonomy is −1,
$d(H(x),H(Y))=\delta$ for every member of the orbit. Let
$a_i=d(x_i,Y_i)\in[0,\pi]$. Bi-invariance and the product triangle inequality give

$$
\delta\le\sum_i a_i.
$$

### The distance optimization

The required scalar inequality is

$$
\sum_{i=0}^3\cos a_i\le4\cos(\delta/4)
\qquad\text{whenever}\quad\sum_i a_i\ge\delta,\quad0\le\delta\le\pi.
\tag{3.1}
$$

First replace the ai by $b_i=\delta a_i/\sum_j a_j$, if necessary. Then $b_i\le a_i$, $\sum_i b_i=\delta$, and $\cos a_i\le\cos b_i$. This is a scalar bound and does not require the rescaled distances to correspond to a link configuration. If $\sum_i a_i>\delta$, the improvement is strict unless the trivial zero-distance case already applies.

Put $A=(b_0+b_1)/2$, $B=(b_2+b_3)/2$. Both lie in $[0,\pi/2]$, so

$$
\begin{aligned}
\sum_i\cos b_i
&=2\cos A\cos((b_0-b_1)/2)
 +2\cos B\cos((b_2-b_3)/2)\\
&\le2\cos A+2\cos B
\le4\cos((A+B)/2)
=4\cos(\delta/4).
\end{aligned}
$$

The second inequality is concavity of cosine on $[0,\pi/2]$. Equality requires $A=B=\delta/4$. Their cosines are then strictly positive, and the first inequality forces equality within each pair. Thus equality in (3.1) requires

$$
a_0=a_1=a_2=a_3=\delta/4.
\tag{3.2}
$$

This resolves the large-distance range where the earlier loss-less-than-one argument is unavailable.

### Transported relative increments

Define fixed suffixes

$$
S_i=x_{i+1}\cdots x_3=U^{3-i},\qquad S_3=1,
$$

and transported increments

$$
T_i(Y)=S_i^{-1}(x_i^{-1}Y_i)S_i.
\tag{3.3}
$$

Their product satisfies

$$
H(Y)=H(x)T_0T_1T_2T_3=-T_0T_1T_2T_3,
\qquad d(1,T_i)=a_i.
$$

Equality in the orbital alignment problem requires the successive products of Ti to form a minimizing path from 1 to their product, of total length δ, with equal step lengths δ/4. For $0<\delta<\pi$, the endpoint is nonantipodal, so the path lies on its unique minimizing great-circle segment. Hence

$$
T_i=e^{(\delta/4)N}\quad\text{for all i},
\qquad N\in S^2\subset\operatorname{Im}\mathbb H.
\tag{3.4}
$$

At δ=π, the endpoint is −1. After the first step $T_0=e^{(\pi/4)N}$, the remaining path has length $3\pi/4$, equal to its nonantipodal endpoint distance from $T_0$ to −1. Its unique minimizing segment is the continuation of the same great circle, again forcing (3.4). At δ=0, every increment is 1 and the configuration is uniquely x.

Conversely, (3.4) gives the required holonomy class and achieves the bound. Therefore

$$
\boxed{\quad
\max_{[Y]=\theta}\langle x,Y\rangle
=4\cos((\pi-\theta)/4),
\quad}
\tag{3.5}
$$

and for every δ>0 the full maximizing set is the common-axis family (3.4). This is a genuine family of configurations, not a unique maximizer. The canonical representative $Y_i^\theta=u(\theta/4)$ is one of them, corresponding to $N=-e_3$.

## 4. Stabilizer isotropy and the exact vanishing of the effective score

Define the transported imaginary sum

$$
R(Y)=\frac12\sum_i\operatorname{Im}T_i(Y).
\tag{4.1}
$$

Since every Si commutes with $e_3$,

$$
A(Y)=\langle v,Y\rangle=e_3\cdot R(Y).
\tag{4.2}
$$

The gauge stabilizer of x contains a complete SU(2). Given $h\in SU(2)$, set

$$
g_i=(x_0\cdots x_{i-1})^{-1}h(x_0\cdots x_{i-1}).
$$

The recursion $g_{i+1}=x_i^{-1}g_ix_i$ fixes every frozen link; consistency around the cycle follows from $H(x)=-1$. Since $(x_0\cdots x_i)S_i=-1$, one also has $g_{i+1}=S_i hS_i^{-1}$. Substitution into (3.3) gives

$$
T_i(gY)=hT_i(Y)h^{-1},\qquad
R(gY)=hR(Y)h^{-1}.
\tag{4.3}
$$

Each orbit-conditional tilted probability is invariant under this stabilizer: the temporal term fixes x, the invariant tail cancels within the orbit, and Haar orbit probability is preserved. The adjoint action of h covers all rotations of $\mathbb R^3$. Consequently

$$
\mathbb E[R\mid\theta]=0,\qquad
\mathbb E[RR^T\mid\theta]
=\frac13\mathbb E[|R|^2\mid\theta]I_3.
\tag{4.4}
$$

In particular, $\mathbb E[A\mid\theta]=0$, $\mathbb E A=0$, and

$$
\operatorname{Var}A=\frac13\mathbb E|R|^2.
\tag{4.5}
$$

The entire tangent effective score vanishes, not only its component in v. By (4.3), the conditional mean of each Ti is fixed by all conjugations and therefore real. Hence $\mathbb E[Y_i\mid\theta]$ is a real multiple of xi, and its projection onto $T_{x_i}S^3$ is zero. The same holds for the unconditional mean. This proves (1.5).

Equivalently, x is gauge equivalent to a configuration with all links central, with one negative link carrying the holonomy −1. Its stabilizer forces every first derivative of an invariant prediction to vanish. The horizontal space at this singular quotient point is larger than the dimension of the regular quotient; horizontality of v does not prevent this vanishing.

In fact every smooth gauge-invariant scalar function has zero gradient at x. More generally, every gauge-equivariant vector field must take a stabilizer-fixed tangent value there, and no nonzero such value exists. The chosen v is therefore a valid direction for an unweighted operator or Hessian bound, but is not the value of a smooth invariant gradient at this background.

## 5. Uniform orbital concentration of the squared transported sum

At every maximizing configuration (3.4),

$$
|R|^2=4\sin^2(\delta/4).
\tag{5.1}
$$

Although the maximizing configuration is no longer unique, this observable takes the same value on the entire maximizing set. That is enough for the needed uniform concentration.

Parametrize the orbit by $gY^\theta$, with normalized Haar measure on the fixed compact gauge group. Let

$$
L_\theta(g)=\langle x,gY^\theta\rangle,\qquad
M_\theta=4\cos((\pi-\theta)/4),\qquad
b(\theta)=4\sin^2((\pi-\theta)/4).
$$

For any ε>0, the compact set of pairs $(g,\theta)$ satisfying
$\big||R(gY^\theta)|^2-b(\theta)\big|\ge\varepsilon$
is separated from the complete maximizing set characterized in Section 3. Thus it has a strictly positive uniform alignment deficit $M_\theta-L_\theta(g)\ge d_\varepsilon>0$, unless the set is empty.

Uniform continuity provides a fixed gauge neighborhood V of the identity with $M_\theta-L_\theta(g)\le d_\varepsilon/2$ for every θ and g in V. If its Haar probability is $m_\varepsilon>0$, the conditional deviation probability is at most

$$
m_\varepsilon^{-1}e^{-\beta d_\varepsilon/2},
$$

uniformly in θ. Since $|R|\le2$, boundedness then proves

$$
\boxed{\quad
\sup_{\theta\in[0,\pi]}
\left|\mathbb E[|R|^2\mid\theta]-4\sin^2((\pi-\theta)/4)\right|
\longrightarrow0.
\quad}
\tag{5.2}
$$

This includes both class endpoints and does not invoke a nondegenerate Hessian or a fixed orbit dimension. The conditional orbit law is independent of the invariant tail, so the bound applies to the true vacuum law even as that law varies with β.

## 6. The explicit baseline and its comparison with the true vacuum

Compare (1.1) with the baseline using only the half-weight as its tail:

$$
\widetilde p_{\beta,x}(dy)
\propto e^{\beta\langle x,y\rangle}e^{(\beta/2)q(y)}\,dy.
\tag{6.1}
$$

By (2.3), the actual law is its normalized reweighting by an increasing function $\Omega_\beta(q)$. Thus, for every bounded increasing function h of q,

$$
\mathbb E_{p_{\beta,x}}h(q)
\ge\mathbb E_{\widetilde p_{\beta,x}}h(q).
\tag{6.2}
$$

This follows directly from the nonnegative covariance of two increasing functions of one real variable, proved by pairing two independent copies of q. No asymptotic eigenfunction is inserted.

The baseline phase at $\delta=\pi-\theta$ is

$$
F(\delta)=4\cos(\delta/4)-\tfrac12\cos\delta,
\qquad 0\le\delta\le\pi.
\tag{6.3}
$$

Put $t=\delta/4$, $c=\cos t$. Its derivative is

$$
F'(\delta)=-\sin(\delta/4)+\tfrac12\sin\delta
=\sin t\,[4c^3-2c-1].
$$

On $c\in[1/\sqrt2,1]$, the cubic is strictly increasing because its derivative is $12c^2-2\ge4$. Its endpoint values are −1 and 1. Therefore there is exactly one root c* in the indicated interval. As δ increases, c decreases; hence F increases until

$$
\delta_*=4\arccos c_*\in(0,\pi)
$$

and decreases afterwards. The unique maximizing class is $\theta_*=\pi-\delta_*$. The maximizing configurations form the common-axis family in Section 3 at δ=δ*.

Compact concentration of (6.1) therefore sends its class-angle distribution to $\theta_*$. In particular, for the increasing continuous function

$$
h(q)=4\sin^2\left(\frac{\arccos(-q)}4\right)
=2-\sqrt{2(1-q)},
\tag{6.4}
$$

one has

$$
\mathbb E_{\widetilde p_{\beta,x}}h(q)
\longrightarrow4(1-c_*^2).
\tag{6.5}
$$

Use (6.2), then use the uniform conditional approximation (5.2) and the exact isotropy identity (4.5). They yield

$$
\liminf_{\beta\to\infty}\beta^{-2}H_{\rm raw}(v,v)
=\liminf_{\beta\to\infty}\frac13\mathbb E|R|^2
\ge\frac43(1-c_*^2)>0.
$$

The weaker lower coefficient is

$$
y_*=\frac43(1-c_*^2)\approx0.289868188410907069.
$$

It is the unique root of $9y^3-24y^2+20y-4=0$ in $(0,2/3)$. Indeed, the cubic for $c_*$ gives $c_*(2-3y)=1$; squaring and eliminating $c_*$ gives this polynomial. Its derivative is $27(y-2/3)(y-10/9)>0$ on that interval. The exact checker and the unchanged spectral program retain this older algebraic control; it is not the sharpest lower bound proved in this note.

The same uniform approximation and $0\le h(q)\le2$ give the upper bound 2/3. The actual class distribution need not be identified, and no limiting raw coefficient is asserted.

### 6.1. A stronger comparison from the vacuum equation

[G4's coordination comment](https://github.com/KirtusJ/Millennium-Prize-Problems/issues/1#issuecomment-7248507924) supplied the stronger coefficient in (1.3). The improvement uses an additional monotone factor already present in the exact eigenfunction equation. Write

$$
\phi_\beta=W_\beta\Omega_\beta,\qquad
Z_\beta=K_\beta\phi_\beta,\qquad
\lambda_\beta\Omega_\beta=W_\beta Z_\beta.
$$

By Section 2, $\phi_\beta$ is positive and nondecreasing in q. Equations (2.1)--(2.2) therefore imply that $Z_\beta$ is also nondecreasing in q. The actual tail can consequently be written as

$$
\phi_\beta=\lambda_\beta^{-1}W_\beta^2Z_\beta.
\tag{6.6}
$$

Compare the true conditional law with

$$
\widehat p_{\beta,x}(dy)
\propto e^{\beta\langle x,y\rangle}W_\beta(y)^2\,dy.
\tag{6.7}
$$

Their likelihood ratio is a positive scalar multiple of the increasing function $Z_\beta(q)$. The same elementary covariance argument as in (6.2) gives
$\mathbb E_p h(q)\ge\mathbb E_{\widehat p}h(q)$ for increasing h. No bound on the size or exponential growth of $Z_\beta$ is assumed.

The baseline phase is now

$$
F_2(\delta)=4\cos(\delta/4)-\cos\delta.
$$

For $0<\delta<\pi$,

$$
F_2'(\delta)=\sin\delta-\sin(\delta/4)
=2\cos(5\delta/8)\sin(3\delta/8).
$$

The sine factor is positive. The cosine factor changes sign exactly once, at $\delta=4\pi/5$. Thus $F_2$ has a unique global maximizing class, with $\theta=\pi/5$. Compact concentration of (6.7) gives

$$
\mathbb E_{\widehat p_{\beta,x}}h(q)
\longrightarrow4\sin^2(\pi/5).
$$

Stochastic comparison, the uniform orbital estimate (5.2), and isotropy (4.5) then yield

$$
\liminf_{\beta\to\infty}\beta^{-2}H_{\rm raw}(v,v)
\ge\frac43\sin^2(\pi/5)=\frac{5-\sqrt5}{6}.
\tag{6.8}
$$

Together with the preceding upper bound, this proves (1.4). It strengthens the lower bound without identifying the actual vacuum's limiting class law or asserting that the coefficient has a limit.

## 7. Spatial and vacuum logarithmic Hessians

For an arbitrary product geodesic, move its imaginary velocities to a common holonomy frame, calling them ai, with $|a_i|=r_i$. Then

$$
q''(0)=\operatorname{Re}\left[
H(0)\left(-\sum_i r_i^2+2\sum_{i<j}a_ia_j\right)\right].
$$

Each product has norm at most the product of the indicated speeds, so

$$
|q''(0)|\le\sum_i r_i^2+2\sum_{i<j}r_ir_j
=\left(\sum_i r_i\right)^2\le4\sum_i r_i^2.
$$

Consequently $\|\operatorname{Hess}q\|\le4$ and
$\|\operatorname{Hess}\log W_\beta\|\le2\beta$.
Equality is attained in magnitude at central holonomy with equal parallel transported velocities, so the constant is sharp.

Along the chosen unit-speed geodesic $x_i(t)=u(\pi/4+t/2)$,

$$
q(x(t))=-\cos(2t),\qquad
\operatorname{Hess}\log W_\beta(v,v)=2\beta.
$$

Let $m_{\beta,i}=\mathbb E_{p_{\beta,x}}Y_i$ and

$$
D_\beta=\sum_i|v_i|^2(x_i\cdot m_{\beta,i}),\qquad |D_\beta|\le1.
$$

Differentiating the normalized fixed-tail integral on the product of spheres gives

$$
\operatorname{Hess}\log Z_\beta(v,v)
=H_{\rm raw}(v,v)-\beta D_\beta.
$$

The exact eigenfunction equation is
$\lambda_\beta\Omega_\beta=W_\beta Z_\beta$. Taking logarithmic Hessians yields (1.7), so the same normalized positive lower and upper bounds hold for the actual vacuum logarithmic Hessian. The tail is held fixed while the frozen endpoint is differentiated; there is no derivative with respect to β in this identity.

### Nearby regular gradient directions

The obstruction is not restricted to including the singular background in the domain of a pointwise upper bound. At each fixed β, the raw covariance and vacuum logarithmic Hessian are continuous in x. Along

$$
x_i(t)=u(\pi/4+t/2),\qquad v_i(t)=x_i(t)e_3/2,
$$

the vector v(t) is unit and horizontal. For sufficiently small nonzero t, the holonomy is noncentral, the cycle quotient is regular, and

$$
q(x(t))=-\cos2t,\qquad
\nabla q(x(t))=2\sin(2t)\,v(t).
\tag{7.1}
$$

Thus v(t), up to sign, is the normalized gradient of the invariant trace at every such regular point. For any proposed constant C, choose β large enough that the raw or vacuum-Hessian value at t=0 strictly exceeds Cβ. Continuity then preserves that strict violation for some nonzero t arbitrarily close to zero, in this regular invariant-gradient direction. Consequently a pointwise upper bound uniform over **all regular backgrounds** also fails in this model.

This supplies no lower bound averaged against a specified Poisson field. The unnormalized invariant gradient tends to zero at the central point, the neighborhood and its vacuum mass can shrink with β, and arbitrary unit directions are not the given fields in a current or prediction argument. The regular-point extension does not alter those quantifier distinctions.

## 8. Embedding and the distinction between raw and effective observations

Select a single elementary plaquette p in a nondegenerate periodic cubic graph and prescribe

$$
W_\beta(Y)=e^{(\beta/2)q_p(Y)},
$$

with the other spatial interactions absent. Reverse the negatively oriented plaquette coordinates by quaternion inversion, which is an orthogonal map preserving Haar measure and the temporal dot kernel. The unprojected transfer then factorizes into the four-cycle transfer and independent electric transfers on every other edge. Their Perron eigenfunctions are constant, so the actual vacuum factorizes as well.

For the cycle-supported direction and frozen selected plaquette above, the raw conditional law of the four selected edges, its raw score variance, and its vacuum logarithmic Hessian are unchanged. The spatial curvature bound remains 2β independently of graph size. Thus the raw and vacuum-Hessian obstruction embeds in a larger graph with one active fundamental plaquette.

No general vanishing assertion for the **full graph's** effective score is needed here: additional loop observables can retain information absent from the selected plaquette trace, and the stabilizer of a specified full frozen connection depends on its exterior links. The exact zero assertion (1.5) concerns the complete four-cycle quotient. In a larger graph the raw obstruction alone does not establish failure of an effective or fibre-weighted prediction estimate.

There is a particular full-graph choice for which the zero assertion does extend: take every link central, with one selected plaquette edge equal to −1 and all other links equal to 1. The selected plaquette has holonomy −1, and its four-link configuration is gauge equivalent to (1.2); transport v by that gauge transformation. Global simultaneous conjugation now stabilizes the entire frozen graph, forcing every conditional link mean to be real and its tangent projection to vanish. Hence the full effective tangent tensor is zero for this central exterior choice, while the raw and vacuum-Hessian bounds remain those above. No such assertion is made for arbitrary exterior links.

This model has one active spatial plaquette and is not the full isotropic, translation-invariant Wilson model. Its center-odd fundamental interaction removes the double-trace example's extra one-edge flip symmetry. The present raw fluctuation instead comes from the continuous gauge stabilizer at an antipodal frozen holonomy: it is an axis fluctuation within the same next gauge orbit. That is precisely why orbit averaging removes it completely on the cycle.

## 9. Review boundary

The proof is analytic and self-contained. Monotonicity follows from the paired-reflection integral (2.2), and spectral positivity follows from the explicit positive-semidefinite temporal kernel. The main new geometric step is the four-distance averaging inequality and its complete equality family for all δ up to π.

The analytic theorem does not use a numerical approximation or an assumed asymptotic eigenfunction. The separate [finite Galerkin calculation](numerics.md) checks consequences and normalization, and [exact controls](check.py) test rational quaternion and reflection fixtures. The [source note](sources.md) distinguishes verified primary-source context from the model-specific proof and records an excluded withdrawn paper. No novelty over the whole literature is asserted.

The result concerns a specified raw observation and its actual vacuum. It is neither an effective-score obstruction at this background nor a counterexample for the full isotropic cubic Wilson model. The single-plaquette embedding, regular-direction extension, and vanishing of invariant gradients at the singular configuration must retain their stated quantifiers. Review provenance and the separate actual-Wilson trial audit are recorded in [review.md](review.md).

## 10. Complementary control for every normalized Poisson source

G4's subsequent [cycle proof at c4c8478e5489b827c7e6214de20068e5ef56fd18](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/c4c8478e5489b827c7e6214de20068e5ef56fd18/yang-mills/joint-refinement/tree-coarse-decorrelation/temporal-columns/cycle.md) addresses the source normalization in this exact model. With $\nu=\Omega_\beta^2\,dX$ and $L_\nu=-\operatorname{div}_\nu\nabla$, it proves

$$
\mathbb E_\nu H_{\rm raw}
 \big(\nabla L_\nu^{-1}F,\nabla L_\nu^{-1}F\big)
\le\frac{90\pi}{4}\,
 \frac{\beta}{\sqrt{\max(1,\beta)}}\|F\|_\nu^2
$$

for every centered invariant $F\in L^2(\nu)$, with the regular full-manifold realization of the generator. The [scoped review](../continuation-review/cycle-review.md) checks the radial flux, constants, rough-source domain and physical inverse consequence.

The quadratic raw bound in this note concerns a unit tangent direction. It is also accessible per unit gradient energy through thin regular-shell trials, but that does not bound the norm of their sources. G4's estimate includes that norm and allows a source concentrated in the antipodal region. The two results therefore give a concrete example in which the pointwise obstruction coexists with all-source physical control. The review states the resulting quantitative cycle contraction. None of these statements extends automatically to the full coupled cubic lattice.
