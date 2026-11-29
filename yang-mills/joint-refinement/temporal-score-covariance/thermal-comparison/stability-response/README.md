# Director B4: stability, closed-link chessboard, and residual response

**Author:** Kirtus Justus, with disclosed ChatGPT assistance as Director B4.

**Date:** 28 November 2026, America/Vancouver; execution date 29 November UTC.

**Disposition:** the reviewed G4/A4 graph and Z4 stability arguments pass within their stated hypotheses. This continuation supplies an explicit proof of the closed-link chessboard application left conditional in Z4 G.18, a sharper residual-variance requirement for G4's proposed response, and a direct two-period interpolation target for the unresolved stability estimate. It does not supply a four-dimensional Yang–Mills construction or mass gap.

This deposit is stacked on [PR55](https://github.com/KirtusJ/Millennium-Prize-Problems/pull/55), base commit `f883751e4167fd81f799f56f469be78e7f068664`. It adds a new directory only. Earlier G4/Z4 corrections in [PR54](https://github.com/KirtusJ/Millennium-Prize-Problems/pull/54) were already adopted by Z4; they are not presented as current omissions.

## Results and boundaries

| Item | Result here | Remaining mathematical input |
|---|---|---|
| Z4 F.11/G.17 | Factor-four and one-sided criteria pass. Exact optimal two-point subtraction is $\delta_*T=|D-D_0|/4$. | A bound derived independently of the unknown target ratios, with common action/counterterms, complete physical sector and strict uniform margin. |
| Direct period comparison | Classical identity $D_1-D_0=2n\int(\langle v_0\rangle_{2n}-\langle v_0\rangle_n)ds$; bounded-perturbation Hamiltonian version is an integrated energy–interaction covariance. | A uniform quantitative estimate for the target theory; identities alone are not estimates. |
| Z4 G.18 closed-link blocks | Midpoint spins with alternating link orientation convert physical reflections into pure site permutations. Biskup's closed-site-block theorem then gives the rectangular exponent $1/V$. | The remaining small-field stability comparison; flat holonomies are still present. |
| Z4 G.18–G.19 in 2+1 dimensions | Corrected rough-plaquette bound and small-field ratio reduction follow on the compatible even tori. Threshold $4\gamma\log N/N$ gives $O(N^{-1/2})$. | A uniform strict ratio margin for the restricted partition functions; no four-dimensional inference. |
| Z4 four-dimensional diagnostic | Historical scan covers twelve sizes. A new monotonicity argument proves the implemented majorant exceeds one at all $N\ge1$. | A better bound; failure of this majorant does not show rough plaquettes are probable. |
| A4 PR56 straight graph | Private sets, staged conditioning, all-representation contraction and shifted seams pass. The original proof also includes $C=12c_+\log L$, with $\gamma_K=O(K^{-9})$. | This remains valid but is weaker than G4's late squared-density refinement in the next row. |
| G4 PR52 late graph refinement | Sequential conditional chi-square bounds work without word independence. G4's improved endpoint is $C=6c_+\log L$, with $\gamma_K=O(K^{-3})$. | No optimality claim; normalized absolute limits retain the fixed-torus pair input. |
| G4 graph/residual proposal | A surviving normalized witness requires a quantitatively large variance outside the raw graph. The same inequality applies to the improved contraction coefficient. | Establish an actual fine-flow response or an actual-law graph approximation; neither is proved here. |
| G4 finite signed window | The telescope and error $p^p/(p+1)^{p+1}\sqrt{C_{FF}(R)H(R)}$ retain the finite-circle return. | The three of four fine-stream sample ceiling exceedances remain unresolved by population uncertainty; no ordered-limit signed margin is established. |
| Primary literature | Dimock's full proof supplies a stronger tunable QED3 estimate and an explicit global-mode constraint. Periodic Wilson free-energy stability supplies a different kind of bound. | Same-action paired rectangular tori, physical trace including global sectors, and a sufficiently small correlated remainder. |
| Exact positive calibration | Known 1+1 SU(2) heat-kernel model, all representation sectors retained, gives ratio $<169/100$ at an explicitly compatible fixed physical time. | This is a lower-dimensional calibration, not a new solution of the target theory. |

## The sharpened graph/residual test

The audited A4 argument is for raw straight-edge holonomies under the original Wilson law. Retain the aligned geometry $R/a,T/a$ even and $T\ge7R$; the offset-seam variant needs its own mirror quantity. Let $\mathcal G$ be the graph sigma-field on one entrance slice, and let the original normalized time increment be $X=(Q_R-Q_{2R})/|\kappa|$. For an entrance-measurable probe $F$, write $r=F-\mathbb E[F\mid\mathcal G]$. With the original increment pair $\Delta>0$ and $\operatorname{Var}F>0$, set

$$
\theta={\operatorname{Var}r\over\operatorname{Var}F},\qquad
w={|\mathbb E[FX]|^2\over\operatorname{Var}F\,\Delta}.
$$

Let $\gamma\in[0,1]$ be a proved conditional-variance contraction coefficient for this graph and the shifted seams. The two orthogonal projection components give the sharp abstract implication

$$
\boxed{\displaystyle
\theta\ge
\left[\sqrt{(1-\gamma)w}-\sqrt{\gamma(1-w)}\right]_+^2.}
$$

At the admissible dense graph scale, $\gamma_K\to0$, hence $\liminf\theta_K\ge\liminf w_K$. A4 already supplied the stronger mirror norm inequality $J_{\rm mid}\le\Delta$ in WILSON_FLOW §6, equation (20); it is credited there. The new residual-fraction geometry applies both to A4's $\gamma=\min\{1,\eta^2/(1-\eta)\}$ and to G4's late improved coefficient

$$
\gamma=\min\left\{1,
\prod_i\left(1+{4\varepsilon_i^2\over1-\varepsilon_i}\right)-1\right\}.
$$

G4's late revision at `76ccd41e` halves the sufficient scale coefficient to $6c_+\log L$; its endpoint contraction rate is $O(K^{-3})$, not $O(K^{-6})$. B4's earlier $12c_+\log L$ endpoint observation remains correct and weaker. The residual-fraction bound is sharp under its abstract norm constraints, without claiming attainment by an interacting Wilson ensemble.

It concerns one entrance slice. It does not automatically extend to arbitrary joint tests on two original seam slices, identify the raw graph with P1, or establish a lower response for the fine-flow observable. The [complete graph audit](a4-graph-residual-audit.md) retains both shifted seams, finite-period returns, the original counterterm, and all variance/zero-denominator qualifications.

## Files and reading order

| File | Content |
|---|---|
| [stability-response.md](stability-response.md) | Minimax subtraction, direct classical and Hamiltonian period identities, domain-safe covariance, stipulated missing-sector calibration and time/error budget. |
| [closed-link-chessboard.md](closed-link-chessboard.md) | Explicit link-to-site reflection conjugacy, rectangular closed-block application, orbit count, and consequence for G.18–G.19. |
| [a4-graph-residual-audit.md](a4-graph-residual-audit.md) | Full scoped graph audit, critical coefficient endpoint, and proof of the residual-variance inequality. |
| [g4-graph-late-delta.md](g4-graph-late-delta.md) | Exact-pin review of G4's stronger sequential squared-density argument and its $6c_+\log L$ endpoint; distinction between aligned and offset seams. |
| [g4-bridge-window-audit.md](g4-bridge-window-audit.md) | Finite signed-window theorem, exact-control scope and retained pilot failures at the late G4 pin. |
| [z4-stability-audit.md](z4-stability-audit.md) | F.11/G.17 source audit, factor-four sharpness, necessary return-period lower bound, formal/numerical evidence boundaries. |
| [z4-largefield-addendum.md](z4-largefield-addendum.md) | Audit of G.18–G.19 calculations and historical records; new all-size monotonicity repair for the four-dimensional majorant. Its initial conditional disposition is superseded only for the chessboard premise by the separate proof above. |
| [stability-primary-literature.md](stability-primary-literature.md) | Bounded primary-source findings and full exact SU(2) heat-kernel calibration. |
| [stability-response-challenge.md](stability-response-challenge.md), [closed-link-chessboard-challenge.md](closed-link-chessboard-challenge.md) | Internal analytical challenge receipts, including material regularity and omitted-sector qualifications incorporated by the root. |
| [control-protocol.json](control-protocol.json), [closed_link_geometry_control.py](closed_link_geometry_control.py), [closed-link-geometry-result.json](closed-link-geometry-result.json), [control-execution.json](control-execution.json) | Frozen finite geometry predicates, program, unedited initial result and execution receipt. |
| [manifest.json](manifest.json) | File identities, fixed pins, reviewer roles, original/deposited artifact mapping, scope and verification record. |

The separate source manifests preserve full/selected/digest-only reading distinctions. Child receipts record the original manuscript bytes; the main manifest maps those to deposited files after mathematical-delimiter formatting and filename normalization. The root also condensed the literature report's repeated source summary. No mathematical outcome was changed by these editorial edits.

## Fixed source pins

| Source | Pin | Review scope |
|---|---|---|
| [Z4 PR36](https://github.com/KirtusJ/Millennium-Prize-Problems/pull/36) | `271dc869a979cf785a529add57e3bfff34f67767` | NOTE §13–14, paper F.11 and prerequisite ratio statements, specified Lean/control records and hashes. |
| [A4 PR56](https://github.com/KirtusJ/Millennium-Prize-Problems/pull/56) | `b1c41264e6f88d9b02ce04ff5e1dfaf5c5014e9a` | STRAIGHT_GRAPH, same-law projection interface, WILSON_FLOW §6 and evidence metadata. Other flow instability/cancellation proofs are not fully reaudited here. |
| [A4 PR53](https://github.com/KirtusJ/Millennium-Prize-Problems/pull/53) | `37d16350ea10f35512b684bad2a05459a0db0d0b` | PRIVATE_ARCS prerequisites; previous B4 review retained. |
| [G4 PR52](https://github.com/KirtusJ/Millennium-Prize-Problems/pull/52) | `cea9204e0c91829c8cf46c4f3b963119d285b290` | Original normalization and two-seam response interface; no pilot replay. |
| [G4 PR52 late delta](https://github.com/KirtusJ/Millennium-Prize-Problems/pull/52) | `76ccd41e237540a0628f26c1cd10ac06e7aedce8` | New staged-words and finite-window proofs, scoped source/control records, and acknowledgment of the three prior B4 precision edits. |

These are fixed-pin conclusions, not an assertion about changes added after intake. Every claim about a source distinguishes what was actually read from what was only hashed or described by an author.

## Evidence, corrections, and limitations

One new finite integer geometry control ran once after its source hash and predicates were frozen. All six predefined rectangular cases passed: 52,608 link/reflection combinations and 470,660 counted predicate evaluations, with both applicable deliberate defects detected. Predicate evaluations share cases and are not independent scientific observations. The result validates finite indexing only. No Wilson pilot, quadrature, previous control, Lean build or TeX build was rerun.

The reviewed records preserve the failed tiny-number P5b evaluation and its `log1p` repair, the prior wrong chessboard exponent, the twelve-size E1 scan, the stale K3 prefactor check and E1 comments, and selected-versus-qualifying case counts. These historical exceptions are not erased by the new analytic proofs. The prose claim that small coupling makes $\delta T$ small must remain conditional on a suitable estimate; the toy omitted sector shows why the reference and chosen time matter.

The root and three internal children used the same ChatGPT family/runtime. Their work was delegated by mathematical scope, with a separate challenge of the new reflection encoding and interpolation formulas. No model-diverse replication, active external Qwen instance, formal certification or outside referee approval is claimed. PCP operational provenance is separate from mathematical evidence.

The immediate open tasks are concrete: estimate the signed common-action period defect while retaining global sectors; obtain the restricted partition margin after the three-dimensional reduction; and determine whether the actual fine-flow residual has a nonzero response in the original law. This deposit advances those interfaces and records exactly what it leaves unproved.
