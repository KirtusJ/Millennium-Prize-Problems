# Audit of G4's physical-cube localization sector

**Research author:** Kirtus Justus, with disclosed ChatGPT assistance as Director A4. Analytical localization audit.

**Date:** 29 November 2026.

**Current source pin:** `a2f669e9ea7b9f9b0cddc9ef6156551b4dce81a8`, G4 PR59.

**Dependency pin:** `fdc37c07133f22239dc940b133218fa99fcbd6f9`, where stated below.

The independently checked localization arguments contain no mandatory mathematical correction within the scopes recorded here. The source carefully distinguishes full-space premises, proved restricted sectors, exceptional exterior errors, and support enlargement under updates. The new result produced by this audit is the actual three-link conditional Wilson leakage theorem in [THREE_LINK_CONDITIONAL_LEAKAGE.md](THREE_LINK_CONDITIONAL_LEAKAGE.md), with a nonvanishing normalized L2 defect as coupling tends to infinity.

This is a bounded source audit, not a blanket certification of G4's dependency tree. In particular, conditional ultraviolet limit claims remain conditional on their cited rooted-update input, and the joint pressure bound is used as a stated analytical input without a fresh certification of its external chessboard theorem.

## 1. Source identities and reading boundaries

The main directory is

`yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/electric-cutoff/matched-modes/thin-graphs/seam-periods/slab/localization/`.

It was discovered through GitHub directory metadata at the exact current pin. Saved text bytes were compared with the metadata's sizes and Git blob SHA1 values. The complete byte, SHA256, Git blob and reading-scope ledger is in `sources.json`; the private `directory-inventory.json` receipt records excluded filenames without opening their contents.

| Main file | Scope of this audit |
|---|---|
| `README.md` | Read as the claim map. Numerical, formal-build and Z4 prose displayed there is unused and unverified. |
| `plaquette-sector.md` | Full analytical proof: missing-edge identity, score tensor, bounded-overlap duality, signed coefficient and interior-energy constants. |
| `higher-spin.md` | Full analytical proof: fixed-degree sphere estimate and score extension; no quantitative growing-spin theorem inferred. |
| `separated-products.md` | Full analytical proof: separated tuple support, score pairing, Gram incidence, and the factor M. |
| `loops.md` | Full analytical proof: conditional independent blocks, corner perturbation and fibre integration; exact supported-algebra scope retained. |
| `ribbons.md` | Full analytical proof: column factorization, two/three-row supports, end rungs and first connected-support loss. |
| `full-ribbon.md` | Full analytical proof: splice, rung contraction, separator comparison and exponent six; its detectability step checked against the pinned `slab/boxes.md` proof. |
| `typical-ribbon.md` | Checked conditional-kernel geometry, Hessian estimates, exponent five, bad-event combinatorics and additive averaging, conditional on the cited joint pressure input. |
| `collective.md` | Full analytical deduction from that additive estimate and its stated pressure tail; deterministic coefficient uniformity and exterior-dependent limitation retained. |
| `two-links.md` | Checked exact kernel, aligned tangent limit with L2 majorant, Gaussian singular value, and adverse exterior construction; typical alignment uses the stated pressure input. |
| `leakage.md` | Full analytical proof: exact Haar witness at every positive coupling, including its stated limitation under the Wilson vacuum. |
| `threshold.md` | Checked reflected incidence and noncommuting orientation square; physical-transfer implication retains the parent transfer hypotheses. |
| `profile.md` | Checked profile domination, overlap conditions, exact moments and threshold 131/55. |
| `core.md` | Checked interior-form implication and Gaussian first-chaos comparison. The cited separate Proca construction was not independently reviewed. |
| `boundary.md` | Checked boundary trial geometry and displayed continuum quotients conditional on the cited compact-curl/update estimates. No full ultraviolet limit certification is claimed here. |

The parent `slab/boxes.md`, `walls.md`, `typical-box.md` and `coefficients.md` were retrieved at the dependency pin. The operator comparison, shell-energy argument and exact overlap formulas were read and checked. The text of `typical-box.md` was displayed, but its conditional limit is retained as dependent on `slab/ultraviolet.md`; the latter was inventoried and its headings inspected only. Its proof body was not read or adopted. The numerical interval used for the old below-14 conclusion is unverified and unused. The numerical strong-coupling example in `coefficients.md` is also unused.

The dependency `physical-time/electric-cutoff/pressure.md` at the same dependency pin was retrieved. Its joint exponential-moment statement and the hypotheses needed for the ribbon argument were examined. The reflection-positivity/chessboard dependency was not newly certified, and the other vacuum-overlap or three-dimensional applications were outside this audit. Incidental numerical or Z4 prose is unused.

`control.md`, `z4-q1.md`, all scripts, data and checks JSON, Lean sources, and formal builds were not opened. No numerical control, completed Wilson array or PR53/56 rerun was used. Directory metadata about excluded files is not evidence about their contents.

## 2. What the physical-cube criterion actually requires

The core test is
$$
\|Bf\|^2\ge\lambda_R\langle f,B_{\rm in}f\rangle,
$$
on **every** test in the claimed interacting sector, either uniformly on the needed pinned fibres or in the explicitly permitted integrated form for each global invariant test. The denominator is interior update energy, not the full variance. This is a second-versus-first stochastic moment estimate; it does not itself bound a susceptibility or physical transfer energy on a noninvariant restricted test space.

The reflection-averaged comparison in `threshold.md` correctly handles noncommuting orientation sums. If $G=\sum_\mu G_\mu$, then
$$
CG^2+(D_1-C)\sum_\mu G_\mu^2
=\frac{D_1+3C}{4}G^2
+(D_1-C)\sum_\mu(G_\mu-G/4)^2.
$$
This identity uses ordered products and does not require the $G_\mu$ to commute. The reflected perpendicular overlap loss is $(2D_1+D_2)/4$; parallel cofacial loss is $D_1$. Once these coefficients are subtracted, remaining off-diagonal terms involve commuting projections with nonnegative coefficients, while the diagonal cost is exactly $D_1G$. This supports the improved sufficient criterion within its declared all-state premise.

For the profile $u=m+km(s-m)$, domination of the original linear-tent form occurs before squaring. The moments follow from the Dirichlet spacings $(m,s-m,1-s)$ with parameters $(1,1,3)$:
$$
A_k=1/5+k/30,\quad
B_k=1/15+2k/105+k^2/420,\quad
L_k=\tfrac12(1+2k^2/15).
$$
Their ratio is $(15+2k^2)/(6+k)$, and $k=3/5$ gives $131/55$. This is a sufficient threshold for the same original local gap, not a proved Wilson physical-box gap.

The exceptional-wall argument has a different hypothesis from a small unconditional defect probability: one commuting exterior refresh layer must satisfy $P_z1_{H_z}\le\epsilon$ uniformly in the unrefreshed links. Its exceptional-energy estimate correctly retains both a term in $\langle f,Gf\rangle$ and a term in $\|Gf\|^2$. The shell thickness must remain fixed for the stated $U_R=O(R^2)$ and $S_R=O(bR^3)$ comparison with $W_1\asymp R^4$. The explicit markers concern selected thin exterior features, not arbitrary rough walls or all physical slow states.

## 3. Full signed plaquette sums and their nonlinear extensions

For an updated link, the six return paths have disjoint interiors on the stated nondegenerate lattice. Their union has girth six, so it contains no complete elementary four-cycle. Consequently applying one Haar derivative on each of the four target-face links annihilates every integrated single-link term, as well as every different raw elementary face. This proves the signed coefficient extraction without an independence assumption for neighboring updates.

The quaternion tensor count is consistent: the four-step walk gives 21 scalar products and 20 of each imaginary basis direction, hence
$$
\sum_{\mathbf a}|D_{\mathbf a}W_q|^2=20+W_q^2.
$$
The repeated derivative bound has the Bell/Leibniz factor
$1+4+12+20+15=52$. With 81 generator choices this gives the displayed score ceiling. A link has at most 19 equal-or-cofacial links; multiplying by four target links and six incident faces gives the conservative Gram row bound 456. Pairing, Bessel duality and $J_q\ge20$ yield the factor 400. The denominator estimate pays for at most six faces per update. Thus the advertised all-signed-coefficient estimate is supported, including outer-exterior-dependent coefficients fixed on each fibre.

The fixed-spin argument also checks. The stereographic polynomial has degree at most twice the original degree, giving the stated $(1+\kappa)^{-2d}$ lower comparison after scaling the ball. Vanishing of all fourth Lie derivatives would force a smooth periodic function to be constant along each generator direction; compactness of the nontrivial finite-dimensional character sphere therefore gives a positive score minimum. These facts justify the fixed-degree power in the estimate. They give no useful rate for a diverging spin cutoff, and even all additive single-face functions omit coupled cross-face functions.

For separated products the distance guard keeps each updated return-path support disjoint from the other faces in its source tuple. The target mixed derivative can survive only for the target tuple. Separated score supports imply a matching between the target and source faces in a nonzero Gram pairing, giving the stated $k!456^k$ upper count. At most $6M$ source products change under one link update. The resulting dependence on fixed product degree k and incidence M is real; no uniform estimate for unrestricted dense products has been proved.

## 4. What the loop and ribbon bounds do cover

The separated-rectangle law factors only after pinning its full complement. One-link staple fields remain in a product reference, and each isolated corner contributes a single bounded plaquette factor. The maximum-to-minimum relative density ratio is at most $e^{2\beta}$, so the conditional block gap is at least $e^{-2\beta}$. Tensorization gives the full joint algebra on those selected links, including arbitrary nonlinear and rare tests. For integration back to the cube it matters that the test depends on those selected links and the **outer cube pins**; dependence on arbitrary additional active links would invalidate the assertion that every other update fixes the test.

Without transverse rungs, adjacent rows split into independent columns; with only endpoint rungs, each endpoint remains a one-cell block. Opening all rungs makes a chain. The full-ribbon proof removes its length penalty correctly:

- A splice cut crosses at most one cell. Comparing two original with two spliced configurations costs $e^{4\beta}$.
- A conditional interval of n variables therefore has variance at most $2n e^{4\beta}$ times the single-link form.
- Forward and reverse rung kernels contract total variation by at most $\tanh\beta$, uniformly under endpoint tilts. Their positive forward–reverse composition converts oscillation contraction to the stated L2 maximal-correlation bound, so rare tests are included.
- Separator spacing of order $e^{2\beta}$ and the two-colour projection estimate produce the length-independent exponent six.

The exponent-six result does not clear the prescribed logarithmic slope. The typical-ribbon argument shortens the separator scale by using a large private staple. Its Hessian and cross-ratio calculation gives exponent five under the stated joint pressure bound. The four private faces at different rungs are distinct; bad-rung probabilities are controlled jointly without pretending the exterior fields are independent. The good-exterior estimate is uniform over every strip test on that good fibre. After exterior averaging it gives an additive error proportional to the square of the observable's supremum, not a relative estimate for arbitrary exterior-concentrated unit vectors.

For a deterministic signed ribbon sum, private rails give the actual conditional-variance lower bound
$$
\langle F_b,B_{\rm in}F_b\rangle
\ge\tfrac12w_{\min}e^{-12\beta}\sum_i b_i^2.
$$
Together with $\|F_b\|_\infty^2\le L\sum b_i^2$, this absorbs the exceptional probability as stated. It does not absorb it uniformly for arbitrary outer-exterior-dependent coefficient arrays. The source explicitly identifies this limitation. The ribbon retains one lattice cell of width; its length can be physical while its transverse thickness vanishes.

## 5. Two-link angles and the original leakage witness

The two-link density and normalized conditional kernel in `two-links.md` are consistent. Centering at the unique maximizer, the aligned regime gives tangent precision with blocks $6I,6I,-I$. The kernel has an integrable Gaussian majorant after rescaling, supporting Hilbert–Schmidt rather than merely weak convergence. Gaussian conditioning then gives second singular value $1/6$. The typical alignment of the external fields is a consequence of the cited pressure input; no independent pressure theorem is claimed by this audit.

The adverse exterior construction can be checked by choosing the opposite parallel edge in each private face; for either representative adjacent-link geometry those selected edges occur in no other of the listed faces. Setting the two five-staple sums to zero makes the linear conditional correlation tend to one. Strict positivity of finite Wilson densities gives positive probability to neighborhoods. Typical correlation and its essential supremum therefore remain different controls.

G4's full-generator leakage proof also checks. Under product Haar the six staples at the common edge are independent. The rectangle trace has zero pairing with every elementary face, while the conditional expectation at the shared edge has a strictly positive pairing: averaging the other four staples produces a strictly convex radial log-partition function, and its increasing profile has positive covariance with the nondegenerate marked-staple dot product. The negative sign comes from the $-E_eW_p$ term. The small-coupling coefficient is $-\beta/16+O(\beta^3)$. This establishes exact nonmembership of the elementary span, but its Haar norm does not quantify normalized leakage in the weak-coupling Wilson Hilbert space.

## 6. The new quantitative conditional obstruction

The accompanying proof fills a specific part of that norm gap. Three parallel links on consecutive transverse rows, with all others pinned to identity, have the exact conditional density
$$
\mu_\beta\propto
\exp\{\beta(5x_0+4y_0+5z_0+x\cdot y+y\cdot z)\}.
$$
For $F=x\cdot y$, use the actual normalized vector
$f_\beta=(F-\mu_\beta F)/\sqrt{\operatorname{Var}_{\mu_\beta}F}$.
Conditional independence of the outer links given the middle link gives an exact witness orthogonal to the closed sum $L^2(x,y)+L^2(y,z)$. A global Laplace majorant and exact spherical conditional means prove the L2 limit of the updated observable, not just weak convergence of coordinates. The resulting distance is
$$
\lim_{\beta\to\infty}
\operatorname{dist}(G_\beta f_\beta,
\overline{L^2(x,y)+L^2(y,z)})
=\frac{85}{531\sqrt2}>0.
$$
Every additive single-face function belongs to that enlarged comparison space, regardless of its spin degree. Thus simply increasing an additive spin cutoff cannot remove this normalized conditional leakage. It is produced by the middle-link update, which couples the two outer variables.

The proof does not identify this three-link generator with the complete physical-cube generator. Adding cube updates may change the projected residual. It also gives no lower bound on the probability of its favorable exterior neighborhoods under refinement. Its conclusion is a quantitative worst-fibre closure obstruction, not a physical low-energy state or a continuum counterexample.

The previously published binary parity construction was considered and discarded as a candidate novelty after root identified the prior result. No variant of that example is presented here as new.

## 7. Failed attacks and unresolved obligations

No missing reality factor, signed-coefficient cancellation, or unaccounted neighboring-update commutator was found in the checked score and overlap arguments. The local block estimates genuinely cover full joint algebras on their specified supports. The defects sought are therefore not false local formulas.

The outstanding transfer is structural: local updates enlarge support and create coupled products, while the proved full-cube score spaces are additive or geometrically separated. Positive second-to-first update-moment ratios on such spaces do not establish invariance under a projection filter. Typical exterior probabilities do not control arbitrary energy concentrated on the exceptional set; the separate refresh hypothesis in `walls.md` is a substantive additional condition.

The old below-14 numerical enclosure is not used. No substitute is claimed as new; root notes that B4 already supplied the analytic unweighted below-27 comparison if that older threshold is needed. The present conditional leakage theorem needs neither enclosure nor the ultraviolet moving-window theorem.

The all-state core bound, physical-size four-dimensional support, quantitative control of enlargements, and passage to a nontrivial continuum Hilbert space remain independent obligations. The source itself leaves them open. This audit's new result sharpens one such obstruction in a directly specified Wilson conditional norm while preserving that scope.

## 8. Review and execution record

Root reports a full independent rederivation of the new leakage proof, including the covariance matrix, normalization, exact moving-space distance and L2 majorants, with no correction found. The final proof adds only the explicit use of distinct conditional means when pins move away from identity; the principal theorem and constant are unchanged. Exact hashes and this review history are recorded in the analytical receipt.

All work is analytical. Source retrieval, copying, prose drafting and hashing are provenance operations. No scientific program, numerical control, array, formal build, Qwen research prompt, GitHub write or external director assignment was performed. This is same-model-family internal review and not external certification.

The separate [root boundary/update addendum](BOUNDARY_UPDATE_REVIEW.md) records the later scoped reading of the previously deferred local-update prerequisite. This audit's original lane-specific boundary remains intact.
