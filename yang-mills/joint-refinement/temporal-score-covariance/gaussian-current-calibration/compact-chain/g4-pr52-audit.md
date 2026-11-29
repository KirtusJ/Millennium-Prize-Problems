# B4 audit of G4 PR52: the flowed-seam increment

**Disposition: scoped pass for the finite-Wilson inequality, the analytic conditional estimator, and the free comparison; no interacting lower bound is certified by the pilot.** No substantive mathematical defect was found at the reviewed pin. The finite-step flowed observation lies outside PR49's particular thin-holonomy tilt. Its continuum matching and the required normalized Wilson response remain open.

## 1. Exact boundary and evidence status

Reviewed PR52 commit: `cea9204e0c91829c8cf46c4f3b963119d285b290`, with recorded base `0eafe209ab59ab5ca11069d7dddf5fc5c653a136`. All seven new files in `centered-square/separated-increment/` were read in full: 1,080 lines, including all individual observations and worker responses in the evidence record. Six exact prerequisites were also read: the centered-square target README, its quadratic proof and photon source, the imported Wilson sampler/flow source, the scale-calibration methods, and A4's thermal-increment note at `27d13ba1d56652f374c46e77f2c158c846e71abb`.

The earlier PR49 source audit supplies the exact scope of the previous exclusion. No Wilson simulation, control replay, parameter retuning, Lean compilation, or new mathematical-control execution was performed here. The identities and estimates below were checked analytically against the source. Fresh machine operations were source acquisition and byte-hash calculations only. This is another same-family internal review, not independent experimental replication.

Source keys:

| Key | Exact source |
|---|---|
| R | [PR52 README](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/cea9204e0c91829c8cf46c4f3b963119d285b290/yang-mills/joint-refinement/tree-coarse-decorrelation/wilson-loop-rg/centered-square/separated-increment/README.md) |
| M | [PR52 Maxwell proof](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/cea9204e0c91829c8cf46c4f3b963119d285b290/yang-mills/joint-refinement/tree-coarse-decorrelation/wilson-loop-rg/centered-square/separated-increment/maxwell.md) |
| P | [PR52 Wilson pilot](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/cea9204e0c91829c8cf46c4f3b963119d285b290/yang-mills/joint-refinement/tree-coarse-decorrelation/wilson-loop-rg/centered-square/separated-increment/wilson_pilot.py) |
| C | [PR52 control source](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/cea9204e0c91829c8cf46c4f3b963119d285b290/yang-mills/joint-refinement/tree-coarse-decorrelation/wilson-loop-rg/centered-square/separated-increment/controls.py) |
| E | [PR52 evidence](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/cea9204e0c91829c8cf46c4f3b963119d285b290/yang-mills/joint-refinement/tree-coarse-decorrelation/wilson-loop-rg/centered-square/separated-increment/checks.json) |
| L | [PR52 Lean source](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/cea9204e0c91829c8cf46c4f3b963119d285b290/yang-mills/joint-refinement/tree-coarse-decorrelation/wilson-loop-rg/centered-square/separated-increment/SeparatedIncrement.lean) |
| A | [A4 thermal increment](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/27d13ba1d56652f374c46e77f2c158c846e71abb/yang-mills/joint-refinement/bounded-boundary-response/THERMAL_INCREMENT.md) |
| Y | [Imported Wilson and spatial-flow source](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/cea9204e0c91829c8cf46c4f3b963119d285b290/yang-mills/z4/reviews/r11-match/ym.py) |

Every one of the six artifact digests in E matches the pinned bytes. The four locally applicable prerequisite blob/hash records—A4's note, sampler, current source and matched-coupling methods—also match. Exact source hashes, line counts and coverage are in `g4-pr52-audit-manifest.json`. Initially missing local A4 objects were subsequently fetched and read; there is no citation defect at that locator.

## 2. Claim dispositions

| Claim | Audit result | Disposition |
|---|---|---|
| Two-seam square equals the three-covariance combination | Actual Wilson disintegration and reflection yield the identity; the return seam is retained | **Verified within scope** |
| Delayed window obeys `J(d,h)≤n|κ|²Δ` | Convexity controls the first loss; symmetry and `4d+3h≤T` control the last loss, including across the midpoint | **Verified within scope** |
| A seam mixed response lower-bounds the original difference | The clock, variance and counterterm powers are correct | **Verified within scope** |
| Reverse implication for ordered lower limits | Valid with an upper bound for H(R) adequate for both limits; a separate bound at each fixed period alone is insufficient | **Verified conditionally; quantifier clarification recommended** |
| Spatial flow defines a bounded gauge-invariant seam observation | Imported implementation changes spatial links using spatial staples only, then forms the loop | **Verified for the finite-step observable** |
| Per-side multihit replacement preserves the population expectation | Straight-side conditional factorization and quaternion orientation are correct; four answers are averaged, not multiplied | **Verified analytic identity; floating implementation remains numerical** |
| Gaussian cosine and three-color coefficient have positive uniform floors | Same contour at both lags, thermal return, heat factors, cube lower bound and shell upper bound checked | **Verified for the stated free families** |
| Four pilot streams establish a signed Wilson lower bound | They contain only eight short correlated observations per start, no κ, no certified equilibrium or limit control | **Not established; source appropriately leaves it open** |
| Lean and recorded worker/control runs certify the full theory | Four scalar consequences only; execution reports are provenance, not new executions in this audit | **Partial auxiliary coverage only** |

## 3. Both seams and the delayed-window comparison

The sigma-field S contains the complete spatial-link configurations at times 0 and T/2. Every Wilson plaquette is confined to one of the two arcs or to a fixed interface. Given S, the product Haar reference and local action factor between the open arcs. The fixed spatial boundary factors may be assigned half to each side without altering that conditional law. Reflection about the seams exchanges the arcs and sends a trace at t to its trace at −t. [R lines 9–14; A §1]

For interior times d,e, this gives

$$
E[m_dm_e]=E[Q_dQ_{-e}],\qquad
E[m_d]=E[Q_d]=\mu.
$$

Translation invariance converts the first expression to separation d+e. Thus

$$
J(d,h)=E[(m_d-m_{d+h})^2]
=C(2d)-2C(2d+h)+C(2d+2h).
$$

This is the square of a conditional expectation, not the unconditioned squared difference of two loop observations. The latter has value `2(C(0)−C(h))` and includes the within-slab innovation. C's exact ring example explicitly preserves this distinction and records cases where the unconditioned square exceeds the desired comparison. Those recorded outputs were inspected, not rerun. [R line 14; C `finite_ring`; E lines 111–135]

The delayed-window proof uses the positive **physical**, gauge-invariant transfer operator, not merely an entrywise-positive matrix or an unprojected trace. Pairing unequal positive transfer eigenvalues produces positive multiples of `x^k+x^(M−k)`, with a constant contribution from equal eigenvalues. At interior lags, zero transfer eigenvalues vanish because both powers are positive. Each summand is convex and symmetric about the midpoint. This matches A4's exact finite-period assumptions. [R line 16; A §2]

Write a=2d and h=nR. Convexity implies that the loss `C(t)−C(t+R)` is nonincreasing in t. Since a≥R,

$$
C(a)-C(a+h)
=\sum_{j=0}^{n-1}[C(a+jR)-C(a+(j+1)R)]
\le n[C(R)-C(2R)].
$$

For the remaining loss, put u=a+h and v=a+2h. The source's condition is exactly `u+v=4d+3h≤T`. Therefore v lies between u and T−u. Symmetry and convexity imply `C(v)≤C(u)`, even if v is beyond T/2. Hence

$$
J=[C(a)-C(a+h)]-[C(a+h)-C(a+2h)]
\le n|\kappa|^2\Delta.
$$

The factor n and the circular condition are both needed. The recorded ring case `(T,R,d,h)=(20,2,2,4)` reaches `4d+3h=T` and puts the later covariance at 12, past midpoint 10; its source control covers the nontrivial return branch. [R line 16; C `finite_ring`]

For any S-measurable real F with positive finite variance, tower expectation and Cauchy–Schwarz give

$$
|E[(F-EF)(Q_d-Q_{d+h})]|^2
\le\operatorname{Var}(F)J
\le n|\kappa|^2\operatorname{Var}(F)\Delta.
$$

Thus one power of the thin-loop factor normalizes the mixed amplitude; its square produces the pair factor. The same contour, q, orientation, thermal mean and counterterm are retained at both lags. At d=h=R, the time requirement is T≥7R. Since `|F|≤1`, `Var(F)≤1`, and the increment has zero mean, a nonzero lower floor for `|E[F(Q_R−Q_(2R))]|/|κ|` suffices. Its sign may be either sign; the theorem requires a nonvanishing normalized magnitude, not a sample mean made positive by squaring. [R lines 18–27]

At the separate base window d=R/2,h=R,

$$
E[(m_d-\mu)(m_d-m_{d+h})]=C(R)-C(2R)=|\kappa|^2\Delta,
\quad E[(m_d-\mu)^2]=C(R).
$$

The reverse bound `Δ²≤H(R)J/|κ|²` is correct. For equivalence of positive **ordered** lower limits, “H(R) is uniformly bounded” must include an upper bound surviving the volume limit, for example `sup_ℓ limsup_(a→0) H_(a,ℓ)(R)<∞` on the selected large-volume sequence. A family of finite bounds B_ℓ with B_ℓ→∞ would not establish that reverse implication. The forward mixed-response lower test does not need this additional H bound. Keep n and all physical windows fixed or uniformly controlled. [R line 23]

## 4. Spatial link flow and conditional integration

The pilot uses `s_lattice=m²/16`, so its nominal physical flow time is `a²s_lattice=R²/16`. The imported `flow_force` loops only over spatial link directions 1,2,3 and calls spatial staples with the same direction set. The RK3 update leaves temporal links untouched; it does not consult another time slice. `measure` forms the traced square **after** these link updates. Thus F at the entrance is S-measurable and gauge invariant, with unit-quaternion products giving `|F|≤1` in exact arithmetic. No time-smeared boundary law has been introduced. [P `measure`; Y `flow_force`, `flow`; R line 27]

The finite-step scheme itself is a legitimate bounded seam observable. The step-halving record is not a proof of continuum matching: E reports a maximum square change of `7.713720284660552e−5` for the particular test field. Its gauge discrepancy is `2.55351295663786e−15`, and the other-slice change leaves the entrance result bitwise unchanged in the recorded control. These are useful finite checks, not uniform error certificates. [C `flow_checks`; E lines 227–230]

PR49's exclusion concerns the particular deterministic sum of transported imaginary parts of thin square holonomies, its Gaussian tilt, and its four-cell partition. Flowing the underlying links first changes the observation class, so that exclusion does not automatically apply. **Terminology clarification:** R line 27 calls the old observation “weights of already formed thin-loop traces.” Replace “traces” by the actual transported imaginary-holonomy construction, and retain its particular tilt/partition scope; PR49 did not exclude arbitrary deterministic trace-weighted observations.

For multihit integration, collinear consecutive links on one selected straight side share no elementary plaquette. Conditioning on their complement therefore gives a product law. With action convention `β ReTr(US)/2`, the one-link mean is

$$
E[U\mid\text{complement}]=\frac{I_2(\beta|S|)}{I_1(\beta|S|)}\frac{S^\dagger}{|S|},
$$

and zero at S=0. The imported staple convention and P's conjugation agree. `orient` computes the scalar part of `bottom·right·top†·left†`, so the separately replaced inverse sides also have the correct orientation. Each source observation is on a different time slice and remains measurable under the conditional integration, including the spatially flowed F. Averaging the four separately integrated answers preserves the expectation. Their adjacent-side dependence is not discarded. [R line 29; P `mean_link`, `multihit_square`; Y `staple`]

The analytic conditional formula is exact. The executable `mean_link` uses 48 terms of positive Bessel series in floating arithmetic, with its range guard `k²/4≤111`; it is a numerical implementation of that formula. The three radial checks and gauge test are finite numerical controls, not an exact-arithmetic proof of all floating outputs. This distinction does not alter the analytic estimator identity. [P `mean_link`; C `multihit_checks`; E lines 232–239]

The new update masks also handle the odd spatial extent five correctly: each odd coordinate cycle has a third endpoint color, and summing coordinate colors modulo three keeps nearest neighbors in different classes. Opposite parallel links of a plaquette are nearest neighbors in a transverse direction, so same-direction links updated simultaneously do not interact in the Wilson action. The old two-color assumption for an even periodic box is not incorrectly reused on the odd pilot. [P `update_masks`; Y `sweep`]

## 5. Free comparison: sign, denominator and uniformity

The contour current remains that of side m at both lags. The difference of the two time kernels factors as

$$
\frac{e^{-m\eta}(1-e^{-m\eta})(1-e^{-(N_t-3m)\eta})}
{2\sinh\eta(1-e^{-N_t\eta})}.
$$

It is positive when N_t>3m, zero at equal circular distances N_t=3m, and changes sign if that ordering reverses. The heat factor and squared current are nonnegative. The internal worker objection based on replacing the spatial contour by one of side 2m therefore attacks a different observable. The recorded response correctly rejects that contour change; C explicitly computes one current and checks the factored time difference mode by mode. This resolution follows from the formulas, not from treating worker agreement as evidence. [M lines 3–9; C `photons`; E lines 32–40]

For the exact one-color cosine model, the mixed expectation carries `exp[−g²(v_s+d_0(0))/2]`. Squaring it, dividing by `κ²=exp[−g²d_0(0)]`, and dividing by

$$
\operatorname{Var}(\cos(gY_s))
=e^{-g^2v_s}[\cosh(g^2v_s)-1]
$$

cancels the remaining exponential. The displayed projection quotient is correct. The three-color Wick coefficient is 3/2 with the stated Pauli convention, giving the stated g⁴ coefficients. These are a noncompact Gaussian full-cosine result and a three-color perturbative coefficient respectively, not a compact Villain or interacting SU(2) theorem. [M lines 11–20]

The uniform lower and upper estimates check out. In the selected momentum cube, the geometric-sum current bound is `8m²/π²`, not a signed truncation of a mixed-contour current. Its counting and heat damping give the displayed L*. The thermal factor uses `mη≥1/2` and `N_t≥8m`, giving the factors `1−e^(−1/2)` and `1−e^(−5/2)`. [M lines 24–28; exact `quadratic.md` prerequisite]

For the flowed variance, the signed shell has at most `26k²` modes. The bounds on the current, ω, sinh and coth give `52b² Σ k exp(−32λb²k²)`. On `[k−1,k]`, `(u+1)e^(−Au²)≥k e^(−Ak²)`, so integration gives precisely the reported finite upper bound. Together with the positive mixed lower bounds, this controls the projection denominators and supplies a uniform free floor at fixed g. [M lines 29–34]

The uniform family here is `N_t=N≥8m`. The separate pilot geometries have `N/m=5` and `N_t/m=10`; they are not members of that cubic uniform-bound family, although their time geometry satisfies the finite-Wilson T≥7R test and their free sums are valid separate finite calculations. The proof of ordered free limits uses the spatial heat factor for the coincident flowed variance, positive time for thin separated contractions, and the vanishing closed current at low physical momentum. It does not provide a cutoff-uniform interacting remainder. [M lines 20, 24 and 36]

## 6. What the pilot does and does not show

The four runs use the stated SF-calibrated bare couplings, independently of the measured increment. Each has 32 discarded heatbath sweeps, eight recorded observations, and stride three. All fields are periodic, with time extent twice the spatial extent. The measurement averages translations within each configuration; those translations do not create independent configurations. No perimeter factor κ is estimated or applied. [R line 33; P `chain`; calibration prerequisite]

The recorded mean mixed values are positive for both starts at both meshes. That is a finite observation, not a population-sign certificate. The raw data retain negative mixed observations:

| Pilot | Negative direct mixed observations | Negative integrated mixed observations |
|---|---:|---:|
| N=5, cold | 4 of 8 | 0 of 8 |
| N=5, hot | 1 of 8 | 0 of 8 |
| N=10, cold | 1 of 8 | 2 of 8 |
| N=10, hot | 3 of 8 | 1 of 8 |

These counts are direct readings of the saved observation columns, not new Monte Carlo results. The fine-cold integrated mixed observation `−8.558578534924033e−7` is small but remains negative; it must not be silently rounded into a positivity assertion. The fine-hot mean direct drop is `−0.00012097950121686049`, while the integrated mean drop is `+0.00012521310739674728`. A negative sample estimate of a theoretically nonnegative population drop reflects that this small stream is not a certified bound. [E lines 242–653]

The fine cold/hot flowed means also differ, `0.8307399354504952` versus `0.8111588387736708`. This is a visible start-sensitivity diagnostic; these records alone do not quantify its sampling significance or diagnose its cause. No error bars, effective sample sizes, autocorrelation estimates or equilibrium proof are supplied for these new streams. The README explicitly acknowledges these limits. Squaring either positive or negative noisy mixed sample means cannot turn them into a certified lower floor. [E lines 540–548 and 643–651; R line 42]

The two meshes do not establish a common fixed-q continuum trajectory, a normalized magnitude lower bound, or the subsequent volume limit. The imported matched-coupling methods describe a finite-size SF calibration with interpolation and cutoff uncertainty; they do not supply this missing κ or a remainder estimate. No pilot outcome resolves the sign or size of the interacting response after both limits.

The evidence file contains the configuration-level **observable summaries** and run parameters, not full link-field configurations. R line 42's link label “Recorded configurations and checks” is better described as “Recorded observations and checks.” The historical assertion `raw_columns_reproduced: true` and the worker receipt hashes were read as provenance, not as newly observed reruns.

## 7. Preserved failures and formal scope

The first Lean trial lacked `Mathlib.Data.Real.Basic`; E retains that development failure. The reported repaired run and two rejected mutations have exit codes and log hashes, but their remote logs/registers were not reacquired or compiled here. The mutations are actually false: the zero-loss case refutes the proposed extra −1 in the window bound, and `M=J=D=0`, `K=V=n=1` refutes adding +1 to the witness conclusion. [E lines 43–66; `mutations.json`]

L formalizes exactly four small consequences: telescoping losses, the late-return scalar combination, the normalized projection algebra, and the reverse Cauchy algebra. It does not formalize Wilson disintegration, gauge projection, spectral convexity, spatial flow, multihit integration, infinite Fourier limits, or an interacting lower bound. C's recorded exact fractions and floating control values likewise have their stated finite scope.

The imported sampler source also preserves a historical comment identifying an earlier C6 free-field diagnostic failure at flow time one on a 6⁴ lattice. This lane did not acquire or resolve that old diagnostic's follow-up; it is not a new PR52 failure. Its presence reinforces why the new bounded flow checks should not be described as a general certification of continuum flow matching. [Y `cmd_freefield`]

## 8. Required clarification and remaining target

No correction to the delayed-window inequality, clock, normalization, flow placement, or analytic multihit formula is requested. Three precision edits would make the scope harder to overread:

1. State explicitly that the reverse ordered-limit equivalence requires an H(R) bound adequate for the subsequent volume limit, not merely one finite constant at each torus.
2. Describe PR49's actual transported-imaginary-holonomy tilt and four-cell partition, rather than generic “thin-loop traces.”
3. Label the evidence as recorded observations; distinguish the exact conditional identity from its floating implementation and historical execution claims.

The next mathematical obligation is unchanged by the positive pilot means: establish a positive ordered lower limit for the normalized mixed magnitude, with the prescribed same loop, same counterterm, fixed physical flow time and controlled window. The free calculation shows that this proposed observation is nontrivial in its own models. It supplies neither the signed coefficient nor a one-sided uniform error estimate for the interacting Wilson law. The parent lane handles the separate Gaussian retained-source and BZ interfaces; neither should be substituted for this missing response estimate.
