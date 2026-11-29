# Literal one-plaquette Wilson flow can cancel a mixed thermal response

**Author:** Kirtus Justus, with disclosed ChatGPT / Director A4 research assistance. 28 November 2026, America/Vancouver. This separately reviewed analytical supplement extends the original quartic comparison. It is not covered by that example’s frozen control. No mathematical program, numerical search or simulation was executed for this supplement.

## 1. Exact scope

The spatial action here is the standard Wilson action on **one isolated four-link plaquette**, with the unit-round product metric. The temporal kernel is an explicitly chosen positive reversible compact-group kernel, **not** the Wilson temporal kernel. The time circle has eight discrete slices and both thermal seams are retained. Its transfer is finite rank, with declared zero modes; no continuous physical-time semigroup is claimed.

The result disproves the inference that boundedness, local gauge covariance, temporal reflection positivity and literal spatial Wilson descent alone force a selected mixed flowed–thin increment to be nonzero. For every prescribed positive finite dimensionless flow time, some temporal kernel in this class gives exactly zero mixed response while the original thin autocorrelation drop and the flowed autocorrelation drop are both strictly positive.

The order of quantifiers is **for every flow time there exists a kernel**. No single kernel is claimed to give zero at every flow time. This is not the three-dimensional spatial Wilson action with all surrounding plaquettes, not the isotropic four-dimensional Wilson law, and not a refined fixed-physical macroscopic square. It therefore does not settle G4's actual response at physical $s=R^2/16$.

## 2. The actual Wilson flow on the four-link plaquette

Let $X$ be four $SU(2)$ links with product Haar measure and product unit-round metric. For the oriented plaquette holonomy $U(X)$ set

$$
q(X)=\tfrac12\operatorname{Tr}U(X),\qquad \mathcal{A}(X)=1-q(X).
$$

Negative gradient flow of this literal one-plaquette Wilson action gives

$$
\frac{dq_\tau}{d\tau}=|\nabla q|^2=4(1-q_\tau^2).
$$

Each of the four link derivatives contributes $1-q^2$. No division of the action by four is made. The group flow is smooth, updates the links before forming the contour product, is locally gauge covariant, and decreases $\mathcal{A}$.

For finite $\tau\ge0$, the flowed trace is exactly

$$
F_\tau(q)=\frac{q+t}{1+tq},\qquad t=\tanh(4\tau).
$$

It is bounded by one and strictly increasing in $q$. Put

$$
r=\tanh(2\tau),\qquad t=\frac{2r}{1+r^2},\qquad
a_r=\frac{(1-r^2)^2}{2}.
$$

The scalar Haar density is $(2/\pi)\sqrt{1-q^2}\,dq$. Write $\phi_n(q)=U_n(q)$ for the orthonormal $SU(2)$ characters, with $\phi_0=1$, $\phi_1=2q$ and $\phi_2=4q^2-1$.

For $0<r<1$, their generating identity gives the uniformly convergent expansion

$$
\frac1{1+tq}=(1+r^2)\sum_{n\ge0}(-r)^n\phi_n(q).
$$

Indeed $|\phi_n(q)|\le n+1$, so exchanging the series with Haar integration is justified. Since

$$
F_\tau(q)=\frac1t-\frac{1-t^2}{t(1+tq)},
$$

the exact nonconstant coefficients are

$$
\boxed{\qquad
\langle F_\tau,\phi_n\rangle=a_r(-r)^{n-1},\quad n\ge1.
\qquad}
$$

At $r=0$ the limiting coefficients give $F_0=q$. The alternating signs arise from the nonlinear Wilson flow itself, without a sign-changing spatial averaging kernel.

## 3. A two-channel positive temporal kernel and its complete ring response

Choose a rotation $c=\cos\theta$, $s_\theta=\sin\theta$ and define

$$
u=c\phi_1+s_\theta\phi_2,\qquad
v=-s_\theta\phi_1+c\phi_2,
$$

$$
K(U,V)=1+\alpha u(U)u(V)+\beta v(U)v(V),\qquad 0<\beta<\alpha<1.
$$

Whenever the pointwise lower bounds below hold, this is a strictly positive symmetric Haar-Markov density with transfer eigenvalues $1,\alpha,\beta$ and zero on the complement. The four-link kernel is $\widetilde K(X,Y)=K(U(X),U(Y))$. Product Haar pushes the plaquette holonomy to Haar, so the three nonzero eigenvalues and all trace formulas are unchanged by this lift. Independent local vertex gauge transformations at each slice preserve the kernel.

Use the actual ring law

$$
d\mathbb P_M=Z^{-1}\prod_{j=0}^{M-1}\widetilde K(X_j,X_{j+1})\prod_jdX_j,
\quad X_M=X_0,\quad M=8,\quad Z=1+\alpha^M+\beta^M.
$$

The temporal transfer is positive and the kernel is strictly pointwise positive. In particular the model has temporal reflection positivity, a simple vacuum and no support holes. The full configurations at slices $0$ and $4$ are the two seams. Take the same unflowed $Q=q$ at lags $R=1$ and $2R=2$, and common $\kappa=1$.

For $0<x<1$ put

$$
b_M(x)=x+x^{M-1}-x^2-x^{M-2}
=x(1-x)(1-x^{M-3}),
$$

$$
w_\alpha=b_M(\alpha),\qquad w_\beta=b_M(\beta),\qquad
w_{\alpha\beta}=\alpha^M b_M(\beta/\alpha).
$$

At $M=8$ the last weight is

$$
w_{\alpha\beta}=\alpha^7\beta+\alpha\beta^7-\alpha^6\beta^2-\alpha^2\beta^6,
\qquad 0<w_{\alpha\beta}\le\alpha^7\beta.
$$

All three are the full thermal weights, including return terms. Put $d=c^2-s_\theta^2$. The character product identities

$$
\phi_1^2=\phi_0+\phi_2,\quad
\phi_2^2=\phi_0+\phi_2+\phi_4,\quad
\phi_1\phi_2=\phi_1+\phi_3
$$

give

$$
uv=cs_\theta\phi_4+d(\phi_1+\phi_3),
\quad Q_{uv}=d/2,
\quad (F_\tau)_{uv}=a_r[d(1+r^2)-cs_\theta r^3].
$$

The two vacuum-channel products are

$$
(F_\tau)_{0u}Q_{0u}=\frac{a_r}{2}c(c-rs_\theta),\qquad
(F_\tau)_{0v}Q_{0v}=\frac{a_r}{2}s_\theta(s_\theta+rc).
$$

Consequently the exact mixed increment is

$$
\boxed{
D_\tau:=\mathbb E_M[F_\tau(X_0)(Q_1-Q_2)]
=\frac{a_r}{2Z}\left[
w_\alpha c(c-rs_\theta)
+w_\beta s_\theta(s_\theta+rc)
+w_{\alpha\beta}d\{d(1+r^2)-cs_\theta r^3\}
\right].
}
$$

The $uv$ term is retained exactly; it cannot be discarded merely because it is small. Diagonal terms, including thermal means, cancel in the lag difference. In particular the actual thermal mean of $Q$ is

$$
\mathbb E_M Q=\frac{cs_\theta(\alpha^M-\beta^M)}{Z},
$$

which is generally not its Haar mean.

At zero flow,

$$
\Delta_M=D_0
=\frac{w_\alpha c^2+w_\beta s_\theta^2+w_{\alpha\beta}d^2}{4Z}>0.
$$

For every finite flow time the flowed autocorrelation drop is positive too: $a_r>0$, and the rotated coefficient vector $a_r(c-rs_\theta,-s_\theta-rc)$ is nonzero. At least one vacuum-channel square therefore contributes positively.

## 4. One fully fixed kernel with an exact finite-time zero

Take

$$
\alpha=1/20,\qquad \beta=1/1000,\qquad
c=3/5,\qquad s_\theta=4/5.
$$

Then $|u|\le18/5$, $|v|\le17/5$, and

$$
K\ge1-\alpha(18/5)^2-\beta(17/5)^2=\frac{8511}{25000}>0.
$$

At the literal four-link flow time $\tau_1=\log(19)/4$, one has $r=9/10$, $t=180/181$ and the explicit observable

$$
F_{\tau_1}(q)=\frac{181q+180}{181+180q}.
$$

The bracket in the mixed formula becomes exactly

$$
\frac{-9w_\alpha+134w_\beta}{125}
+\frac{74963}{312500}w_{\alpha\beta}.
$$

Using $b_M(\alpha)\ge\alpha(1-\alpha)^2$ for $M\ge4$ and $b_M(\beta)\le\beta(1-\beta)$ gives

$$
\frac{-9w_\alpha+134w_\beta}{125}
\le-\frac{272259}{125000000}<-\frac1{500}.
$$

The positive excited-to-excited term is bounded by

$$
\frac{74963}{312500}w_{\alpha\beta}
<\frac14\alpha^7\beta
=\frac1{5120000000000}<\frac1{500}.
$$

Therefore $D_{\tau_1}<0$, whereas $D_0=\Delta_M>0$. Continuity gives a finite $\tau_*\in(0,\tau_1)$ with

$$
D_{\tau_*}=0,\qquad \Delta_M>0,\qquad \Delta_{F_{\tau_*}}>0.
$$

Both self-drops and the equal-time covariance remain positive. The zero is a cancellation of temporal spectral channels, not a constant flowed trace or disappearance of all signal. This fixed-kernel statement makes no claim that its particular zero occurs at $\tau=1/16$.

## 5. A prescribed finite flow time can also be matched analytically

Fix any $\tau_0>0$, so $r=\tanh(2\tau_0)\in(0,1)$, and set

$$
\alpha=1/20,\qquad \beta=\alpha r^2/100.
$$

Hold these eigenvalues fixed while rotating $(u,v)$ continuously from $c=1,s_\theta=0$ to

$$
c=r/2,\qquad s_\theta=\sqrt{1-r^2/4}.
$$

For every rotation, Cauchy–Schwarz gives $|u|^2,|v|^2\le\phi_1^2+\phi_2^2\le13$. Hence the entire path of kernels has the common strict lower bound

$$
K\ge1-13(\alpha+\beta)\ge\frac{687}{2000}>0.
$$

At the initial rotation, the response bracket equals

$$
w_\alpha+(1+r^2)w_{\alpha\beta}>0.
$$

At the endpoint, $s_\theta\ge\sqrt3/2>5/6$, so

$$
c(c-rs_\theta)\le-r^2/6,
\qquad w_\alpha\ge\alpha/2.
$$

The other ground coefficient is at most $2$, $w_\beta\le\beta$, and

$$
|d\{d(1+r^2)-cs_\theta r^3\}|\le3,
\qquad w_{\alpha\beta}\le\alpha^7\beta,
\qquad 3\alpha^7\le1.
$$

Thus the full bracket, including the excited-to-excited channel, is at most

$$
-\frac{\alpha r^2}{12}+2\beta+\beta
=-\frac{4\alpha r^2}{75}<0.
$$

It depends continuously on the rotation. The intermediate value theorem therefore produces a temporal kernel with exactly zero mixed response at the prescribed $\tau_0$. Its two self-drops remain positive by Section 3. This includes the numerical clock value $\tau_0=1/16$ for an isolated one-plaquette interpretation, while keeping the temporal action non-Wilson and the spatial graph unrefined.

The eigenvalue choice depends on $\tau_0$, and the final rotation is supplied by an analytic existence argument. No numerical search, kernel fitting to data or control run is involved. There is still no implication for the actual fixed-physical macroscopic Wilson square across ultraviolet and volume limits.

## 6. Source relation and limits of the conclusion

The relevant primary target is [PR52 at cea9204e0c91829c8cf46c4f3b963119d285b290](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/cea9204e0c91829c8cf46c4f3b963119d285b290/yang-mills/joint-refinement/tree-coarse-decorrelation/wilson-loop-rg/centered-square/separated-increment/README.md), whose analytic prefix was the only PR52 content inspected. It explicitly leaves the interacting lower response bound open. The finite two-seam inequality is not contradicted: a zero sufficient test is compatible with a positive original drop.

The spatial action-gradient convention is grounded in Sakai–Sasaki [arXiv:2211.15176v2, Section II.2, equations (3)–(4)](https://arxiv.org/html/2211.15176v2) and Lüscher [arXiv:1006.4518v3, equations (1.3)–(1.4)](https://arxiv.org/html/1006.4518v3). The factor-four trace clock here follows directly from the product unit-round metric; it is not the one-group trace clock. No numerical section of these sources was used.

The new countermodel sharpens the distinction between a spatial descent property and temporal spectral alignment. It removes the artificial quartic spatial potential from the earlier compact example while retaining an artificial temporal kernel and an isolated plaquette. That is the exact gain and the remaining scope boundary. It is a disproof of a generic finite-cutoff inference, not a disproof of the Yang–Mills continuum construction or mass gap.
