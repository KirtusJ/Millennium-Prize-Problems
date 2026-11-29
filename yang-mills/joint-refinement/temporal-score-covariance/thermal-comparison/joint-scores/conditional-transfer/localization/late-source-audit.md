# Narrow audit of the sampler-midpoint and whole-slice criteria

**Research author:** Kirtus Justus, with disclosed ChatGPT assistance.  
**Reviewer:** /root/a4_response_continuation, internal B4 specialist using the same inherited model family.  
**Date:** 29 November 2026.  
**Late immutable source pin:** 8a46ef96ad655247298ab70326f950236fda0aca.  
**Disposition:** the assigned midpoint, whole-slice and finite-network arguments pass within their stated finite-regulator and uniformity assumptions. No required mathematical correction was found.

## 1. Exact intake and exclusions

This is a narrow follow-up to a later G4 head. It does not change the earlier localization audit's pin a2f669e9ea7b9f9b0cddc9ef6156551b4dce81a8 or reopen its completed mathematics. The three mathematical targets are in the rectangles subdirectory beneath that localization package at the late pin. README.md was read for context. Exact snapshots and identities accompany this report.

| Text | Bytes | Git blob | SHA256 |
|---|---:|---|---|
| director-checks.md | 5038 | c4b68691bb0c1d3da1999c50ced261a6c556d4c1 | 5638c9074268b351aacf73d6146eed6f170a1627d1fa82612fc9edc909a82257 |
| slice.md | 4536 | 8c829fa908ccf33a19065ad4e4299e2e043b7176 | f19e6c569d792d548edd96f7344c79c0da9ccf560a11e09ebf40b325476a9737 |
| finite-slice.md | 5006 | 53524021e5976afe6d7cfb6a1a2c7d8909bf450f | 1f013238239d5ec29e768af4d778119fc27b055b7dcaf8bdf73a20d8ddc657b9 |
| README.md | 3697 | 094984317b018a82150269b2dc1f6ba12172b4f6 | f021f8e9557b3d3438b2fbf821b762536539d18b50327c62ce4ac3016a83c3b5 |
| Prerequisite electric-cutoff/wilson.md | 8874 | 5e66a686651d17f18bb82c1c1a7719d4e079a281 | 4e57e439b6e03472df3430c806ee5e5617fc48bd2d641ad05837236cf4a762e4 |

All five texts were displayed and read completely, totaling 27,151 bytes. Certification is narrower than that reading. The Z4 numerical portion of director-checks.md, its quantitative handoff claims, the README's cubic/rectangle/spectral claims, and all linked numerical, formal and hosted-model records remain context only. The electric prerequisite is checked for the single-link and global low-energy cutoff bounds needed here; its decimal cluster calibration and general-group extension are not newly certified by this review.

The electric source was freshly fetched at the late immutable pin. Its Git blob also matches the earlier saved source at b4-after68/g4-electric/sources/wilson.md. This equality was checked mechanically; the relevant proof was nevertheless read and reconstructed here. No scientific program, array, numerical quadrature, simulation, formal build or external-model call was run.

## 2. Midpoint factorization and the sharp common-reference test

Let the stationary reversible full-configuration sampler be observed at times $0,t/2,t$. Denote its complete midpoint configuration by $X$ and the two corresponding chosen spatial slices by $Y,Y'$. The Markov property makes past and future conditionally independent given $X$. Reversibility identifies their conditional slice kernels, denoted $q_X$.

For $Cf(X)=\mathbb E[f(Y)\mid X]$ and centered slice functions,

$$
\mathbb E[\overline{f(Y)}g(Y')]
=\mathbb E[\overline{Cf(X)}Cg(X)].
$$

Hence the slice transition compression is exactly $K=C^*C$. It is a positive self-adjoint Markov contraction, and its centered norm is $\|C_0\|^2$. Restriction to the physical gauge-invariant slice algebra preserves the argument. The midpoint must contain the whole configuration, rather than just the same spatial slice; that is what gives the conditional independence used in the factorization.

The verified PR72 channel theorem therefore gives

$$
\operatorname*{ess\,sup}_X\operatorname{TV}(q_X,\lambda)\le\epsilon<\tfrac12
\quad\Longrightarrow\quad
\|K_0\|\le2\epsilon,
\qquad\delta\ge1-2\epsilon.
$$

This squares the one-channel norm bound. There is no spatial-link count in this abstract implication and no graph-deletion error. It is still a sufficient hypothesis about the complete joint observation, not a consequence of individual-loop or individual-link marginal estimates.

For a gauge-invariant slice set $A$, conditional independence gives the exact unnormalized stationary flux

$$
\mathbb P(Y\in A,Y'\notin A)
=\mathbb E[q_X(A)(1-q_X(A))].
$$

The corresponding conditional exit probability divides this quantity by the actual slice probability of $A$. No factor of two is missing in this one-direction flux.

## 3. The density atom obstruction and volume-sensitive TV

The rate-one clocks are independent of the midpoint configuration on the forward half-interval. If none of the four links of a selected spatial plaquette rings during its duration $t/2$, its trace remains exactly its midpoint value. The probability is

$$
\exp[-4(t/2)]=e^{-2t}.
$$

Thus the conditional trace law has an atom of at least that weight at a midpoint-dependent level. The stationary trace law is nonatomic. One may see this either from the analytic level-set argument in the source or by first integrating one Haar link: the holonomy is Haar, its real part has a continuous law, and the finite Wilson density is equivalent to Haar.

For any fixed reference probability, its trace pushforward has at most countably many atoms. Almost every midpoint trace avoids those atoms. For those midpoints the conditional trace law charges a reference-null level set. Consequently even absolute continuity with respect to one common reference fails; in particular the bilateral pointwise density condition cannot hold. This remains an obstruction after passing to gauge-invariant observations, because the plaquette trace is invariant.

The atom weight can be extremely small on the scaling $t=\tau/a^2$. The argument excludes this density hypothesis at each finite regulator and finite time; it neither supplies a positive limiting TV obstruction on every refinement trajectory nor invalidates the TV or operator routes.

The independent-bit example demonstrates a distinct limitation of worst-input total variation. The half-channel on $n$ unbiased bits has centered Walsh eigenvalues $r^{|S|}$, so its norm is $r$ and the endpoint norm is $r^2$, independently of $n$. Given a fixed input string, the number of matching output bits is binomial with success probability $(1+r)/2$; under the product marginal it has success probability $1/2$. A separating threshold between these two values shows TV tending to one.

The assertion about all common references is justified. The functional
$F(\lambda)=\max_x\operatorname{TV}(q_x,\lambda)$
is convex and invariant under the simultaneous bit-flip group. Averaging any reference under this transitive group gives the uniform product marginal. Therefore its value there is no larger than $F(\lambda)$ for any other reference. The worsening of worst-input TV is not cured by a better common reference. This example concerns the sampler-midpoint route and does not make an assertion about Wilson continuum dynamics.

## 4. From a slice sampler defect to a local sweep estimate

The source assumes fixed $\tau>0$ and $0<\delta\le1$, with the same constants for all sufficiently long even time circles at each spatial regulator and then uniformly on the spatial families under study. The lower defect must hold for every centered gauge-invariant whole-slice function, including rare normalized ones. A few chosen readouts do not supply that condition.

The two sweep inequalities can be reconstructed directly. For an ordered update sweep, squared norm losses telescope. A particular update's rejected component can be affected later only by updates on at most 18 cofacial links. Cauchy–Schwarz and the reverse incidence count give the factor $18^2$ in

$$
\|G^{1/2}Dv\|^2\le18^2\langle v,(I-D^*D)v\rangle.
$$

Within each of the eight commuting classes, the product of conditional integrations is an orthogonal projection. The sum of its eight layer losses equals the total squared norm loss. Telescoping the changes of the vector and applying Cauchy–Schwarz over the eight layers gives

$$
\|Dv-v\|\le\sqrt{8\langle v,(I-S)v\rangle},\qquad S=D^*D.
$$

Neither argument uses a full sampler spectral gap. Positivity and gauge covariance keep the physical invariant subspace available throughout.

Set $t=\tau/a^2$, $\lambda=\delta/(2t)$, and $P=\mathbf1_{[0,\lambda]}(G)$. The assumed defect for a unit slice test implies

$$
\delta\le\langle f,(I-e^{-tG})f\rangle
\le t\lambda+\|(I-P)f\|^2.
$$

Thus $\|Pf\|\le\sqrt{1-\delta/2}$. With
$m=(1-\sqrt{1-\delta/2})/2$, this is $\|Pf\|\le1-2m$.
For a unit vector $v$ in the spectral range $[1-\epsilon,1]$ of $S$,

$$
\|(I-P)v\|
\le\|v-Dv\|+\lambda^{-1/2}\|G^{1/2}Dv\|
\le(\sqrt8+18/\sqrt\lambda)\sqrt\epsilon.
$$

The stated choice
$\epsilon=m^2\lambda/(18+\sqrt{8\lambda})^2$
makes this at most $m$. Splitting the pairing with $f$ at the two $G$ spectral ranges gives
$|\langle f,v\rangle|\le(1-2m)+m=1-m$.
Duality gives the claimed slice projection bound. In particular a slow bulk sweep vector is not forbidden; only its overlap with slice tests is restricted.

## 5. Chebyshev propagation and the physical constant

The denominator of the normalized Chebyshev filter is controlled by

$$
\operatorname{arcosh}\frac{1+\epsilon}{1-\epsilon}
=2\operatorname{artanh}\sqrt\epsilon\ge2\sqrt\epsilon.
$$

The low-interval bound $2e^{-2k\sqrt\epsilon}$ and the high-interval bound one follow. The chosen $\epsilon$ lies strictly between zero and one, so the filter is well defined.

One layer propagates support by at most one plaquette adjacency. Inactive updates can be moved to the beginning of their commuting layer and act as the identity; active updates cannot activate another update in that class. A degree-$k$ polynomial in $S$ propagates by at most $16k$ layers. Before that support reaches the other slice in either direction around the ring, self-adjoint conditional integrations can be removed from the pairing. This proves the local filter identity without a number-of-links prefactor.

Splitting into the two $S$ spectral intervals gives the absolute normalized correlation bound

$$
(1-m)^2+2e^{-2k\sqrt\epsilon}.
$$

With $k=\lceil\log(4/m)/(2\sqrt\epsilon)\rceil$, the second term is at most $m/2$. Their sum is at most $1-m/2$ because $0<m<1$. The choice $d=16k+2$ is even and strictly beyond the support radius. The temporal period is taken sufficiently long that the other direction also exceeds that radius, and then tends to infinity at fixed spatial regulator and fixed $a,d$.

Centering in the thermal measure and then passing to vacuum centering is valid for bounded slice tests. The finite-regulator positive vacuum is continuous with positive minimum, so bounded gauge-invariant multipliers times it are dense in the physical Hilbert space. The positive physical transfer then gives
$e^{-ad\Delta_{\rm phys}}\le1-m/2$.
The sampler time $\tau/a^2$ and physical transfer separation $ad$ are not identified; they are connected by this projection argument.

Finally,

$$
\lambda=\frac{\delta a^2}{2\tau},\qquad
\sqrt\epsilon=\frac{ma\sqrt{\delta/(2\tau)}}{18+\sqrt8\,a\sqrt{\delta/(2\tau)}},
$$

so ceiling errors vanish after multiplication by $a$, and

$$
ad\longrightarrow\frac{144\sqrt{2\tau/\delta}\log(4/m)}{m}.
$$

This reproduces the exact positive lower-limit constant printed in slice.md. The time-circumference-first order and uniformity of $\tau,\delta$ are essential. A continuum Hilbert-space construction and survival statement remain separate.

## 6. The finite network test and actual density normalization

At fixed spatial regulator and temporal period, the functions $v_i=h_i/\sqrt{\pi_T}$ are orthonormal in the actual slice $L^2$ space. Consequently their centered Gram matrix is exactly
$A_{ij}=\delta_{ij}-\overline{c_i}c_j$.
The cross-time matrix is positive Hermitian because it compresses a positive reversible sampler semigroup. The inequality $L\preceq(1-\delta)A$ is required on all coefficient vectors, including small-norm and rare-state combinations. Possible null directions of $A$ represent zero centered observables and cause no problem.

The raw Haar cutoff is the gauge-invariant span of all networks whose integer labels $2j$ are strictly below $n$ on every link. It is finite dimensional at fixed regulator and cutoff. The electric source uses $Q_{e,n}$ for labels at least $n$, so the convention matches exactly, with the representation dimension $n+1$ in its tail multiplier.

The single-link analytic-continuation estimate gives

$$
\|Q_{e,n}U\|
\le e^{3\beta(\cosh u-1)}
\frac{(n+1)\sinh u}{\sinh((n+1)u)}.
$$

Its exponent 3 consists of one temporal plaquette and four half-weight spatial plaquettes at the continued endpoint. The axis-averaged multiplier is the normalized character continuation. Positive-kernel domination bounds its operator norm on arbitrary input states; no analyticity of a general input vector is assumed.

Since the electric projections commute, $I-P_n\preceq\sum_eQ_{e,n}$. The operator union bound therefore has the factor $\sqrt{3N^3}$. For a unit vector in the physical subspace $H\le\Lambda$, the identity $\psi=Ue^{aH}\psi$ supplies the single factor $e^{a\Lambda}$ and yields exactly $\eta_n$ in finite-slice.md. The projections need not commute with the transfer.

At $u=1$, if $\beta\le B\log N$ and $a\Lambda$ is bounded, then for $n=\lceil C\log N\rceil$ the estimate is bounded by a constant times
$\log N\,N^{3/2+3B(\cosh1-1)-C}$.
Choosing $C$ sufficiently large makes it smaller than any prescribed positive constant tolerance. This is a constant-error low-energy overlap statement; it does not require an $o(a)$ operator approximation or assert practical tractability of the enormous finite matrix.

## 7. Long-period limits and the low-eigenfunction argument

At fixed regulator the normalized physical transfer is positive compact with a simple positive vacuum. Its thermal diagonal satisfies

$$
U^T(x,x)=\Omega(x)^2+\sum_{j\ge1}r_j^T|\psi_j(x)|^2,
\qquad
\sum_{j\ge1}r_j^T|\psi_j(x)|^2
\le r_1^{T-2}U^2(x,x).
$$

The continuous bounded squared-kernel diagonal and the trace tending to one give uniform convergence $\pi_T\to\Omega^2$. The vacuum's minimum is positive at fixed regulator, so the reciprocals of the square roots also converge uniformly. Every fixed finite network combination therefore has the stated uniform limit after density matching and centering.

The joint sampler limit is justified at fixed $a,N,t$, not uniformly in the refinement parameters. Starting from the $3N^3$ observed slice links, an ordered backward dependency chain of $j$ updates has at most 19 choices per step. Poisson factorial moments bound its probability by $3N^3(19t)^j/j!$, including repeated clocks. This tends to zero as $j$ increases with the regulator and sampler time fixed. A sufficiently long time circle contains the finite enlarged cylinder without wrapping; the initial equilibrium law on that cylinder has the usual vacuum limit. This establishes the claimed joint law limit on bounded tests, and hence the finite-matrix limit. Positivity and contraction of the slice compression pass to that limit.

For a putative first physical eigenfunction below $\Lambda$, let $f=\psi/\Omega$. It is centered and has norm one. Positive-eigenvalue transfer eigenfunctions are continuous, so $f$ is bounded at this fixed regulator. Put $g=(P_n\psi)/\Omega-\mathbb E[(P_n\psi)/\Omega]$. Orthogonal centering gives

$$
\|f-g\|\le\|(I-P_n)\psi\|\le\eta_n,
\qquad\|g\|\ge1-\eta_n.
$$

There is no factor two in this approximation error. The limiting matrix inequality applies to $g$. Since $0\preceq I-K\preceq I$,

$$
\|(I-K)^{1/2}f\|
\ge\sqrt\delta(1-\eta_n)-\eta_n.
$$

The displayed tolerance $\eta_n\le\sqrt\delta/[2(1+\sqrt\delta)]$ makes this at least $\sqrt\delta/2$, hence gives deficit at least $\delta/4$. As in the whole-slice criterion one may use $0<\delta\le1$ without loss. The weaker deficit $\delta/8$ permits passage back to sufficiently long finite circles with slack.

Although the original slice theorem is stated for every slice vector, its filter extraction for a proposed low physical eigenvalue only uses this particular test and its translate. The proof of the spectral projection overlap bound is vectorwise once its sampler deficit is known. Therefore the finite-network argument does not need to prove the whole-slice hypothesis on all vectors before excluding a low eigenfunction. Translation invariance supplies the same estimate at the other slice. If no positive eigenvalue lies below the prescribed cap, the cap itself is already a lower bound; otherwise the filter bound applies. This justifies taking the smaller of the cap and the stated physical lower constant with deficit $\delta/8$.

## 8. Conductance normalization and research consequence

For a reversible slice kernel write $Q(dx,dy)=\nu(dx)K(x,dy)$. If every set of mass at most one half has $Q(A,A^c)\ge h\nu(A)$, the constant $h^2/2$ in the Cheeger implication is correct. For a nonnegative $g$ supported on such a set, coarea gives

$$
\int|g(x)^2-g(y)^2|\,Q(dx,dy)\ge2h\|g\|_2^2.
$$

Cauchy–Schwarz bounds its square by
$2\mathcal E(g)\,4\|g\|_2^2$,
where $\mathcal E(g)=\langle g,(I-K)g\rangle$. Thus $\mathcal E(g)\ge(h^2/2)\|g\|^2$. Splitting a centered real function at a median into its positive and negative parts gives the full gap bound. For the converse, the centered indicator has squared norm $\nu(A)(1-\nu(A))$ and Dirichlet form $Q(A,A^c)$, so its exit probability is at least $\delta(1-\nu(A))\ge\delta/2$. The same proof applies in the gauge-invariant observation algebra.

The late response creates no conflict with PR72's sharp channel theorem. The density route is a sufficient condition that fails for this particular continuous-time midpoint channel; the TV constant remains valid, and its volume-sensitive strength is correctly illustrated by the bit example. The new finite-spin mixed-score theorem concerns static conditional tilted-Haar laws and is unaffected by sampler no-jump atoms.

The finite network criterion is a different sufficient route that retains the full physical low-energy sector with controlled approximation error. Its uniform lower matrix inequality is still unproved. It does not turn the previously controlled additive or separated-score classes into an invariant domain, and it supplies neither a continuum construction nor a Yang–Mills solution.
