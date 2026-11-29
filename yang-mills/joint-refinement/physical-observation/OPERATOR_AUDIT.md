# Conditional graph transfer, growing resolution and physical survival

**Research author:** Kirtus Justus, with disclosed ChatGPT assistance as Director A4. Analytical operator audit, 29 November 2026.

This is a source-first, same-model-family internal review. It is not an external certification, a numerical audit, or a Yang–Mills gap result. The immutable source identities and exact reading scopes are in [sources.json](sources.json). The new analytical consequence is [BARE_GRAPH_RESOLUTION.md](BARE_GRAPH_RESOLUTION.md).

## 1. Findings and source boundaries

The reviewed mathematical claims of B4 and G4 survive the challenges described below. In particular, **B4's one-step tower argument is a valid improvement over A4's earlier large-lag sufficient estimate**. The sharp conditional constants also improve that estimate. These improvements should be adopted without retaining an unnecessary lag penalty.

The main new consequence established in this unit is an explicit growing-grid gate. On a fixed physical cubic torus, the complete gauge-invariant algebra of bare coarse edge products cannot approximate any bounded-physical-energy unit state if its mesh is too coarse. Under logarithmic bare coupling, fixed nonzero overlap requires the necessary scale

$$
\ell=O\!\left(a[\log(1/a)]^2\right).
$$

This conclusion includes arbitrary square-integrable functions of the entire graph, not only selected characters or uniformly bounded observations. The constants are proved uniform in the growing edge count. It is a restriction on an observation algebra; it neither excludes low-energy states from the complete theory nor constructs one.

| Source | Immutable pin | Reading and disposition |
|---|---|---|
| B4 `conditional-transfer.md` and its `README.md` | `f342b3d8904be0bea5a3ec1e04bf392dd3401ec0` | Complete text read; sharp conditional estimates, tower step, joint projection geometry and finite-state example analytically rederived. No mathematical defect found. |
| B4 `joint-score-threshold.md` | `f23da31a84331b387f042dce5cc876953b1f0b8e` | Complete text read; abstract threshold, compression and count estimates rederived. Its three Wilson score-construction inputs remain imported hypotheses in this child's review. |
| G4 `graph.md`, `smearing.md`, `tube.md` | `c801cc963fee933e28866ec2bc3aa66c79c7d0b6` | Complete mathematical text read and challenged, including joint laws, smoothing geometry, tube Hessian, rare exteriors, and orders of limits. No defect found within the stated regimes. |
| G4 `directors.md`, `static.md` | Same G4 pin | Complete text read. Joint-score orthogonality and the one-link Fisher/charged-transfer prerequisites checked. A historical numerical paragraph in `directors.md` was unused and unverified. |
| G4 `pressure.md` | Same G4 pin | Exact bytes match the previously fully audited mathematical prerequisite. That analytical review is carried forward by identity, not repeated or replaced by a reported check. |
| A4 `GRAPH_CONDITIONAL_TRANSFER.md` | `c85cb26051e63abd1552a738bb1ac7d2f1721811` | Complete text read as the comparison target. Its extra lag term is unnecessary under the stronger exterior-measurability hypothesis used here. |
| G4 `all-times.md` | `a2f669e9ea7b9f9b0cddc9ef6156551b4dce81a8` | Complete mathematical text read for the separate exact-kernel cross-review. Fixed-regulator completeness and the late-time ratio criterion are retained. |

The original proofs constructing the scalar, coarse-function and all-group Wilson score sectors were not independently reopened by this child in this unit. The sharp abstract result applies if their stated projection inequalities and their common actual coarse embedding hold. This qualification is distinct from finding an error in those earlier sources. The parent has a separate source-review lane.

## 2. B4's sharp conditional channel estimates

Let $C:L^2(p)\to L^2(\pi)$ be conditional expectation from the observation to its exterior, and let $C_0$ denote the restriction to centered inputs. The relevant positive self-adjoint Markov operator is $K=C^*C$.

### 2.1 From row variation to the Hilbert-space norm

If the Dobrushin row diameter of $K$ is at most $b<1$, then for bounded centered real $f$, oscillation contraction gives

$$
\|K^n f\|_\infty\le b^n\operatorname{osc}(f),
\qquad
\langle f,K^n f\rangle
\le \|f\|_1\operatorname{osc}(f)b^n.
$$

The scalar spectral measure is positive and supported in $[0,1]$. Any mass above $b$ contradicts this inequality as $n\to\infty$. Density of bounded centered functions, followed by complexification, proves $\|C_0\|^2\le b$. The zero-diameter case follows directly. This avoids assuming a pointwise lower bound on the actual observation marginal.

If all exterior conditional laws are within total variation $\epsilon$ of one common law, the rows of $K$ are mixtures of those laws. Their diameter is at most $\min(1,2\epsilon)$, giving

$$
\|C_0\|\le\sqrt{\min(1,2\epsilon)}.
$$

The source's rare three-point observation example attains $\sqrt{2\epsilon}$ for $\epsilon\le1/2$, and the cap at one is attainable. The example uses the actual marginal in the input norm, so this is not an artefact of substituting the reference law for the physical law.

### 2.2 The density hypothesis is stronger

If every conditional density relative to one probability measure lies in $[1-\epsilon,1+\epsilon]$, then the forward row diameter is at most $\epsilon$. For two observations, the posterior exterior laws are related by a normalized tilt whose ratio lies in $[R^{-1},R]$, with $R=(1+\epsilon)/(1-\epsilon)$.

For a positive tilt $g\in[m,M]$, its normalized total-variation displacement is at most

$$
\frac{\sqrt M-\sqrt m}{\sqrt M+\sqrt m}.
$$

This follows by bounding the positive part of the affine difference by the chord on $[m,M]$, then maximizing at mean $\sqrt{mM}$. It gives posterior diameter at most $\epsilon$, so composition has diameter at most $\epsilon^2$ and

$$
\|C_0\|\le\epsilon.
$$

The two-sign density $1+\epsilon\xi z$ attains the result. The common almost-everywhere representative used in the proof is legitimate by Fubini. Neither sharp estimate requires bounded inputs once the operator inequality is obtained.

### 2.3 The next-slice tower removes A4's lag term

For a graph observation on slice zero, the full unselected spacetime exterior contains slice one. Reversibility identifies the backward conditional operator with the positive vacuum transfer $U$. Consequently

$$
U(f\circ Z)(X_1)=\mathbb E\!\left[\mathbb E[f\circ Z\mid\mathrm{exterior}]\mid X_1\right].
$$

Both conditional expectations are contractions, hence $\|UG\|\le\|C_0\|$, and $\|U^kG\|\le\|UG\|$ for every $k\ge1$. There is no extra inverse-square-root lag contribution. One cannot replace this conclusion by $\|U^kG\|\le\|UG\|^k$ without an invariant-subspace argument, which is not assumed.

Spectral calculus then gives $\|E_\Lambda G\|\le e^{a\Lambda}\|UG\|$. For lags at least two, the graph autocorrelation has the corresponding squared bound by sandwiching with $Uf$. A mean-one source of second moment $M$ changes a normalized graph observation by at most $\sqrt{M-1}\|UG\|$. Such source-cost lower bounds are necessary conditions, not attainability statements.

The pointwise product-density estimate $(1+\epsilon_{\rm edge})^m-1$ in the B4 application is valid, including its lower-tail counterpart. It can be weaker than the square-root-in-$m$ Hellinger estimate already available in G4. The propositions address different hypotheses; no contradiction follows.

## 3. B4's joint score and graph removal

The abstract score threshold proof is sound. If $P_i\le Q$ and $P_i\le K_i(I-U)$, define $F=\sum_iP_i$, $\Gamma=\sum_iK_i$, and $P_\theta=\mathbf1_{[\theta,\infty)}(F)$. Then

$$
\theta P_\theta\le F\le\Gamma(I-U).
$$

The thresholded sector is therefore controlled with constant $\Gamma/\theta$. Removing the entire span without a positive frame threshold is a different operation; small frame eigenvalues can invalidate such an extrapolation. The proof correctly retains this distinction.

The compression comparison does not need the removed projection to commute with $U$. For a unit vector $u$ in a leading $j$-dimensional eigenspace of $U$, put $q=\|Pu\|^2$. If $F_j$ projects onto that eigenspace, then

$$
\langle u,F_jPu\rangle=q,
\qquad \|F_jPu\|^2\ge q^2.
$$

The normalized projected vector $(I-P)u/\sqrt{1-q}$ has mass outside $F_j$ at most $q$. When $q\le\eta<1$, the projected trial space retains its dimension. Min–max yields

$$
x_j^k(1-\eta)\le\lambda_j\!\left((I-P)U^k(I-P)\right)\le x_j^k.
$$

Multiplicity and the vacuum can be handled as in the source. The retained spectrum is compared at the same ordered index, not merely by one chosen Rayleigh quotient.

For a score sector $S$ and a graph sector $G$, the essential orthogonality is $S\le I-JJ^*$, $G\le JJ^*$ for the **same actual induced coarse embedding** $J$. With $SG=0$, a score constant $K_s$ and graph one-step bound $g$ give

$$
\eta_j=K_s(1-x_j)+g^2/x_j^2.
$$

This is the quantity controlling the projection loss. On a fixed physical band, and with $\eta_\Lambda\le1/2$, the source's energy comparison

$$
E_j\le E_j^{R}\le
\left(1+\frac{2K_s}{k}\right)E_j+
\frac{2g^2e^{2a\Lambda}}{ka}
$$

follows from $-\log(1-\eta)\le2\eta$. The score error is relative to energy; the graph contribution is an absolute shift. The count comparison and retained-gap criterion follow from this same ordered-index statement. They still require an actual lower bound for the retained gap. The abstract theorem does not provide one.

The threshold source's semigroup calculation correctly separates the controlled score part from the unresolved retained-complement part. No positive term is silently discarded in the direction needed for a gap certificate.

### A positive-time counterexample to a relative graph error

The four-state example in B4 is a valid obstruction to treating graph removal as a uniformly relative energy perturbation. In its notation, $U=\Pi+\lambda|\xi\rangle\langle\xi|$, while the graph projection captures a fraction $2\epsilon$ of $\xi$. Removing the graph changes the retained transfer eigenvalue to $\lambda^k(1-2\epsilon)$. The added deficit divided by the original deficit diverges when $1-\lambda\ll\epsilon$.

The positive-spectrum regularization $U_\zeta=\zeta I+(1-\zeta)U$ is also valid. Its nontrivial eigenvalues are $\vartheta=\zeta+(1-\zeta)\lambda$ and $\zeta$. Every real positive power has a nonnegative Markov kernel, because its three terms can be arranged as the diagonal contribution, the constant $1-\zeta^s$, and $(\vartheta^s-\zeta^s)\xi\xi'$, whose off-diagonal minimum is $1-\vartheta^s\ge0$. Thus the example is not dependent on a zero-eigenvalue obstruction or on discrete time alone. It remains an abstract finite-state comparison, not a Wilson counterexample.

## 4. G4's bare-graph theorem

### 4.1 One-link input and uniform Peter–Weyl tail

The general one-link Fisher argument in `static.md` is sufficient for the graph proof. For $p\propto e^{\beta\psi}$, where $\psi$ is the sum of at most six normalized action traces,

$$
I=\int|\nabla\log p|^2p
=-\mathbb E\Delta\log p
=\beta C_R\mathbb E\psi\le6\beta C_R.
$$

For a real matrix coefficient attaining the norm of a representation average, the pointwise bound $|\nabla f|^2\le C_\pi(1-f^2)$ follows by projecting the fixed vector onto the real orthogonal complement of the representation vector and using the Casimir sum. Integration by parts and Cauchy–Schwarz give

$$
\|\widehat p(\pi)\|\le
\left(1+\frac{C_\pi}{6\beta C_R}\right)^{-1/2}.
$$

This is uniform in noncentral staples. Translations and inversions preserve the required Fourier norm. Peter–Weyl summation of products of selected independent factors therefore supplies a complete edge-density estimate. Splitting the exponent reserves a summable compact-Laplacian tail and an exponential factor in the selected-link count divided by $\beta$. No perturbative replacement of the exterior law is involved.

### 4.2 Complete conditional laws, including rare inputs

For the source's separated rectilinear graphs, the omitted endpoint links and minimum separation prevent any plaquette from containing two selected links. Conditioning on all remaining spacetime links gives independence of the selected variables and of the coarse words. The resulting law is a joint product law **conditional on the actual exterior**. It is not an unconditional product claim.

If each edge density is within $\epsilon$ of Haar in supremum norm, Hellinger affinity tensorization gives joint Hellinger distance at most $\sqrt m\epsilon$. Convexity gives the same bound for the actual marginal. For a marginal-centered input, factoring the density difference through square roots gives

$$
|\mathbb E[f\mid\xi]|^2
\le 2H_2(p_\xi,p)^2\int|f|^2(p_\xi+p).
$$

Averaging over $\xi$ yields the source's $4\sqrt m\epsilon$ operator bound. It remains valid for every finite-variance input and hence covers rare observations with no uniform supremum bound. Marginal closeness alone would not have sufficed, but that is not the hypothesis used here.

Gauge averaging preserves tensor sectors centered on exactly a specified edge support. Distinct supports remain orthogonal. A support with a leaf vanishes after integrating the gauge variable at that leaf. Every surviving connected component has at least the graph's girth many edges. Bounded-degree connected-support counting then yields the exponential-of-a-connected-sum bound in `graph.md`. These are exact finite-graph statements.

### 4.3 The growing-grid extension is proved, not assumed

The new companion fixes a complete cubic coarse grid with $q\mid N$, $q\ge4$, $N/q\ge4$, and selects the $q-2$ interior fine links on every stored coarse edge. A modular-coordinate proof excludes two selected links in one plaquette even at shared endpoints and periodic seams. This gives a lower selected count on **every** edge and constants independent of the growing edge count $m=3(N/q)^3$.

In the quaternion normalization the explicit one-edge estimate is

$$
\epsilon\le A_0e^{-c_0(q-2)/\beta},\qquad
c_0=\tfrac14\log(7/6),\qquad q-2\ge8\beta.
$$

The finite constant $A_0$ is a convergent symbolic series, not a numerical estimate. A connected-support count with a fixed degree-six constant gives a gauge-invariant improvement controlled by $m\epsilon^8$. Combining the one-step transfer bound with a physical spectral band proves the resolution condition stated in §1. The derivation explicitly checks separation, shared vertices, selected-edge independence, the complete joint law, and growing counts before taking the limit.

### 4.4 Projective Haar and the physical scope

For fixed admissible finite spacetime graphs, the conditional law tends to independent Haar edge variables. These finite distributions are consistent under subdivision, reversal and deletion. The compact projective construction supplies a probability law on a countable nested family; for strict positive-time cylinders and their reflected copies, the disjoint edge coordinates give a one-dimensional Osterwalder–Schrader quotient. Additional time-zero Haar fluctuations do not turn the instant projection into a strongly continuous physical semigroup.

The primary background checked here is Ashtekar and Lewandowski, [*Projective Techniques and Functional Integration*](https://arxiv.org/pdf/gr-qc/9411046), specifically the independent finite-coordinate description in §3.1 and induced Haar construction in §3.3. That paper supplies projective-measure background. The Wilson convergence and the restricted reflected-cylinder conclusion must be established by the present hypotheses; they are not imported from the paper. The conclusion concerns these bare graph observations and does not identify a nontrivial continuum Yang–Mills theory.

## 5. G4's two smoothing regimes

### 5.1 The common convolution lemma

The source uses a translated Haar-ball minorant of mass $w$ and radius $h$. Centrality of the ball permits its convolution factor to pass the interposed translations. The Fourier estimates for a small ball give a uniform nontrivial-mode contraction $1-ch^2$, while the density prefactor is of order $h^{-3/2}$. A binomial count of available ball factors yields

$$
\operatorname{TV}\le e^{-ckw}
+C h^{-3/2}e^{-ckwh^2}.
$$

The small, intermediate and large representation-frequency ranges must all be considered; the proof does so. The independent pivot count is essential. The conditional-channel consequence stated in G4 is valid, although B4's sharp total-variation constant can improve its numerical prefactor.

### 5.2 Spatial Wilson flow

At a finite regulator, spatial Wilson flow is a smooth diffeomorphism on the compact one-slice link manifold. Pulling back the conditional density includes both the transformed Wilson action and the backward-flow Jacobian. The proof retains this determinant term. Finite-range variational equations give a spatial derivative tail with size $e^{Cs-cd}$, uniformly in lattice volume.

The transformed log density has a coordinate Lipschitz bound of order $(1+\beta)e^{Cs}$. The two-coordinate finite difference is controlled by reserving part of the exponential spatial decay. Selecting pivots at distance

$$
D=A\{\log P+s+\log(2+\beta)\}
$$

makes the accumulated anchored-product error small. The factor count is of order $P/D$. Each anchored one-link density has a ball minorant from its Lipschitz bound and the fact that its maximum is at least one. In the stated regime $s=o(\log P)$, the loss in the ball size is subpolynomial in $P$, so the convolution mixing term vanishes.

This argument does not cover a fixed physical flow radius, whose lattice flow time is of order $a^{-2}$. That limit is not silently substituted into the displayed regime. The separate root kernel-composition result covers its particular normalized full-array kernel at such flow times; it does not extend this conditional bare-graph theorem to all flowed observables.

### 5.3 Repeated APE steps

The private-coordinate geometry is the critical point. A raw parallel link at transverse distance $t$ from a target after $t$ APE steps can reach it only by the unique sequence of outward parallel staples: every dependency hop has displacement at most one, and attaining the maximal transverse displacement consumes every hop. The corner trimming excludes every other loop output, including omitted corner factors, from that private coordinate's dependence cone. Distinct private links are selected with no common elementary plaquette.

Conditional on the remaining raw Wilson links, the target outputs are therefore independent functions of private coordinates. Each private-coordinate map is a composition, up to Haar isometries, of $z\mapsto(c+z)/|c+z|$, with uniformly bounded $|c|$ for fixed positive APE parameter. Singular sets and zero-Jacobian sets have Haar measure zero. The local inverse argument gives a ball-radius recursion bounded below by $r\mapsto cr^8$, with a corresponding density loss $\lambda\mapsto c\lambda r^6$. It keeps sufficient lower mass through the stated number of steps.

Starting from the actual one-link Wilson cap yields the source's lower minorant of exponential size $\exp[-C8^t\log(2+\beta)]$. The condition $8^t\log(2+\beta)=o(\log P)$ is therefore enough for mixing with order-$P$ independent pivots. No fixed physical smoothing-radius conclusion follows from this limited step regime.

## 6. G4's tube coefficient and static-charge consequence

The tube proof conditions on an exterior and retains a finite transverse Dirichlet cross-section. Separate axial layers contain disjoint active variables and no common active plaquette. Each layer contains precisely one used loop link after the stated corner trimming and side-separation conditions. The original exterior law is retained.

At identity exterior, the finite-layer potential has a unique maximum and Hessian $L_D\otimes I_3$. The central-link covariance is $G_D(0,0)I_3/\beta$ to leading order. At fixed transverse radius, compactness away from the minimum and the positive Hessian give a single local branch and uniform Laplace moments for sufficiently good exteriors.

The norm calculation correctly uses an independent duplicate:

$$
1-\|Mv\|^2
=\tfrac12\mathbb E\|\pi(q_0)v-\pi(q'_0)v\|^2.
$$

This removes a possible phase or mean-drift error. With the source's quaternion Casimir convention, it gives

$$
\beta(1-s_i(M))\longrightarrow \tfrac12 C_lG_D(0,0).
$$

The factor one half, the three colour components and the distinction between singular values and trace were independently checked. The representation label is fixed; no uniform high-spin limit is proved by this calculation.

The good-exterior event is measurable in the exterior. A flat actual finite patch supplies an admissible endpoint-frame choice, so a bad exterior forces at least one actual rough plaquette. The pressure estimate bounds many bad layers with no independence assumption on their indicators. The union contains only order-many faces, with bounded multiplicity. On the complement, ordered matrix products contract by their norms even when the factors do not commute.

The required order is refinement at fixed transverse radius and fixed tolerances, then tolerance removal, then radius growth. The Dirichlet Green functions increase to the finite three-dimensional value by the killed-random-walk representation; integrability of the defining Fourier integral near zero supplies finiteness. The numerical approximations displayed in the source were not used or checked.

At the crossover where selected count divided by $\beta$ tends to a finite constant, the probability of any bad fixed-radius layer vanishes, and upper and lower singular-value bounds squeeze the ordered conditional product. This still does not identify the trace: a nontrivial rotation can cancel it. The source explicitly keeps that distinction.

The separated-loop implication is a necessary lower size for a multiplicative counterterm if a specified normalized difference is to remain nonzero. It gives neither the sign nor a matching asymptotic. Repeated-edge fusion channels are outside the simple-loop geometry and are not covered.

The static-charge argument uses a positive transfer in the charged physical sector. Its Polyakov-character ratio is a ratio of traces with the representation dimensions included. Sending temporal period to infinity first removes the finite dimension factors and the exponentially rare exterior cost per period. With separated sites, the fixed-radius tubes can be made disjoint. The resulting energy bound concerns bare static self-energy, not the neutral vacuum gap or confinement.

## 7. Complete-kernel and conditional-leakage cross-reviews

The parent theorem [GAUGE_KERNEL_ATTENUATION.md](GAUGE_KERNEL_ATTENUATION.md) was read in full at its final SHA-256 `e51d5b5489a21186c053b0658d3c4554bd3a548762ebf6b5e72f76d780e2cc53`. The separate receipt [kernel cross-review gate](VERIFICATION.md#review-gates) records the exact cycle integral, the degree-four lower bound, the actual Wilson variance floor, the preprocessing corollary and the RKHS norm cost. No mathematical correction remains. It proves amplitude attenuation for the prescribed normalized complete kernel; it does not determine the variance-normalized spectral law.

The other child theorem [THREE_LINK_CONDITIONAL_LEAKAGE.md](THREE_LINK_CONDITIONAL_LEAKAGE.md) was read in full at SHA-256 `89237b8e7b54db35d51ae24fc42b454779ccfe5417277098ffdeb14127c69642`. The separate receipt [three-link cross-review gate](VERIFICATION.md#review-gates) verifies its actual conditional Wilson density, exact orthogonal witness, controlled L2 limit and constant $85/(531\sqrt2)$. The conclusion is confined to the specified three-link stochastic generator and conditional norm. No full-cube or physical Euclidean transfer conclusion is obtained by enlarging the update set.

These results address different obstructions. A bare graph can miss every fixed physical band; a complete kernel can assign vanishing total amplitude while still seeing every finite-regulator eigenstate; and an additive plaquette approximation can leak by an order-one amount in its own normalized conditional example. None alone supplies an actual low-energy continuum Wilson state.

## 8. Execution, exposure and certification limits

No scientific program, numerical experiment, control file, numerical array, formal build or Qwen research prompt was run or used. File serialization, exact hashes and metadata are source bookkeeping only. No public repository write was made by this child.

The following displayed material was unused and unverified: author-reported numerical/check-byte prose in B4's README, decimal approximations in the opening of G4's tube note, and the historical Z4 numerical paragraph encountered while reading `directors.md`. No linked controls or measurement files were opened. A workspace filename inventory also displayed runtime filenames without their contents; it supplied no mathematical evidence. Parent and child analytical notes are arguments to check, not certificates.

The review accepts the primary Wilson transfer and pressure prerequisites only to the exact extent recorded in the ledger. The threshold theorem's three earlier score-construction proofs are not newly certified here. The primary projective-measure paper was read in the named sections only. Mathematical formulas were rederived analytically; hash agreement establishes source identity, not correctness.

The remaining disproof obligation is still constructive: a family of physical states with controlled small physical energy and nonzero continuum weight under an explicit identification. The new resolution theorem narrows which bare observation algebras could provide such states. It leaves the full Yang–Mills existence and mass-gap questions open.
