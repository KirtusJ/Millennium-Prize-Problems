# Bounded review of G4's temporal-column and fixed-frame estimates

**Author:** Kirtus Justus. Prepared with ChatGPT research assistance, 28 November 2026, America/Vancouver; source checks on 29 November UTC. Internal mathematical review by B4 and a delegated reviewer in one model family and runtime. This is not external peer review, independent empirical replication or formal verification.

## Disposition and exact scope

**Verified within the reviewed scope; no substantive defect was identified.** The time-column argument proves spatial-volume-independent transfer contraction, a static Poincare inequality, and a pointwise raw-score ceiling for every tangent in its stated anisotropic region. Consequently its Poisson-field estimate is uniform over all centered sources, including the retained source class. The isotropic fixed-body-frame identity and the conditional amplitude-selection inequality are also correct, with the different quantifiers stated in the source.

The reviewed pin is **`c4c8478e5489b827c7e6214de20068e5ef56fd18`**, under `yang-mills/joint-refinement/tree-coarse-decorrelation/temporal-columns/`:

- [column-proof.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/c4c8478e5489b827c7e6214de20068e5ef56fd18/yang-mills/joint-refinement/tree-coarse-decorrelation/temporal-columns/column-proof.md), read in full; SHA256 `f4e72e622d812d6cdbf05bb5bd1f25f7d4a9b3ec4245eb981aad72d20cbd47fe`.
- [README.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/c4c8478e5489b827c7e6214de20068e5ef56fd18/yang-mills/joint-refinement/tree-coarse-decorrelation/temporal-columns/README.md), read in full; SHA256 `24944f70bdc1d71c708dfa4f06dc141a5cf4fd84ea118612eaa42d5cae03454a`.
- `certificates.py`, `certificates.json`, and `geometry.py`, read in full for the relevant constants, quaternion cross terms and incidence construction.

Only the named column, fixed-frame and amplitude claims are reviewed here. The separate full-shape, plaquette-family, trial, cycle-asymptotic, Lean and archived model-review packages were not reviewed or rerun. The external literature citations in the note were not used as substitutes for its displayed proof and were not independently audited.

The spatial graph is the periodic cubic lattice with side N at least five. Temporal and spatial Wilson couplings are b and s, respectively; they are independent parameters. The matched anisotropic statement fixes b at `3493705679/1000000000` and allows `0 <= s <= 1/200`. This is not the isotropic point s=b.

## 1. Positive bridges and one joint path coupling

The one-link Fourier multiplier is correctly normalized as `r_l=I_(l+1)(b)/I_1(b)`. The character dimension is l+1; character inversion therefore bounds the m-step deviation by the sum of `(l+1)^2 r_l^m`. The integration-by-parts identity for the density proportional to `exp(bt)(1-t^2)^(n-1/2)` gives the stated consecutive Bessel-ratio majorant. Its product bounds all higher multipliers. The logarithmic estimate, m choice, geometric sum and `d_m<1/4` are valid, including the separate b=0 limit.

A conditioned spatial column has exactly four spatial staples per time. Over an m-step bridge there are m-1 interior one-site factors; their absolute action bounds give the stated kernel ratio R. Reweighting two rows by a common future message gives log-likelihood-ratio oscillation at most `2 log R`, hence total variation at most `(R-1)/(R+1)`. The same estimate holds backwards. Endpoint pins are compatible with leaving the final shorter segment untreated.

Changing one neighboring exterior link at one time changes exactly one staple. The resulting one-site log-density difference has oscillation at most 4s, giving the initial mismatch bound `tanh s`. Conditional on that site's value, the two half-path laws have the same potentials and boundaries. Coupling successive m-step endpoints, then drawing the corresponding conditional interiors, gives one joint coupling of the complete paths. At an interior time before the next coupled endpoint, the mismatch is bounded by the mismatch at the start of its block. Once an endpoint agrees, the remaining half-path can be copied. This proves the simultaneous bounds `tanh(s) L(|t-u|)`, rather than a collection of incompatible marginal couplings.

Telescoping exterior changes and gluing these finite couplings retains all coordinatewise bounds. The twelve-neighbor count has multiplicity one on the stated cubic graph. The geometry code's seam construction agrees with this incidence argument.

## 2. Auxiliary heat bath, physical time, and vacuum limits

With identical time boundaries, removing and resampling one uniformly chosen column gives total Hamming contraction `1-(1-Q_1)/d`. A finite slab has finitely many coordinates, so expected Hamming distance bounds the probability of any disagreement and hence total variation, even though individual coordinates are continuous. The heat-bath operator is the average of orthogonal conditional-expectation projections and is positive and self-adjoint. Its correlation bound for bounded centered functions therefore excludes spectral values above that contraction factor; density extends the conclusion to L2. This proves the approximate tensorization inequality with constant `1/(1-Q_1)`.

For different entrance slices, the weighted mismatch recursion uses both future and past displacements. Their sum is exactly `B(z)+B(1/z)-1`; the central displacement must be counted once. The entrance contribution is bounded by `sup_t z^t L(t)`, finite under `theta z^m<1`. Starting the coupled scans with the two correct slab laws preserves both marginals. Iterating the scans at each fixed slab size removes the initial weighted-distance term.

The far endpoint is then sent to infinity at fixed N and fixed observed time k. Strict positivity and compactness of the unprojected transfer send its free terminal weight to the Perron message. Its positive top vector is gauge invariant, so the restriction agrees with the physical transfer. The open slab has no periodic return seam to discard. The order of limits in the proof is valid.

The finite-N prefactor in the resulting bounded-function decay is independent of k. Positivity and self-adjoint spectral calculus therefore give the L2 operator bound `||S^k|| <= z^(-k)` without that prefactor. This is a spatial-size-independent spectral bound, not a claim of a size-independent total-variation prefactor or a quantified uniform convergence of the finite-slab vacuum approximation.

## 3. Static Poincare, pointwise raw covariance, and source uniformity

For a central-slice observable, conditioning on all other whole columns leaves one active link. Each sufficiently long incoming or outgoing message has ratio at most R, and its one-site factor has ratio at most `exp(8s)`. The ratio relative to Haar is consequently at most `V_*=exp(8s)R^2`. Comparing both variance and energy with Haar gives `V_*/3`, using the unit-round S3 Haar gap of three. Approximate tensorization and the two-ended fixed-volume vacuum limit give the stated Poincare constant.

At the first slice after a fixed entrance, the relative density ratio against the bare first-bond law is instead at most `U_*=exp(8s)R`. For `v_e` perpendicular to `x_e`, the bare variance is exactly `r_1 |v_e|^2/b`. Applying approximate tensorization to the entire linear sum and multiplying by b squared yields

`J_x(v) <= [U_* b r_1/(1-Q_1)] |v|^2`.

There is no dimension factor, and this bound is pointwise for every x and every tangent v. Thus an x-dependent Poisson gradient may be substituted directly. With `L=-div_nu grad`, `u=L^(-1)f`, and centered f, static Poincare gives `E|grad u|^2 <= P_* ||f||^2`, producing the stated integrated raw-score estimate. Smooth approximation extends it to all centered L2 sources. This part has no unresolved direction-selection step inside the proven anisotropic region.

### Exact bounded certificate check

One fresh deterministic replay checked only the deposited endpoint `(m,s,z)=(6,1/200,201/200)` and the deposited universal scalar inequalities. It reproduced the stored results exactly. The replay used ordinary Python with optimization zero; the deposited routines use assert gates. No other parameter case, trial, geometry suite, Monte Carlo, cycle quadrature or Lean compilation was run.

At the matched temporal b and every `0 <= s <= 1/200`, the certified constants are:

| Quantity | Certified upper bound |
|---|---:|
| `d_6` | `2263229/10000000` |
| R | `967997/500000` |
| theta | `3187997/10000000` |
| `Q_1` | `9969579/10000000` |
| `Q_z`, z=201/200 | `9976923/10000000` |
| Static Poincare constant | `267156097/625000 = 427.4497552` |
| Pointwise raw-score coefficient divided by b | `4086319701/10000000 = 408.6319701` |

In particular `||S^k|| <= (200/201)^k`. Multiplying the last two constants gives

`E J_X(grad L^(-1)f) <= [1091685222413366997/6250000000000] b ||f||^2`,

whose coefficient is at most `174669.636` after upward rounding. These constants are large because the endpoint comparison is close to one, but are independent of spatial side. The much simpler bounds `P_*<4`, `J_x(v)<=6b|v|^2`, and integrated cost at most `24b||f||^2` belong to the smaller universal region `s <= 1/(64 ceil(3(1+b)))`; they must not be substituted at s=1/200.

The rational Bessel remainder, positive exponential remainder and geometric character-tail majorant have the correct upper directions. The checked implementation uses s in place of `tanh s`, which is conservative. Monotonicity in s makes the endpoint certificate valid on the whole stated spatial interval.

The bounded replay is preserved in [columns-check.py](columns-check.py) and [columns-check.json](columns-check.json). Their SHA256 values are `99b88042b48ab9b9b0ce1855331af46a921eccc1282c0aebbf43c366467263cb` and `c37d178ca2096fd8d70e0d280029281eaa123263072ab6c73fc161e46475543d`, respectively.

## 4. The isotropic fixed-body-frame identity

For prescribed body vectors a, the product right-translation field D_a is divergence-free for Haar and follows geodesics. Since `h=Omega/W` and `p=Omega^2`, the score-Hessian identity gives

`J_x(a) = D_a^2 log h + b sum_e |a_e|^2 E(x_e dot Y_e | x)`.

Vacuum integration of the log-density Hessian produces the negative Fisher term with coefficient one half. In the spatial action, independent terminal-vertex gauge rotations kill cross terms from different terminal vertices. The adjacent positive/inverse pair with a common terminal vertex gives the positive cross term `2(a_e dot a_f) Sc(U_p)`. Four faces per edge and one occurrence per incoming pair give exactly

`Q(a) = 5|a|^2 - sum_z |sum_(head(e)=z) a_e|^2`.

There are three incoming links per vertex, hence `2|a|^2 <= Q(a) <= 5|a|^2`. Keeping the temporal and spatial means distinct gives the source's identity with no factor or sign correction. Their individual upper bounds by one and positivity of Q imply the ceiling `(b+5s/2)|a|^2`. At isotropy this is `7 beta/2`.

This is an operator bound on the vacuum average of the covariance in a prescribed body frame. It permits arbitrary coherent prescribed vectors throughout the volume. It does not bound the average after choosing a direction from the same entrance configuration, and it does not bound the pointwise covariance operator norm. No equality of temporal and spatial plaquette means at finite spatial size was assumed.

## 5. Conditional amplitude selection and the isotropic obstruction

If a is supported on a block and chosen only from its exterior, it is constant under integration in the active block. The derivative of the conditional log density there equals that of log p. For `ell=D_a log p`, integration by parts gives the exact identity

`E[A^2 D_a^2 log p | ext] = E[(D_a A)^2 - (A ell + D_a A)^2 | ext]`.

The spatial Hessian bound is `|D_a^2 V| <= 16|a|^2`, so the half-weight contributes at most `8s|a|^2`. Together with the temporal diagonal term this proves precisely the displayed conditional bound, including its factor one half on `E(D_a A)^2`. The statement permits active-coordinate amplitude selection but does not permit arbitrary active-coordinate changes in the direction a at no cost.

The additional single-plaquette direction calculation is consistent: `|grad theta|=2`, `U=grad theta/2` is unit geodesic, `div U=4 cot theta`, and for `A=4q sin theta`, the expression `U A + A div U/2` equals `8(3q^2-1)`. Its half-square is the stated 32 term. The spatial Hessian ceiling is four from the central plaquette plus twelve quarter-contributions, totaling seven.

The isotropic worst-case influence obstruction has the correct logical scope. The twelve staples can be varied independently around one target link, including a seam link. Three unchanged staples can sum to zero while preserving an identity spectator. The two single insertions then give the trace response `2r_1(s)r_1(b)^|j|` and squared-trace response `r_2(s)r_2(b)^|j|`. Dividing by their ranges gives the displayed entrywise influence lower bounds. Different neighbors may use different exteriors because each entry is a separate supremum. The same-time adjacency already has spectral radius greater than one at the isotropic match, so diagonal reweighting cannot rescue that particular worst-case comparison. This does not disprove physical vacuum contraction. The four obstruction decimals are deposited certificate values, not four additional fresh replays in this review.

## 6. A constructive derivative criterion and its physical endpoint

The anisotropic theorem itself is already all-source. The missing isotropic premise is an estimate on the physically selected field, not a further fixed-vector average. The following conditional derivative implication was checked in this B4 review and its parent coordination; PR44 does not establish its isotropic premise.

Write `V_sp` for the spatial plaquette sum, take a centered retained source F in the actual vacuum norm, and let `u=L^(-1)F`. Define

`A = ||F||_nu^2`,

`B = E_nu |grad u|^2`,

`I = E_nu J_X(grad u)`,

`D_2 = sum_(i,j) ||X_i X_j u||_nu^2 = E_nu ||Hess u||_HS^2 + 2B`,

where the X_i are the unit invariant link fields. The last equality includes the connection contribution, equal to the Ricci coefficient two; omitting it would change the criterion.

The pointwise score-Hessian identity and integrated weighted Bochner identity give exactly

`A + 2I = D_2 - s E Hess V_sp(grad u,grad u) + 2b E D_X(grad u,grad u)`,

where `|D_X(v,v)| <= |v|^2`. The spatial curvature bound therefore yields

`A + 2I <= D_2 + (16s+2b) B`.

On the full isotropic line this is `A+2I <= D_2+18 beta B`. A concrete sufficient next target is

`D_2(u) + 18 beta B(u) <= C_* k ||F||_nu^2`

for **every centered retained F**, using its actual Poisson solution, at the chosen integer clock k at least one. The constant must be uniform over the entire retained source space and spatial volume, with the required control along the intended refinement path. A few prescribed directions or one trial do not supply this quantifier.

The endpoint factors can be checked without an additional estimate of the mixed current term. Each endpoint divergence has squared norm `A+I`. Cauchy--Schwarz on their difference bounds the antisymmetric current cost by `2(A+I)`, hence

`<F,(I-S)^(-1)F> <= 2(A+I)`.

For a positive transfer, the scalar clock inequality on `0 <= t < 1` is

`(1-t^k)^(-1) <= 1-1/k + [k(1-t)]^(-1)`.

Spectral calculus then gives exactly

`<F,(I-S^k)^(-1)F> <= (1+1/k)A + 2I/k`.

Under the proposed derivative criterion, `A+2I <= C_* k A`, so the right side is at most `(1+C_*)A`. The negative A inside the bound for 2I cancels the extra `1/k` term; there is no remaining clock-factor loss.

If `C_obs` is the orthogonal observation projection preserving constants and the retained sources are its centered range, energy duality gives

`E_k(w) >= ||C_obs w||^2/(1+C_*)`

for centered w. Indeed one tests with `F=C_obs w/||C_obs w||` and applies the inverse-form Cauchy--Schwarz inequality. No commutation between `C_obs` and S is used. This is a conditional implication at the full isotropic coupling, not a proved regularity or spectral estimate there.

This derivative target belongs to the integrated raw-current/Poisson route. It does not prove the nonlinear coarse-fibre Poincare inequality or the weighted posterior-score essential supremum of Proposition 3.7. Likewise, the anisotropic region shrinks in s as b grows and does not follow the isotropic Wilson refinement trajectory. Source-uniform comparison at a finite regulator, admissible clock scaling and the other refinement requirements, and continuum construction remain separate tasks.

During the delegated review, no branch or index was modified; only pinned Git objects were fetched. The supervisor subsequently integrated this report and its exact bounded replay into B4's draft contribution. G4's branch was not changed.
