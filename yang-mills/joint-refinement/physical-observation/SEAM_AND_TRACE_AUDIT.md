# Full-sector diagnostics: source audit and continuum boundary

**Kirtus Justus, with disclosed ChatGPT assistance as Director A4.** Analytical audit of G4's mathematical texts at immutable PR59 head a2f669e9ea7b9f9b0cddc9ef6156551b4dce81a8. The reviewed claims below pass within their stated hypotheses. This disposition does not certify the source's numerical controls or establish a four-dimensional continuum gap.

## 1. Exact scope

The complete texts read in this root lane are all-times.md, gap-from-seam.md, seam.md, and seam-periods/{information,staples,force,reveal,overlap,typical}.md under the pinned thin-graphs directory. The ledger records exact UTF-8 and Git-blob identities. In seam.md, historical control readings were incidentally displayed but are unused and unverified. No linked control, array, script or build was opened or run. The mathematical argument is checked independently of those readings.

The late localization and conditional-box manuscripts are a separate specialist lane. B4's new sharp conditional-transfer theorem is also read completely and adopted separately. A source's own verification labels do not substitute for this audit's stated reading scope.

## 2. Ordinary-vacuum complete kernel

In all-times.md the Gaussian feature representation yields a positive scalar covariance

$$
 C(k)=\sum_{j>0}w_jr_j^k,\qquad
 w_j>0,\quad \sum_jw_j\le1,\quad r_j=e^{-aE_j}.
$$

The coefficient is the squared Gaussian-frequency norm of the Fourier transform of the finite signed measure $\psi_j\nu$. Gauge averaging drops out against a physical eigenfunction. A nonzero finite measure on the compact coordinate image has a nonzero Fourier transform; continuity and full Gaussian support make the squared norm strictly positive. The argument does not give a lower bound uniform in the regulator.

For a positive integer lag $L$, the difference between consecutive ratios has the sign of the covariance of $r$ and $r^L$ in the measure tilted by $r^k$. The two-point difference formula makes that covariance nonnegative. The ratios therefore increase to $r_1^L$ at a fixed regulator. A finite-time effective mass is an upper bound on the full first gap, and an upper ratio bound at all sufficiently late times is a valid lower-gap criterion. The source states both directions correctly.

The new [kernel attenuation theorem](GAUGE_KERNEL_ATTENUATION.md) leaves this finite-regulator result intact but proves a quantitative limitation for its exact kernel: on a cubic spatial refinement the *entire* nonvacuum weight is $O(E^{-3})=O(a^9)$ in a fixed physical cube. Thus the finite-regulator complete diagnostic tends uniformly to zero as an unnormalized covariance, at every choice of temporal lag. Its normalized spectral law is not determined by this attenuation estimate.

## 3. Replica seam and the midpoint slope

In seam.md the two cut-strip interiors give the positive operator
$B=M(T^{n-1})^{\otimes2}M$. The separate temporal gauge variables at the seam can be absorbed into the exit arrays because the physical strip kernel and spatial half-weights are gauge invariant. This step is necessary: replacing the projected kinetic kernel by a pointwise square would change the ensemble.

With sum and difference arrays $S,D$, the closing kernel is

$$
 K_z(X,Y)=e^{\beta S_X\cdot S_Y}e^{\beta zD_X\cdot D_Y}.
$$

Each Taylor coefficient is a positive Gram kernel. The parity under exchanging the two replicas confines odd powers to the antisymmetric space and even powers to the symmetric space. The trace contraction therefore has nonnegative coefficients. The sum at $z=1$ agrees with the symmetric/antisymmetric decomposition of $(\operatorname{Tr}T^n)^2$ and $\operatorname{Tr}T^{2n}$. Coefficient positivity alone does not control the required ratio of the two sums.

In gap-from-seam.md, vanishing of the first coefficient on a decomposable antisymmetric eigenpair implies
$Q\nabla P-P\nabla Q=0$ for its two compact-support Laplace transforms. On any ball where $P\ne0$, the quotient is constant; real analyticity and uniqueness of moments force proportional eigenfunctions. This contradiction proves positive weight for every vacuum–excited pair. It does not prove injectivity of the coefficient on arbitrary sums of antisymmetric tensors, and the source does not claim that stronger property.

The leading products in the odd and even positive sums are respectively $\lambda_0\lambda_1$ and $\lambda_0^2$. Their logarithmic ratio gives the exact first gap when strip length tends to infinity at fixed regulator. Reserving one finite starting power makes the remaining trace weights summable, so the root-limit comparison is justified.

For odd periods, writing each half as $T^h$ gives an actual positive conditional-square identity after integrating the common Gaussian variable. Its outer density contains the square of the half normalization. Omitting that normalization or replacing the conditional mean by an unconditional seam statistic would not preserve the identity. The formula supplies no regulator-uniform lower overlap or late-time onset.

## 4. Thermal information sees the full trace

Let $K=T^h$, $Z=\operatorname{Tr}T^{2h}$ and $p(x,y)=K(x,y)^2/Z$. The maximal affinity to a product probability is the operator norm of $K/\sqrt Z$ on nonnegative square-root densities, attained by the positive vacuum. Hence it is $\sqrt{p_0}$, with $p_0=\lambda_0^{2h}/Z$.

Jensen's inequality applied to the log density ratio gives the lower information bound. The ensemble of normalized rows of $K$ has mean state $\rho=T^{2h}/Z$; measuring its endpoint gives the mutual information, so the standard entropy bound for that measurement and the order-one-half Rényi bound give

$$
 \log\!\left(1+\sum_{j>0}e^{-2haE_j}\right)
 \le I(X;Y)\le S(\rho)\le\log\Gamma(h).
 \tag{1}
$$

The finite Wilson kernel is smooth, compact and strictly positive at fixed regulator; the source's finite trace and entropy conditions apply. Its asymptotic expansion around the vacuum has joint perturbation $2F_h$ and squared norm $4\sum_{j>0}r_j^{2h}$. The quadratic entropy term therefore has leading coefficient $2\operatorname{mult}(\Delta)$, as stated. The expansion and its derivative estimates are fixed-regulator assertions.

A certified *total* information upper bound below $\log2$ gives a full-sector lower gap bound at that time. Dividing the information by volume first changes this implication. Similarly, one or two period measurements cannot replace the all-late-time statement. The source explicitly retains these restrictions.

The bounded endpoint observable $2\sqrt{PQ}/(P+Q)$ has expectation equal to the affinity because the endpoint swap interchanges $P,Q$ while preserving the observable. This verifies the factor of two and distinguishes it from $2Q/(P+Q)$. With partially retained half interiors, the crossed closures have the same physical-purity integral but the observable is only a lower estimate until the missing half kernels are integrated. The ratio identity includes both small expectations; it is not a free lower bound on physical purity.

## 5. Conditional forces and spin truncation

In force.md, differentiating the half kernel adds the spatial half-weight and the conditional forward temporal force. Reflection makes the two half-force laws identical and conditionally independent given both endpoints. The residual two-half product is therefore $J_h$ plus a nonnegative predictor error. This is an expectation identity for a fixed or independently fitted predictor, not a pointwise nonnegative reading.

The vector Poincaré inequality gives $1-p_0\le C(q)J_h$. With a trial wavefunction, orthogonality in the other endpoint gives the stated positive spectral sum. A constant product-Haar trial has an explicit Poincaré constant but can leave a nonzero vacuum residual. The source correctly separates a good Poincaré constant from closeness to the actual vacuum.

In reveal.md, each conditional normalization is independent of the link being differentiated. Thus the score difference is the derivative of the conditional log likelihood ratio. The one-link bounded perturbation estimate costs $e^{12\beta}$, and applying it to the square root of the ratio supplies the factor one quarter. The chain rule then sums the entire slice information. The tree-prefix terms vanish by independent endpoint gauge invariance. Every later term conditions on the already revealed links and the *whole opposite slice*.

In staples.md the predictive densities are mixtures of the exact one-link heat bath under two different normalized exterior laws. Peter–Weyl Parseval puts one dimension factor in front of the squared matrix norm. The conditional-completion variance identity is valid in those two conditional laws; unconditional staple means would erase the relevant response.

The Bessel-series bound and factorial tail give an explicit positive additive allowance $b_K$ before applying either information estimate. The chain of inequalities is

$$
 I_h\le\min\{e^{12\beta}(B_K+b_K),\ 12\beta\sqrt{E(B_K+b_K)}\}.
 \tag{2}
$$

The complete trace remains in (1), so this finite-spin test does not miss a rare eigenstate merely because prescribed Wilson loops have no overlap. Its unresolved input is the stringent upper bound on the conditional responses, including the full additive tail. A bounded spin cutoff independent of coupling or an unconditional mean is not that input.

## 6. The two negative estimator tests

The raw slice-swap obstruction in overlap.md uses disjoint endpoint gauge rotations under the swapped law and a joint plaquette exponential bound under the direct law. Exponential Cauchy–Schwarz gives the stated product suppression. The source's separate fixed-lattice-lag, gauge-invariant obstruction uses the existing local Maxwell limit at each finite averaging window and only then grows that window. It does not insert a physical lag into the ultraviolet approximation.

The trial-density obstruction follows from the elementary two-eigenspace bound
$\langle\phi,\rho\phi\rangle\le1-p_0+(2p_0-1)w$ when $p_0>1/2$, where $w=|\langle\phi,\Omega\rangle|^2$. Thus $w\le1/2$ prevents the force threshold at every period. The cited fine-fibre overlap estimate excludes the specified unweighted coarse trials, not every physically adapted trial.

In typical.md, the spherical heat-bath limit must put both old and new conditional laws in the same tangent chart. The pressure estimate controls the star; the one changed staple is transverse to the common direction to first order, giving a factor one sixth in the displacement. The displayed limiting total variation and squared-influence estimates follow from the equal-covariance Gaussian half-space formula. Their elementary analytic bounds are distinct from the source's printed decimal reading. The collective linear response retains cross terms: a sum of squared single-neighbour influences below one does not control the operator on coherent transverse modes. No numerical control is adopted here.

## 7. Required continuum statement for a disproof

The [Clay statement](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf), §4, asks for a nontrivial theory on four-dimensional Euclidean space with the stated axiomatic and spectral properties. Every diagnostic audited above is presently a regulated statement or a conditional reduction. They do not identify a nonzero state in that limiting physical Hilbert space.

For a possible spectral disproof after a specified continuum reconstruction, a concrete sufficient target is a family of nonzero centered physical states $v_R$ and physical times $t_R\to\infty$ with

$$
 \frac{\langle v_R,e^{-t_RH}v_R\rangle}{\|v_R\|^2}\ge c>0.
 \tag{3}
$$

If a positive gap $\Delta$ existed, the left side would be at most $e^{-t_R\Delta}$, contradicting (3). Cutoff correlators can establish (3) only after their nonzero physical normalization and convergence to these states have been justified. The attenuation theorem shows why G4's present unscaled complete kernel supplies no such nonzero covariance by itself. The three-link stochastic leakage result and bare-graph resolution bound address further obstructions, with their own stated scopes.

## Disposition

No required correction was found in the nine mathematical source texts within this reading scope. G4's full-sector fixed-regulator targets are stronger than a prescribed finite list of loop overlaps. Their continuum use still needs quantitative information that those exact identities do not themselves provide. The new work quantifies this missing normalization for the actual complete kernel and does not label an estimator obstruction as a Yang–Mills disproof.
