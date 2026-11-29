# Exact-file review of the sampler-midpoint follow-up

**Research author:** Kirtus Justus, with disclosed ChatGPT assistance.  
**Reviewer:** /root/a4_response_continuation, internal same-model-family B4 specialist.  
**Date:** 29 November 2026.  
**Disposition:** all eight sections of the final manuscript pass this analytical review. One required distinction between a finite-regulator lower constant and its refinement limit was found and resolved. No required correction remains.

## 1. Exact final target and correction history

The final midpoint-slice-followup.md has **17,025 bytes**, SHA256 **1dc20262fe1c210e741a7e4ad008dc5d9850a0f19a725266be671bbbf3ecaa5e**, Git blob **db272e5ebb425270ff5a7dc97ae85b3392c46b49**. Every section and equation was read completely after the correction. An exact snapshot is retained under snapshots/midpoint-slice-followup-reviewed.md.

The first complete read concerned the 16,764-byte manuscript, SHA256 08783e34c2fc75f04b9402c735ede09321e7f8b8132549b3ee1eccf2aa6d88e3. Its §7 called $\min\{\Lambda,F(\delta/8,\tau)\}$ a regulator lower bound even though $F$ in (6.3) is the limit of the actual finite-regulator constant. The integer filter separation and positive finite-$a$ terms cannot be discarded before refinement.

The final version now states (7.3) explicitly as

$$
\liminf\Delta_{\rm phys}\ge\min\{\Lambda,F(\delta/8,\tau)\},
$$

and separately identifies the finite-$a$ filter value $-\log(1-m_8/2)/(a d_a)$. This resolves the issue. For the full gap at that regulator the energy-cap alternative gives the smaller of this value and $\Lambda$, whenever the matrix hypothesis and cutoff tolerance hold. The corrected limit follows by continuity of the minimum.

The source-first prerequisite audit is the adjacent audit.md, SHA256 697729ae6adf22d5dd70bf84e0b4ababa2ba37152603a8167d73d5aa1c879868. It completely reads the three selected G4 texts at 8a46ef96ad655247298ab70326f950236fda0aca, their contextual README and the freshly fetched electric-spin prerequisite. Its certification exclusions are preserved here. No Z4 numerical quantity or other newly added cubic/rectangle research is adopted as evidence.

## 2. Exact channel and invariant trace atoms

The midpoint identity is valid on the complete gauge-invariant slice sector. Stationarity and reversibility identify the backward half-channel with $P_{t/2}J$, and the Markov property gives conditional independence of the two endpoints. Thus
$K=J^*P_tJ=C^*C$.
The conditional variance identity follows from the law of total second moments:

$$
\mathbb E\operatorname{Var}_{q_X}(f)
=\|f\|_{L^2(\pi)}^2-\|Cf\|_{L^2(\mu)}^2.
$$

It applies to complex functions with the usual absolute-square variance, or by separating real and imaginary parts. For indicators the unnormalized one-way flux is exactly $\mathbb E[q_X(A)(1-q_X(A))]$. The sharp PR72 total-variation estimate consequently gives the stated defect $1-2\varepsilon$, with no extra graph error or volume factor.

Four distinct rate-one clocks over a half-time $t/2$ give the no-ring probability $e^{-2t}$. On that event the invariant plaquette trace is unchanged regardless of all other update outcomes. Its equilibrium distribution is nonatomic. In the present SU(2) setting this follows directly from Haar's continuous real-coordinate law and equivalence of the finite Wilson measure to Haar; the source's analytic level-set argument is also valid for a nonconstant analytic action trace.

A common reference has at most countably many trace atoms, which almost every midpoint avoids. The resulting conditional singular component excludes even absolute continuity with respect to a common reference, and therefore excludes the bilateral density hypothesis. This concerns the sampler midpoint. It does not contradict the conditional density theorem as an implication or the static tilted-Haar laws used by the mixed-score theorem.

## 3. The new Wilson packing bound

The proposition's quantifiers are correct: for **each fixed** common reference, the claimed lower bound holds for almost every midpoint, with a reference-dependent null set. A common null set simultaneously valid for all possible references is neither claimed nor needed.

The equality sets used in the proof are Borel because the traces are continuous. Fubini gives, for each selected face,

$$
\int\lambda\{y:W_i(y)=W_i(X)\}\,\mu(dX)=0.
$$

This uses only the individual nonatomic equilibrium trace distribution, not independence of the midpoint traces. The finite union $A_X$ therefore has zero reference mass for almost every midpoint.

Given the midpoint, future Poisson clocks are independent of it. Pairwise disjoint face-edge sets give independent no-ring events, each with probability $p=e^{-2t}$. If any such event occurs, the endpoint lies in $A_X$. Hence

$$
q_X(A_X)\ge1-(1-p)^M,
\qquad
\operatorname{TV}(q_X,\lambda)\ge1-(1-e^{-2t})^M.
$$

The dependence of Wilson fields and the state-dependent heat-bath draw kernels do not interfere with this clock event. Shared vertices are harmless because the clocks are attached to links.

The checkerboard count is exact. In the 12-plane, a direction-1 link is incident to faces whose bases differ by one step in direction 2, while a direction-2 link is incident to bases differing in direction 1. Their base parities are opposite. Selecting the even faces therefore includes each such link in exactly one selected face. Repeating at every third coordinate gives $M=N_1N_2N_3/2$. The nondegenerate even-period condition prevents an identification from spoiling the elementary four-edge description.

The fixed-regulator volume consequence is valid even when the reference changes with the volume: the same lower bound holds for every possible reference at each volume. It tends to one as $M\to\infty$ for finite fixed $t$. The exponential lower estimate and necessary condition

$$
1-(1-e^{-2t})^M\ge1-e^{-Me^{-2t}},\qquad
Me^{-2t}\le-\log(1-\varepsilon)
$$

have the correct inequality directions. The necessary condition is not asserted sufficient.

At fixed physical spatial volume, $M=O(a^{-3})$ and $t=\tau/a^2$, so $Me^{-2t}\to0$. The union bound also bounds the displayed floor above by that product, proving that this particular floor tends to zero. Conversely a joint sequence with the product tending to infinity has floor tending to one. The manuscript distinguishes these orders of limits correctly and does not turn a common-reference obstruction into a sampler or physical gap upper bound.

## 4. Coarea normalization and the stronger Cheeger value

With the symmetric stationary measure $Q(dx,dy)=\pi(dx)K(x,dy)$, the Dirichlet form is half the integral of the squared difference. Layer cake for a nonnegative function supported on mass at most one half gives

$$
\int|g(x)^2-g(y)^2|dQ\ge2h\|g\|^2.
$$

The two factors in Cauchy–Schwarz are exactly

$$
\int(g(x)-g(y))^2dQ=2\mathcal E(g),\qquad
\int(g(x)+g(y))^2dQ=4\|g\|^2-2\mathcal E(g).
$$

Thus the source's factors of two are correct. Dropping the subtraction gives $\mathcal E(g)\ge(h^2/2)\|g\|^2$. Retaining it yields $h^2\le e(2-e)$ for $e=\mathcal E(g)/\|g\|^2$, hence the lower root $e\ge1-\sqrt{1-h^2}$. Splitting a real centered function at a median, then using truncation and complexification as needed, proves both stated full-sector bounds.

Conversely, the centered indicator has variance $\pi(A)(1-\pi(A))$ and Dirichlet form $Q(A,A^c)$, so a deficit $\delta$ implies exit probability at least $\delta/2$ for the prescribed sets. The packing sets do not contradict this: each fixed $A_X$ is equilibrium-null and is not a positive-mass set in the conductance infimum. The fact that the TV witness may depend on the conditioned midpoint is also retained explicitly.

## 5. Whole-slice filter and physical extraction

The source's overlap and layer estimates were rederived in the prerequisite audit. The factor $18^2$ comes from the two noncommutation incidences in the norm-loss telescope; the factor eight comes from the number of orthogonal commuting layers. Neither requires a bulk sampler gap.

The slice deficit at sampler time $t$ implies at most $1-\delta/2$ squared spectral mass below $\lambda=\delta/(2t)$ for each unit tested vector. A vector in the upper $S=D^*D$ interval is within $m$ of the low-$G$ subspace after the stated choice of $\epsilon$. Pairing the two decompositions gives the bound $1-m$ by duality. This is vectorwise and will also be available for the individual low physical eigenfunction in §7.

The normalized Chebyshev filter has the claimed bounds because its denominator exponent is $2\operatorname{artanh}\sqrt\epsilon\ge2\sqrt\epsilon$. At degree $k$ the dependency radius is at most $16k$ layers. The even separation $d=16k+2$, with a sufficiently long ring in both directions, permits the exact pairing identity. Splitting the spectral intervals gives $(1-m)^2+2e^{-2k\sqrt\epsilon}$; the selected ceiling makes the second term at most $m/2$, leaving the stated slack.

Thermal centering is passed to vacuum centering at fixed spatial regulator and fixed separation before refinement. The positive continuous vacuum permits the dense multiplier identification with the physical Hilbert space. The normalized physical transfer and its spectral theorem then yield the exact finite-regulator constant $-\log(1-m/2)/(ad)$.

Substituting $\lambda=\delta a^2/(2\tau)$ gives

$$
ad\to144\sqrt{2\tau/\delta}\,\log(4/m)/m.
$$

The printed function $F(\delta,\tau)$ is therefore the correct refinement lower limit. The whole-slice assumption must remain uniform on sufficiently long temporal circles and on the spatial family; the proof does not supply that missing Wilson estimate.

## 6. Finite-network implication and the resolved limit distinction

The actual-density normalization is exact. $h_i/\sqrt{\pi_T}$ is an orthonormal family in the true thermal slice space, and centering produces the displayed matrix $A$. The cross-time matrix $L$ is positive Hermitian. Its full quadratic-form comparison is stronger than separate diagonal autocorrelation checks and correctly includes rare or nearly null centered combinations.

The electric cutoff convention matches the pinned prerequisite: every retained label is $2j<n$, and the upper tail starts at $n$. The sharper single-link operator estimate has multiplier $\sinh((n+1)u)/[(n+1)\sinh u]$ and boundary cost $3\beta(\cosh u-1)$. Commuting electric projections give the square-root link-count factor, and the low-energy representation $\psi=Ue^{aH}\psi$ gives one factor $e^{a\Lambda}$. This reproduces (7.2) on the whole low-energy subspace, without commuting the cutoff with the transfer.

For $u=1$, $\beta\le b\log N$ and $n=\lceil C\log N\rceil$, the error is at most a constant times $\log N$ times $N^{3/2+3b(\cosh1-1)-C}$ when $a\Lambda$ is bounded. The strict inequality on $C$ with a positive margin therefore makes the error tend to zero. No claim about matrix computational cost follows.

At fixed regulator the thermal diagonal remainder is uniformly bounded by $r_1^{T-2}U^2(x,x)$, and the trace tends to one. Hence $\pi_T\to\Omega^2$ uniformly; positivity of the vacuum controls the reciprocal square roots. The local graphical construction bounds the probability of a long backward influence chain by $3N^3(19t)^j/j!$. Both arguments are used with $a,N,t$ fixed before sending the time circumference to infinity. They justify convergence of the finite network combinations and their sampler matrix entries without interchanging refinement and thermal limits.

For a putative low eigenfunction, division by $\Omega$ turns its raw-Haar cutoff error into the vacuum weighted $L^2$ error. Applying the orthogonal centering projection contracts that error, so it is $\eta_n$, not $2\eta_n$. The triangle inequality for $(I-K)^{1/2}$ then gives

$$
\|(I-K)^{1/2}f\|
\ge\sqrt\delta(1-\eta_n)-\eta_n.
$$

The tolerance in the text gives a squared deficit at least $\delta/4$. Choosing $\delta/8$ for the finite-circle extraction leaves positive slack. The filter proof uses only this eigenfunction-derived test and its translate. It therefore applies even though the finite network condition has not first been promoted to a full-slice inequality on every vector.

If the first positive physical energy is at least $\Lambda$, the cap already supplies the lower bound. Otherwise the eigenfunction argument gives the finite-$a$ filter constant. Consequently the finite-regulator conclusion is the minimum with that actual constant; after refinement its lower limit is the displayed $\min\{\Lambda,F(\delta/8,\tau)\}$. The final manuscript states this order correctly. Its earlier replacement of the finite constant by the limiting $F$ was the only required correction identified in this review.

## 7. Scope and retained limitations

The final manuscript preserves the original localization pin and treats this as a separate three-source late intake. Its midpoint and finite-sector analysis neither certifies Z4 numerical work nor adopts the new cubic-response package. The physical matrix inequality, conductance lower bound and complete operator deficit remain open sufficient inputs. No all-state Wilson lower bound, continuum construction or Yang–Mills solution is inferred.

The late-follow-up paragraph and correction-history sentence of the root README were inspected as a bounded consistency check at 7,852 bytes, SHA256 afbdae48e729b1a41905aa7514f2f504994bd64be2ed5537dadcc8a18101648c. They retain the fixed-volume versus arbitrary-volume distinction and explicitly record the finite-regulator/limit correction. This is not a fresh complete review of that README's other sections.

All target and prerequisite mathematical work in this review was analytical. Mechanical reading, copying and hashing preserve the exact-file boundary. No scientific control, formal build, external model, external comment, target edit or peer-branch modification was performed.
