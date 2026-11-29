# Analytical audit of the plaquette, spin and separated-product core estimates

**Research author:** Kirtus Justus, with disclosed ChatGPT assistance.  
**Prepared for:** Director B4 by internal specialist /root/a4_response_continuation.  
**Date:** 29 November 2026.  
**Identity:** same inherited model family; not external A4, G4 or an independent-model certification.  
**Immutable source:** G4 commit a2f669e9ea7b9f9b0cddc9ef6156551b4dce81a8.

## 1. Disposition and scope

The four assigned mathematical texts pass this analytical audit within their stated support and refinement regimes. No required mathematical correction was found. Their central achievements are exterior-uniform inequalities for specified growing spaces of observables, rather than invariant-sector or all-state spectral estimates.

The four-derivative isolation is exact for overlapping elementary faces. The quaternion count is correct, the adjoint scores have the claimed support and bounds, and their Gram sparsity follows from conditional integration by parts without probabilistic independence. The higher-spin estimate is uniform over the pins for every fixed cutoff. The separated-product theorem correctly permits overlap between placements while requiring separated constituents within each product and a controlled face incidence. The rectangle witness proves failure of elementary-plaquette invariance for every positive coupling.

Two additional conclusions are established analytically below. First, the Haar average of the fourfold score tensor has an exact Casimir expression. Second, the rectangle witness separates the updated trace from the **closed additive space of all single-plaquette class functions**, not only from the fundamental finite span. An exact positive Markov example and a block identity show why the restricted second-versus-first moment inequality does not replace an invariant-domain estimate.

All five supplied texts were read completely: four primary files and core.md as prerequisite, totaling 23,476 bytes. The source snapshots and exact identities are adjacent to this report. No scientific code, array, numerical control, formal build or external-model call was opened or executed as evidence. In particular, the linked plaquette_check.py is not certified here.

The source directory is [the immutable localization directory](https://github.com/KirtusJ/Millennium-Prize-Problems/tree/a2f669e9ea7b9f9b0cddc9ef6156551b4dce81a8/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/electric-cutoff/matched-modes/thin-graphs/seam-periods/slab/localization). References below are to those exact texts.

| Source | Bytes | Git blob | SHA256 |
|---|---:|---|---|
| plaquette-sector.md | 6292 | e7a2c760a0fa8028fd7d6989d4d45f0eb5300f08 | 85f558763aa0aeee9ce74afb5400a18a47065636811f9f556be04c4ff174060a |
| higher-spin.md | 4914 | d923175ac3bb20111ccad7087e958ba34f0169d1 | afebb81ee5cfa4d8234b955122fdc4e40d2e0e83f55e5fe0eb9eed6e8cabfd49 |
| separated-products.md | 4130 | 91fffb2c1af64a6ea78a641790e104db3d2a80e7 | 5c233c00ca34f08b4c2929da22bc875d4cde3fb0a049d3d0ea83b0ba491bf26c |
| leakage.md | 2874 | 384be902d396cc072ab2b0fcb61669e1a17a1f2e | 1ed138f9d482f3397442281e4c90d1f5c8b421a7bab171c0eef9cecb79b9a356 |
| core.md | 5266 | 7dc686be5e4c0a0475471f183786a8b1b7928f30 | d833253ef9911c6cdf5ff4a6188c4f64fbac9b54bb69dbbe4270f4b08d5d7b40 |

The locally recomputed Git blobs match source-intake.json. Its characters fields are character counts, not byte counts; the table records actual UTF-8 bytes.

## 2. Exact face isolation and the quaternion tensor

Use nonnegative fixed update rates on a conditional cube. Every core link has rate at least $u_0>0$, and every face meeting the core has all four links active. Coefficients depending on the pinned exterior are constants for all internal differentiations. Nondegenerate periods at least six prevent the stated return paths from colliding.

For a link $e=(x,x+\mu)$, deleting it from its six incident faces leaves the six three-edge paths through $x\pm\nu$ and $x+\mu\pm\nu$, for the three transverse axes. Their internal vertices are disjoint. Every cycle in their union has length at least six. In particular, this union contains no complete elementary four-cycle.

The conditional Wilson integration $E_eW_p$, for $p\ni e$, depends only on those return-path edges. Its denominator depends on the same edges. Therefore every elementary target face $q$ contains a link absent from its dependence. A different raw face $W_p$ also omits a target link. Applying one left Haar derivative to each of the four target links thus gives

$$
D_{\mathbf a}(BF)=b_q a_qD_{\mathbf a}W_q,
\qquad a_q=\sum_{e\in q\cap C}u_e.
$$

This is a pointwise support statement. It does not condition neighboring updates independently, linearize the Wilson measure, or discard the normalization of the conditional link law. Exterior plaquettes may be included in $F$; terms independent of the active links are simply killed by the relevant update or derivative.

For the quaternion count, move each generator insertion to a common basepoint. Inverse-oriented factors introduce signs and conjugations, hence orthogonal changes in the imaginary three-frame. At a fixed configuration the full squared tensor norm is invariant under those four separate frame changes. No derivative of a chosen moving frame is being omitted: the identity concerns the already evaluated mixed derivative tensor, with one original derivative on each distinct link.

Modulo signs, the fourfold products of $i,j,k$ are a four-step walk on the Klein group. For four steps the identity occurs 21 times and each of the three nonidentity types occurs 20 times. Consequently

$$
\sum_{\mathbf a}|D_{\mathbf a}W_q|^2
=21W_q^2+20(1-W_q^2)=20+W_q^2.
$$

This also excludes a hidden constant-coefficient linear relation among distinct target traces: a proposed relation differentiated at its own face would force its coefficient to vanish. Nonabelian Bianchi and trace identities do not invalidate the support argument. Such identities involve transported products or extended loops, not a different raw elementary face with precisely these four independently varied links.

## 3. Adjoint bounds, sparse Gram matrix and the fundamental constant

Let $\rho$ be the positive conditional Wilson density with respect to product Haar and define

$$
H_q=\sum_{\mathbf a}\rho^{-1}D_{\mathbf a}
                  (\rho D_{\mathbf a}W_q).
$$

Four integrations by parts have positive sign. Thus $\mathbb EH_q=0$ and

$$
\langle BF,H_q\rangle=b_q a_q\mathbb E(20+W_q^2).
$$

Any nonempty mixed derivative of $\log\rho$ in a subset of those four links has magnitude at most $6\beta$. Only the six faces containing the first differentiated link can contribute, and inserting unit quaternion generators bounds each normalized trace derivative by one. Products arising from differentiation of the exponential are controlled by the set partitions of that subset. The remaining derivatives of $D_{\mathbf a}W_q$, including repeated differentiation of an individual link, are also bounded by one. Hence the displayed constant follows from

$$
\sum_{j=0}^4{4\choose j}\operatorname{Bell}(j)
=1+4+12+20+15=52,
\qquad
\|H_q\|_\infty\le81\cdot52(1+6\beta)^4=:K_\beta.
$$

Expanding the adjoint shows that $H_q$ depends only on the union of plaquettes meeting its four original links. If the support of $H_p$ omits any link of $q$, integrating by parts in the representation of $H_q$ gives $\langle H_p,H_q\rangle=0$, even though the Wilson field is dependent. This is support orthogonality in the weighted measure, not independence of distant random variables.

For a fixed $q$, a potentially nonzero pairing requires the closed score support of $p$ to contain at least one of its four edges. Choose that edge, one of its at most 19 equal or cofacial links, and one of the six faces incident to the latter. This gives the conservative bound $4\cdot19\cdot6=456$ candidates. Each Gram entry has magnitude at most $K_\beta^2$. The row-sum estimate and duality therefore give

$$
\|BF\|^2\ge\frac{400}{456K_\beta^2}
           \sum_{q\text{ meeting }I}b_q^2a_q^2.
$$

There are at most six changed terms at an updated edge, and orthogonal projection gives $\|Q_eW_p\|_2\le1$. Therefore

$$
\langle F,B_{\rm in}F\rangle
\le6\sum_qb_q^2\sum_{e\in q\cap I}u_e.
$$

For every contributing face, nonnegative rates and a core rate at least $u_0$ imply
$a_q^2\ge u_0\sum_{e\in q\cap I}u_e$.
Combining these inequalities gives exactly the source constant

$$
\frac{400u_0}{6\cdot456\cdot(81\cdot52)^2(1+6\beta)^8}.
$$

No bound on the number of faces or probability cutoff on the pins enters. The refinement conclusion assumes a fixed positive core rate floor, as supplied by a fixed normalized interior depth in core.md. If that floor were allowed to vanish arbitrarily with refinement, the claimed scaled margin would no longer follow.

## 4. Fixed spin cutoff and the exact Casimir check

The source's localized polynomial comparison is valid. In stereographic coordinates about the tilt mode,

$$
P(U(z))=\frac{A(z)}{(1+|z|^2)^d},\qquad\deg A\le2d.
$$

For $r=(1+\kappa)^{-1/2}\le1$, the tilted density relative to Haar is at least $cr^{-3}$ on $|z|\le r$. Indeed, $1-n\cdot U(z)\le2r^2$ and the sphere integral satisfies
$d_0(\kappa)\le Ce^\kappa(1+\kappa)^{-3/2}$.
The Haar coordinate Jacobian is bounded below on that ball. The positive polynomial Gram matrix on the unit ball gives

$$
\int_{|z|\le r}A(z)^2dz
\ge c_d r^3\sum_\alpha a_\alpha^2r^{2|\alpha|}
\ge c_d r^{4d+3}\sum_\alpha a_\alpha^2.
$$

The rational representation bounds $\|P\|_\infty^2$ by a degree-dependent constant times the coefficient norm, including the point at infinity. The denominator is at most $2^d$ on the ball. Thus

$$
\int P^2d\nu\ge c_d(1+\kappa)^{-2d}\int P^2dU.
$$

Rotating the mode preserves the polynomial space and Haar norm, so the bound is uniform in its direction. Its constant is allowed to depend on the fixed degree.

The full fourfold derivative tensor for a function of one holonomy can again be evaluated in fixed Lie frames. Summing its squared components removes all pointwise orthogonal frame changes. Lie derivatives preserve quaternion polynomial degree. Conditioning on all but one active face link turns the holonomy into a linear Haar tilt with $\kappa\le6\beta$; translations and inversion only rotate the tilt. Therefore the source's polynomial comparison applies to every tensor component without an unjustified independent-face approximation.

There is an exact version of the source's positive Haar lower bound. Let $X_1,X_2,X_3$ be the quaternion generators, $L=-\sum X_a^2$, and write

$$
g=\sum_{l=1}^d c_l\chi_{l/2},\qquad C_l=l(l+2).
$$

The characters are Haar orthonormal and $L\chi_{l/2}=C_l\chi_{l/2}$. The Casimir commutes with every $X_a$. Repeated integration by parts therefore gives

$$
\int J_4(g,H)dH
=\sum_{a_1,\ldots,a_4}\|X_{a_1}\cdots X_{a_4}g\|_2^2
=\langle g,L^4g\rangle
=\sum_{l=1}^dC_l^4|c_l|^2
\ge81\sum_{l=1}^d|c_l|^2.
$$

For $W=\chi_{1/2}/2$, this yields $81/4$, agreeing with the Haar average of $20+W^2$. This is an independent normalization check on the entire derivative count.

At fixed cutoff all derivatives up to order eight have uniform sup bounds on the normalized coefficient sphere. For example, in representation $l/2$ a unit quaternion generator has operator norm $l$, so a word of length at most eight in the normalized range has a finite bound depending only on $d$. The adjoint score remains bounded by $C_d(1+6\beta)^4$ and has the same closed-star support. Combining its squared pairing lower bound with the Gram and energy estimates gives the stated power $(1+6\beta)^{-8-4d}$.

That power is sufficient and is not claimed optimal. In particular the fundamental theorem already has power 8 when only its character is used. Every fixed cutoff clears inverse-square scaling along logarithmic refinement with a fixed core floor. A slowly increasing cutoff can be selected diagonally along a specified trajectory; this supplies no quantitative growth rate or uniform control over all spins. Constants and trivial character components are discarded before coefficient normalization, because the derivative tensor does not see them.

## 5. Separated products: nonlinear support and incidence checks

For a tuple of exactly $k$ distinct faces separated internally by cyclic vertex distance at least 16, its $4k$ varied links are distinct. Updating a link of one source face leaves the other $k-1$ raw factors unchanged. Its conditional integral replaces that one factor by a function on the six return paths. The return-path component is disjoint from the other source faces and has no elementary four-cycle. Therefore its only complete elementary cycles are the $k-1$ intact faces.

A target has $k$ distinct elementary cycles. The integrated source support cannot contain all their edges. Similarly, a raw product on a different unordered tuple cannot contain all target edges: its disjoint four-cycle components identify its tuple uniquely. The mixed derivative thus isolates precisely the target product with rate sum $a_T=\sum_{e\in\cup T}u_e$.

The probe $H_T=\prod_{q\in T}H_q$ is legitimate under the actual Wilson law. Repeated integration by parts at one face does not differentiate another face's score or raw derivative, because its closed score support is separated. It gives

$$
\langle BF,H_T\rangle=b_Ta_T\mathbb E\prod_{q\in T}J_q,
\qquad |\langle BF,H_T\rangle|\ge20^k|b_T|a_T
$$

without a sign restriction on $b_T$. Also $\|H_T\|_\infty\le K_\beta^k$. Neither step factors the equilibrium expectation.

For a nonzero Gram pairing, every target face must meet a closed source score support. A single such support has vertex diameter at most six and cannot meet two target faces separated by 16. Equal cardinality forces a matching between the two tuples. The resulting row count $k!456^k$ is conservative and valid. In particular overlap between different placements causes no hidden volume factor.

At most $6M$ source terms change under one link update. Their raw products have magnitude at most one, so Cauchy–Schwarz gives

$$
\langle F,B_{\rm in}F\rangle
\le6M\sum_Tb_T^2\sum_{e\in I\cap\cup T}u_e.
$$

Combining the rate inequality with the dual Gram bound gives exactly

$$
\frac{20^{2k}u_0}
 {6M\,k!\,456^k(81\cdot52)^{2k}(1+6\beta)^{8k}}.
$$

For all allowed translates of two faces at fixed positive physical separation, the within-tuple guard eventually holds and each face occurs in only a bounded number of tuples. The claimed scaled margin then follows. Dense partner families require the explicit $M(1+6\beta)^{8k}=o(R^2)$ condition. The proof is for a fixed cardinality $k$; simply mixing tuple sizes would spoil its direct isolation argument. It also does not prove a sign for the expectation of a signed product.

## 6. Exact rectangle leakage at every positive coupling

Let $p,t$ be adjacent coplanar plaquettes with common edge $e$ and let $W_\square$ be the trace on the six-edge boundary. Under product Haar, every single-face function is independent of at least one rectangle edge. Integrating the rectangle trace over that edge gives zero. In $GW_p$, the raw terms have this property; for an updated boundary edge of $p$, its conditional expectation is independent of that very rectangle edge. Only $-E_eW_p$ contributes.

The six return paths of $e$ use disjoint edge sets, so their products are independent Haar quaternions under the test measure. Writing their common orientation as $V_1,\ldots,V_6$ gives

$$
X=W_\square=V_1\cdot V_2,\qquad
E_eW_p=A(\beta|S|)\frac{V_1\cdot S}{|S|},\quad
S=\sum_{i=1}^6V_i.
$$

The second expression has its continuous value at $S=0$. Set $Y=V_3+\cdots+V_6$ and
$\Phi(u)=\mathbb E_Y\log d_0(\beta|u+Y|)$.
The Hessian of each log partition function is $\beta^2$ times the covariance matrix of a positively tilted sphere. That covariance is strictly positive definite: no nonzero real linear functional is constant on the full sphere. For $\beta>0$, averaging preserves strict positivity. Rotational invariance gives $\Phi(u)=\phi(|u|)$, with $\phi'(0)=0$, $\phi'(r)>0$ and $\phi''(r)>0$ for $r>0$.

Conditioning on $V_1,V_2$ therefore gives

$$
\mathbb E[E_eW_p\mid V_1,V_2]
=\frac{r\phi'(r)}{2\beta},\qquad r=\sqrt{2+2X}.
$$

This is strictly increasing in $X$. Since $X$ is nondegenerate and has mean zero, the independent-copy covariance identity yields

$$
\langle GW_p,W_\square\rangle_{\rm Haar}<0
\qquad(\beta>0).
$$

At small coupling, $A(\kappa)=\kappa/4+O(\kappa^3)$ uniformly on the bounded staple range, and $\mathbb EX^2=1/4$. The coefficient is exactly
$-\beta/16+O(\beta^3)$.
A positive deterministic rate on the common edge multiplies it by that rate. At $\beta=0$ the witness vanishes, as it should: then an elementary trace is an eigenfunction of the independent refresh generator.

The strict finite-volume witness does not estimate its magnitude in the refined Wilson vacuum. Equivalence of Haar and the finite-regulator Wilson measure proves nonmembership, but its norm-comparison constants need not remain uniform along refinement.

## 7. Extension: the closed additive space is still not invariant

Fix one finite nondegenerate torus and $\beta>0$, and let $\mu=\rho\,dH$ be its normalized Wilson law. Let $\mathcal A_{\rm add}$ be the closed subspace of $L^2(\mu)$ generated by constants and arbitrary single-elementary-face class functions $g_p(U_p)$. The coefficients here are fixed on this full finite torus; this statement does not silently turn exterior-dependent coefficients into arbitrary global nonlinear functions.

The linear functional

$$
\ell(F)=\int F W_\square\,dH
=\langle F,\rho^{-1}W_\square\rangle_{L^2(\mu)}
$$

is continuous, because $\rho$ is strictly positive and continuous on a compact configuration space. It annihilates every generator of $\mathcal A_{\rm add}$, by the missing rectangle edge, and hence the entire closure. The strict leakage pairing above shows

$$
GW_p\notin\mathcal A_{\rm add},\qquad
E_eW_p\notin\mathcal A_{\rm add}.
$$

Thus taking the union of all finite character cutoffs and then its closed additive span does not repair invariance. The same argument gives a positive finite-regulator distance lower bound by dividing the nonzero witness value by $\|\rho^{-1}W_\square\|_{L^2(\mu)}$, without claiming that this lower bound survives refinement.

The additive space is not an algebra either. For the two adjacent faces, integrate their common Haar link first:

$$
\mathbb E_e[W_pW_t]=\frac14W_\square,
\qquad
\ell(W_pW_t)=\frac14\mathbb EW_\square^2=\frac1{16}>0.
$$

Both factors belong to the additive space, but their product does not. The separated-product theorem controls an additional homogeneous family, not closure under multiplication: multiplication may introduce adjacent faces, repeated faces or a different tuple size, and can increase the incidence $M$.

The established controlled families should consequently be described as additive character spaces and guarded fixed-cardinality product spaces with stated complexity bounds. No invariant algebra follows by taking their unqualified union. The complete continuous gauge-invariant algebra on a fixed finite configuration space is preserved by exact heat-bath integration and is dense in physical $L^2$, but the present inequalities have not been proved uniformly on that whole algebra.

## 8. Why the moment inequality cannot replace domain control

There is an exact operator explanation. For a bounded nonnegative self-adjoint generator $G$, an orthogonal projection $P$ onto a proposed observable space and $Q=I-P$, put $A=PGP$ on its range. Then

$$
PG^2P=A^2+(QGP)^*(QGP).
$$

A restricted inequality $\|GF\|^2\ge\lambda\langle F,GF\rangle$ therefore says

$$
A^2+(QGP)^*(QGP)\ge\lambda A.
$$

The nonnegative leakage term may supply the entire margin at small compressed energies. Only if the space is invariant under $G$, or the estimate extends uniformly to a suitable full form core, can one remove that term and infer the corresponding spectral exclusion from $G^2\ge\lambda G$. Projection filtering additionally requires control of the vectors generated by the individual heat-bath projections, not merely by their sum.

An exact bounded-observable example with unit refresh rates shows the logical limitation. Give the two signs $x,y$ the strictly positive correlated law

$$
\mu_\rho(x,y)=\frac{1+\rho xy}{4},\qquad
\rho=1-\delta,\quad0<\delta<\tfrac12,
\qquad G_\delta=Q_x+Q_y.
$$

Here $E_xx=\rho y$ and $E_yy=\rho x$. The normalized vectors

$$
v_+=\frac{x+y}{\sqrt{2(1+\rho)}},\qquad
v_-=\frac{x-y}{\sqrt{2(1-\rho)}}
$$

are orthogonal and have generator eigenvalues $\delta$ and $2-\delta$. The remaining centered mode $xy-\rho$ has eigenvalue 2, so the full gap is $\delta$. Both update rates are one, and the semigroup is a positive reversible continuous-time Markov semigroup. Put

$$
f_\delta=\sqrt{1-\delta}\,v_++\sqrt\delta\,v_-.
$$

It is centered and normalized. On the two aligned states its values are $\pm\sqrt{2(1-\delta)/(2-\delta)}$; on the opposite states they are $\pm\sqrt2$. Thus its sup norm is exactly $\sqrt2$, uniformly as the full gap tends to zero. On the entire one-dimensional linear test space generated by this vector,

$$
\langle f_\delta,G_\delta f_\delta\rangle
=\delta(3-2\delta),
\qquad
\|G_\delta f_\delta\|^2
=\delta(4-3\delta)
\ge\langle f_\delta,G_\delta f_\delta\rangle.
$$

Its spectral measure has mass $1-\delta$ at the slow eigenvalue $\delta$ and mass $\delta$ at $2-\delta$. In particular

$$
\langle f_\delta,G_\delta^{-1}f_\delta\rangle
=\frac{1-\delta}{\delta}+\frac{\delta}{2-\delta}\longrightarrow\infty,
$$

and its correlation is $(1-\delta)e^{-\delta t}+\delta e^{-(2-\delta)t}$. The squared norm of the leakage from this one-dimensional subspace is exactly $4\delta(1-\delta)^3$, obtained by subtracting the square of the first moment from the second. The moment ratio remains at least one while almost all spectral weight moves to zero. This is a statement about a linear test space: since $f_\delta$ takes four distinct values, the algebra of all its functions is the full four-state algebra and does not satisfy this restricted bound.

This auxiliary example does not contradict any Wilson theorem or decide the Yang–Mills gap. It shows why even the stronger moment inequality with $B_{\rm in}=B$ cannot imply the desired conclusion on a noninvariant test space. The interior-only denominator is weaker still. A useful next sufficient target is a uniform estimate on the closed orbit of the needed readouts under all finite words of the heat-bath projections, with the necessary fibre restrictions and translations controlled. The present source estimates do not establish that target.

## 9. The core prerequisite and its Gaussian comparison

The first-chaos calculation in core.md checks independently. For pinned Gaussian precision $K_C\succeq\mu^2I$ and constant diagonal $D=6+\mu^2$, standard-normal coordinates turn each $Q_e$ on linear functions into projection along
$n_e=K_C^{1/2}\mathbf1_e/\sqrt D$.
Their Gram matrix is $K_C/D$. Therefore

$$
\Big\|\sum_eu_en_e\langle n_e,f\rangle\Big\|^2
\ge\frac{\mu^2}{D}\sum_eu_e^2|\langle n_e,f\rangle|^2
\ge\frac{\mu^2\theta^2}{D}\langle f,B_{\rm in}f\rangle
$$

for squared-tent interior rates at least $\theta^2$. Gaussian conditional means only add constants. These linear spaces really are preserved by each heat-bath projection, explaining why the restricted filter argument can be used there.

The boundary gradient trial $v=d\mathbf1_x$ is supported in the active set and satisfies $K_Cv=\mu^2v$. Its conditional variance and update energy give the stated small pinned-gap upper bound. The divergence covariance is $(d^*d)/\mu^2$, hence contact-supported. At noncontact temporal separation, the momentum denominator yields the physical decay $2\operatorname{arsinh}(\mu/2)$, realized by a spatial polarization at zero spatial momentum. These statements concern the displayed quadratic vector model, not a reduction of interacting Wilson theory to first chaos.

The summed weighted comparison in the opening of core.md invokes threshold.md. The present review reads the complete core statement, checks the finite-dimensional Gaussian argument and the distinction between interior energy and variance, and uses the summed criterion only as that stated prerequisite. The separate weighted-profile reviewer reports a complete same-pin audit of threshold/profile/boundary/core and accepts the comparison. Its retained conditions include even four-tori with each period greater than $2R+2$, the common active kernel, the correct pins-preserving gauge sector, linear-tent domination before squaring, and the time-circumference limit at fixed spatial regulator before refinement. This is attributed companion evidence, not a fresh complete threshold/profile read by this child. No complete review of those files or of the linked Chatterjee, Wilson-transfer or finite-size-criterion papers is claimed here.

## 10. Remaining boundaries

All lower bounds in the four target notes are conditional-fibre statements with coefficients fixed by the exterior, nonnegative fixed rates and internal differentiation. Their constants are uniform over those exteriors. Fixed spin, fixed tuple cardinality, the distance guard, the incidence bound and a fixed positive core floor are material parts of their refinement claims.

The new closed-additive-space witness is a finite-regulator full-torus statement. Its use of equivalence to Haar does not produce a cutoff-uniform numerical leakage estimate. The exact Casimir identity and the two-bit moment example are analytical additions in this report. Root's proposed improved tilt exponent and arbitrary character-tensor theorem are a separate manuscript and require their own exact-file review; the source disposition here does not presume that later review.

No all-state Wilson core bound, physical interacting retained gap, nontrivial continuum construction or Yang–Mills solution is established by this audit.
