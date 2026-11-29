# Exact transfer realization of a positive invariant tail

**Author:** Kirtus Justus. Prepared with ChatGPT research assistance, 28 November 2026. Draft finite-dimensional lemma; see [review and verification](review.md).

## Disposition

**The lemma holds for every finite number of links and every finite beta >= 0**, with a normalization qualification: the identity W Omega=phi holds before normalizing Omega. After normalizing the vacuum, the tail is phi divided by its corresponding normalization constant, which does not change the conditional law.

For beta>0 the unprojected transfer is also injective, as is its restriction to the physical invariant sector. For beta=0 it is rank one; a finite self-adjoint Hamiltonian logarithm on a nontrivial centered physical sector does not exist. Positivity of the kernel alone would not imply positive semidefiniteness for negative beta, so beta>=0 is a real hypothesis.

Combined with the [cycle countermodel](countermodel.md), the construction proves that positivity, gauge invariance, a positive Perron vacuum, and a positive-semidefinite reversible transfer do not by themselves imply the proposed uniform score-covariance bound. What it does **not** preserve is the prescribed local Wilson spatial weight, or any uniform geometric estimates on that weight.

## 1. Setting and construction

Let M=(S^3)^E for finite E, with normalized product Haar measure mu, and identify x with its E unit-quaternion coordinates in R^{4E}. Fix beta>=0 and a smooth function phi:M -> (0,infinity). If gauge invariance is wanted, suppose phi is invariant under the usual finite-lattice compact gauge group, or more generally under a compact group acting on M that preserves mu and the ambient inner product.

Define the integral operator K by

$$
(Kf)(x)=\int_M c(x,y)f(y)\,d\mu(y),\qquad
c(x,y)=\exp\left(\beta\sum_{e=1}^E x_e\cdot y_e\right).
$$

Set

$$
Z=K\phi,\qquad W=\sqrt{\phi/Z},\qquad
\Omega_0=\sqrt{\phi Z},\qquad
Q=\int_M\phi Z\,d\mu,\qquad
\Omega=Q^{-1/2}\Omega_0.
$$

Here W denotes both the function and its multiplication operator. Compactness, strict positivity and smoothness give finite positive lower and upper bounds on phi, Z and W. In particular W is a bounded invertible multiplication operator, and all the displayed functions are smooth. Put T=WKW. Its kernel is continuous, smooth and strictly positive, so T is compact and self-adjoint on L2(mu).

The identities are exact:

$$
W\Omega_0=\phi,\qquad
T\Omega_0=W K\phi=W Z=\Omega_0.
$$

Consequently T Omega=Omega and ||Omega||_2=1. The normalized tail identity is

$$
W\Omega=\phi/\sqrt Q.
$$

One can instead rescale the initial tail to phi/sqrt(Q), with Z rescaled identically. This leaves W and T unchanged and makes its unnormalized expression for the vacuum already normalized. Multiplying phi by any positive constant changes neither T nor the conditional law below.

## 2. Reversible Markov similarity proves the spectral normalization

Let

$$
\nu(dx)=\Omega(x)^2d\mu(x)=Q^{-1}\phi(x)Z(x)d\mu(x).
$$

Multiplication U:f -> Omega f is a unitary map L2(nu) -> L2(mu). The conjugate S=U^{-1}TU has the explicit action

$$
(Sf)(x)=\frac{K(\phi f)(x)}{Z(x)}
=\int_M f(y)\,p_x(dy),\qquad
p_x(dy)=\frac{c(x,y)\phi(y)}{Z(x)}d\mu(y).
$$

Its stationary pair measure is

$$
\nu(dx)p_x(dy)
=Q^{-1}\phi(x)c(x,y)\phi(y)d\mu(x)d\mu(y).
$$

This is symmetric and has both marginals nu. Thus S is reversible, preserves constants, and is a contraction on L2(nu): Jensen gives |Sf|^2<=S|f|^2, and integration against nu gives ||Sf||_2<=||f||_2. Since S1=1, ||T||=||S||=1 and the spectral radius of T is **exactly 1**. This proves the claimed normalization without assuming beforehand that the exhibited eigenfunction is the largest one.

The eigenvalue 1 is simple. If Sf=f, equality must hold in the integrated conditional-variance inequality; because every p_x is equivalent to mu with strictly positive density, f must be constant. More generally, if Sf=lambda f and |lambda|=1, the same equality argument makes f constant and hence lambda=1. This works for complex functions as well.

Because S is compact, its centered restriction has norm strictly below 1: a sequence of eigenvalues accumulating at 1 is impossible for a compact operator, and there are no further eigenvalues of modulus 1. Hence Omega is the unique normalized strictly positive Perron vacuum. The strict positivity of Omega is exhibited directly; the argument also rules out an unnoticed larger or equal-modulus eigenvalue.

All these are finite-parameter statements. The centered deficit can depend strongly on beta and E. They provide no uniform refinement or infinite-volume estimate.

## 3. Positive semidefiniteness and injectivity

For complex f in L2(mu), expansion of the exponential gives

$$
\langle f,Kf\rangle
=\sum_{n=0}^{\infty}\frac{\beta^n}{n!}
\left\|\int_M f(x)\,x^{\otimes n}\,d\mu(x)\right\|^2\ge0.
$$

The placement of complex conjugation inside the tensor moment can be reversed without changing the squared norm. The series/integral interchange is justified by absolute domination: |x dot y|<=E, f is integrable on the probability space, and sum_n beta^n |x dot y|^n/n!<=exp(beta E). Thus K>=0 and T=WKW>=0.

If beta>0 and the displayed quadratic form vanishes, every tensor moment vanishes. Hence f is orthogonal to all restrictions of ambient polynomials to M. Those polynomials contain constants, are closed under conjugation and separate points. Their uniform density in C(M), followed by density of continuous functions in L2(mu), gives f=0. Therefore K has strictly positive quadratic form on every nonzero f and is injective. Since W is invertible, T is injective too. This is injectivity, **not** a bounded inverse: compactness on the infinite-dimensional space forces eigenvalues toward zero.

If desired, the same expansion proves trace-class regularity. The feature map

$$
\Phi(x)=\bigoplus_{n\ge0}\sqrt{\beta^n/n!}\,x^{\otimes n}
$$

has squared norm exp(beta E). The integral map f -> integral W(x)f(x)Phi(x)dmu(x) is Hilbert–Schmidt and factors T as its adjoint times itself. Consequently

$$
\operatorname{Tr}T=e^{\beta E}\int_M W(x)^2d\mu(x)<\infty.
$$

Thus finite-period transfer traces are also well-defined in this construction; their existence adds no Wilson locality premise.

## 4. Gauge projection and the physical sector

For an oriented spatial edge e, a gauge transformation acts as x_e -> g_source x_e g_target^{-1}. Left and right quaternion multiplication by unit quaternions are real orthogonal transformations, and normalized Haar measure is invariant. Therefore c(gx,gy)=c(x,y).

Let R_g be the corresponding unitary group action on L2(mu). Then K commutes with every R_g. If phi is invariant, a change of variables in the integral for Z proves Z invariant. Thus W and Omega are invariant, and T commutes with the group. With Pi=integral R_g dg the normalized Haar gauge projector, define

$$
T_{\mathrm{phys}}=T\Pi=\Pi T.
$$

This is compact, self-adjoint and positive semidefinite because

$$
\langle f,T_{\mathrm{phys}}f\rangle
=\langle\Pi f,T\Pi f\rangle\ge0.
$$

It has the same eigenfunction Omega and eigenvalue 1. On the invariant sector it equals T. For beta>0 its kernel on the full Hilbert space is exactly ker(Pi), and it is injective on the invariant sector. The physical kernel is

$$
W(x)\bar c(x,y)W(y),\qquad
\bar c(x,y)=\int c(x,gy)\,dg,
$$

which is still smooth and strictly positive. The normalized physical pair law is

$$
Q^{-1}\phi(x)\bar c(x,y)\phi(y)d\mu(x)d\mu(y).
$$

Its conditional law differs from the raw p_x on noninvariant coordinates. It agrees with p_x on invariant test functions, since phi and Haar measure are invariant. Consequently it is legitimate to retain the raw temporal-score calculation for an invariant predictor; it is not legitimate to substitute the covariance of independently gauge-projected link coordinates for the aligned raw covariance.

For any physical mesh a>0 and beta>0, spectral calculus on the invariant sector defines the self-adjoint nonnegative Hamiltonian

$$
H=-a^{-1}\log S_{\mathrm{phys}},\qquad e^{-aH}=S_{\mathrm{phys}}.
$$

The operator is generally unbounded. Its ground state in vacuum coordinates is the constant function, and its centered spectral gap at this fixed cutoff is positive because the centered transfer norm is strictly below 1. No logarithm is asserted on the full space's gauge-projection kernel.

## 5. The beta=0 endpoint

Let A=integral phi dmu. At beta=0,

$$
Z=A,\quad Q=A^2,\quad
W=\Omega=\sqrt{\phi/A},\quad
T=|W\rangle\langle W|.
$$

The conditional law is phi(y)dmu(y)/A, independent of x. S is the projection onto constants, so the centered one-step operator, successive-slice correlations, and temporal scores vanish. The conditional next-link covariance itself generally does not vanish. This remains a valid positive reversible transfer/vacuum realization. It is not injective if the Hilbert space has a nontrivial centered sector; a self-adjoint operator with finite real spectral values cannot exponentiate to zero on that sector. The Hamiltonian logarithm claim must therefore exclude beta=0 (apart from a trivial one-dimensional physical sector).

For beta<0 the construction of W, the reversible conditional law and the norm-one property still work, but K need not be positive semidefinite. The stated positive-transfer conclusion should not be extended to that range.

## 6. Scope for the covariance estimate

The realized temporal factor is exactly the prescribed exponential dot kernel. The resulting spatial slice weight is

$$
W(x)^2=\frac{\phi(x)}{(K\phi)(x)},\qquad
-\log W(x)^2=\log(K\phi)(x)-\log\phi(x).
$$

This is smooth and gauge invariant, but usually nonlocal in the spatial links, beta-dependent, and unrelated to the Wilson spatial plaquette action. Around a time circle the raw transfer product has weight product_t c(x_t,x_{t+1})phi(x_t)/Z(x_t); inserting the gauge projector gives the corresponding physical gauge-integrated version. These are exact models, not an approximation to the fixed isotropic Wilson model.

Accordingly, an arbitrary-tail score countermodel can be strengthened to an exact positive reversible transfer/vacuum countermodel in this class. It cannot be presented as a counterexample to the actual Wilson estimate. To exclude it, a proof must use a property of the **prescribed Wilson spatial weight** or other quantitative structure that this construction does not satisfy. Merely adding “phi=W Omega for a positive Perron vacuum” or “the transfer is positive semidefinite” does not remove the countermodel.

## 7. The cycle realization fails a known Wilson curvature bound

On the single cycle, the invariant weight $W_\beta$ is a function of its sole holonomy class. Nonlocality on a general graph is therefore not the decisive distinction for this example. There is a quantitative difference already on the fixed cycle.

Use the [countermodel's](countermodel.md) notation

$$
\phi_\beta=e^{\beta c_nq^2},\quad c_n=\sin(\pi/(4n)),\quad
x_i=u(\pi/(2n)),\quad v_i=x_ie_3/\sqrt n,\quad
A(Y)=\langle v,Y\rangle.
$$

Let $m_\beta=\mathbb E_{\beta,x}Y$ and

$$
D_\beta=\sum_i|v_i|^2(x_i\cdot m_{\beta,i}),\qquad |D_\beta|\le1.
$$

The unit-speed product geodesic $x_i(t)=u(\pi/(2n)+t/\sqrt n)$ has holonomy angle $\pi/2+\sqrt n\,t$, so

$$
\operatorname{Hess}\log\phi_\beta(v,v)
=\left.\frac{d^2}{dt^2}\left[\beta c_n\sin^2(\sqrt n\,t)\right]\right|_{t=0}
=2\beta n c_n.
$$

The product-sphere identity gives

$$
\operatorname{Hess}\log Z_\beta(v,v)
=\beta^2\operatorname{Var}_{\beta,x}(A)-\beta D_\beta.
$$

Since $\log W_\beta=\tfrac12(\log\phi_\beta-\log Z_\beta)$, their exact combination is

$$
\operatorname{Hess}\log W_\beta(v,v)
=-\tfrac12\beta^2\operatorname{Var}_{\beta,x}(A)
 +\beta n c_n+\tfrac12\beta D_\beta.
$$

The two-atom concentration proved in the countermodel yields
$\operatorname{Var}_{\beta,x}(A)\to b_n^2=n\sin^2(\pi/(4n))$. Therefore

$$
\boxed{\displaystyle
\lim_{\beta\to\infty}\beta^{-2}
\operatorname{Hess}\log W_\beta(v,v)
=-\tfrac12n\sin^2(\pi/(4n))<0.}
$$

This is a leading-order limit; no rate is asserted for its remainder. It violates every fixed order-$\beta$ bound on the absolute spatial-weight Hessian. The prescribed cubic-lattice Wilson half-weight has the elementary degree-count bound $\|\operatorname{Hess}\log W\|\le8\beta$, proved in [identities.md](identities.md) under its stated geometry. The constructed weight thus fails a known property of that action, even though the chosen tail's logarithmic derivatives are only of order $\beta$ on this fixed graph.

This comparison proves neither success nor failure of the covariance estimate for the prescribed Wilson weight. The separate [prescribed-action followup](prescribed-spatial-weight/README.md) now handles the different problem $W_\beta=e^{\beta q^2}$ with its actual Perron vacuum. It proves a sharp spatial bound $8\beta$ together with a positive quadratic effective-score lower bound. That theorem does not alter this arbitrary-tail realization or identify the double-trace action with the fundamental Wilson action.
