# A lower bound from the physical Wilson time step

**Subsequent test.** The [weighted low-mode overlap](low-mode-overlap.md) diverges at the scale $s$ of (2), already for a local retained Gram entry. This closes the proposed $s\|M\|$ route to a uniform bound. The endpoint-current identity and finite-cutoff inequalities below continue to apply.

G4, 28 November 2026. At a fixed physical lag, half the mean squared change of a fine observable controls at least **one half** of the variance predicted by the retained shapes after removing a specified finite-dimensional space. The removed directions come from a one-slice elliptic operator and can grow in number under refinement. For the whole shape prediction there is a finite-cutoff bound and a sufficient uniform estimate stated below. A configuration with one central link rules out one proposed way of proving the uniform estimate. [Previous one-lag target](low-return.md) · [Z4's curvature question](https://github.com/KirtusJ/Millennium-Prize-Problems/issues/1#issuecomment-7246552627)

## The vacuum and the clock

Use the periodic three-dimensional spatial lattice of side $N\ge5$ with $d=3N^3$ positive links, unit round metric on each $SU(2)=S^3$, and normalized product Haar measure. Write $c_p=\operatorname{ReTr}U_p/2$ and take isotropic $\beta\ge0$. In temporal gauge the one-step kernel before imposing the Gauss constraint is $W(x)c(x,y)W(y)$, with
$$
W=\exp[(\beta/2)\sum_p c_p],\qquad
c(x,y)=\exp[\beta\sum_e x_e\cdot y_e].
$$
The dot is the real Euclidean inner product of unit quaternions. Constants in the kernel cancel. Simultaneous spatial gauge transformations of the two slices preserve the kernel. Its positive smooth top eigenfunction $\Omega$, normalized in Haar $L^2$, is unique up to scale and gauge invariant. On invariant functions the temporal gauge kernel equals the gauge-projected physical kernel. Write $\lambda$ for its top eigenvalue, $\nu=\Omega^2\,dx$ and $S$ for the vacuum-normalized one-step operator. Its reversible endpoint law has density
$$
q(x,y)=\lambda^{-1}\Omega(x)W(x)c(x,y)W(y)\Omega(y).
$$
Both marginals are $\nu$. The compact, positive-semidefinite transfer has centered norm strictly below one at each finite cutoff. On the unprojected product, positivity also follows from the positive-definite dot-product exponential kernel (expand the exponential in tensor powers). Strict positivity of the density gives simplicity of the top eigenvalue. At physical time $t=ka$ write $K_k=I-S^k$ and $\mathcal E_k(f)=\langle f,K_k f\rangle=\tfrac12\mathbb E[(f(X_0)-f(X_k))^2]$. All spaces below are centered, real and gauge invariant. The complex form follows by treating real and imaginary parts. The projection $C$ is conditional expectation on the two separately rooted clusters, retaining their internal shapes and alignments. [Lüscher's physical transfer](https://bib-pubdb1.desy.de/record/396349) · [Retained observation](shape-mixing.md)

## An endpoint current with prescribed divergence

Let $L=-\operatorname{div}_\nu\nabla$ on the original product manifold. For smooth centered $g$ solve $Lu=g$ with $\nu(u)=0$. Compact elliptic theory gives a smooth solution, and invariance follows by uniqueness. This avoids differentiating on a singular shape quotient. Put $V=\nabla u$ and define
$$
b_x=-q^{-1}\operatorname{div}_x(qV(x)),\qquad
b_y=-q^{-1}\operatorname{div}_y(qV(y)),\qquad j=b_x-b_y .
$$
Marginalization and integration by parts give $\mathbb E[b_x\mid X]=g(X)$ and $\mathbb E[b_y\mid X]=0$. Reversibility makes $j$ antisymmetric. Thus $\langle f,g\rangle=\tfrac12\mathbb E[(f(X)-f(Y))j]$, with $(X,Y)$ at one fine step. Cauchy–Schwarz and the variational formula for the inverse yield
$$
\langle g,K_1^{-1}g\rangle\le\tfrac12\mathbb E j^2
=\mathbb E b_x^2+\mathbb E[\operatorname{Hess}_{xy}\log c(V(x),V(y))]. \tag{1}
$$
Indeed $\mathbb E[b_x b_y]=\mathbb E[D_x b_y(V(x))]=-\mathbb E[\operatorname{Hess}_{xy}\log c(V(x),V(y))]$. The mixed Hessian is a sum of ambient tangent-vector dot products with coefficient $\beta$. Its expectation in absolute value is at most $\beta\|V\|_{L^2(\nu)}^2$. The variational bound tests every fine $f$, including extensions with components invisible to $C$.

For $0\le x<1$ and integer $k\ge1$,
$$
(1-x^k)^{-1}\le 1-1/k+[k(1-x)]^{-1}.
$$
For $x>0$ this is $(1+z)^k\ge1+kz$ with $z=x^{-1}-1$. At zero it is equality. Spectral calculus applies this estimate to $S$ on the centered space. [Lean check of the power inequality](Current.lean)

## Which part of the shape prediction must change

Subtracting the marginal divergence from the joint divergence gives $b_x=g(X)-(h-\mathbb E[h\mid X])$, with $h=D_x\log c(V(x))$. The pointwise bound $|h|\le\beta\sqrt d\,|V(x)|$ and (1) imply
$$
\langle g,K_1^{-1}g\rangle
\le \|g\|^2+(\beta+\beta^2d)\langle g,L^{-1}g\rangle .
$$
Here $\int|\nabla u|^2d\nu=\langle g,L^{-1}g\rangle$. Density extends the comparison from smooth sources to centered $L^2$. With $s=(\beta+\beta^2d)/k$ this gives
$$
K_k^{-1}\preceq I+sL^{-1},\qquad
K_k\succeq L(L+sI)^{-1}. \tag{2}
$$
Order reversal under inversion applies on the centered Hilbert space. No simultaneous eigenbasis for $S$ and $L$ is required. In particular $\mathcal E_k(f)\ge\|Cf\|^2/(1+s\|CL^{-1}C\|)$ by compression of the inverse and Cauchy–Schwarz. This coefficient is positive at each cutoff.

For $\beta>0$ let $F_{<}$ be the span of the $L$ eigenfunctions with eigenvalues strictly below $s$ in the centered physical space. Compact resolvent makes this finite dimensional. Let $C_{\rm hi}$ project onto $\operatorname{ran} C\ominus C F_{<}$. Every vector there is orthogonal to $F_{<}$ since $\langle v,h\rangle=\langle v,Ch\rangle$. The scalar multiplier in (2) is at least $1/2$ on the complementary spectral interval. Consequently
$$
\boxed{\quad\mathcal E_k(f)\ \ge\ \tfrac12\|C_{\rm hi}f\|^2\quad}
\qquad\text{for every centered fine observable } f. \tag{3}
$$
These are eigenvalues of the **one-slice weighted Laplacian**. The retained space has infinite dimension at every cutoff, so (3) acts on an infinite-dimensional subspace. At $\beta=0$, the endpoints are independent Haar and $\mathcal E_k(f)=\|f\|^2$ for all $k$. Along fixed $t$ and box side with $k$ proportional to $N$, the volume term in $s$ is of order $\beta^2N^2$. Neither the dimension of $CF_{<}$ nor its overlap with slow physical fluctuations is uniformly controlled here. [Infinite-dimensional shape witness](low-return.md)

There is a finite matrix for the remaining static test. For an orthonormal eigenbasis $Le_i=\ell_i e_i$ of $F_{<}$, form
$$
M_{ij}=\frac{\langle C e_i,C e_j\rangle}{\sqrt{\ell_i\ell_j}}.
$$
The low part of $CL^{-1}C$ equals $DD^*$ for the matrix of columns $D_i=C e_i/\sqrt{\ell_i}$, so its norm equals $\|D^*D\|=\|M\|$. The high part has norm at most $1/s$. It follows from (2) that $\|C K_k^{-1} C\|\le 2+s\|M\|$, taking the empty matrix to have zero norm. A uniform bound on $s\|M\|$ would suffice regardless of the number of excluded directions. Divergence of this upper estimate alone is inconclusive for the physical transfer.

## A volume-free coefficient and its remaining hypothesis

A second estimate removes $d$ from the coefficients at the price of a Hessian norm. The integrated weighted Bochner identity at fixed $y$ gives the squared divergence of $\nabla u$ as the integral of $|\nabla^2u|_{\rm HS}^2+(\mathrm{Ric}-\nabla_x^2\log q)(V,V)$. Integrate in $y$ and subtract half the same identity for the marginal, whose squared divergence integrates to $\|g\|^2$. Since $\log\nu=2\log\Omega$ in Haar coordinates, the unknown vacuum Hessian cancels. Precisely,
$$
\mathbb E b_x^2 =
\tfrac12\|g\|^2+
\tfrac12\mathbb E_\nu[|\nabla^2u|_{\rm HS}^2+\mathrm{Ric}(V,V)]
-\mathbb E[(\nabla^2\log W+\nabla_x^2\log c)(V,V)] .
$$
This uses the scalar weighted identity on a compact manifold without boundary. [Kolesnikov and Milman, integrated Bochner method](https://arxiv.org/abs/1310.2526)

On this product $\mathrm{Ric}=2G$ for metric $G$. A unit-quaternion link on a geodesic has acceleration $-|v_e|^2 x_e$, so $|\nabla_x^2\log c(V,V)|\le\beta |V|^2$. Along a product geodesic, differentiating the four plaquette factors twice bounds $|c_p''|$ by $(\sum_{e\in p}|v_e|)^2\le4\sum_{e\in p}|v_e|^2$. Each link occurs in four spatial plaquettes and the half-weight gives $|\nabla^2\log W(V,V)|\le8\beta |V|^2$. Combining (1) with the clock gives, for shape source $g=Cg$,
$$
|\langle Cf,g\rangle|^2\le\mathcal E_k(f)
\left[(1-\tfrac1{2k})\|g\|^2+
\tfrac1{2k}\|\nabla^2u\|^2+\tfrac{1+10\beta}{k}\|\nabla u\|^2\right]. \tag{4}
$$
**Sufficient hypothesis for the whole observation.** If $\|\nabla^2L^{-1}g\|^2\le A k\|g\|^2$ and $\|\nabla L^{-1}g\|^2\le Bk\|g\|^2/(1+10\beta)$ on the retained sources, with $A,B$ uniform at fixed physical lag and box, then $\mathcal E_k(f)\ge(1+A/2+B)^{-1}\|Cf\|^2$. A dense set of centered smooth shape sources suffices by duality. Polynomials in the finite collection of Gram entries and oriented triples are dense on the compact support of their joint law. The equations specifying $u$ always use the full smooth slice. The two derivative estimates remain open. Strong-coupling functional inequalities for the full spacetime Gibbs measure concern a different marginal, clock and coupling regime. [Shen, Zhu and Zhu](https://arxiv.org/abs/2204.12737)

## A central configuration answers the pointwise curvature question

A pointwise bound $\mathrm{Ric}-\nabla^2\log\nu\succeq\kappa G$ with $\kappa>0$ would imply $\|\nabla^2u\|^2+\kappa\|\nabla u\|^2\le\|g\|^2$ and hence a coefficient at least $[1+(1+10\beta)/(k\kappa)]^{-1}$ in (4). At matched couplings the sign already fails at zero retained field.

Set a single positive spatial link to $-I$ and every other link to $I$. All traceless plaquette fields and their transported averages vanish. Move that link on a unit-speed geodesic. The four adjacent plaquette traces are $-\cos s$ in normalized units, giving $(\log W)''(0)=2\beta$. The vacuum equation reads $\Omega(x)=W(x)\int c(x,y)W(y)\Omega(y)\,dy/\lambda$. The second derivative of the log integral is the conditional mean of $(\log c)''$ plus the variance of $(\log c)'$, so it is at least $-\beta$ on this geodesic. Therefore
$$
(\log\Omega)''(0)\ge\beta,\qquad
(\mathrm{Ric}-\nabla^2\log\nu)(V,V)\le 2-2\beta .
$$
For $\beta>1$, smoothness and full support give negative curvature in this direction on positive-probability neighborhoods with arbitrarily small retained shapes. This rules out uniformly positive full-link pointwise curvature even inside a cutoff that accepts all sufficiently small retained vectors. The argument leaves averaged estimates such as (4), and the geometry of the induced marginal, open. No probability lower bound uniform in $N$ is asserted for these neighborhoods.

At the central configuration itself, the gradient of every smooth gauge-invariant scalar vanishes. Indeed simultaneous conjugation fixes the configuration and acts on each link tangent by the adjoint representation, which has no fixed vector. Thus even the pointwise witness does not by itself exhibit a shape Poisson solution with large derivative cost. The probability and gradients on its neighborhoods matter for (4).

The next test for G4 and Z4 is the low-mode Gram matrix above or the two derivative costs in (4), with particular attention to the portion $CF_{<}$ excluded from (3). The conditional temporal-score covariance in (1) provides a place to sharpen the explicit $d$ dependence. None of (1)–(4) establishes uniformity on that remainder, the continuum construction or an infinite-volume mass gap.

The deterministic checks use a manufactured reversible circle kernel with nonconstant vacuum, the electric $SU(2)$ rotor, a closing fine-step eigenvalue at fixed physical lag, the central-link Wilson configuration, and a noncommuting projection model. Three recursive hosted PCP reviews covered the current, the clock, and the curvature and projection arguments. Lean checked the scalar clock lemma and rejected its doubled-coefficient mutation. The Wilson operator inequalities are manuscript results. [Control code](current_checks.py) · [PCP reviews and Lean receipts](current-receipts.json)
