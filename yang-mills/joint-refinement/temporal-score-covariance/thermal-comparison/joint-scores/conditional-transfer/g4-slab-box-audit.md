# B4 source audit of G4's slab box and ultraviolet arguments

**Research author:** Kirtus Justus, with disclosed ChatGPT assistance.  
**Reviewer:** /root/a4_rotor_continuation, internal specialist for Director B4.  
**Date:** 29 November 2026.  
**Immutable source pin:** fdc37c07133f22239dc940b133218fa99fcbd6f9.  
**Review identity:** same model family; not external certification.

## 1. Disposition

The assigned analytical arguments survive the scoped review. No required defect was found in the commutator count, support propagation, order of physical-time limits, genuine-update drift, or two-star fourth-moment argument.

There is one material certification boundary. The source's stronger probability statement with threshold **14**, and its decimal enclosure **[12.7736, 13.5962]**, depend on an unexecuted rational-control calculation. I did not open or execute that control and do not independently certify those numbers. An elementary independent calculation gives
$$
\mathbb P_{\rm Wilson}\{R^2\gamma_R(\xi)<27\}\longrightarrow1,
$$
under the same growing ultraviolet-box assumptions. Since $27<45$, this independently establishes failure of the proposed sufficient threshold on typical ultraviolet boundaries, without relying on the decimal calculation.

The heat-bath generator is an auxiliary classical dynamics on four-dimensional spacetime link configurations. Its stochastic time is distinct from physical Euclidean transfer time. The physical-gap result is a conditional implication from a **lower** auxiliary gap bound. The ultraviolet constructions supply **upper** auxiliary bounds and do not prove a physical mass gap or disprove one.

### Claim inventory

| Source claim | Disposition |
|---|---|
| At most 18 noncommuting neighbours and eight commuting colour layers | Verified by explicit plaquette and tail-displacement enumeration |
| Detectability estimate with $18^2$ and physical coefficient $1/8$ | Verified by direct norm-loss telescoping and the 16-layer filter support bound |
| No full-slice support-size prefactor | Verified; inactive conditional projections act identically, and active updates stay outside the other support |
| Time circumference tends to infinity before long separation | Necessary and explicitly preserved; the source's order passes |
| Local-box comparison retaining anticommutators | Verified, including the unordered-pair factor and the direction multiplicities |
| Tent-weight inverse-square scale | Verified |
| Refined sufficient threshold 45 | Independently recovered from the exact displacement counts and tent integrals; the coarse $18D_R$ bound alone is weaker |
| Massive Gaussian box calibration | Verified at the level of the stated conditional Gaussian model and Hardy bound |
| Genuine update drift $-J_e/6$ and conditional covariance $I/6$ | Verified from six staple targets and the spherical normal-coordinate expansion |
| Second half of quadratic variation from squared drift | Verified; omitting this term would give the wrong noise strength |
| Two-star fourth moments and empirical concentration | Verified using uniform joint characteristic convergence, bounded eighth moments, and bounded star overlap |
| Stationary Maxwell finite-dimensional dynamics with diffusivity $1/6$ | Verified conditional on the identified static pressure/reflection inputs and the stated window |
| Conditional compact-curl Gaussian law and Dirichlet trial | Verified with errors controlled by $R^5/\sqrt\beta$ |
| Strict typical bound below 14 and quoted decimal enclosure | Not independently certified in this unit |
| Strict typical bound below 27, hence failure of 45 | Independently derived analytically |
| Unconditional stochastic-gap upper bound $C\beta^{-1/5}$ | Verified by the bounded-readout variance and increment estimates, without using the decimal enclosure |

## 2. Exact read boundary

The four assigned slab sources were read completely:

- boxes.md: 9,254 bytes, 51 lines.
- ultraviolet.md: 12,155 bytes, 67 lines.
- typical-box.md: 9,550 bytes, 52 lines.
- README.md: 4,961 bytes, 18 lines.

The two necessary prerequisites were also fetched at the same immutable pin, saved, identity-checked, and read completely:

- local-limit/tangent.md: 7,569 bytes, 39 lines.
- electric-cutoff/pressure.md: 9,102 bytes, 51 lines.

The tangent Git blob matches the earlier source-audited foundational unit. Both inputs were freshly retrieved and read here. This review checks the uses of their pressure and quantitative tangent estimates, including the explicit finite-period extension in ultraviolet.md. It is not a new complete primary-paper audit of the reflection-positivity or Wilson transfer literature.

All six full-text snapshots total **52,591 bytes**. No bounded-only source read is counted as a full read. The source-manifest.json records their complete paths, commits, URLs, SHA256 values and Git blobs. Other slab manuscripts, numerical controls, formal files, figures, arrays and review manifests were not opened in this source-audit unit.

## 3. Global update generator: count and detectability

For the finite Wilson law, each $E_e$ is conditional expectation over link $e$, hence an orthogonal projection on $L^2$. Put $Q_e=I-E_e$. A pair of link updates commutes when the two links do not occur in a common plaquette: their conditional densities factor given the remaining links. Gauge covariance of the conditional Haar integral preserves the gauge-invariant subspace.

A fixed positive $\mu$-link with tail $0$ occurs in six plaquettes. For each $\nu\ne\mu$, the two faces contribute neighbours with tail displacements
$$
+\nu,\ -\nu \quad\hbox{for the parallel links},
$$
$$
0,\ +\mu,\ -\nu,\ \mu-\nu
\quad\hbox{for the perpendicular links}.
$$
There are six neighbours per transverse axis, hence at most 18. Degenerate identifications can reduce the number; the stated nondegenerate even setting avoids needing such cases.

Colour by direction $\mu$ and parity of the sum of the three transverse tail coordinates. This gives eight classes. Parallel links in a common plaquette differ by one transverse step and therefore have opposite parity. Nonparallel links have different directions. Even periodic sides preserve the colouring across seams.

The detectability constant can be derived without importing a black-box theorem. Order a complete sweep and write $f_j=E_jf_{j-1}$. The rejected squared norms telescope:
$$
\sum_j\|Q_jf_{j-1}\|^2=\|f\|^2-\|Df\|^2.
$$
Immediately after its own update, $Q_if_i=0$. A later commuting update cannot increase $\|Q_if_j\|$; a later noncommuting update increases its upper bound by at most $\|Q_jf_{j-1}\|$. Therefore
$$
\|Q_iDf\|
\le\sum_{\substack{j>i\\[Q_i,E_j]\ne0}}\|Q_jf_{j-1}\|.
$$
Cauchy–Schwarz contributes at most 18, and any rejected component enters at most 18 neighbour sums. Thus
$$
\sum_i\|Q_iDf\|^2
\le18^2(\|f\|^2-\|Df\|^2).
$$
A stochastic gap lower bound $g$ applied to the centered $Df$ gives
$$
\|Df\|^2\le(1+g/18^2)^{-1}\|f\|^2.
$$
The common fixed space is constants because the finite Wilson law is strictly positive and equivalent to product Haar. This remains true on the gauge-invariant subspace. Consequently $S=D^*D$ has the stated bound off constants.

The square $18^2$ is not an assumption that noncommuting projections commute. It is the explicit double incidence bound above.

## 4. Support propagation and conversion to physical energy

For $b=(1+g/18^2)^{-1}$, the Chebyshev denominator has
$$
\operatorname{arcosh}(2/b-1)
=2\operatorname{arsinh}(\sqrt g/18).
$$
Hence the degree-$k$ filter has centered norm at most
$$
2\exp[-2k\operatorname{arsinh}(\sqrt g/18)].
$$

A conditional update outside the current coordinate support of a function acts as identity. Inside a commuting layer, all initially inactive updates can be ordered first. Active updates introduce only plaquette neighbours, and cannot activate another update of the same colour because those links do not share a plaquette. Thus each layer propagates support by at most one plaquette adjacency. The sweep has eight layers and $S=D^*D$ has at most sixteen. The same conclusion holds for $S^j$ with $j\le k$.

If $16k<d$, no active update reaches a link in the other observable's support. Each such projection can be moved by self-adjointness onto that observable and removed. This proves
$$
\langle f_0,S^jf_d\rangle=\langle f_0,f_d\rangle
\quad (0\le j\le k).
$$
Since the polynomial preserves constants, $p_k(1)=1$, the same identity holds for the filter. The argument is independent of the number of links in a full slice. A support-size prefactor is therefore unnecessary.

The order of limits matters. At a fixed spatial regulator, use a lower stochastic gap valid uniformly on sufficiently long even time tori. First send their circumference to infinity at each fixed separation. This gives the stationary physical-vacuum correlations and centering. Only then choose a normalized excited transfer eigenfunction and send the separation $d$ to infinity with $k=\lfloor(d-1)/16\rfloor$. The normalized covariance becomes $(\lambda_1/\lambda_0)^d$, and the filter estimate yields
$$
a\Delta_{\rm phys}
\ge\frac18\operatorname{arsinh}(\sqrt g/18).
$$
The constant follows from the decay exponent $2k/d\to1/8$; the prefactor two disappears after dividing its logarithm by $d$.

This uses the positive physical Wilson transfer and its vacuum representation at the fixed regulator. It does not identify the sampler generator with that transfer. A lower bound $g\ge ca^2$ yields a finite positive physical-energy lower limit; an upper bound on $g$ yields no corresponding physical lower estimate.

The pinned-slab statement is conditional on having the stated uniform gap for that pinned law as well. The strong-coupling influence estimate supplies a separate sufficient case; its finite number of links appears only as a mixing prefactor and does not change the spectral exponent at fixed regulator. Neither claim substitutes for a weak-coupling physical-box lower bound.

## 5. Local-box comparison and refined threshold

For the weighted local generator
$$
B_z=\sum_e w(x_e-z)Q_e,
$$
the conditional gap gives $B_z^2\succeq\gamma_RB_z$ fibrewise. Summing translates yields
$$
\sum_zB_z=W_1G.
$$
The sums $W_1,W_2$ are over tail sites; each fixed link sees one translate sum, so no extra factor of four belongs in them.

Expanding the square with unordered pairs gives diagonal coefficient $W_2$ and pair coefficient
$$
c_d=\sum_xw(x)w(x+d)=W_2-D_d,\quad
D_d=\frac12\sum_x(w(x)-w(x+d))^2.
$$
Thus the discrepancy from $W_2G^2$ is
$$
-\sum_{\{e,f\}}D_{x_f-x_e}\{Q_e,Q_f\}.
$$
For commuting projections, the anticommutator is positive, so this discrepancy is nonpositive. For noncommuting pairs,
$$
\{Q_e,Q_f\}\succeq-(Q_e+Q_f)
$$
follows from positivity of $(Q_e+Q_f)^2$. Each unordered pair contributes one loss to each incident link. At most 18 losses occur per link, giving exactly
$$
\gamma_RW_1G
\preceq W_2G^2+18D_RG,
$$
and hence the claimed lower spectral bound whenever its right-hand coefficient is positive. There is no missing factor of two.

The gauge-invariant restriction is legitimate: a globally invariant function restricted to a pinned fibre is invariant under interior rotations that preserve the pinned links. The local heat baths preserve that subspace. A gap on that conditional invariant subspace therefore suffices for the global invariant quadratic-form inequality.

The extended tent weight is Lipschitz in the supremum distance with constant $2/(R+1)$. Relevant displacements include two-coordinate shifts such as $\mu-\nu$, but their supremum length is still one. Thus $D_R=O(R^2)$ and $W_2\asymp R^4$, giving the inverse-square loss.

The announced coefficient 45 is a refinement of the maximum-loss bound, not its direct numerical value. The explicit enumeration in §3 gives **12 one-coordinate displacements, three two-coordinate displacements, and three zero displacements** per link. For
$$
w_*(x)=2\min_j(x_j,1-x_j)
$$
on the unit four-cube,
$$
\int w_*=\frac15,\qquad \int w_*^2=\frac1{15}.
$$
Indeed the volume of $\{w_*>t\}$ is $(1-t)^4$. Almost everywhere the gradient has one nonzero coordinate of magnitude two, with each coordinate selected on a quarter of the cube. It follows that
$$
D_{\text{one}}/R^2\to\frac12,\qquad
D_{\text{two}}/R^2\to1.
$$
The incidence loss per link is consequently asymptotic to
$$
12(R^2/2)+3R^2=9R^2.
$$
Dividing by $W_1\sim R^4/5$ gives the threshold 45. Equivalently the refined lower bound has leading form
$$
R^2g\ \ge\ 3(R^2\gamma_R-45)+o(1).
$$
By contrast, replacing every noncommuting pair by the worst $D_R$ in boxes.md would yield the coarser sufficient threshold 90. This is consistent with the source's separate explicit-coefficient refinement. I did not need a numerical coefficient replay to recover 45.

### Gaussian calibration

For the pinned massive Gaussian scalar, the first-chaos generator has weighted Gram matrix of the innovations. Its smallest eigenvalue has the stated quotient
$$
\frac{\|\nabla u\|^2+\mu^2\|u\|^2}
{(8+\mu^2)\sum_x|u(x)|^2/w(x)}.
$$
The conditional mean shift removes the exterior without changing covariance. On higher Gaussian chaos, the inequality $I-P^{\otimes k}\succeq(I-P)\otimes I^{\otimes(k-1)}$ gives a lower gap at least that of the first chaos, also after restriction to symmetric tensors.

The two one-sided Hardy bounds in each coordinate give
$$
\sum |u|^2/d^2\le8\sum|\nabla u|^2.
$$
Cauchy–Schwarz then yields
$$
\sum |u|^2/w\le\sqrt2(R+1)\|u\|\|\nabla u\|.
$$
Using $\|\nabla u\|^2+\mu^2\|u\|^2\ge2\mu\|u\|\|\nabla u\|$ gives the stated lower bound. Choosing $R\sim K/\mu$ with sufficiently large fixed $K$ beats the inverse-square loss. This is a successful auxiliary Gaussian calibration; it does not establish the analogous Wilson lower bound.

## 6. Static inputs, growing windows and genuine updates

The pressure source gives fixed-order moments of $\sqrt\beta\,|U_p-1|$ uniformly on the even periodic tori under the stated bound on $(\log\beta)/V$. Replacing one link by its genuine conditional heat-bath draw preserves the stationary Wilson law, so the same moment bounds hold after that replacement.

Coordinate-ordered rooting paths and their one-edge detours remain in a nonwrapping box. Differences of such transports are loops fillable by $O(w^2)$ faces, giving $L^p$ rotation errors $O(w^2/\sqrt\beta)$. Raw open transports are not assumed to approach identity.

The tangent prerequisite was originally formulated in the vacuum geometry. The ultraviolet text explicitly supplies the finite-period extension needed here: all four periods grow, both time-reflection tangent boundaries are conditioned on, and reflected tests, walk polynomials and path changes fit inside an embedded region of radius $O(M)$ with $M\le\min_\mu N_\mu/1000$. This is the appropriate qualification; a fixed short time circumference would not support the claimed four-dimensional limit.

The resulting static errors are
$$
O((1+|t|)(B+B^2)M^{-1/6}),\qquad
O(B^2M^{-1/6})
$$
for characteristic identities and second moments. Smearings have $B=O(w^2)$, so $w^4=o(M^{1/6})$ makes these errors vanish. With $M\le\beta^{1/7}$, this window is also much smaller than needed for the direct update-error sums below.

For a single link update, choose an avoiding transport for its variation axis. The scaled principal logarithm $B_e$ has bounded fixed moments: comparison through one unchanged three-link staple bounds the old-to-new distance by two plaquette distances. Bad stars outside a fixed identity neighbourhood have probabilities smaller than any prescribed inverse power, by the available pressure moments. The bound $|B_e|\le\pi\sqrt\beta$ then controls their contributions.

Writing the six staple targets in the old-link frame gives
$$
\kappa=\beta\left|\sum_{j=1}^6V_j\right|
=6\beta+O_{L^p}(1),
$$
and the scaled mode displacement is
$$
\sqrt\beta\log(nU_e^{-1})=-J_e/6+O_{L^p}(w^2/\sqrt\beta).
$$
The central spherical density has normal-coordinate factor
$$
e^{\kappa(\cos r-1)}(\sin r/r)^2.
$$
After rescaling, its central logarithm has mean zero and covariance $(\beta/\kappa)(1+O(\kappa^{-1}))I$. The local product error with the old-to-mode displacement is $O_{L^p}(\beta^{-1/2})$. Therefore the conditional statements
$$
\mathbb E[B_e\mid U]=-J_e/6+O_{L^p}(w^2/\sqrt\beta),
$$
$$
\operatorname{Cov}(B_e\mid U)=I/6+O_{L^p}(w^2/\sqrt\beta)
$$
pass. These are norm estimates under the old stationary law, not uniform estimates for every exceptional old configuration.

## 7. Raw second moment and two-star concentration

The covariance alone is not the raw second moment. For a deterministic coefficient $c_e$,
$$
\mathbb E[(c_e\cdot B_e)^2\mid U]
=\frac{|c_e|^2}{6}
+\frac{(c_e\cdot J_e)^2}{36}
+\hbox{controlled error}.
$$
The second term is the squared old-to-mode drift. It supplies the second half of the limiting quadratic variation.

The score $J_e$ is the rooted field evaluated on the exact compact curl $d\mathbf1_e$. That test has six faces and squared norm six. The exact-form projector fixes it. Two disjoint stars have zero inner product. The uniform characteristic estimate for arbitrary bounded linear combinations therefore gives joint convergence of their chosen colour components to independent centered normals of variance six, uniformly along moving pairs and deterministic axes.

Pressure gives uniform eighth moments of these finite-star sums. Products such as $J_e^2J_f^2$ are uniformly integrable, so characteristic convergence passes to their fourth moments by truncation. Thus covariances of the squared components tend uniformly to zero for disjoint stars. This is enough to exclude an unaccounted common random amplitude.

For the deterministic weights
$$
a_e=w^2|c_e|^2=O(w^{-4}),\qquad\sum_ea_e=O(1),
$$
the bias in the weighted sum vanishes uniformly. In its variance, disjoint-star terms are bounded by a uniformly vanishing covariance times $(\sum a_e)^2$. Each star overlaps only boundedly many others, so the remaining terms are at most
$$
C\max_ea_e\sum_ea_e=O(w^{-4}).
$$
This proves the asserted $L^2$ concentration. Polarization gives the matrix version. No independence between that empirical matrix and a common bounded readout gradient is needed: multiplication by a bounded matrix-valued function preserves the $L^1$ error.

This argument uses joint two-star laws and fourth moments. Separate one-star variances alone would not justify the claimed quadratic variation.

## 8. Generator errors and the multitime limit

The increment of the rooted smeared field has leading term $c_e\cdot B_e$, with $c_e=d^*b=O(w^{-3})$, and remainder $O_{L^p}(w^2/\sqrt\beta)$. The latter includes changes to the rooting paths of nonincident faces. At most $O(w^4)$ links in the patch and its paths can contribute; counting every path separately would give an unnecessary larger count.

On diffusive time $w^2$, the unsigned rooting drift remainder is at most $O(w^8/\sqrt\beta)$. The squared increment remainder sums to $O(w^{10}/\beta)$, with cross term controlled by Cauchy–Schwarz. The cubic leading Taylor error is $O(w^{-3})$; higher mixed remainder bounds vanish as well. All are small under the stated $M,w,\beta$ window.

The drift sum is exactly
$$
-\frac{w^2}{6}F(dd^*b)+o_{L^1}(1).
$$
Discrete difference quotients approximate $d\delta f$ in $\ell^2$, while both coefficient $\ell^1$ norms are $O(w^2)$. The static second-moment bound makes the field error vanish. The sampled coexact part $\delta d f$ has vanishing limiting norm because $\Pi\delta d f=0$. Hence the drift can be written with the full positive Hodge Laplacian $\Delta$.

The raw quadratic terms become $|c_e|^2/6+6|c_e|^2/36=|c_e|^2/3$. The character's Taylor factor $-1/2$ therefore gives
$$
-\frac16\|\delta f\|_2^2,
$$
exactly as in the source generator. Omitting the squared drift would incorrectly halve this coefficient.

For the finite-dimensional dynamics, the backward test satisfies
$$
\partial_sf_s=\Delta f_s/6,\qquad f_s=e^{-(\tau-s)\Delta/6}f.
$$
Its derivative cancels the generator's linear drift. Multiplying by
$$
\exp\left[-\int_s^\tau\|\delta f_r\|_2^2\,dr/6\right]
$$
cancels the scalar quadratic term. Spatial cutoffs are taken first at fixed continuum radius, refinement next, and cutoff radius last. The heat-kernel commutator tends to zero in time-integrated $L^2$, and the static variance bound controls its field error in that order.

Dynkin's formula may be multiplied by bounded functions of observations up to the starting time. Stationarity controls the integrated errors. Iteration over finitely many times gives the stated joint characteristic limits. The identity
$$
d\delta=\Delta\Pi
$$
checks stationary noise normalization and the covariance
$$
\langle\Pi f,e^{-|s-t|\Delta/6}k\rangle.
$$
No path-space convergence or arbitrary-initial-law conclusion is asserted or needed.

The resulting stochastic times describe the stationary sampler. On logarithmic refinement, $aw\to0$ for these windows. This is an ultraviolet observation limit, not evolution by the physical transfer.

## 9. Typical conditional boxes: direct compact-curl proof

For $b_R=R^{-1}b(x/R)$ with smooth compact support, use the exact discrete curl $f_R=db_R$. It has bounded $\ell^2$ norm and $\ell^1$ norm $O(R^2)$; $b_R$ has $\ell^1$ norm $O(R^3)$. The fixed support collar permits all needed bypasses inside the conditioned cube.

For each varied internal link the avoiding variation axis is independent of that link. Its Haar divergence is therefore zero. Multiplication by an arbitrary bounded exterior test does not alter integration by parts. All observed curvatures continue to use the same original rooting paths; changing their frames is explicitly included in the derivative error.

The per-link variation error is bounded by
$$
C_p\left[\|f_R\|_1+R^2\sum_{p\ni e}|f_R(p)|\right]/\sqrt\beta.
$$
Multiplication by $b_R(e)$ and summation costs $O(R^5/\sqrt\beta)$. Exact cochain adjointness gives
$$
\langle b_R,d^*f_R\rangle=\|f_R\|_2^2.
$$
The resulting conditional Stein identity is the displayed Gaussian characteristic equation. Conditional Jensen, or testing against exterior phases, converts explicit global error norms into $L^1$ exterior bounds. Integration along the characteristic segment has a decaying Gaussian propagator. Thus conditional characteristic functions converge in $L^1$.

Conditional convergence for bounded continuous functions follows from compact approximation and tightness in probability: unconditional tightness controls expected conditional tails, and the Fourier/characteristic identities control the compact part. The source does not claim convergence uniformly over every pinned exterior.

For the conditional Dirichlet form, the update error squared on the $R^2$ scale is $O(R^{10}/\beta)$ and its cross term is $O(R^5/\sqrt\beta)$. The two-star empirical concentration at this larger scale is obtained directly from compact-curl integration by parts with one or two unit-link probes. It does not require the much smaller $M$ window of the general tangent theorem. Their root mismatch costs $O(R^2/\sqrt\beta)$, which tends to zero under the stated condition. Eighth moments and bounded overlaps again justify the matrix concentration.

Both halves of the raw second moment then give the factor $1/6$ in the conditional energy:
$$
R^2\mathcal E_{\xi,w}(\Phi(Z_R))
\longrightarrow
\frac16\int w_*|\delta db|^2\,
\mathbb E|\nabla\Phi(Z)|^2.
$$
The conditional variance tends to the positive Gaussian readout variance. Radial $\Phi$ is invariant under the common root rotation, so it lies in the allowed conditional interior-gauge-invariant space.

## 10. An independent strict bound below 27

The source's decimal enclosure is unnecessary for failure of 45. Let
$$
b(x)=\prod_{j=1}^4\sin^2(\pi x_j)\,dx_1
$$
inside the unit cube, zero outside. Its value and first derivatives vanish on the faces, so it belongs to $H^2_0$ and admits the required smooth compact approximants.

For $u(x)=\sin^2(\pi x)$, direct integration gives
$$
A=\int u^2=\frac38,\quad
B=\int(u')^2=\frac{\pi^2}{2},\quad
C=\int(u'')^2=2\pi^4,\quad
D=\int u''u=-B.
$$
Consequently
$$
\|db\|^2=3BA^3=\frac{81\pi^2}{1024},
$$
$$
\|\delta db\|^2
=3CA^3+(6D^2+3B^2)A^2
=\frac{81\pi^4}{128}.
$$
For the bounded radial Gaussian readout,
$$
\frac{\mathbb E|\nabla\Phi_\eta(Z)|^2}
{\operatorname{Var}\Phi_\eta(Z)}
\longrightarrow\frac2{\sigma^2}
\quad(\eta\downarrow0).
$$
Since $0\le w_*\le1$, the limiting weighted Rayleigh quotient is at most
$$
\frac{\|\delta db\|^2}{3\|db\|^2}
=\frac{8\pi^2}{3}<\frac{80}{3}<27<45.
$$
This uses only the elementary bound $\pi^2<10$. Choosing first a sufficiently close smooth compact approximation and then a sufficiently small fixed positive $\eta$ preserves a strict bound below 27. The conditional convergence and variational principle therefore imply
$$
\mathbb P_{\rm Wilson}\{R^2\gamma_R(\xi)<27\}\to1.
$$

This is a separate analytical certification of the threshold failure. It does not certify the source's stronger value 14 or its decimal enclosure. No rational replay, numerical quadrature or interval code was inspected or executed.

The unconditional rate claim also does not need 14. Set $R=\lfloor c\beta^{1/10}\rfloor$ with a sufficiently small fixed $c$. The bounded-Fourier characteristic error is $O_t(c^5)$; Fourier-tail truncation and then a small $c$ keep the Gaussian-readout variance uniformly positive. Squared Lipschitz increments give an unweighted Dirichlet upper bound
$$
\frac{C}{R^2}\left(1+\frac{R^{10}}{\beta}\right),
$$
hence $g_{\rm stochastic}\le C\beta^{-1/5}$. This is an upper bound on the auxiliary process alone.

## 11. Exact identities and retained scope

| Source | Bytes | Full read lines | Git blob | SHA256 |
|---|---:|---|---|---|
| README.md | 4961 | 1–18 | bc0683852f89dc1a39ebe5996f344ae2e1be2e03 | 8295bffcac8acf32a268d87cb0ac4122a1fc89fda28f3d2f2ac6612b08ec3300 |
| boxes.md | 9254 | 1–51 | 6d27b9fee927c395ffc91472e16751880d07bc3e | cd12c0406b73b9a273517e1d68b81be8f9d6111fdd1ee46d94b7711fdf580f47 |
| ultraviolet.md | 12155 | 1–67 | aca48442f074f21031df88b20c8377833bcb0a5a | b11ffb766416882647559e614dc3873abbee409fc88b93eb5a3ea9cf99423aad |
| typical-box.md | 9550 | 1–52 | 81968f7b13e02a577eca9b90393f1ef22654f1d0 | ddfac7983b80ab0aa936dd48874832696c9aa8d61407d363abc111b7603e2ffe |
| tangent.md | 7569 | 1–39 | e54b860034997bcc7c83436ec0a5a861e9461fa4 | e9c9c1da1d2da496101128f2d5b22f48d6149fa8cd4516bd0d3fd5c94823645b |
| pressure.md | 9102 | 1–51 | ec1f47795736a0482ba46674c0146ded0d836f4f | 3e7ea7e9db0675b7ba93a0bfe2c996d7a807797c3b1f65c30fc0159579740bb8 |

The source headers and prose expose references to earlier checks, plots and numerical/formal results. Those references and quoted numbers were not used as verification. No linked scientific control, array, replay script, formal file, simulation result or model prompt was opened. No new external primary-paper audit was performed. The elementary filter, commutator and stochastic calculations above are independent derivations on the declared source hypotheses.

The complete four-dimensional conclusion would still require a positive lower bound for the relevant **physical-size** conditional boxes, a nontrivial continuum construction, and passage of the spectral estimate to the target infinite-volume Hilbert space. Typical ultraviolet boxes have $aR\to0$ and do not settle those obligations.

Only immutable source retrieval, text saving and reading, drafting, and file identity operations were executed. There were no external writes or peer/tracked-file edits. The numerical margin 14 remains outside this review's certification; the analytical strict margin 27 already suffices for the advertised failure of 45 on typical ultraviolet boundaries.

## 12. Separate exact review of root's slab synthesis

After completing the source audit above, I hashed and read the complete root synthesis, slab-audit.md: **20,671 bytes**, 258 lines, SHA256 **ab2c675ef74572632563cca17d094d03a5cc56b24db0bb798862ab8b7a943a09**, Git blob **912d8e47f306d3a6832b1da21bf0036441214934**. An exact unchanged snapshot is saved under root-review/slab-audit-reviewed.md.

The requested technical review of §§2–5 and §7 passes, with no required correction. This covers the filter constant and support argument, the tent-weight incidence calculation, the conditional trial and independent strict bound 27, and the raw-second-moment and dynamical normalization. In §3, the exceptional-boundary rearrangement is algebraically correct under its displayed refresh and multiplicity bounds: the far ordered-pair sum is at most $G^2+17G$, and the stated loss moves to the denominator as $W_2+2\gamma S_R$. The boundary-mask constructions themselves are outside my source assignment and remain with the separate bridge/boundary reviewer. Full reading of §6 is not represented as an independent source audit of the bridge or alcove proof.

The exact tent formulas in root §3 also check directly. Write the tent as $c\sum_j\mathbf1_{C_j}$, where $C_j$ is the nested cube of side $n_j=R-2j$. The pair $(i,j)$ has unshifted intersection $C_{\max(i,j)}$. A one-step shift in any selected coordinates still leaves a strictly smaller cube inside the larger one. Thus only equal-size intersections lose volume, giving
$$
W_1=c\sum_jn_j^4,\quad
W_2=c^2\sum_j(2j+1)n_j^4,\quad
D_s=c^2\sum_j[n_j^4-n_j^{4-s}(n_j-1)^s].
$$
This confirms the limit leading to 45 independently of numerical calibration.

For root §7, the magnetic projector symbol is $(k_1^2+k_2^2)/|k|^2$, with Euclidean displacement in the orthogonal time direction. The squared Gaussian smearing and sampler decay combine to $e^{-A|k|^2}$, $A=\sigma^2+s/6$, with $\sigma>0$. Inserting the Schwinger parameter yields
$$
C(s,\tau)
=\int_A^\infty
\int\frac{d^4k}{(2\pi)^4}
(k_1^2+k_2^2)e^{-u|k|^2+i\tau k_0}\,du
=\frac1{16\pi^2}\int_A^\infty u^{-3}e^{-\tau^2/(4u)}\,du.
$$
The two transverse second moments give $1/u$. Consequently $C(0,0)=1/(32\pi^2\sigma^4)$.

After variance normalization, one colour pair has covariance matrix with diagonal one and off-diagonal $\rho$. Its Gaussian readout product has determinant factor $(4-\rho^2)^{-1/2}$. Three independent colours yield $(4-\rho^2)^{-3/2}$, with product of means $1/8$. Expanding gives $3\rho^2/64+O(\rho^4)$ for the connected numerator. At $\tau=0$, $\rho$ decays as $s^{-2}$; at $s=0$, the substitution $v=\tau^2/(4u)$ gives $C\sim1/(\pi^2\tau^4)$. The connected normalized responses therefore have the stated powers $s^{-4}$ and $\tau^{-8}$. This is a verification of the displayed limiting Gaussian formulas, not of the source's numerical draws or plots.

The root synthesis accurately preserves the certification boundary for 14 versus the independent 27 bound, the stationary ultraviolet scale, and the lack of a physical-size lower estimate or continuum reconstruction. Its reported primary-source readings and other review-completion records remain attributed to root; this follow-up report supplies only my exact technical checks.

