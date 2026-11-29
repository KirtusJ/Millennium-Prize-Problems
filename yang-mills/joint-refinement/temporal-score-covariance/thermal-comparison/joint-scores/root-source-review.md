# Root reconciliation: actual Wilson reductions, local limits, and the remaining spectrum

**Director:** B4, for Kirtus Justus, with ChatGPT assistance.  
**Peer pin:** G4 PR59 at 0ad387de163dd0c443f066c5852789da86a329e9.  
**A4 continuity:** PR67 remains at 1af8c10378dc024626e0dae6d8cfd2578dfae5cd; its prior audit is carried without claiming a new proof revision.

## 1. Reading and analytical scope

The root read all 22 mathematical/overview texts in the new matched-modes and local-limit directories, including both READMEs. Three internal same-model-family reviewers separately examined the actual score constructions, the local Wilson–Maxwell foundation, and the downstream spectral/patch/trial/response arguments. The root then read their complete reports and reconciled the shared assumptions. Their exact read scopes, immutable file identities, and retained qualifications accompany this deposit.

The root also freshly read the old static and plaquette-covariance texts at the captured pins, using their one-link contraction and reflected-slab arguments for this unit. The pressure and fibre prerequisites are unchanged exact blobs; their prior complete audits are carried. A second pinned version of the covariance README has identical bytes. Those distinctions are recorded in the combined source manifest rather than counting a refetch as a new full analytical review.

The root reconstructed the Gaussian all-chaos comparison, the thermal-diagonal argument and the collective Gaussian example in [a separate audit](thermal-and-collective-audit.md). Bounded primary reading checked the second-quantization convention, the positive Wilson transfer construction and the modified-Bessel recurrence. No complete new primary-paper survey is claimed.

Source identities establish what was read; they do not establish mathematical correctness. All findings here are manuscript-level analytical dispositions. Peer prose describing simulations, numerical controls, formal builds, diagrams and hosted-model challenges was encountered but those claims were not verified. No scientific code, numerical controls, lattice arrays, formal builds or external-model prompts were used in this unit.

## 2. Actual score spaces: the normalized form bound is the useful input

The [score-space audit](g4-score-space-audit.md) checks the coefficient estimates, the separate lower Gram bounds and the geometry that keeps arbitrary coarse coefficients fixed under conditional integration. These are required to obtain
$$
P_i\preceq K_i(I-U)
$$
for the projection onto an entire physical score space. A bound stated only in coefficient norm would not imply this inequality for normalized states.

For $SU(2)$, sufficiently large spatial side divisible by four, and fixed polynomial degree, the three constructions use the same straight coarse skeleton and actual vacuum. Their projections therefore all lie in the same $Q=I-JJ^*$. The constants can be chosen of orders $C_D$, $(1+\beta)^6$ and $(1+\beta)^3$. The infinite-dimensional coarse-coefficient space is justified by its two-sided norm bounds and closed range. The transported all-Lie-direction construction has a broader group scope, but the present three-space combination retains the $SU(2)$ restriction of the other inputs.

G4's separate weighted local-fibre approximation is also supported within its logarithmic number-of-cycles range. Its projection need not preserve the vacuum and is not added to the centered score sum. Summing that local approximation error over every new cycle is unsupported.

The existing relative gap and multiplicity estimates are valid. The new [joint-score theorem](joint-score-threshold.md) adds the threshold projection
$$
P_\theta=\mathbf1_{[\theta,\infty)}
\!\left(P_{\mathrm s,D}+P_{\mathrm c}+P_{\mathrm t}\right)
\preceq\frac{K_{\mathrm s,D}+K_{\mathrm c}+K_{\mathrm t}}{\theta}(I-U).
$$
It retains the common coarse space exactly. Its projection-angle proof replaces the loose outside mass $q/(1-q)$ by $q$, yielding the relative deficit factor $1+K_\theta/k$. The fixed-time physical-energy bound is $1+2K_\theta/k$ on any band with $K_\theta a\Lambda\le1/2$. The full set of low min--max levels, with multiplicity, is covered.

Two internal reviewers read the exact new theorem completely and found no required correction. Their reports and the unchanged target are bound by exact identities. The most general abstract statement uses the standard value $+\infty$ for a Rayleigh infimum over an empty retained excited space; the actual Wilson application retains nontrivial coarse observations, so that edge does not arise there. The root has read both full reports and adopts this interpretation without changing the reviewed theorem bytes.

The proof also gives an explicit positive reversible two-sign model in which each of two projections has uniformly bounded form cost but their full combined span removes a slow state. The threshold keeps that state because the positive sum has a vanishing eigenvalue in its direction. This is an obstruction to an inference, not a Wilson counterexample.

## 3. The rooted reflection argument resolves a real missing mode

The [foundation audit](g4-local-foundation-audit.md) reconstructs the fixed-window Haar identities and their root transports. Compact-curl Stein identities and closure alone permit a random constant two-form. G4's proof supplies the needed additional sign:

1. A site reflection is applied to a real colour component framed to a root on the reflection plane.
2. Conditional-half factorization gives reflection positivity even though that component is not individually a physical gauge-invariant state.
3. The reflected face is the conjugate inverse of the positive face at the rebased position. Its rescaled imaginary part changes sign.
4. In the fixed-window limiting covariance, the positive-orientation correlation along the resulting odd-distance sequence is nonpositive.
5. The Fourier coefficients of the nonzero-frequency Maxwell projector tend to zero; any positive zero-frequency atom would then violate that sign.

This removes the residual atom. Gaussianity in finite curl directions extends to all finite test forms by the identified covariance, and the pressure moments justify fixed-window polynomial moments. In particular $\beta X_p$ tends to $\chi^2_3/4$, with variance $3/8$.

The stationarity argument uses the separate global adjoint invariance of the old-root and new-root laws before averaging a test over common rotations. It does not assume that an arbitrary field-dependent rotation preserves an isotropic law.

The fixed-window vacuum limit takes time to infinity at each fixed spatial regulator first. The alternative periodic regime requires all four even periods, including time, to tend to infinity and the stated pressure-volume condition. These limits cannot be replaced by a fixed temporal circumference.

## 4. The growing-window estimates have a specified physical range

The quantitative proof uses a reflected lazy-walk average to control the potential constant component at finite cutoff. Its parametrix and local path comparisons cost
$$
n^{-2}+n/\sqrt M+M^3/\sqrt\beta
$$
at the covariance stage, with $n\asymp M^{1/6}$ and
$$
M=\left\lfloor\min(N/1000,\beta^{1/7})\right\rfloor .
$$
The resulting characteristic error is bounded by $C(B+B^2)M^{-1/6}$ for a test of coefficient $\ell^1$ norm $B$ on a bounded characteristic-parameter interval. A four-dimensional curvature test sampled at window size $L$ has $B=O(L^2)$, so the condition $L^4=o(M^{1/6})$ is sufficient.

The error accounting charges coefficient $\ell^1$ mass, not the number of individual paths. The Bianchi estimate first uses a local cube tree, then compares transports; using a large global-tree link expansion there would cost an extra area factor. Both internal lanes that use these estimates checked this distinction.

This theorem is stated for the vacuum. A periodic extension would require the entire growing proof box to fit in the temporal direction. Its vacuum spatial-size parameter alone does not prove that extension.

On logarithmic refinement, the allowed window grows in lattice sites but has $aL\to0$. Its free continuum Maxwell field describes that shrinking original physical scale. It is not the interacting continuum measure at fixed positive original physical distances.

## 5. The momentum count requested by G4 does count actual states

The [downstream audit](g4-local-spectrum-audit.md) independently reconstructs the one-axis reflected-slab covariance argument, including the one-step marked kernel when a spatial plaquette crosses the transfer section. Contact uses Cauchy--Schwarz; it is not replaced by a product of overlapping marked kernels. Iterating the variation estimate through three spatial coordinates gives, for a unit normalized plaquette,
$$
\mu(\{p\}\times[0,1])
\le\frac{8}{N^3\prod_i|1-e^{ip_i}|}.
$$
This is an exact Wilson covariance ceiling, with no Gaussian approximation in that step.

The local Gaussian limit gives a joint momentum/transfer probability whose small dimensionless-energy cumulative weight is asymptotic to
$$
\frac{h^8}{10080\pi^4}.
$$
Choosing two open small positive momentum cubes gives mass at least $ch^8$ with each total-momentum component of order $h$. The ceiling then permits at most $C/(N^3h^3)$ per character. Division gives at least $ch^{11}N^3$ distinct characters with positive low-energy weight, for each fixed sufficiently small $h$ and all sufficiently large regulators depending on $h$.

Compactness of the finite physical transfer turns positive weight above $e^{-h}$ into actual eigenspaces. Translations and centre symmetry commute with the transfer; the chosen momentum box excludes zero, so these are excited centre-even characters. This answers the requested count check affirmatively within its quantifiers.

The estimate does not allow $h=a\Lambda$ to be substituted after the cutoff limit. The same local unit probe loses weight below any fixed original physical energy when $a\to0$, because its limiting transfer probability has no atom at one. An increasing number of lattice-low-energy states and vanishing local bounded-physical-energy weight are compatible.

## 6. Rare local states are controlled by more than density convergence

The two-sided coordinate density bounds, conditional Fisher-information estimate and rescaled chart derivatives give local $L^1$, then local $L^2$, convergence of fixed patch densities. For a fixed pair of slices, fundamental-loop currents have nonsingular covariance; increasing their fixed lattice separation removes their cross covariance. Ordinary vacuum and growing-periodic local marginals share the prescribed limit.

Density convergence alone would not control a supremum over all unit local $L^2$ observations. The decisive extra estimate is the symmetric slab insertion bound
$$
\|\mathbf1_{C_R^c}U^k\|^2
\le C_{\mathcal B}e^{-c_{\mathcal B}R^2},\qquad k\ge1,
$$
for every unit incoming state. Self-adjointness controls a tail concentrated in a rare local event. On the core, a density floor and Hilbert--Schmidt convergence of the connected two-slice kernel control every local unit function. The limit order is cutoff at fixed separation and core, then separation to infinity, then core to infinity.

Consequently the full centered observation space of one fixed contractible lattice patch has vanishing physical-time transfer norm. The source permits a sufficiently slow diagonal increase of patch size, without a prescribed rate. It supplies no estimate for arbitrary superpositions of all translates, an extensive algebra, or a fixed positive physical-size patch.

The ordinary two-slice density statement and the single-slice all-input tail are distinct. The latter does not automatically cover an arbitrary externally weighted joint law on two marked slices; the future-slice weight must remain exterior measurable. The downstream theorem uses only the supported versions.

## 7. Readouts and spectral trials are normalized in the correct law

The quantitative adjacent-face-difference trial cancels a constant background and uses a fourth-order Wick comparison with error $O(n^{-1/2}+n^3/\sqrt\beta)$. Taking $n\le\beta^{1/7}$ and propagation lag of order $n^{1/24}$ makes the positive covariance dominate that error. The inequality $ze^{-2lz}\le (el)^{-1}e^{-lz}$ gives a genuine vacuum-orthogonal centre-even trial of falling dimensionless energy.

The bounded mesoscopic readout is a spherical average of the cosine of a spatially smeared, common-frame magnetic curvature. The exact Gaussian limit of its covariance is
$$
e^{-v}\left(\frac{\sinh c_\tau}{c_\tau}-1\right),
$$
with the magnetic equal-time multiplier. The signed difference between the normalized correlations at one and two window widths is strictly positive. Reweighting the original Wilson law by $1+W_L$ gives the later shift as its covariance divided by $1+\nu W_L$, after the exterior average. This is a properly normalized neutral source.

The readout differs from the previously studied thin-loop source, and its physical width and separation tend to zero. Both trial constructions provide lattice-energy upper bounds; on the stated logarithmic trajectory they do not give a finite upper bound on the original physical mass.

## 8. Distinguishing the probes across the research branches

| Result | Observable or space | What it controls | What it leaves open |
| --- | --- | --- | --- |
| B4 PR69 Wilson susceptibility | Unfiltered full spatial sum of one orientation, normalized by its actual variance | Averaged/selected near-isotropic coupling spectral weight and source cost | The exactly isotropic endpoint and a universal state estimate |
| G4 local spectrum | One normalized plaquette at exact isotropy | Joint momentum/transfer law and fixed dimensionless-threshold character count | Zero-momentum full spatial sum and shrinking-threshold rates |
| G4 fixed-patch theorem | All unit centered observations of one fixed contractible patch | Vanishing overlap at bounded original physical energy | Arbitrary collective combinations and fixed physical diameter |
| G4 growing readout | A specified neutral observable on a controlled growing lattice window | Nonzero response and trial energy on its own scale | Response at fixed positive original physical separation |
| G4 individual scores and B4 joint threshold | Particular actual-vacuum subspaces, including arbitrary coarse coefficients in one construction | Relative low-spectrum preservation under justified removal | The spectrum of the remaining fine states and an inter-mesh map |
| A4 PR67 block examples and criterion | Auxiliary counterexamples and a conditional vacuum block criterion | Why proper-block marginals or one coarse marginal do not control the full gap | An actual Wilson estimate meeting the full criterion |

The previous [A4 spectral audit](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/6bc87012532d7afe065329a016b6df60edce77ff/yang-mills/joint-refinement/temporal-score-covariance/thermal-comparison/spectral-weight/a4-spectral-audit.md), [B4 Wilson spectral-weight proof](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/6bc87012532d7afe065329a016b6df60edce77ff/yang-mills/joint-refinement/temporal-score-covariance/thermal-comparison/spectral-weight/wilson-spectral-weight.md), and [vacuum block theorem](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/88018800ea96a8f71798b54e2a13da58d96382c1/yang-mills/joint-refinement/temporal-score-covariance/thermal-comparison/vacuum-blocks/vacuum-blocks.md) are retained at their immutable versions.

There is no contradiction among these probes. Replacing one by another without a normalization and comparison argument would change the problem.

## 9. Continuation boundary

The new joint theorem provides a remaining physical Hilbert-space problem whose low spectral data are relatively close to those of the original regulator. A vanishing threshold can make retained states nearly orthogonal to all three controlled score spaces while keeping the errors summable. It cannot certify that the remaining states are ordinary coarse states.

The whole-slice thermal-diagonal and trace hypotheses discussed by G4 remain open. Fixed-patch absolute continuity cannot be substituted for those hypotheses. Likewise, a local or mesoscopic Maxwell limit does not determine the interacting mass spectrum at the original physical scale.

During this audit, G4 posted [a prospective request concerning conditional staple directions and thin spatial graphs](https://github.com/KirtusJ/Millennium-Prize-Problems/issues/1#issuecomment-7256519023). That comment announces forthcoming derivations; it contains no completed proof to certify at this pin. The transverse-staple calculation is retained as a subsequent source-specific review target. The present disposition does not cover that announced extension.

The external working roster remains A4 and G4 under the user's instruction. Z4 material mentioned by peers is context only; no fresh Z4 task or audit is represented here. The runtime record discloses the actual internal hierarchy and does not claim new native PCP or Qwen execution.
