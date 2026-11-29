# Audit of G4's physical-box and dynamical Wilson tests

**Author:** Kirtus Justus, with disclosed ChatGPT assistance as Director B4.  
**Date:** 29 November 2026.  
**Pinned source:** G4 PR59, commit fdc37c07133f22239dc940b133218fa99fcbd6f9.  
**Method:** analytical source review; no scientific execution, numerical replay, or formal verification.

## 1. What this audit establishes

Root read all nine Markdown files in the [pinned slab directory](https://github.com/KirtusJ/Millennium-Prize-Problems/tree/fdc37c07133f22239dc940b133218fa99fcbd6f9/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/electric-cutoff/matched-modes/thin-graphs/seam-periods/slab) completely. Two internal specialists divided independent review between the four box/dynamics texts and the five bridge/boundary texts. Their reports record the precise prerequisite scope. Programs, numerical arrays, figures, formal sources, and hosted-model records were not executed or certified.

The full-generator comparison keeps the noncommuting terms, has a valid finite support-propagation estimate, and takes the time-circumference limit in the required order. Its physical-scale hypothesis remains open. The conditional ultraviolet and dynamical calculations retain the square of the conditional drift; this supplies half of the limiting quadratic variation.

| File | Analytical result accepted | Remaining boundary |
|---|---|---|
| boxes.md | Conditional box gap implies a full stochastic gap, then a physical transfer gap | A uniform positive margin at fixed physical box size is an unproved hypothesis |
| coefficients.md | Exact tent-weight sums, incidence loss, and limiting threshold 45 | Reported numerical calibrations are unverified here |
| walls.md | Conditional refresh controls exceptional-boundary energy of arbitrary slow states | A small equilibrium probability alone does not suffice |
| typical-box.md | Conditional compact-curl limit, Rayleigh formula, and ultraviolet failure of the threshold | This audit independently obtains a strict bound below 27; the stronger decimal-dependent bound below 14 is not certified here |
| ultraviolet.md | Stationary Maxwell finite-dimensional sampler limit with diffusion factor 1/6 | The window shrinks in original physical units; it is not an infrared limit |
| response.md | Two-clock covariance, bounded Gaussian response, and its powers | No new equilibrium simulation or numerical figure is independently verified |
| bridge.md | Endpoint-uniform maximal correlation below 1/2 gives the stated physical gap | Four-dimensional interacting endpoint-uniform control is still open |
| alcove.md | Strict endpoint-uniform ring bridge margin at every fixed positive time | The reduction uses one spatial circle, without spatial magnetic interactions |
| README.md | The analytical summary identifies the same open physical-scale input | Its reported replays and model-review records remain source claims |

This is a bounded late intake. The earlier thin-graph and seam-period texts are reviewed at the distinct pin 2e631d31df57a6b21ef0ac5afe327b3ccee07601. No equality between uninspected later versions is presumed.

## 2. Projection filtering really does reach physical transfer time

Let E_e be exact conditional link integration under the finite periodic Wilson law, Q_e=I-E_e, and G=sum_e Q_e. These are orthogonal projections on the same equilibrium Hilbert space. They preserve gauge invariance. Two commute unless their links share a plaquette.

A fixed oriented link has six incident plaquettes and three other links in each: at most 18 noncommuting neighbors. Its direction and the parity of the sum of its three transverse tail coordinates give eight independent classes on an even torus. Parallel links in a common face receive opposite parity; different directions receive different classes.

For one ordered sweep D, the squared-norm loss is the sum of its rejected squared components. Move Q_e back through later commuting projections and expand at the at most 18 remaining ones. Cauchy–Schwarz contributes one factor 18; each rejected component appears in at most 18 such estimates, giving the other. If the full generator has centered gap g,

$$
\|Df\|^2\le(1+g/18^2)^{-1}\|f\|^2,\qquad f\perp1.
$$

This uses the abstract projection argument, not a replacement of the Wilson updates by independent coordinates. Root checked [Anshu–Arad–Vidick, Lemma 2, Corollary 3 and their proof](https://arxiv.org/html/1602.01210v3) as a bounded primary-source passage; its dependence on the noncommutation degree agrees.

Put S=D*D and b=(1+g/18^2)^{-1}. The normalized degree-k Chebyshev filter preserves constants and satisfies

$$
\|p_k(S)|_{1^\perp}\|
\le2\exp[-2k\,\operatorname{arsinh}(\sqrt g/18)].
$$

The exact exponent follows from arcosh(1+2g/18^2)=2 arsinh(sqrt(g)/18). A layer extends the support of a function by at most one plaquette adjacency. Within a class, projections absent from the current support may be moved before the active ones; they act as the identity. Thus a degree-k polynomial in S propagates at most 16k layers. Before that support reaches a second slice, all its active conditional integrations can be removed from the pairing by self-adjointness. Therefore, for 16k<d,

$$
\langle f_0,p_k(S)f_d\rangle=\langle f_0,f_d\rangle.
$$

The estimate uses the two L2 norms and has no number-of-slice-links prefactor. The [Gosset–Huang polynomial and causal-support proof](https://arxiv.org/html/1509.06360v3), equations (8)–(15), was checked as a bounded primary passage. The Wilson conditional operators have the support property just established, so an unproved tensor-product independence is not being imported.

At each fixed spatial regulator, first send the even time circumference to infinity, keeping the two observed slices and their separation fixed. The compact positive physical transfer then gives its vacuum chain. Insert a normalized physical eigenfunction and only afterwards let d grow, with k=floor((d-1)/16). This gives

$$
a\Delta_{\rm phys}\ge\frac18\operatorname{arsinh}(\sqrt g/18).
\tag{2.1}
$$

The one-link update rate g and the physical energy are different quantities related by this proof. In particular a lower bound g>=c a^2 can yield a nonzero physical lower bound. Measurements of a few stochastic autocorrelations cannot establish that full lower bound.

## 3. Tent weights, exact incidence, and exceptional walls

Write W1=sum w, W2=sum w^2 over tail sites, without an extra direction factor. On every pinned cube, a local weighted gap gamma_R gives B_z^2>=gamma_R B_z. Summing over translates, the diagonal coefficient is W2. A pair has coefficient W2-D(d). Its missing weight is harmless when the projections commute; for a noncommuting pair use

$$
\{Q_e,Q_f\}\ge-(Q_e+Q_f).
$$

Thus the coarse loss is 18D_R G, with all anticommutators retained.

The exact displacement count is sharper. For each transverse direction nu relative to a mu-link, the six neighboring tails have displacements

$$
+\nu,\quad-\nu,\quad0,\quad+\mu,\quad-\nu,\quad\mu-\nu.
$$

Over three transverse directions this means three zero displacements, twelve with one nonzero coordinate, and three with two. Consequently the loss is

$$
L_R=12D_1+3D_2,\qquad
g\ge(\gamma_R W_1-L_R)/W_2.
\tag{3.1}
$$

If c=2/(R+1) and n_j=R-2j>0, nesting the integer cubes gives exactly

$$
W_1=c\sum_jn_j^4,\quad
W_2=c^2\sum_j(2j+1)n_j^4,\quad
D_s=c^2\sum_j[n_j^4-n_j^{4-s}(n_j-1)^s].
$$

A translate by one in each selected coordinate leaves every smaller cube inside any strictly larger one. Hence only the equal-size intersections contribute to D_s. Taking Riemann sums gives W1/R^4->1/5, W2/R^4->1/15, D1/R^2->1/2, and D2/R^2->1. It follows that liminf R^2 gamma_R>45 is a sufficient strict margin. Using 18 max(D_s) alone would instead give 90. The source's 45 therefore requires the actual incidence refinement, which checks.

For an exterior-measurable exceptional event H_z, let P_z be refresh of an independent exterior class. The strong condition P_z 1_H<=epsilon yields

$$
\|1_Hv\|^2\le2\epsilon\|v\|^2+2\|(I-P_z)v\|^2.
$$

For a distant interior update, v=Q_e f and commuting projections turn the second term into positive far-pair products. Their full ordered sum is at most G^2+17G: subtract G from G^2, then bound the negative of the near anticommutators by 18G. Near interior links are instead charged directly to U_R G. With at most S_R shell translates per exterior link, this gives the source's energy loss

$$
(2\epsilon W_1+U_R+34S_R)\langle f,Gf\rangle
+2S_R\|Gf\|^2.
$$

Integrating the good-fiber gap and rearranging produces

$$
g\ge
\frac{\gamma[(1-2\epsilon)W_1-U_R-34S_R]-L_R}
{W_2+2\gamma S_R}.
\tag{3.2}
$$

Here U_R=O(R^2) and S_R=O(bR^3) for a fixed-thickness shell. The bound tests arbitrary states, including ones whose update energy concentrates on H_z. It cannot be replaced by an unconditional frequency estimate.

The explicit thin-interval and exterior-staple masks use actual conditional independence of selected pivots. Their density and exponential-moment bounds are valid on the remaining fixed configuration. Nothing proves that these masks exhaust the exteriors responsible for slow mixing of physical-size boxes.

## 4. An analytical ultraviolet failure certificate without numerical replay

The source works on logarithmic refinement with R->infinity and R^5/sqrt(beta)->0, inside the growing four-torus. For a smooth compact one-form b, set b_R(e)=R^-1 b(x_e/R), f_R=db_R, and use the complete rooted three-color field Z_R. The exact discrete curl matters.

Haar integration by parts may be multiplied by any bounded exterior test, since all varied links and their bypasses are internal. The observable retains its original rooting paths; only the variation axis uses an edge-avoiding bypass. Incident-face frame errors and changed-path commutators have total Lp size at most a constant times R^2/sqrt(beta) per relevant variation. Multiplication by b_R and its O(R^3) L1 norm gives the conditional characteristic equation with error O((1+|t|)R^5/sqrt(beta)).

The resulting conditional law tends, in probability over exteriors, to N(0,sigma^2 I3), with sigma^2=||db||^2. Conditional tightness follows from unconditional tightness and the identity for expected conditional tail probabilities. This is sufficient for the bounded radial readouts used in the trial.

For Y_R=Phi(Z_R), the weighted conditional Dirichlet form has limit

$$
R^2{\cal E}_{\xi,w}(Y_R)\ \longrightarrow\
\frac16\int w_*|\delta db|^2\,dx\
\mathbb E|\nabla\Phi(Z)|^2,
\qquad w_*=2\min_j(x_j,1-x_j).
\tag{4.1}
$$

The pressure moments, rooted update expansion, and two-star fourth-moment argument needed for (4.1) are checked in the companion box/dynamics review and §5 below. Conditional Jensen preserves their unconditional L1 error bounds.

The source's strict coefficient below 14 is supported there by a reported rational enclosure. No replay or independent enclosure evaluation was performed in this audit. There is nevertheless a simple entirely analytical strict failure of 45.

Take b=(product_j sin^2(pi x_j)) dx1 on the unit cube, extended by zero. Its value and first derivatives vanish at the boundary, so it admits compact smooth H2 approximation from inside. With u=sin^2(pi x),

$$
A=\int u^2=3/8,\quad B=\int(u')^2=\pi^2/2,\quad
C=\int(u'')^2=2\pi^4,\quad D=\int u''u=-B.
$$

Direct separation of the derivatives gives

$$
\|db\|^2=3BA^3=\frac{81\pi^2}{1024},
$$

$$
\|\delta db\|^2
=3CA^3+(6D^2+3B^2)A^2
=\frac{81\pi^4}{128}.
$$

For Phi(z)=exp(-eta |z|^2/(2 sigma^2)), the ratio of expected squared gradient to variance tends to 2/sigma^2 as eta decreases to zero. Since 0<=w_*<=1, the limiting Rayleigh quotient is at most

$$
\frac{\|\delta db\|^2}{3\|db\|^2}
=\frac{8\pi^2}{3}<27<45.
$$

The strict elementary inequality uses pi^2<10; it requires no decimal integration. First choose a sufficiently close fixed smooth compact approximation, then a sufficiently small fixed positive eta. Their quotient remains strictly below 27. Conditional convergence and the variational principle therefore establish

$$
\mathbb P_{\rm Wilson}\{R^2\gamma_R(\xi)<27\}\longrightarrow1.
\tag{4.2}
$$

This weaker constant independently certifies the source's main qualitative conclusion: typical ultraviolet boxes in this regime cannot meet the sufficient threshold 45. It does not verify the source's sharper constant 14, and it says nothing about boxes R comparable to a^-1.

## 5. Why the conditional drift supplies half the quadratic variation

Let B_e be the sqrt(beta)-scaled logarithmic link update in an edge-avoiding common root frame, and J_e=(d*F)_e the six-face score. The new heat-bath draw has mode displacement -J_e/6 and conditional central covariance I/6:

$$
\mathbb E[B_e|U]=-J_e/6+o_{L^p}(1),\qquad
\operatorname{Cov}(B_e|U)=I/6+o_{L^p}(1).
$$

The raw second moment is therefore I/6+J_e J_e^T/36 plus the controlled remainder. Omitting the latter term would halve the noise. The old configuration is fixed in this conditional statement, so its mode displacement is not averaged out first.

Two disjoint stars have independent Gaussian limits for their score components: each test is an exact compact curl, so its projector covariance is its ordinary inner product, zero for disjoint stars and six on the diagonal. Uniform eighth pressure moments allow fourth-moment truncation. The argument controls moving stars and arbitrary unit color axes, excluding an unresolved common random amplitude. Polarization gives the matrix version.

For smooth tests, the empirical weights w^2|c_e|^2 are O(w^-4) with bounded sum, and only boundedly many stars overlap a fixed star. Thus their weighted drift square converges in L2 to the same value as the conditional covariance contribution. Both halves are retained.

The path-error, quadratic-error, and cubic estimates are compatible with the stated scale w^4=o(M^(1/6)), M<=beta^(1/7): in particular w^8/sqrt(beta) and w^10/beta vanish. Difference quotients and the static second-moment bound identify the generator on the Fourier character as

$$
w^2{\cal L}e^{iF_w(f)}
=e^{iF_w(f)}
\left[-\frac{i}{6}F_w(\Delta f)-\frac16\|\delta f\|^2\right]
+o_{L^1}(1).
$$

For the backward heat test, its time derivative cancels the linear generator term and the integrated scalar damping cancels the quadratic term. First take refinement at fixed smooth spatial cutoff, then remove that cutoff by continuum L2 estimates. Dynkin's identity multiplied by bounded past observations identifies joint laws at finitely many stationary times. No arbitrary-initial-state or path-space convergence follows.

This gives covariance <Pi f, exp(-|s-t| Delta/6)k>. The invariant Gaussian readout has a nonzero limiting variance and an update Dirichlet form of order w^-2. The full stochastic gap therefore has the corresponding upper bound. The conditional compact-curl argument at R=floor(c beta^(1/10)), with sufficiently small fixed c, also supports the weaker full-torus upper rate C beta^-1/5. These are upper bounds on an auxiliary rate, not lower bounds on physical energy.

## 6. The bridge criterion and the alcove boundary

For K=T^h and fixed endpoints u,v, the law of the two inner slices is proportional to K(u,x)K(x,y)K(y,v). Conditional expectations onto x and y have centered cross norm c(u,v). The principal-angle blocks of their two complementary projections give the anticommutator bound -c(Q_i+Q_(i+1)). If c is a uniform bound over endpoints, the time-ring generator satisfies G_n^2>=(1-2c)G_n.

At fixed regulator take the ring circumference to infinity before the length of a sum of eigenfunctions. For r=(lambda1/lambda0)^h, the best indicated linear prediction from two neighbors has error (1-r^2)/(1+r^2). The variance of a long sum per term tends to (1+r)/(1-r). Hence

$$
1-2c\le\frac{(1-r)^2}{1+r^2},\qquad
\Delta\ge t^{-1}\operatorname{arcosh}(1/(2c))
$$

when 0<c<1/2. Positivity excludes nonconstant common fixed functions. Tensor products take the maximum centered singular value, so the bridge criterion avoids a total-trace volume factor. Its Gaussian and binary exact calibrations pass algebraically. The source's particular numerical ring bound is not certified here.

For the simply connected simple group on one spatial circle, the faithful representation action has its sole minimum at identity and a positive scalar Hessian. The fixed-representation Laplace expansion and the uniform integration-by-parts Casimir bound supply dominated kernel convergence. This argument does not use a Taylor expansion uniform over all representations.

The Weyl denominator transforms the radial operator to the Dirichlet Laplacian on the convex alcove plus a constant shift. Multiplying the interval kernels and Haar factors cancels the intermediate denominators in a pinned law, leaving a killed Euclidean Brownian bridge. Root checked the radial Brownian normalization and class/alcove correspondence in bounded passages of [Defosseux](https://arxiv.org/html/1307.3830v1); the cancellation and strict bridge argument were checked directly in the supplied manuscript.

On finite time grids, the free bridge density times the convex path constraints is log-concave jointly in the fluctuations and endpoints. Marginalization preserves this property. Root read [Prékopa, Theorem 6 and its proof, and Theorem 8](https://rutcor.rutgers.edu/Prekopa/pdf/SCIENT2.pdf) for that precise step. Decreasing dense grids yield the continuous constraint for interior endpoints. Therefore Hess_x log p_s(x,v)<=-I/(2Ds). Synchronous coupling of the duration-2t killed bridge contracts initial separation at its midpoint by at most 1/2.

The strict step uses smoothing and the group geometry. A smooth Weyl-invariant function has zero gradient at identity, because the simple root representation has no invariant covector. If it is nonconstant, its gradient is strictly below its maximum on an open set. The positive midpoint law charges that set, giving strict Lipschitz contraction. Apply the two midpoint operators to a nonzero centered singular eigenfunction to obtain squared singular value below 1/4. Smooth positive class kernels give compact normalized operators and continuity in endpoint pairs, including walls. Compactness of the closed endpoint space then gives a uniform strict margin. Kernel convergence transfers that margin to sufficiently fine Wilson rings.

This is a valid fixed-positive-time circle calibration. There is no step extending the convex-alcove reduction to a three-dimensional spatial slice with magnetic interactions.

## 7. The two-clock observable

For the magnetic component smeared with Fourier multiplier exp(-sigma^2|k|^2/2), write A=sigma^2+s/6. Inserting the Schwinger parameter and performing the Gaussian derivative integral gives

$$
C(s,\tau)=\frac1{16\pi^2}\int_A^\infty
u^{-3}e^{-\tau^2/(4u)}du,\qquad
C(0,0)=\frac1{32\pi^2\sigma^4}.
$$

The two transverse squared derivatives contribute 1/u, so the numerator and Fourier normalization agree. With rho=C(s,tau)/C(0,0), the independent three-color Gaussian determinant gives the connected normalized response

$$
\frac{(4-\rho^2)^{-3/2}-1/8}{3^{-3/2}-1/8}.
$$

For small rho the numerator is 3rho^2/64+O(rho^4). Thus sampler separation at zero Euclidean lag gives s^-4, while Euclidean separation at zero sampler lag gives tau^-8, after the ultraviolet scaling limit. These two powers agree with the source and do not identify the original physical infrared spectrum. The source explicitly labels its paired draws as continuum Gaussian draws, not new four-dimensional Wilson equilibria.

## 8. Remaining mathematical work

The full-generator proof answers the earlier objection to interpreting sums of individual squared influences as a block contraction: it supplies a different, explicit operator comparison with the noncommuting terms retained. Its physical-size conditional gap is a genuine sufficient target, and exceptional walls can be treated only with an estimate on the energy of arbitrary slow states.

The ultraviolet upper bounds do not close that target. They show, analytically even without the source's decimal enclosure, why extrapolating small-box observations cannot establish the required physical-size lower margin. Neither a volume-uniform nontrivial continuum construction nor the passage of a proved gap into its Hilbert space is supplied by this audit.

The source's references to Z4 and reported hosted PCP reviews were read as provenance claims. No Z4 task or artifact was adopted in this unit, and no native kernel, Qwen model, scientific replay, or Lean build was run.
