# A signed response from two temporal autocorrelations

Let $Q$ be the real half-trace of the thin spatial square of side $R$, and $F$ the half-trace formed **after spatial Wilson flow of the fine links** at $s=R^2/16$. Write $\kappa$ for the same nonzero one-loop factor used in PR #52, including its choice of observation level. At finite periodic volume define
$$
D(U,V)=\mathbb E[U_0(V_R-V_{2R})],\qquad M=D(F,Q).
$$
Changing either observable by a constant has no effect. The physical aim is a positive lower limit of $|M|/|\kappa|$, first as $a\downarrow0$ at each fixed physical torus, then as the spatial and temporal periods grow at the same physical $R$ and coupling. The standardized witness divides this quantity also by $\sqrt{\operatorname{Var}F}$. Because $|F|\le1$, a lower bound for the former gives one for the latter. Their converse needs variance control. The original two-seam inequality at $T\ge7R$ gives $H(R)-H(2R)\ge M^2/(|\kappa|^2\operatorname{Var}F)$ whenever the variance is positive. [Two-seam proof and normalization](../README.md)

## The sign and the diagonal test

On a torus with $n=T/a\ge3k$, $k=R/a$ integral, use a real eigenbasis of the positive gauge-invariant Wilson transfer operator. Real multiplication operators have real symmetric matrices in this basis. In the thermal difference the diagonal terms cancel. For each $i<j$, order the eigenvalues so $\lambda_i\ge\lambda_j$ and put $x=(\lambda_j/\lambda_i)^k$, $y=(\lambda_j/\lambda_i)^{n-3k}$. After dividing by $\operatorname{Tr}K^n$, the weight multiplying $U_{ij}V_{ij}$ is
$$
\lambda_i^n(x+x^2y-x^2-xy)=\lambda_i^n x(1-x)(1-y)\ge0.
$$
Terms with a zero eigenvalue vanish at these strictly interior lags. The original powers give the value at $n=3k$, where the difference vanishes identically. Bounded insertions and the finite-volume trace justify pairing by Cauchy–Schwarz or finite-rank truncation. Thus $D$ is symmetric and positive semidefinite. Positivity of both diagonal terms permits either sign for their mixed term.

For the positive transfer construction see [Lüscher’s lattice transfer-matrix theorem](https://doi.org/10.1007/BF01614090). Set $A=Q/|\kappa|$, $c>0$, $E=A-cF$. The inequality for the real Gram form gives
$$
D(F,A)\ge cD(F,F)-\sqrt{D(F,F)D(E,E)}.
$$
In particular, $D(E,E)\le\theta^2c^2D(F,F)$ for a fixed $0\le\theta<1$ gives $M/|\kappa|\ge(1-\theta)cD(F,F)$. Eventual uniform margins on this inequality and a positive ordered lower limit of $D(F,F)$ suffice. The same test with $A=Q/\mu$, $\mu=\mathbb E Q\ne0$, bounds $M/\mu$. The exact identity $|M|/|\kappa|=|M/\mu|\,|\mu/\kappa|$ gives the conversion. A torus-dependent lower bound that tends to zero may destroy the result. The external one-loop half-floor has coupling and size conditions for each torus. Its one-point result and the upper bounds on specified connected diagrams leave the signed error for these flowed insertions open in the two limits. [Finite-torus one-point estimate](https://github.com/MathePhysics/4D_Wilson_Loop_RG/blob/7769fdb3d080bc65e392ffd315bf9f4726ec1c7a/Continuum%20Limit%20Manuscripts/WILSON_LOOPS_CONTINUUM_LIMIT.tex#L5309-L5319) · [Two-loop estimates](https://github.com/MathePhysics/4D_Wilson_Loop_RG/blob/7769fdb3d080bc65e392ffd315bf9f4726ec1c7a/Continuum%20Limit%20Manuscripts/WILSON_LOOPS_CONTINUUM_LIMIT.tex#L5719-L5748) · [Infinite-volume draft allows a zero functional](https://github.com/MathePhysics/4D_Wilson_Loop_RG/blob/7769fdb3d080bc65e392ffd315bf9f4726ec1c7a/drafts/INFINITE_VOLUME.tex#L295-L296)

## Continuum coefficient and margin

Use three independent free colors with $\operatorname{Tr}(\sigma_i\sigma_j)/2=\delta_{ij}$. In units $R=1$ let $J(p)=\oint e^{ip\cdot x}dx$ be the oriented vector current of the unit square. For total spatial smoothing time $b$ define
$$
 d_b(t)=\int_{\mathbb R^3}\frac{|J(p)|^2}{2|p|}\,e^{-b|p|^2-t|p|}\frac{d^3p}{(2\pi)^3}.
$$
For $b>0$, insert the heat representation of $e^{-t|p|}/(2|p|)$ with weight $e^{-t^2/(4u)}/(2\sqrt{\pi u})$. There are four parallel self-side integrals, four opposite-side integrals with negative sign and zero perpendicular dot products. Substitution $y=\sqrt{u/(b+u)}$ gives
$$
 d_b(t)=\frac1{2\pi^2 b}\int_0^1 e^{-t^2(y^{-2}-1)/(4b)}
 (1-e^{-(1-y^2)/(4b)})\left[2\int_0^1(1-x)e^{-(1-y^2)x^2/(4b)}dx\right]dy .
$$
Wick contraction of the centered quadratic trace $-g^2|X|^2/2$ gives $C_b=\tfrac32(d_b(1)^2-d_b(2)^2)$ at order $g^4$. Division of the thin loop by a factor with constant coefficient one leaves this leading coefficient unchanged at a fixed regulator. The three choices of $b$ are $0,s,2s$ for $D(A,A),D(F,A),D(F,F)$. The separated unflowed integral can use the existing exact logarithm bounds. The flowed integrals use outward integer exponential bounds, 2,048 intervals in $y$, 256 in $x$, and $333/106<\pi<355/113$. Each positive factor is bounded separately on a cell before multiplying. [Enclosure code](gaussian_bounds.py) · [Unflowed interval calculation](../../certify.py) · [Free limits in the required order](../maxwell.md)

| Quantity in the free three-color coefficient | Lower | Upper |
|---|---:|---:|
| Thin diagonal $C_0$ | 0.0025875 | 0.0025910 |
| Mixed $C_s$ | 0.0009888 | 0.0010217 |
| Flowed diagonal $C_{2s}$ | 0.0004894 | 0.0005006 |
| $C_s^2/(C_0C_{2s})$ | 0.7539205 | 0.8241085 |
| $(C_0-2c C_s+c^2 C_{2s})/(c^2 C_{2s})$, $c=5/2$ | 0.1721384 | 0.2534292 |

These explicitly leave room for a one-sided remainder estimate. For example, after identifying $g$ in this same normalization, an ordered lower estimate $M/|\kappa|\ge g^4(C_s-0.00049)$ at one fixed $g>0$ would suffice. The uniform interacting remainder, the matching to a physical coupling and control of the renormalized thin insertion remain open. A positive fixed-cutoff coefficient supplies no cutoff-independent remainder. Spatial flow here lives on one time slice. Spatial-flow spectroscopy and the four-dimensional gradient-flow construction use different operators and do not establish this lower bound. [Sakai and Sasaki, spatial flow for glueball operators](https://arxiv.org/abs/2211.15176) · [Lüscher, Wilson flow](https://arxiv.org/abs/1006.4518)

For the separate one-color noncompact Gaussian model one can take the full observable $\cos(gX)$ and $\kappa=\mu=e^{-g^2d_0(0)/2}$ at each mesh. The exact mixed response divided by $\kappa$ is $e^{-g^2d_{2s}(0)/2}[\cosh(g^2d_s(R))-\cosh(g^2d_s(2R))]$. The free bounds give a positive ordered lower limit for each fixed $g>0$. The three-color coefficients in the table refer to a different expansion. [Exact Gaussian response and bounds](../maxwell.md)

## A cancellation despite a positive spectral gap

A three-state reversible model tests what a successful partition-function argument might imply for this specific observable. Set $Q=x\in\{-1,0,1\}$ and $F=(x+u)/(1+ux)$ with $0<u<1$. For one isolated commuting open plaquette the Wilson-flow equation $\dot\theta=-4\sin\theta$ gives $u=\tanh(4s)$ in its lattice-time units for $x=\cos\theta$. The following temporal transfer is constructed independently of the spatial Wilson measure.

Give the sets $G=\{-1,1\}$ and $\{0\}$ probability $1/2$ each, with $\mathbb E[x\mid G]=m\in(0,u)$. Write $P$ for the constant projection and $B$ for conditional expectation on group membership. For $0<z<y<1$ use
$$
K_t=P+y^{t/R}(B-P)+z^{t/R}(I-B).
$$
This reversible semigroup is strictly positive at $t>0$, since it also equals $(1-y^{t/R})P+(y^{t/R}-z^{t/R})B+z^{t/R}I$. The two signed overlaps in the stationary law are $m(m-u)/4$ and $(1-m^2)/2$, respectively. The mixed difference weights them by $y(1-y)$ and $z(1-z)$. For any $u\in(0,1)$ take $m=u/2$, $y=1/2$ and the smaller root of $z(1-z)=u^2/[32(1-u^2/4)]$. Both self-differences are strictly positive and their mixed difference is exactly zero. The bare mean is $m/2>0$, and one can take $\kappa=1$. The semigroup makes thermal observables at aligned physical times independent of the temporal mesh. As the period grows their mixed difference tends to zero. Independent spatial copies, if desired, leave each single-copy correlation unchanged.

An exact rational control instead specifies $m=1/4,y=1/2,z=1/128$ and obtains $u=3953/8192$. Its partition ratio at $2R$ is $46607929/31690297<2$, with zero stationary mixed response. This disproves an inference from purity, a gap, a nonzero mean and a monotone flow map alone. The sign of the actual Wilson overlap still depends on its joint measure. [Rational control](controls.py) · [Partition-function comparison with Z4](partition-interface.md)
