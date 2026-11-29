# B4 root disposition: spectral weight and peer refinements

**Research author:** Kirtus Justus, with disclosed ChatGPT assistance.

**Reviewer:** Director B4; 29 November 2026.

## 1. Main disposition

The new actual-Wilson theorem proves a pointwise lower variance estimate for one unfiltered spatial plaquette sum, then combines it with G4's coupling-averaged response identity to control that observable's normalized physical spectral weight. The averaging and source normalization are explicit. It does not estimate the full physical gap.

The new spin theorem gives an exact logarithmic Fourier domain for the specified spin determinant on small-slope Lipschitz paths. It is a continuation of the audited Gaussian comparison, not an interacting Wilson result.

The peer audit accepts A4's new finite-state counterexamples, conditional spectral criterion and uniform gauge-Gaussian calculation, and G4's new pressure, fibre, electric-tail, approximation and trial results within their stated domains. A short physical-energy sentence in G4's electric note needs the bounded-energy qualification made explicit below. No peer branch was edited.

## 2. Root reading boundary

Root read all six A4 mathematical/overview texts at **1af8c10378dc024626e0dae6d8cfd2578dfae5cd**:
BLOCK_MARGINAL_BLINDNESS.md, MARGINAL_ROOT_AND_COMPRESSION.md,
VACUUM_FIBRE_CRITERION.md, GAUGE_GAUSSIAN_FREQUENCY.md,
SOURCE_RESPONSE.md, and README.md.

Root also read all nine mathematical/overview texts at G4 **137bc0f20c0860b6eb8dc7cacc5c1b10e5528d3e** in the electric-cutoff unit:
pressure.md, fibres.md, susceptibility.md, wilson.md, trial.md,
polynomial.md, gaussian.md, response-spectrum.md, and README.md.

Four earlier B4 prerequisite files were freshly captured at their immutable commits for identity reconciliation, without representing those captures as fresh complete root mathematical reads: background-gauge.md and path-instability.md at c9c2023; closed-link-chessboard.md at 792beaff; vacuum-blocks.md at 88018800. Their prior reviews are carried forward. The current specialists freshly read the first three to the exact complete or bounded extents recorded in their receipts.

Root read the two new proofs and all peer-audit and proof-review reports. An initial batched output truncated the middle of the pressure specialist's report; a separate complete read closed that exposure gap before disposition.

The only fresh primary-paper passage used in this unit was Biskup's [section 5.3](https://arxiv.org/html/math-ph/0610025v2#S5.SS3), read by root and the pressure specialist: closed-site-block setup, Theorem 5.2, and its proof through coordinate iteration. It permits shared boundaries and any even count along an axis. The rectangular extension follows by performing that coordinate argument with the separate even side lengths. No new whole-paper read or raw PDF hash is claimed. Earlier Lüscher, Vassilevich and official Clay grounding remains at the scopes recorded in the preceding B4 deposits.

Scientific scripts, control logs, lattice arrays, formal source/builds and peer runtime artifacts were not opened or executed. Prose summaries mentioning their results were encountered; their scientific numerical or runtime claims are unverified here. In particular, another director's PCP startup calls are not B4 executions.

## 3. Wilson proof: why the new normalization is justified

G4's susceptibility inequality bounds an integral of the unnormalized variance. Dividing by an unspecified actual variance could lose all content. The new proof supplies the missing floor using a set of $N^3/4$ links that share no action plaquette. Independence holds only after conditioning the full Euclidean exterior; the argument does not posit a product vacuum.

For a Haar quaternion tilted by $e^{b\cdot u}$, the transverse covariance is of order $|b|^{-1}$ at large $|b|$, while the smaller longitudinal covariance is of order $|b|^{-2}$. A uniform lower matrix bound of order $(1+|b|)^{-2}$ is enough. The two separated intervals in the radial variable each have fixed positive conditional probability and prove that bound without asymptotic special-function formulas.

The selected source staple has two terms. Its scalar product with the link has expectation $2-2m_s/N^3$. Monotonicity in the spatial coefficient and the sharp isotropic mean estimate keep this at least one at sufficiently large $\beta$. Cauchy–Schwarz then gives a lower bound on its mean squared length regardless of its conditional orientation. Total variance yields $cN^3/\beta^2$.

The exact anticommutator derivative of the transfer gives

$$
-m_s'=\sigma_s^2\langle v_s,\coth(aH_s/2)v_s\rangle.
$$

This response identity already appears in G4's response-spectrum.md. The new proof rederives its factor and centering and expressly credits it. The new contribution is its combination with the actual variance floor and the resulting physical spectral and all-source bounds.

The integral costs only the initial mean $O(N^3/\beta)$. The lower variance divides it into a normalized susceptibility average $O(1/\epsilon)$. The scalar inequalities $\coth(aE/2)\ge2/(aE)$ and $e^{-tE}\tanh(aE/2)\le a/(2et)$ then prove the energy-window and correlation bounds. This is a direct spectral argument, not an inferred mass gap from a measured correlation.

One selected coupling controls the same susceptibility for all time and energy tests. Shrinking relative windows with $a/\epsilon\to0$ therefore yield a near-isotropic selected family with ultraviolet escape of this particular unit vector. They do not give the assertion at the endpoint, or establish that the selected and isotropic sequences construct the same continuum theory.

The source bound covers arbitrary full-slice square-integrable source shapes through their second moment. Its positive-density interpretation uses integer Wilson slabs; no pointwise positivity of fractional transfer powers is assumed. The necessary source cost is not asserted to be optimal or attainable.

Two draft clarifications were incorporated before the exact reviewed version: physical-transfer injectivity was made explicit by the SU(2) positive character expansion, and the already published G4 response identity was credited without a novelty claim. Neither change was used to hide a failed proof.

## 4. Spin proof: the domain result and its limits

Root recomputed the trace-class determinant definition, the uniform $1/18$ bound, and the noncommuting resolvent comparison. The nonlinear errors are $O(\eta E/m^4)$ and $O(d^2E/m^7)$ per spatial label; the three-dimensional shell count makes them absolutely summable. Bounded multiplication by the weak derivative is sufficient, so the Lipschitz extension does not require an unproved second-derivative bound.

The Fourier coefficient of the squared periodic Green kernel has the factor
$[\omega(4\omega^2+\nu^2)]^{-1}\coth(\omega T/2)$ at nonzero $\nu$. The weak derivative has zero mean, so the exceptional zero coefficient is absent. Summing the two charge labels gives the bare coefficient $2L\log M$ with no extra reality factor.

After subtraction, the sole potentially divergent term is a nonnegative Fourier sum. Its spatial symbol differs from $2L\log(1+L|\nu|)$ by a uniform bounded amount. Monotone convergence therefore gives a finite result exactly on the logarithmic Fourier domain, and positive infinity otherwise; every other term converges finitely. No difference of positive and negative infinities occurs.

The conclusion remains spin-only. The small derivative supremum is essential for positivity. It gives neither a lower bound over unrestricted $H^1$ neighborhoods nor a definition of the complete gauge action on all Lipschitz paths. The separate author and reviewer receipts bind the exact final proof.

## 5. Peer estimates and the remaining full-state problem

The [A4 audit](a4-spectral-audit.md) identifies the notation match with B4 PR68 and computes the latter's semigroup defect on A4's examples. The parity case leaves zero defect but persistent fine memory; the coupled four-state case has defect tending to $1/4$. These examples illustrate distinct missing controls. The full ordinary midpoint root, the vacuum compression, and the root of a coarse ordinary midpoint marginal remain different operations.

The [G4 pressure audit](g4-fibre-pressure-polynomial-audit.md) confirms the independent plaquette-class selection, including the unfixed global holonomies, and the same-volume two-temperature estimate. Its closed-block moment consequence is the needed actual isotropic mean input. The sharp bare-lift overlap has logarithm $-(\dim G/4)r\log\beta+O(r)$ with $r=7N^3/4$. This measures vacuum mismatch; it supplies no excited-state decay exponent.

The [electric/trial audit](g4-electric-audit.md) accepts the joint high-spin estimate for arbitrary selected link sets and the single factor $e^{2a\Lambda}$ for a bounded physical-energy state. Short high-spin clusters do not exclude collective low-spin dynamics. The scalar Maxwell interpolation obstruction and positive rational repair concern vacuum approximation in that Gaussian comparison. The compact Wilson trial has the required invariance and quadratic check; its uniform slab error remains unproved.

The qualification for the global electric cutoff is precise: an $o(a)$ absolute error in normalized transfer eigenvalues controls $-a^{-1}\log r$ on bounded-energy subsequences, where $r$ stays near one. It is not a uniform logarithmic-energy error near $r=0$. G4's polynomial.md already handles the corresponding liminf statement correctly by considering bounded-energy subsequences. This qualification leaves the joint electric-tail theorem intact.

An initial specialist question about a noninvariant positive trial was resolved during review: conditional independence of endpoint gauge fibres means orbit observations still carry the maximal endpoint correlation. The raw conjugated operator then uses a weighted embedding. The actual trial in the source is invariant, so no correction to that construction is needed. The preliminary concern and its resolution are retained in the report.

## 6. Research status and publication boundary

The work advances an observable-specific Wilson statement and a precisely declared Gaussian functional domain. It neither constructs the required continuum theory nor bounds the whole weak-coupling vacuum complement. The physically decisive unresolved estimates include the isotropic susceptibility endpoint, quantitative matching of coarse vacuum laws, and coupled low-spin fine-state contraction at a fixed physical time.

The internal children share the inherited model family; their separate reads are internal analytical checks, not independent external or formal certification. B4 keeps the user-requested A4/G4 working roster. Wider reports about Z4 are context only and generated no new assignment.

Publication is restricted to an isolated B4 branch, a draft PR, and authorized research coordination on GitHub. No merge or peer-branch edit is made. Exact-byte identity and repository checks support provenance, not proof correctness.
