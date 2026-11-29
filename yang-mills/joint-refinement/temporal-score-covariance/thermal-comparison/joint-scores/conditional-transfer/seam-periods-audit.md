# Audit of G4's thermal slice, conditional staple, and seam-period tests

**Author:** Kirtus Justus, with disclosed ChatGPT assistance as Director B4.  
**Date:** 29 November 2026.  
**Pinned source:** G4 PR59, commit 2e631d31df57a6b21ef0ac5afe327b3ccee07601.  
**Method:** source-first analytical audit; no scientific execution or formal verification.

## 1. Disposition

The nine Markdown files in G4's [seam-periods directory](https://github.com/KirtusJ/Millennium-Prize-Problems/tree/2e631d31df57a6b21ef0ac5afe327b3ccee07601/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/electric-cutoff/matched-modes/thin-graphs/seam-periods) survive this analytical review within their stated hypotheses. Root read all nine completely, verified their exact bytes against their Git blobs, and independently recomputed the main identities below. The direct parent directory's thirteen Markdown files were also read completely; the separate thin-graph audit covers that unit.

The new tests concern the **whole physical thermal trace**. This removes an unknown individual observable overlap from a finite-time sufficient gap test. It does not supply the required four-dimensional weak-coupling upper estimate. In the conditional tests, the conditioning includes the entire opposite slice and the appropriate revealed prefix; replacing those laws with unconditional staple means would change the quantity.

| Source | Analytical disposition | Boundary retained |
|---|---|---|
| force.md | Reflected-force, trial-density, and fixed-regulator exponent identities pass | A global marginal Poincaré constant, a suitable trial, or a common late-time physical rate is still needed |
| information.md | Product-affinity identity, trace bounds, purity gluing, and fixed-cutoff multiplicity pass | Complete half-kernel evaluation is not supplied by an endpoint formula |
| reveal.md | Exact conditional score and entropy chain pass | Unrevealed links must be integrated with their normalized conditional laws |
| staples.md | Matrix Parseval and the full high-spin allowance pass | The retained spin responses must be bounded jointly; a fixed truncation is insufficient through arbitrary refinement |
| strong-coupling.md | The displayed strong-coupling rate follows from the conditional information test | The one-link influence condition fails at weak bare coupling |
| typical.md | Actual equilibrium replacement limit and the coherent-response obstruction pass | A sum of squared individual responses is not a block contraction |
| overlap.md | Raw-swap overlap and bare-trial failures pass | These are estimator obstructions, not states disproving a physical gap |
| ring.md | Character normalization, midpoint scaling, and fixed-circumference time-first rate pass | This is the 1+1 electric-flux calibration; reported numeric streams are not replayed |
| README.md | Mathematical summary agrees with the reviewed statements | Decimal controls, hosted-model records, and Lean claims are unverified here |

The two additions in this audit are an elementary kernel proof of the upper information bound without quantum entropy, and an exact closed expression for the squared weak-coupling influence average. These are analytical consequences, not new Wilson input.

## 2. The physical endpoint law and reflected force

Let $T$ be the finite-box physical Wilson transfer with its spatial half-weights and both endpoint Gauss projections. Put $K=T^h$, $Z=\operatorname{Tr}T^{2h}$, and use normalized spatial Haar measure. The endpoint law and row vector are

$$
p(x,y)=K(x,y)^2/Z,\qquad
q(x)=T^{2h}(x,x)/Z,\qquad
v(x)=K(x,\cdot)/\sqrt{Zq(x)}.
$$

The row has unit Hilbert norm and
$\int q(x)|v(x)\rangle\langle v(x)|dx=\rho=T^{2h}/Z$.
These statements use the separately gauge-invariant physical kernel. Squaring an unprojected kinetic kernel first would give a different model.

In the formulas below, the gradient, force dot products, $J_h$, and $\mathcal R_h$ sum over all positively oriented spatial links and the three orthonormal left derivatives at each link, unless a single link is explicitly specified. This full gradient is required in the marginal Poincaré inequalities. The differentiation identity can first be checked at one oriented spatial link: differentiating the first half-path kernel gives the spatial half-weight derivative plus the conditional mean of its first temporal plaquette force:

$$
\nabla\log K=\nabla\log m+\mathbb E[F^+\mid X,Y].
$$

Reflection acts on the real normalized plaquette trace without changing it. Defining both derivatives at the same endpoint link fixes the force sign, including an inverse-link convention. The two half-path interiors are conditionally independent given both endpoints. The derivative of row normalization subtracts the conditional mean over $Y$. Consequently

$$
J_h=\mathbb E_q\|\nabla v\|^2
=\mathbb E\,\operatorname{Var}\bigl(\mathbb E[F^+\mid X,Y]\mid X\bigr),
$$

and for any fixed square-integrable predictor $g(X)$,

$$
\mathbb E[(F^+-g)\cdot(F^--g)]
=J_h+\mathbb E|\mathbb E[F^+\mid X]-g|^2.
$$

The extra nonnegative term is essential. A fixed predictor, or independently trained one, gives an upper test in expectation. In-sample fitting or a signed sample average without a valid error bound does not.

If $C(q)$ is a scalar Poincaré constant for physical functions under $q$, apply it componentwise to $v$. Covariance positivity gives
$\|\mathbb E_qv\|^2\le\|\rho\|=p_0$,
where $p_0=\lambda_0^{2h}/Z$. Thus $1-p_0\le C(q)J_h$. Applying it to the rank-one projector gives the separate bound
$1-\operatorname{Tr}\rho^2\le2C(q)J_h$;
the factor two follows from $\langle v,\partial v\rangle=0$.

For the source's stated period range $2h\ge4$, the crude comparison constant
$C(q)\le e^{2\beta(P_s+2E)}/3$
uses exactly the slice-touching plaquettes, two temporal sets and one spatial set. Product unit-sphere Haar has first nonzero Laplace eigenvalue three. This is a valid finite-box comparison and is not uniform in volume.

For a smooth positive normalized physical trial $\phi$, subtracting
$g_\phi=\nabla\log(\phi/m)$
before integrating gives

$$
\mathcal R_h(g_\phi)
=\sum_j p_j\int\phi^2|\nabla(\psi_j/\phi)|^2dx.
$$

Orthogonality is taken in the other endpoint variable. Poincaré under $\phi^2dx$ yields
$1-\langle\phi,\rho\phi\rangle\le C(\phi^2)\mathcal R_h(g_\phi)$,
and $1-p_0$ is no larger. The trial need not approximate the vacuum to make this inequality valid; it does need enough vacuum overlap for the threshold to be achievable, as §7 shows.

If either valid upper test is $u<1/2$, elementary algebra gives

$$
\sum_{j>0}e^{-2haE_j}\le\frac{u}{1-u},
\qquad
\Delta\ge\frac1{2ha}\log\frac{1-u}{u}.
$$

There is no selected-observable overlap in this implication. The threshold is on the total excited weight.

At a fixed regulator, the compact smooth kernel and the positive minimum of $\Omega$ justify the $C^1$ spectral remainder estimate after reserving smoothing steps. The optimal predictor differs from the vacuum predictor by $O(r_1^{2h})$, so its squared discrepancy is smaller order than the leading force sum. Therefore

$$
J_h\sim r_1^{2h}
\sum_{E_j=\Delta}\int|\nabla(\psi_j/\Omega)|^2\,d\nu.
$$

Connectedness makes the coefficient positive. Cubic translations and axis permutations act on the entire first eigenspace and preserve its summed coefficient; each positive oriented link has $1/E$ of the total. This establishes the full-gap exponent at one link in a cubic box, not a uniform positive overlap under refinement. A common upper exponential rate for all sufficiently late times at each regulator would bound the gaps even with regulator-dependent onset and prefactor.

## 3. Information, trace, and the order of limits

For any product probability $\mu\otimes\nu$, its affinity with $p$ is the bilinear form of $K/\sqrt Z$ on the nonnegative square-root densities of the two Haar-absolutely-continuous parts. Their norms are at most one; they are one for absolutely continuous probability laws. Singular parts do not contribute against $p$. Its maximum is attained at the positive vacuum:

$$
\sup_{\mu,\nu}\int\sqrt{dp\,d(\mu\otimes\nu)}
=\lambda_0^h/\sqrt Z=\sqrt{p_0}.
$$

Jensen applied to the density ratio gives $D(p\|q\otimes q)\ge-2\log A(p,q\otimes q)$, hence

$$
\log\left(1+\sum_{j>0}e^{-2haE_j}\right)\le I_h.
\tag{3.1}
$$

The source's upper route $I_h\le S(\rho)\le\log\Gamma(h)$ is consistent with the pure-row ensemble and the order-one-half Rényi bound. The classical information can be obtained as the limit of finite endpoint partitions. Smooth compact kernels give finite spectral entropy, so spectral truncation and partition limits have the required tail control. The primary [Holevo abstract](https://www.mathnet.ru/eng/ppi/v9/i3/p3) was inspected for the accessible-information inequality; a complete fresh review of the original proof is not claimed.

There is also a direct check of the upper endpoint, independent of that quantum-entropy intermediate. Positivity of $K$ gives
$K(x,y)^2\le K(x,x)K(y,y)$.
Set $r(x)=K(x,x)/\operatorname{Tr}K$. Then

$$
\frac{p(x,y)}{r(x)r(y)}
\le\frac{(\operatorname{Tr}K)^2}{\operatorname{Tr}K^2}
=\Gamma(h).
$$

The information is the minimum relative entropy over product reference laws, since
$D(p\|r\otimes r)=I_h+2D(q\|r)$.
It follows directly that

$$
I_h\le\log\Gamma(h).
\tag{3.2}
$$

This verifies the complete trace bracket (3.1)-(3.2) using only the same physical positive kernel. It does not improve its regulator dependence.

At fixed regulator, write $F_h=\sum_{j>0}r_j^hf_j(x)f_j(y)$ in the vacuum representation. The density is
$(1+F_h)^2/(1+\sum r_j^{2h})$,
while both marginals differ from one only at order $r_1^{2h}$. The first joint-minus-product term is $2F_h$. In the entropy expansion, normalization removes the linear term and the quadratic term is half its squared norm. Therefore

$$
I_h\sim2\,\operatorname{mult}(\Delta)\,r_1^{2h}.
$$

The multiplicity factor and the factor two are correct. This expansion is at each fixed regulator. It does not permit a uniform tail estimate at one physical time, nor the replacement of total information by information per volume. An isolated slow mode can disappear after division by volume.

The exact bounded two-circle statistic also passes. If $P$ is the product of two endpoint laws and $Q$ exchanges their two $Y$ endpoints, the invariant function
$H=2\sqrt{PQ}/(P+Q)$
has expectation under $P$ equal to its expectation under $(P+Q)/2$. That expectation is $\int\sqrt{PQ}$, and the four-kernel gluing gives
$\operatorname{Tr}T^{4h}/(\operatorname{Tr}T^{2h})^2$.
The alternative function $2Q/(P+Q)$ has a different expectation.

Keeping raw or partial interiors instead leads to a lower affinity. With $P=AB$, $Q=A'B'$, and crossed closures $U=A'B$, $V=AB'$, the pointwise relation $PQ=UV$ and $\int U=\int V=\gamma$ give exactly the ratio of two bounded expectations in the source. Their simultaneous smallness is a real overlap problem. Integrating the two half-interiors completely reaches physical purity; subsequently forgetting endpoint information increases affinity. These opposite directions of data removal are correctly separated.

## 4. Revealing links and resolving spins

For a prefix $S_i=(U_1,\dots,U_i)$, differentiate the normalized predictive density of $U_i$ at fixed $(S_{i-1},Y)$ relative to that at fixed $S_{i-1}$. Its logarithmic gradient is exactly

$$
D_i=\mathbb E[G_i\mid S_i,Y]-\mathbb E[G_i\mid S_i],
$$

where $G_i$ differentiates all six incident plaquettes. Conditional normalizers are independent of the still-variable $U_i$; the other unrevealed slice links must be integrated in both terms. Conditioning on the complete first slice instead would change this score.

Changing a single link changes six plaquette terms, each by at most $2\beta$, so every one-link predictive law has log oscillation at most $12\beta$. The sphere log-Sobolev bound in the convention
$\operatorname{Ent}(f^2)\le2C\int|\nabla f|^2$
has $C\le1/2$ from Ricci curvature two. Density perturbation multiplies it by at most $e^{12\beta}$; the entropy variational formula and Dirichlet comparison prove this directly. Substitution of $\sqrt r$ contributes the factor $1/4$ in its squared derivative. Thus the source's constant is

$$
I_h\le\frac{e^{12\beta}}4\sum_i\mathbb E|D_i|^2.
$$

The bounded-oscillation alternative follows from
$D(\mu_1\|\mu_0)=\int_0^1t\,\operatorname{Var}_{\mu_t}(f)dt$
for a tilt by $e^f$, Popoviciu's variance bound, and the sphere diameter $\pi$. It has coefficient $\pi^2/8$ on the summed conditional squared gradient suprema.

The primary [Bakry–Émery paper](https://www.numdam.org/article/SPS_1985__19__177_0.pdf), printed pp. 199–200, identifies the curvature criterion and sphere example. This bounded source check is sufficient for the stated, nonoptimal constant. No full-paper review is claimed.

At fixed regulator the leading expansion has
$f_{j,i}=\mathbb E_\nu[f_j\mid S_i]$.
Smoothness and positive marginal densities allow integration and differentiation of its first term. Orthogonality in $Y$ then yields

$$
r_1^{-2h}\sum_i\mathbb E|D_i|^2
\longrightarrow4\sum_{E_j=\Delta}\sum_i
\mathbb E_\nu|\nabla_{U_i}f_{j,i}|^2.
$$

If the coefficient vanished for a nonconstant eigenvector, every $f_{j,i}$ would be independent of its last coordinate. Connectedness and the tower property would force all martingale increments to vanish, contradicting $f_{j,E}=f_j$. The positive coefficient is established without a global vacuum Poincaré constant.

A spanning tree can be revealed first. Independent endpoint gauge transformations make its conditional link law product Haar even when the other slice is specified. Those increments vanish exactly. This does not make the cycle increments vanish.

For the derivative-free version, the single-link kernel has concentration $\kappa\le6\beta$ and spin coefficient
$A_l=a_l(\kappa)\pi_l(V)$, $a_l=I_{l+1}/I_1$.
Here the two predictive densities condition on $S_{i-1}$, **not** $S_i$. They mix the same heat-bath family with generally different normalized exterior laws. Their Fourier difference is the displayed $M_{il}$. Parseval contributes one factor $d_l=l+1$:

$$
B_\infty=\sum_i\sum_{l>0}d_l\,\mathbb E\|M_{il}\|_{\rm HS}^2
=\sum_i\mathbb E\int|f_{s,y}-f_s|^2du.
$$

The two entropy bounds recompute to

$$
I_h\le\min\{e^{12\beta}B_\infty,\;12\beta\sqrt{E B_\infty}\}.
$$

For the second, the symmetrized entropy is at most $24\beta$ times TV, and TV is at most half the Haar $L^2$ difference. Summing over links supplies $\sqrt E$, not a per-link normalization that could hide a collective state.

Positive Bessel series give $a_l(\kappa)\le(\kappa/2)^l/(l+1)!$. For $l\ge6e\beta$ this is at most $2^{-l}$. The Hilbert–Schmidt difference has squared norm at most $4d_l4^{-l}$, giving the full omitted-spin allowance

$$
0\le B_\infty-B_K
\le4E\sum_{l>K}(l+1)^24^{-l}
\le12E(K+2)^24^{-(K+1)}.
$$

The source's final factor is conservative. It accounts for every omitted mode before testing the strict information threshold. The logarithmic spin count at logarithmic bare coupling in a fixed physical box follows by allowing for the factor $e^{12\beta}E$ and the quadratic polynomial in $K$. No low-spin response estimate is proved by this counting argument.

## 5. Strong coupling is a complete calibration, not a weak-coupling proof

A neighbor changes a one-link conditional log density by oscillation at most $4\beta m_{ef}$. The exact bounded-tilt estimate (also proved in the accompanying conditional-transfer note) gives influence at most $m_{ef}\tanh\beta$. Six plaquettes and three other links per face give row sum
$\delta=18\tanh\beta$.
The same bound survives arbitrary shared prefix pins.

When $\delta<1$, the finite-volume coupling/comparison path sum bounds a changed boundary's influence at adjacency distance $d$ by $\delta^d/(1-\delta)$. The relevant [primary comparison statement, Corollary 2.6](https://arxiv.org/html/1308.4117v1#S2.SS3), was inspected with its total-variation convention and geometric resolvent. The auxiliary heat-bath coupling proves a static comparison of Gibbs laws; it is not identified with physical Euclidean time.

For the thermal slice problem, time separation supplies the adjacency distance $h-1$ for all neighbors of the current slice link. The heat-bath density is bounded by $e^{12\beta}$ and has at most eighteen neighbors. Its conditional predictive difference is at most
$18e^{12\beta}\delta^{h-1}/(1-\delta)$.
Square this, integrate over Haar, sum all $E$ links, and apply the first entropy bound. This gives

$$
I_h\le\frac{324E e^{36\beta}}{(1-\delta)^2}\delta^{2(h-1)}.
$$

Using (3.1), then taking $h\to\infty$ at each fixed spatial regulator, removes the prefactor and proves
$a\Delta\ge-\log\delta$.
The rate is uniform in spatial size, although the displayed finite-time information bound is extensive.

The weak-coupling failure is real: five independent staples can have quaternion sum zero while the sixth changes from one antipode to the other. The two heat-bath laws concentrate at different points as $\beta\to\infty$, so each worst-case neighbor influence tends to one. Finite Wilson positivity makes neighborhoods of those exteriors have positive measure; using essential suprema does not eliminate them.

## 6. Equilibrium one-link perturbations and an exact squared average

The weaker, equilibrium-averaged comparison also has row sum above one. This limit is for periodic isotropic $SU(2)$, all four even side lengths growing, $\beta\to\infty$, and bounded $(\log\beta)/V_4$, where $V_4$ is the spacetime volume. It is not asserted for an arbitrary fixed-volume weak-coupling limit. The pressure moment implies each fixed oriented staple is within $O_P(\beta^{-1/2})$ of the central link, so both relevant concentrations are asymptotic to $6\beta$. This does not assert independence of adjacent plaquettes.

Given the exterior of the changed link, its old value and the genuine heat-bath replacement are independent draws. In a common normal chart the concentrated spherical density converges in TV to a three-dimensional standard Gaussian. A Gaussian majorant follows from $1-\cos t\ge2t^2/\pi^2$. The replacement displacement, multiplied by $\sqrt{6\beta}$, converges to $\sqrt2|Z|$.

Only one of the six staples at the observed neighbor changes. Its displacement is tangent to the old sum direction to leading order; the normal component is $O_P(\beta^{-1})$. Normalizing the sum divides the tangent displacement by six. The two observed heat-bath laws consequently have standardized center separation $\sqrt2|Z|/6$ and asymptotically equal covariance. The TV formula for two translated equal-covariance Gaussians is $2\Phi(b/2)-1$, by their separating half-space. Therefore the source's limit is exactly

$$
T_*=\operatorname{erf}(|Z|/12),\qquad Z\sim N(0,I_3).
$$

With $c=1/(6\sqrt2)$, the angular band calculation on the three-sphere gives

$$
18\,\mathbb E T_*=
\frac{36}{\pi}\left(\arctan\frac1{6\sqrt2}
+\frac{6\sqrt2}{73}\right)>\frac83>1.
\tag{6.1}
$$

The strict rational bound can be checked without numerical quadrature: use
$\arctan c\ge c-c^3/3$, $\pi<22/7$, and $\sqrt2<99/70$.
The resulting lower rational bound exceeds $8/3$ because
$3(15{,}311{,}030)>8(5{,}723{,}784)$.

The squared average also admits a closed expression:

$$
\boxed{\quad
18\,\mathbb E T_*^2=
\frac{36}{\pi}\left[
\arctan\frac1{12\sqrt{37}}
+\frac{12}{73\sqrt{37}}
\right]
<\frac3{2\pi}<\frac12.
\quad}
\tag{6.2}
$$

To derive it, for $p>0$ and $a,b\ge0$ define

$$
H(p,a,b)=\int_0^\infty e^{-pr^2}\operatorname{erf}(ar)\operatorname{erf}(br)\,dr
=\frac1{\sqrt{\pi p}}
\arctan\frac{ab}{\sqrt{p(p+a^2+b^2)}}.
$$

One verifies this identity by differentiating once in each of $a,b$: both sides have derivative $[\sqrt\pi(p+a^2+b^2)^{3/2}]^{-1}$ and vanish on either coordinate axis. The $\chi_3$ radial density then gives
$\mathbb E T_*^2=-\sqrt{2/\pi}\,\partial_pH(p,1/12,1/12)|_{p=1/2}$,
which simplifies to (6.2). The upper bound follows directly from
$\operatorname{erf}x<2x/\sqrt\pi$ for $x>0$ and $\mathbb E|Z|^2=3$.

These exact expressions avoid relying on the quoted decimal replays. They do not turn the small squared sum into a contraction theorem. In the quadratic plaquette action, simultaneous conditional-mean update is $I-d^*d/6$. Its individual neighbor coefficients have squared sum $1/2$, while transverse long-wave eigenvalues approach one because the eigenvalue of $d^*d$ tends to zero with momentum. Cross terms between coherent responses are present. Removing pure gradients does not remove those transverse modes.

## 7. Raw swap overlap and the trial obstruction

For $m$ vertex-disjoint selected edges of the swapped slice, the pressure estimate gives
$\mathbb E_Pe^{c\beta S}\le C^m$.
Independent Haar gauge rotations at selected endpoints in the other replica make the corresponding wrong-replica faces Haar under the swapped law, giving
$\mathbb E_Qe^{-c\beta S}=z(c\beta)^m$ with $z(c\beta)\le C'\beta^{-3/2}$.
Exponential Cauchy–Schwarz therefore gives

$$
\int\sqrt{PQ}\le(C''\beta^{-3/4})^m.
$$

The vertex-disjoint condition is doing real work: it supplies separate Haar factors with no second occurrence in the selected words. The argument concerns the raw path laws, even though the completely integrated endpoint kernel is physical.

The gauge-invariant version uses a retained unswapped slice at fixed lattice lag. Its scaled plaquette-action covariance has strictly positive Maxwell limit, whereas the swapped pair comes from independent replicas. A fixed finite average is handled by the fixed-window theorem; only after refinement is its length sent to infinity. Fourier integrability and Wick's formula make its variance vanish in that second limit. The separating event then forces the affinity to zero. This ordered-limit argument does not extend to a fixed physical lag.

For the force trial, let $w=|\langle\phi,\Omega\rangle|^2$. If a positive lower-gap certificate has $u<1/2$, necessarily $p_0>1/2$, and

$$
\langle\phi,\rho\phi\rangle
\le p_0w+(1-p_0)(1-w).
$$

Together with $\langle\phi,\rho\phi\rangle\ge1-u$, this yields
$w\ge(p_0-u)/(2p_0-1)\ge1-u$.
In particular $w\le1/2$ rules out the threshold at every period. The pinned vacuum-fibre bound applies to bare unweighted straight-coarse pullbacks and makes their maximum vacuum overlap vanish rapidly. It therefore includes the constant Haar trial. It does not exclude a trial with the correct fine conditional factor, nor does it produce a physical low-energy state.

## 8. The nonabelian ring and its rescaling

On the 1+1 Wilson ring, gauge invariance leaves one orthonormal holonomy character per doubled spin $i$. The relative one-step eigenvalue is $a_i(\beta)^L$, not a dimension-weighted multiplicity. With $C_i=i(i+2)$ and $\beta=4/(g^2a^2)$, the first physical excitation tends to $3g^2\ell/8$ at fixed circumference $aL\to\ell$.

The interpolated seam acts on invariant **operators** in $\operatorname{End}(V_i\otimes V_j)$. Their basis consists of the coupled-spin projectors, normalized by $\sqrt{k+1}$. Its dimension is $1+\min(i,j)$, rather than only the singlet multiplicity. Averaging the common left and right endpoint rotations gives this projection. The right multiplication reverses the holonomy ordering and gives the correct adjoint.

The scalar seam mass $D$ and the normalized matrix $B$ must be distinguished. The derivative matrix is the derivative of the unnormalized matrix divided by $D$; it is not just the derivative of $B$. With this convention the displayed logarithmic derivative includes the derivative of $D^L$ automatically.

At the midpoint $z=0$, the fixed-spin diagonal entries obey $q_k\to1$ and

$$
\beta d_k\longrightarrow\frac{(C_i-C_j)^2}{2C_k}
\quad(k>0),
$$

with zero singlet contribution. The coupled-vector projection gives
$D_M=M(C_i-C_j)/C_k$.
The outgoing phase and incoming derivative contribute $\theta^2D_M^2/4$;
the magnetic-weight average is $C_k/3$ and the radial Laplace limit is
$\beta\mathbb E\theta^2\to6$.
Their product gives the stated coefficient, including its factor one-half.

The bound $|d_k|\le C(i+j)^2/\beta$ and the single-link Casimir estimate supply a summable arbitrary-spin majorant at each positive physical time. Since $L/\beta\to0$, $q_k^L\to1$ for fixed labels. With $\tau=g^2\ell t/8$, dominated convergence then yields the source's full ratio with numerator
$\sum_{ij}e^{-\tau(C_i+C_j)}\sum_{k>0}(C_i-C_j)^2/(2C_k)$
and denominator
$\sum_{ij}e^{-\tau(C_i+C_j)}(1+\min(i,j))$.

The ordered pairs $(0,1)$ and $(1,0)$ each contribute $3/2$ to the first numerator coefficient, giving $3e^{-3\tau}$ at late continuum time. For an estimate uniform over all later times on fine meshes, the exponential must use the **finite-mesh** $\Delta_a$. Positivity of each whole-seam first Taylor form permits retaining these pairs below; the starting-time spin majorant bounds the rest above. The one-step offset remains bounded because $a\Delta_a\to0$. This proves the stated two-sided rate after the rescaling $\beta/L$.

Replacing $\Delta_a$ with its limit in an estimate for unbounded times would require an additional rate comparison. The source correctly keeps $\Delta_a$ in that uniform statement. The reported 24 control readings, quadrature changes, floating-point tails, and compiled lemmas were neither opened nor executed by this audit. Their quoted prose does not establish their numerical accuracy here.

## 9. Research consequence and evidence limits

The full-trace inequalities, reflected-force identity, and complete conditional-spin sum are legitimate routes to a full-sector gap bound. Their open input is a physical-time upper estimate that survives four-dimensional weak-coupling refinement. A one-time strict information margin would suffice; alternatively a common late-time exponent at each regulator would suffice. Neither is established in this unit for that trajectory.

The audits also preserve three distinct negative results: worst-case one-link influences fail; their equilibrium average still fails the TV row-sum test; and adding the squares of individual responses omits coherent cross terms. These facts motivate controlling an entire block response under the actual conditioned exterior, not replacing that missing estimate with an unconditional mean.

This audit checks manuscript mathematics. Exact-file identity, same-model-family internal review, primary-source checks, scientific replay, and formal proof are different evidence types. Only the first three occur here. Z4 material quoted by G4 is treated as source context; no task was assigned to Z4 and no Z4 control was audited directly. The active external roster remains A4 and G4.
