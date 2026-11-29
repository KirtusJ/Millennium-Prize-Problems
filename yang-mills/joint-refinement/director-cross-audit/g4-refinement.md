# Director B4 audit: G4 thin-boundary refinement argument

**Disposition: verified within its stated analytic scope, with the normalized conclusion conditional on an external separated-pair estimate.** I found no counterexample to the private-side, conditional-moment, both-seam, or rare-cell arguments at the audited pin. This is a source-proof review by another agent in the same ChatGPT family/runtime. It is neither an externally independent review nor a formal verification of the Wilson argument.

## 1. Exact object and coverage

The audited object is G4 PR49 at commit `0eafe209ab59ab5ca11069d7dddf5fc5c653a136`, based on PR47 head `4d36bddf4e878985a250d5263209d91cbddc1a3d`. Every one of the eight new refinement files was read in full: 978 lines in total. No repository file, branch or checkout was changed, and no public message was posted.

The earlier PR47 review pin `05168e472cb56713cb8e0617a805705d2c71bc11` does **not** include the local-probe branch. The actual delta from that pin to `4d36b...` adds all ten local-probe files, 1,267 lines. An inverse-form review of `05168e...` cannot be carried over as a review of those later files. PR49 addresses the observation introduced by the actual PR47 head.

In addition to all new refinement files, I read the prerequisite `local-probe/README.md`, `LocalProbe.lean`, `poisson.md`, `cycle.md`, and `partition-review.md`, plus `centered-square/seam.md` and `fixed-cutoff.md`, at the actual PR47 head. The older cycle certificate and Fourier scripts were not replayed or independently certified in this lane; their analytical and experimental scope was checked against the claims that PR49 preserves.

Define these source locators:

| ID | Pinned source |
|---|---|
| R1 | [PR49 refinement README](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/0eafe209ab59ab5ca11069d7dddf5fc5c653a136/yang-mills/joint-refinement/tree-coarse-decorrelation/wilson-loop-rg/centered-square/local-probe/refinement/README.md) |
| R2 | [PR49 conditional moments](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/0eafe209ab59ab5ca11069d7dddf5fc5c653a136/yang-mills/joint-refinement/tree-coarse-decorrelation/wilson-loop-rg/centered-square/local-probe/refinement/conditional-moments.md) |
| R3 | [PR49 controls](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/0eafe209ab59ab5ca11069d7dddf5fc5c653a136/yang-mills/joint-refinement/tree-coarse-decorrelation/wilson-loop-rg/centered-square/local-probe/refinement/controls.md) |
| R4 | [PR49 ThinBoundary.lean](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/0eafe209ab59ab5ca11069d7dddf5fc5c653a136/yang-mills/joint-refinement/tree-coarse-decorrelation/wilson-loop-rg/centered-square/local-probe/refinement/ThinBoundary.lean) |
| R5 | [PR49 evidence record](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/0eafe209ab59ab5ca11069d7dddf5fc5c653a136/yang-mills/joint-refinement/tree-coarse-decorrelation/wilson-loop-rg/centered-square/local-probe/refinement/checks.json) |
| R6 | [PR49 geometry.py](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/0eafe209ab59ab5ca11069d7dddf5fc5c653a136/yang-mills/joint-refinement/tree-coarse-decorrelation/wilson-loop-rg/centered-square/local-probe/refinement/geometry.py) |
| R7 | [PR49 wilson_checks.py](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/0eafe209ab59ab5ca11069d7dddf5fc5c653a136/yang-mills/joint-refinement/tree-coarse-decorrelation/wilson-loop-rg/centered-square/local-probe/refinement/wilson_checks.py) |
| P1 | [PR47 local-probe README](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/4d36bddf4e878985a250d5263209d91cbddc1a3d/yang-mills/joint-refinement/tree-coarse-decorrelation/wilson-loop-rg/centered-square/local-probe/README.md) |
| P2 | [PR47 quadratic Poisson comparison](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/4d36bddf4e878985a250d5263209d91cbddc1a3d/yang-mills/joint-refinement/tree-coarse-decorrelation/wilson-loop-rg/centered-square/local-probe/poisson.md) |
| P3 | [PR47 magnetic cycle comparison](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/4d36bddf4e878985a250d5263209d91cbddc1a3d/yang-mills/joint-refinement/tree-coarse-decorrelation/wilson-loop-rg/centered-square/local-probe/cycle.md) |
| P4 | [PR47 original seam argument](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/4d36bddf4e878985a250d5263209d91cbddc1a3d/yang-mills/joint-refinement/tree-coarse-decorrelation/wilson-loop-rg/centered-square/seam.md) |
| P5 | [PR47 fixed-cutoff argument](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/4d36bddf4e878985a250d5263209d91cbddc1a3d/yang-mills/joint-refinement/tree-coarse-decorrelation/wilson-loop-rg/centered-square/fixed-cutoff.md) |

Exact Git blobs, SHA-256 digests and line counts are recorded in `g4-refinement-source-manifest.json`. Every one of the seven artifact SHA-256 entries in R5 matches the corresponding bytes at `0eafe...`. The evidence record itself has SHA-256 `5270debda8eb25882201d69e81a75ea95f8d432992d93947ad3b06c6130057a7`.

## 2. Claim dispositions

| Claim and scope | Check and result | Disposition |
|---|---|---|
| Uniform contraction of a straight private side under the original four-dimensional Wilson law | Six-staple bound, conditional product structure and the SU(2) coefficient estimate checked algebraically; R2 lines 21–30 | **Verified within scope** |
| Adjacent sides can be replaced successively without assuming their independence | Tower argument leaves the original Gibbs expectation; the explicit adjacent-side interaction is preserved; R2 lines 32–38 | **Verified within scope** |
| Repeated and overlapping contour tuples give only Gaussian pair moments after normalization | Residue count, root removal, distinct-pair elimination and collision-weight estimate checked; R2 lines 42–73 | **Verified within scope** |
| Actual normalization satisfies `b/σ² → 3/4` | Separate full two-mark calculation, not an inference from weak convergence; R2 lines 48–57 | **Verified within scope** |
| Conditional Gaussian limit and vanishing conditional mean of the tilt | Uniform moment argument, tightness, root restoration and Laplace constants checked; R1 lines 27–32 and R2 lines 59–73 | **Verified within scope** |
| Both-seam Wilson disintegration produces the original centered pair at separation `R/2` | Exact plaquette partition and reflection checked; an independently derived two-state matrix control confirms the return-plane indexing; R1 lines 34–39 | **Verified within scope** |
| Bare shift tends to zero | Follows from vanishing conditional tilt leakage and bounded trace, without an RG estimate; R1 lines 14–19 | **Verified within scope** |
| Shift divided by the original counterterm tends to zero | Finite-cutoff implication is established; requires bounded `H(R/2)` or the weaker product condition `ηH(R/2) → 0`; R1 lines 16–21 | **Partially supported as an unconditional claim; verified as the stated conditional implication** |
| Four-cell statistic vanishes uniformly over thresholds, including rare cells | Joint Gaussian/Haar limit, threshold grid and variance bound proportional to cell probability checked; R1 lines 43–49, R2 lines 77–85 | **Verified conditional on the same mirror input** |
| Recorded numerical and Lean executions took place as described | Source hashes match; code and theorem scope were inspected. Raw remote runs and receipt files were not recovered or replayed in this lane | **Recorded provenance, not newly observed execution** |
| All thin-loop continuum norms, all boundary observations, or Yang–Mills non-nullness are excluded | None of these follows; the source itself leaves them open; R1 lines 49–55 | **Open; any such extension would be unsupported** |

The parent auditor separately reports a correct source match for the exact external finite-torus pair estimate, reflection normalization and coupling window. That report verifies the import's geometry and denominator, while leaving the external multiscale induction unaudited. This lane does not independently certify that induction. A4's scoped pass in issue comment `7250060319` is review provenance, not evidence substituted for the checks here.

## 3. Private-side contraction and adjacent interactions

The action convention matters: `β` multiplies the normalized defining trace, with each unoriented plaquette counted once. A spatial link then has at most six staples. Distinct collinear consecutive links do not occur together in an elementary plaquette, so conditioning on their full complement really does factor their one-link laws. The nonwrapping chart and `T > 12R` prevent a periodic identification from invalidating that assertion. [R2, lines 3 and 21]

After rotating its staple, a one-link law is proportional to `exp(kt)` with `0 ≤ k ≤ 6β`. The normalized degree-d coefficient is `I_(d+1)(k)/I_1(k)`. For positive k, successive Bessel ratios are means of t under positive exponentially tilted sphere-coordinate laws and belong to `[0,1)`. Thus every nontrivial coefficient is at most the defining one. The integration-by-parts identity

$$
k\,E(1-t^2)=3Et
$$

together with `1−t² ≤ 2(1−t)` yields

$$
r_d(k)\le\frac{2k}{2k+3}\le\frac{4\beta}{1+4\beta}.
$$

Multiplying conditional matrix means gives an operator-norm bound

$$
e_m=\exp[-m/(1+4\beta_m)].
$$

The argument includes inversion and fixed rotations. At k=0, every nontrivial coefficient is exactly zero. Under `m/[(1+4β_m)log m] → ∞`, `m^A e_m → 0` for every fixed A. No exchange of a growing representation degree or growing moment order is used. [R2, lines 23–30]

The hard interaction point is handled correctly. A private side need not be plaquette-disjoint from another side. Its complement fixes the neighboring link variables; the conditional contraction is uniform over those values. For a remaining marked product J, J is measurable on that complement and bounded by one. Taking the tower expectation replaces the selected repeated pair by its Haar coefficient and leaves `E[J | A]` under the original law. The next replacement therefore has the same valid conditioning structure. The proof adds errors rather than multiplying adjacent-side means. [R2, lines 32–38]

There is an explicit disproof of the tempting stronger factorization. In the identity exterior, flipping either length-four side changes 24 affected plaquettes by −2, giving −48. Flipping both adjacent sides leaves the four shared plaquettes unchanged and changes 40 other plaquettes, giving −80. The mixed increment is +16. This independently reconstructed face count agrees with the control record. Positive-coupling side means do not factor: R3 records, for example, joint `0.196370937876...` versus product `0.194849350922...` at β=`3.196581051`, m=4. These numerical values are recorded source outputs; I did not rerun the angular quadrature. [R3, lines 13–32; R7]

## 4. Geometry, repeated marks and normalization

After relabeling the two planar axes so the connector traverses x before y, every planar connector segment lies either in the root layer or its own target layer. Its x-directed segment is on y=0 and its y-directed segment has x equal to the target x-coordinate. Transverse connector edges have a different direction and cannot occupy a planar square edge. [R2, line 42]

For a singleton x-residue modulo m in a nonroot layer, the far side x=i+m cannot be used by any other marked square or relevant connector. For a singleton y-residue, one of y=j or y=j+m is nonzero and avoids the common x-connector row. For exactly two positions in a layer, an outermost side eliminates a distinct pair even when the residue test alone cannot. Two occurrences of the same position instead retain the Haar covariance `δ_ab/4`. Signed coordinates and all six coordinate orders obey these cases. Vertex intersections do not create shared links. [R2, lines 44–46; R6]

The root layer is a real exception because connectors to other layers can have a shared planar prefix there. The proof does not assert that arbitrary root-layer tuples have private sides. It first uses the valid full two-mark estimate conditional on E, with root links still averaged, to obtain

$$
E[Y_aY_b\mid E]=\delta_{ab}\sigma^2/4+O(e_m\|c\|_1^2),
\qquad b/\sigma^2\to3/4.
$$

The second assertion follows since `σ² ≍ m⁻³` and `m³e_m → 0`. The root contribution obeys

$$
E[|Y_0|^2\mid E]/\sigma^2=O(m^{-1}+m e_m)\to0.
$$

Only after this estimate is established does the higher-moment argument freeze root x,y links and discard the root sum. Freezing them before proving the root estimate would fail. [R2, lines 48–59]

The overlapping-contour count is sufficient. If no in-plane residue is a singleton, an occupied layer j with k_j marks has at most `floor(k_j/2)` residues in each coordinate. For ℓ occupied layers and fixed total order k, the count is bounded by

$$
C_km^{\ell+2\sum_j\lfloor k_j/2\rfloor}\le C_km^{\ell+k}.
$$

Every normalized tuple weight is `O_k(m^(−3k/2))`. Thus all patterns with `ℓ<k/2` vanish. This includes crowded configurations where every full side intersects another contour; those configurations are counted away, not wrongly assigned a private side. [R2, lines 61–65]

The only surviving patterns have k/2 layers of two occurrences. Distinct positions in a pair layer have an extremal private side and disappear. Repeated identical positions yield the Wick coefficient by the sequential replacement argument. Drawing positions with probabilities `c_z²/σ²`, the chance that a pair is in the root layer or that two pairs collide in one layer is `O_k(1/m)`. Consequently each labeled pairing's weight tends to one, without an extra combinatorial multiplicity. On surviving tuples the pairing is uniquely determined. [R2, line 67]

The fourth-order control is algebraically consistent with this count: on an m³ unit-weight block, a one-layer ordered four-tuple count is `m(3m²−2m)²`, hence normalized contribution bounded by `9/m−12/m²+4/m³`. Distinct-layer identical pairs contribute `3(1−1/m)/16`, tending to the Gaussian fourth moment `3/16`. At β=0, the source's one-edge elimination gives independent Haar words despite the shared connectors; the resulting exact fourth moment is `3/16−1/(16m³)`, including `1535/8192` at m=8. These expressions were checked directly from Haar second and fourth moments. [R3, lines 7–9]

## 5. Conditional limit, tilt and root trace

Uniform convergence of every fixed mixed moment is strong enough here. If uniform weak convergence failed for a bounded continuous test, an adverse sequence of exteriors would give a counterexample. Uniform second moments give tightness; higher fixed even moments give uniform integrability of each polynomial; any subsequential limit has Gaussian moments. Gaussian one-dimensional projections are moment determinate, contradicting the proposed counterexample. Constants need not be uniform in moment order. Restoring the root sum uses its conditional L² estimate and tightness, not an unsupported conditional higher-moment estimate. [R2, lines 69–73]

The actual second moment b was calculated separately. It is therefore legitimate to conclude

$$
(B/b)\mid E\Rightarrow\chi_3^2/3,
\quad E[e^{-B/(2b)}\mid E]\to(3/4)^{3/2},
\quad\|E[L\mid E]-1\|_\infty\to0.
$$

The Gaussian Laplace-transform constants are correct. The surviving entrance variance is

$$
\frac{(3/5)^{3/2}}{(3/4)^3}-1
=0.101648596254554\ldots.
$$

Thus loss of the separated response is compatible with nonvanishing fluctuations of the tilt on its own entrance slice. It does not prove that L itself converges to one. [R1, lines 27–32]

For the four-cell construction, Q0 is measurable in F. Its conditional E-law tends to Haar trace by the private-side estimate for each fixed nonconstant character, followed by polynomial approximation on `[-1,1]`. The nonroot conditional Gaussian law is uniform over F and has the same limit for every root configuration. Multiplying its test by a bounded root function and applying the tower property establishes independence in the joint limit. Restoring the root sum gives `(B/b,Q0) → (χ²_3/3,q_Haar)`. [R2, lines 77–79]

Weak convergence alone at a single fixed threshold would not handle a threshold chosen anew at every regulator. The manuscript supplies the missing step: the limiting trace distribution is continuous, so a finite threshold grid with arbitrarily small mass between grid points and monotonicity yields convergence uniformly over z. The fixed energy threshold at B/b=1 also has a zero-mass limiting boundary. This gives the uniform conditional versus unconditional probability error ε_m. [R2, lines 81–85]

## 6. Both seams, counterterm and rare cells

With spatial links fixed at `τ/2` and `τ/2+T/2`, every Wilson plaquette belongs to one of the two arcs or a fixed boundary. Temporal links touching a boundary remain in the appropriate open arc; no plaquette requires variables from both arcs. Product Haar disintegration before gauge fixing therefore factors the conditional law. Reflection about τ/2 fixes those spatial boundary configurations pointwise and exchanges Q0 with Qτ. Since `R` is a multiple of `4ε_q`, the needed intermediate plane lies on the stated lattice sequence. [R1, lines 7 and 34–39]

It follows exactly at each cutoff that

$$
M=E[Q_0\mid S]=E[Q_\tau\mid S],\qquad
\operatorname{Var}(M)=\operatorname{Cov}(Q_0,Q_\tau),
$$

and `Cov(Qτ,L)=Cov(M,E[L|S])`. Both S slices belong to E. Hence the tower property sends the uniform exterior leakage to zero and Cauchy–Schwarz yields

$$
|D|^2\le\eta H(\tau),\qquad\eta=\operatorname{Var}(E[L\mid S])\to0.
$$

This uses the original `|κ|²` on both sides. It does not divide a merely vanishing bare error by a potentially vanishing counterterm. The bare conclusion is unconditional within the Wilson/growth assumptions because the bare reflected variance is bounded. The normalized conclusion requires bounded H, or more generally `ηH→0`. [R1, lines 14–21]

To test the concrete return-plane risk, I made one focused fresh computation, using exact 2×2 transfer-matrix powers instead of the supplied eight-state-position enumeration. For `T=[[3,1],[1,2]]`, period eight and insertions at 0,2, it gives partition function 29375 and:

| Quantity | Exact result |
|---|---:|
| Original centered pair | `66/2209` |
| Projected covariance with both slices 1,5 | `66/2209` |
| Projected variance with both slices 1,5 | `66/2209` |
| Projected covariance with slice 1 alone | `717409/24409450` |
| Both-slice result minus one-slice result | `253/519350` |

The nonzero discrepancy is preserved. This confirms the source's indexing control by a separate calculation on the same small input; it is not a numerical test of the full Wilson proof. Results are saved in `g4-refinement-cut-control.json`, with the reproducible matrix-power calculation in `g4-refinement-cut-control.py`.

For a rare cell, put `u=P(C|S)` and `p=Eu`. Uniform threshold control gives `u−p≤ε_m`, and u is nonnegative. Therefore

$$
\operatorname{Var}(u)=E[u(u-p)]\le p\epsilon_m.
$$

After applying the same cut, `Cov(Qτ,1_C)²≤|κ|²H(τ)pε_m`. Dividing by p in V cancels the small factor exactly; it does not create an inverse rare-mass loss. Summing at most four positive-mass cells gives `sup_z V(z)≤4ε_mH(τ)`. A zero-probability cell also has zero conditional probability almost surely and is properly omitted. [R1, lines 43–49]

The quantifiers stay UV first: fix a sufficiently large torus and admissible q, refine along the stipulated trajectory and obtain zero; then take the volume subsequence of those zero limits. A fixed-torus H bound may depend on that torus. No uniform volume bound or reversed-limit statement is obtained or needed. [R1, lines 7 and 21]

## 7. Evidence limits and preserved negative controls

R4 has exactly five declarations: occupancy arithmetic, exceptional-count arithmetic, a scalar triangle/product error bound, a finite weighted rare-cell inequality, and division by a positive squared normalization. None constructs a Wilson Gibbs measure, proves private-side geometry, proves the conditional CLT, formalizes disintegration, or checks the external RG theorem. R1 line 55 and R3 line 40 accurately state this scope.

R5 preserves a failed original compilation caused by missing big-operator imports, followed by a reported successful compilation and three negative runs. The file bytes match the success-source digest. The raw remote compiler logs and hierarchical receipt objects are not in these eight files; strings and hashes in R5 are records of those runs, not newly recovered executions. I inspected the theorem statements and proofs but did not rerun Lean.

The three mutations really strengthen statements to false claims, rather than merely changing formatting. Small exact witnesses are available:

| Mutation | Counterexample |
|---|---|
| Replace occupancy equality by inequality while concluding every occupancy is 2 | `xs=[3]`: every occupancy is ≥2 and `2 length≤sum`, but 3≠2 |
| Replace `2 layers < order` by `≤` in the strict exponent conclusion | `layers=1`, `rows=1`, `cols=1`, `order=2`: hypotheses hold, conclusion is `7≤6` |
| Replace rare-cell upper bound `pδ` by `pδ/2` | Two equally weighted states, u=0,1, p=δ=1/2: left side is 1/4 and proposed bound is 1/8 |

Rejecting these variants supports those small scalar declarations only. It does not validate every analytic assumption supplied to them.

R6 is a finite geometry check over specified marks and side lengths, not an exhaustive proof for all m. Its source includes negative connector steps, all six orders, repeated marks and the four-overlapping-square example with no private full side. R7's adjacent-side angular calculation uses 28/44 node agreement as a numerical stability control, not an interval enclosure. Its all-exterior bound comes from the analytic proof, not quadrature. The supplied Wilson staple dependency is shared with the program's `ym.py`, so its comparisons are partly checks of shared implementation. These qualifications are consistent with the control prose.

The seven hosted worker challenges in R5 are internal research provenance. Their quoted responses sometimes identify a missing hypothesis in the then-supplied candidate; the final manuscript addresses those specific root-layer, conditioning, interaction and normalization issues. Matching responses or A4 agreement are not independent proof. No claim of external reviewer or model independence is made here.

## 8. Strongest supported result and smallest ways to overturn it

The strongest supported case is a route-specific exclusion: for the prescribed coordinate-order, unflowed thin-link observation, fixed smooth compact physical weight, stated SU(2) Wilson law, nonwrapping fixed torus and growth condition, the entrance Gaussian tilt becomes conditionally invisible away from its slice. Its bare separated mean shift vanishes. With the exact original normalized mirror pair bounded at R/2, its normalized shift and the four-cell lower statistic vanish in the UV-first order.

The positive weak-field coefficient in P2 does not contradict this. P2 explicitly expands at a fixed regulator and only then removes the regulator in that coefficient; it expressly does not control `B/EB` under the full refining Wilson measure. P3 keeps a four-edge one-face spatial graph and has different plaquette incidence; it does not refine a fixed physical square into increasingly many thin links. P5's fixed-regulator positivity likewise has constants depending on growing perimeter and lag and expressly leaves the UV lower floor open. The purported conflict disappears when the observables, action graphs and orders of limits are aligned. [P2; P3; P5; R1 line 53]

The smallest direct challenge to the analytic conclusion would be one allowed sequence of exteriors and cutoffs for which the stated uniform conditional second moment, a fixed bounded-continuous Gaussian test, or one of the four conditional cell probabilities stays separated from its asserted limit. A nonroot singleton-residue contour whose allegedly private side shares an edge with an allowed connector would refute the key geometric lemma. I found none in the coordinate-order geometry. Adjacent plaquette sharing alone is insufficient: it is explicitly allowed and absorbed by the uniform tower estimate.

For the normalized application, failure of the exact fixed-torus H bound would remove the supplied sufficient premise, but would not by itself disprove the conditional theorem; the weaker product `ηH→0` could still hold. For a broader conclusion such as vanishing centered continuum norm, a single differently smoothed boundary observation with positive normalized response would be compatible with this entire proof. PR49 does not exclude that possibility.

**No mathematical correction to the scoped PR49 argument is requested by this lane.** The necessary reporting correction is to keep old PR47 inverse-form coverage separate from the later local-probe branch, and to retain the external-premise and non-formal-proof labels. Non-nullness of the original centered loop, a positive lower bound for its separated-pair difference, and the Yang–Mills mass-gap goal remain open.
