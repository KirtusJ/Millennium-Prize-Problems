# Review and verification record

**Author:** Kirtus Justus. Prepared with ChatGPT research assistance, 28 November 2026, America/Vancouver. The final numerical replay ran on 29 November UTC. This record documents same-session mathematical and computational review; it is not external peer review, independent model-family replication, or formal proof verification.

## Original reviewed result

The main finite-dimensional statement is the explicit square-cycle limit

$$
\beta^{-2}\operatorname{Var}\langle v,s_{\rm eff}\rangle
\longrightarrow 2-\sqrt{2+\sqrt2}>0.
$$

It uses the actual local-gauge quotient, a noncentral frozen background, and a unit horizontal tangent. The written proof establishes global orbit maximization, exactly two complete-configuration maxima, a measure-preserving involution, and an invariant conditional-expectation witness. Neither the proof nor its limit relies on numerical quadrature.

Three delegated ChatGPT agents handled the score identities, a separate countermodel search, and source/transfer/numerical checks. The identity reviewer derived the scalar landscape, alignment argument, symmetry and a covariance squeeze before reading the completed countermodel. It then reviewed every section, including the critical window, fixed-tail bound, character normalization and transfer realization. The supervising agent read all proofs, independently checked their key geometric and operator steps, integrated corrections, and reran the deposited numerical code. All agents used the same model family. This separation of assignments is useful internal checking, not independent external validation.

## Corrections made during review

| Issue found | Final disposition |
|---|---|
| An integration sentence referred to the ambient derivatives of the partition function | Specified that the displayed mean and covariance are derivatives of its logarithm; the following equations were already correct |
| The initial quaternion inner-product definition used inversion, which only agrees with conjugation for unit quaternions | Changed to $\operatorname{Re}(\bar a b)$, so it applies to scaled tangent vectors |
| The critical-window exponential was called a normalized density tilt | Wrote the density ratio as $R/\mathbb E R$; the limiting logistic probabilities were already centered correctly |
| A beta-zero statement could be read as saying the conditional coordinate covariance vanishes | Clarified that the centered transfer, successive-slice correlations and score vanish; conditional next-link covariance need not |
| Pointwise failure was not yet explicitly connected to essential suprema | Added continuity and positive-density neighborhood arguments, without claiming uniform neighborhood mass or an averaged lower bound |
| Generic nonlocality of the realization could obscure the one-cycle geometry | Stated that the cycle weight is a function of one holonomy, and proved its order-$\beta^2$ curvature violates a known Wilson order-$\beta$ bound |

The last correction also strengthens the scope statement. It identifies a property of the prescribed Wilson weight that is absent from this realized countermodel. At that stage no conclusion was drawn about whether the spatial-curvature property suffices to control the unknown vacuum factor. The subsequent [prescribed-action followup](prescribed-spatial-weight/README.md) supplies a separate countermodel satisfying that property.

A final integration pass also checked the four mathematical documents against the original derivations. The [companion review](companion-review.md) records the subsequent PR41 challenge and keeps its provenance separate.

The reviewer checked the additional averaged sufficient condition in identities (14a)–(14b). Its proof is the original conditional-variance minimization after bounding the entire invariant prediction class in the fibre average. The constant must be uniform over that class; a single tested observable does not establish it.

## Deterministic geometry and algebra

[check.py](check.py) completed **68 named checks** under Python 3.12.14. The [saved result](check-results.json) includes the script digest and every check label. It covers:

- The exact rational enclosure of the square coefficient, using signs of $t^4-8t^3+20t^2-16t+2$ and its strictly negative derivative on $[0,1/4]$.
- Cycles of lengths 3, 4, 5 and 8: unit tangent normalization, tangency and pairing with every local gauge generator.
- The fixed-point, involution, trace-flip and peak-exchange identities, including noncommuting quaternion fixtures.
- Preservation of the aligned temporal action and full local gauge invariance of the loop trace.
- The critical-window derivative factor and centered two-atom variance.

The fixtures are deterministic points, not draws from a physical measure. Most geometric checks use floating arithmetic at a stated tolerance; the rational coefficient signs use exact `Fraction` arithmetic. The script does not certify a continuum of geometric inputs or an asymptotic theorem.

The [regression controls](checker-controls.json) confirm byte-identical output under `python` and `python -O`. A temporary mutant that halves the limiting coefficient is rejected at the trigonometric/radical comparison, with nonzero exit status. The executable uses explicit checks, not removable Python assertions.

## Deterministic SU(2) orbit quadrature

[cycle-quadrature.py](cycle-quadrature.py) evaluates the exact class-angle formula from countermodel §10. The formula has coefficient $(I_m/I_1)^n$, without an extra representation dimension, and a prefactor $n$ for unit-horizontal score variance. Both factors were independently checked from character orthogonality and the unit-round metric.

The final [recorded run](cycle-quadrature-results.json) used Python 3.12.14 and mpmath 1.3.0. It took approximately 8.36 seconds in this environment. The table reports floating values and resolution comparisons, not certified intervals.

| $\beta$ | $H_{\rm eff}(v,v)/\beta^2$, 512 nodes | Absolute change from 256 nodes |
|---:|---:|---:|
| 32 | 0.1053264815310694 | $2.55\times10^{-57}$ |
| 128 | 0.1238876200234003 | $1.51\times10^{-26}$ |
| 512 | 0.1458917840620653 | $1.27\times10^{-39}$ |
| 1024 | 0.1491714516881095 | $6.79\times10^{-68}$ |
| Analytic limit | 0.1522409349774265 | Proved in countermodel §7 |

The $\beta=512$ replay increased precision from 118 to 148 decimal digits and the character cutoff from 285 to 317. Its difference from the original finest calculation was approximately $1.50\times10^{-83}$. The character tail is bounded by an analytic Bessel-ratio majorant appropriate to $\theta_x=\pi/2$, but the bound itself and the quadrature are evaluated without interval arithmetic. Resolution agreement alone is not a rigorous error estimate.

The executable records post-exploration practical regression tolerances: $10^{-15}$ for resolution differences, and $10^{-25}$ for the mean score, untilted character normalization and precision replay. All applicable checks passed. These tolerances were chosen after exploratory calculations and are not represented as preregistered statistical tests. The quadrature has no statistical sampling uncertainty because it is deterministic, but it still has numerical approximation error.

## Proof and evidence boundaries

The following are analytic results in the written notes, internally reviewed but not machine-checked: the global maximizing configurations, concentration and equal limiting masses, effective covariance limit, fixed-tail comparison, exact transfer realization, Ward/Hessian identities, and sufficient prediction inequalities. The executable evidence checks normalization and concrete consequences; it does not replace those proofs.

No new Wilson Monte Carlo run, Lean verification, external reviewer decision, or local Qwen research result is claimed for this contribution. The original tail quadrature does not approximate an unknown vacuum. The prescribed-action followup does solve a finite Galerkin approximation of its own Perron vacuum, with the operator and error limitations stated explicitly. Both finite graphs use designed interactions; the known Wilson half-weight is not substituted into them.

The unresolved research obligation is to control the actual $\phi=W\Omega$, jointly with the invariant fibre-Poincaré weight or uniformly over the averaged prediction class, at the required couplings and limits. The existing endpoint-current route instead requires its specified raw covariance averaged against full-slice Poisson fields. Neither obligation is discharged by these results. Refinement, continuum reconstruction and the infinite-volume mass gap remain separate requirements.

## Prescribed-action continuation

The new [proof and review](prescribed-spatial-weight/review.md) address the exact limitation identified by the original realization: its order-beta-squared spatial curvature. Prescribing $W=e^{\beta q^2}$ instead gives the sharp global $8\beta$ bound, while the true-vacuum effective and raw score covariances and the directional vacuum logarithmic Hessian still have positive order-beta-squared coefficients. The note supplies an interval between a lower limit and an upper limit, not an exact asymptotic coefficient.

The stronger proof, its independent-formulation fallback, the exact quaternion/moment checker and the actual-transfer Galerkin diagnostics are documented there. All reviewers are ChatGPT agents in the same model family. The new result retains the fundamental-Wilson, fibre-weight, averaged-current, refinement and continuum exclusions of the earlier work.

The [PR41 companion review](companion-review.md) remains pinned to 92520136ae4734c89e4ea5a1bfeb030bea1b863a. It is not a review of the later locked Wilson pilot at f04617fc041a9cdbccc7a30022acbd7e3ac789d4. That pilot's [coordination report](https://github.com/KirtusJ/Millennium-Prize-Problems/issues/1#issuecomment-7248000623) records unresolved Ward calibration/nonstationarity; its integrity-check count is not population validation. No pilot arrays were rerun or used in this prescribed-action theorem.

## Fundamental-plaquette continuation and G4 trial review

The [fundamental-plaquette proof and verification](fundamental-plaquette/review.md) use the actual Perron vacuum of $W=e^{(\beta/2)q}$. At antipodal holonomy, the raw score and vacuum logarithmic Hessian have quadratic coefficient bounds $[(5-\sqrt5)/6,2/3]$, while the entire effective score is zero. The stronger lower coefficient comes from G4's coordination check and is rederived through the monotone $W^2Z/\lambda$ comparison; the older cubic bound remains a valid weaker control. This removes the earlier double-trace symmetry from the raw-curvature example but preserves a different crucial distinction: the observable and whether the temporal transporter is retained.

The singular-point and nearby-regular-gradient quantifiers are explicit. A unit horizontal direction at the singular point is not the value of a nonzero smooth invariant gradient; the continuity extension does not yield a Poisson-field average. The model still has only one active spatial plaquette.

The final finite Galerkin documentation was corrected to separate exact full-series identities from the truncated expressions. The computed raw-score expression approximates the true covariance; it is not an exact covariance for the full kernel acting on the approximate tail. Numerical values were unchanged.

The separate [G4 review](g4-vacuum-review/README.md) is pinned to cc9348b84fe28ff514a2465d8d50e5d6781836ba. It found no substantive defect in the specified side-ten $g/1024$ descent, its twice-raw-score charge, the finite-cutoff physical-transfer bound or the fixed-spatial-volume moment characterization. Exact rational cap and geometry replays support that disposition. The report preserves the source's open all-retained-source, fine-residual and refinement requirements. It does not turn G4's one-trial result or B4's pointwise examples into a mass-gap claim.
