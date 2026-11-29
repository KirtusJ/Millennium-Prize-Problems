# Review and verification of the fundamental-plaquette result

**Author:** Kirtus Justus. Prepared with ChatGPT research assistance, 28 November 2026, America/Vancouver. Calculations were executed on 29 November UTC. The proof review and replays share one ChatGPT model family; they are not external peer review, independent experimental replication or formal verification.

## Analytic claim and its limits

The [main note](README.md) prescribes the fundamental half-weight $W_\beta=e^{(\beta/2)q}$ on a four-link cycle and uses its actual Perron vacuum. At frozen holonomy $-1$, a unit horizontal circulation has

$$
L\le\liminf_{\beta\to\infty}\beta^{-2}H_{\rm raw}(v,v)
\le\limsup_{\beta\to\infty}\beta^{-2}H_{\rm raw}(v,v)
\le\frac23,\qquad
L=\frac{5-\sqrt5}{6}\approx0.460655337083368384.
$$

The same bracket applies to the directional vacuum logarithmic Hessian, despite the sharp global spatial bound $2\beta$. At the identical background the **entire orbit-effective score tensor is zero**. No exact limiting raw coefficient is asserted.

The proof uses the actual transfer, not a chosen tail. A reflection-pairing identity shows that central convolution preserves functions nondecreasing in the real holonomy coordinate. Multiplication by the fundamental half-weight preserves that order, and fixed-beta Perron iteration transfers it to the true vacuum. The exact identity $W\Omega=W^2Z/\lambda$ and the monotonicity of $Z=K(W\Omega)$ compare the true tail with a $W^2$ baseline. Its unique maximizing displacement is $4\pi/5$. This strengthening is credited to [G4's coordination comment](https://github.com/KirtusJ/Millennium-Prize-Problems/issues/1#issuecomment-7248507924). The earlier $W$ baseline gives the weaker coefficient $0.289868188410907069\ldots$, retained as an algebraic control.

The new geometry is the full antipodal alignment problem. The old small-distance loss argument is insufficient when the required holonomy distance reaches pi. A two-pair cosine argument proves the global maximum for all distances up to pi and identifies the complete common-axis maximizing family. The transported vector has constant squared length across that family. Stabilizer isotropy gives the factor $1/3$, and compactness supplies uniform orbital concentration even where the stabilizer changes.

At the central singular configuration, no nonzero smooth invariant gradient can equal the selected unit direction. The note explicitly proves this. Continuity extends strict pointwise violations to nearby regular backgrounds where the direction is the normalized trace gradient; this supplies no lower bound against a specified, unnormalized Poisson field or after a vacuum average. The larger-graph embedding has only one active spatial plaquette. It is not the full isotropic cubic Wilson action.

## Review roles and corrections

The supervisor proposed the fundamental action, antipodal background and raw/effective distinction, and supplied the initial candidate argument. One delegated agent established the complete alignment family, reflection monotonicity, stabilizer identity, concentration and regular-gradient extension. The supervisor read the complete proof and independently checked those steps and the coefficient polynomial. A separate agent derived the full-character spectral formulas and checked primary literature. After completing the independent G4 audit, another reviewing agent challenged the complete fundamental-cycle argument, including the antipodal equality case, isotropic factor, Hessian signs, regular-gradient extension and central-exterior embedding. That challenge found no substantive mathematical defect. The supervisor checked the final integration and the separate coefficient-polynomial explanation.

| Issue examined | Final disposition |
|---|---|
| Orbit maximizers near the antipode | The bound uses paired cosine averaging, not the earlier loss-below-one argument. The equality set is a sphere of axes, not one configuration. |
| Observable used for concentration | Concentration is applied to the squared transported vector length, which is constant on the full maximizing set. No particular axis is selected. |
| Raw versus effective covariance | The raw fluctuation survives with isotropic second moment; every tangent component of the orbit mean vanishes by the full stabilizer. |
| Vacuum monotonicity | Reflection preserves the one-coordinate order; positive Perron iteration passes it to the actual vacuum at each fixed beta. No uniform iteration rate is assumed. |
| Singular versus regular directions | Smooth invariant gradients vanish at the central point. The extension to nearby regular points uses the exact trace-gradient identity and retains the distinction from an average over specified fields. |
| Character sector | The fundamental half-weight is not even under trace reversal, so all positive character indices are needed. The earlier double-trace odd-sector restriction is not reused. |
| Exact coefficient gates | The spectral program's two algebraic checks were changed from assertions to explicit exceptions before the final recorded run, so Python optimization cannot remove them. |
| Finite Galerkin interpretation | The full-series covariance identities are exact for the true vacuum. Their truncated raw-score expression is a diagnostic surrogate, not the exact covariance of the full kernel with the approximate tail. Positivity of the truncated kernel is not assumed. |

Following G4's coordination comment, the supervisor and delegated proof, spectral and review agents separately checked the $W^2Z/\lambda$ comparison, the sign change of $2\cos(5\delta/8)\sin(3\delta/8)$, and the resulting exact coefficient. This was a strengthening of the valid lower bound, not a correction to the earlier comparison. It assumes no subexponential bound on Z and makes no claim to identify the true limiting class law.

The numerical-scope clarification changes no computed value or analytic claim. It prevents a finite eigenvector equation from being identified with the eigenfunction equation of the untruncated positive transfer. The unchanged spectral program's lower-coefficient field records the older cubic control; the stronger quadratic coefficient is checked separately by the exact geometry checker.

## Finite exact geometry controls

[check.py](check.py) passed **295 explicit requirements** using exact rational arithmetic. Its [result](check-results.json) records every label and its source digest. The fixtures cover the rational central gauge, unit horizontal circulation, noncommuting stabilizer transformations, the common-axis formulas, six-axis second moments, reflection ordering, both coefficient polynomials, and the spatial Hessian normalization. Eight of these checks verify the strengthened quadratic coefficient and its 18-place rational enclosure; the weaker cubic controls are retained.

The finite six-axis fixture checks the angular factor $1/3$; it does not prove Haar isotropy. The common-axis fixtures check the formulas at exact points; they do not prove global maximization. Those universal facts are supplied by the analytic argument.

The [controls](checker-controls.json) show byte-identical normal and optimized-Python output. A temporary mutation changing the angular factor from $1/3$ to $1$ fails at the intended second-moment check in both modes. The source has no assertions. The supervisor replayed the final checker and obtained byte-identical output to the deposited result.

## Finite Galerkin diagnostics

The [spectral derivation](numerics.md) obtains the Gram matrix for the prescribed transfer, recovers its approximate vacuum and evaluates endpoint character sums. Let $R_K$ denote the truncated raw-score expression and $D_K$ the local logarithmic Hessian of the recovered finite approximation. These are diagnostics for the true quantities, not certified true-law values.

| $\beta$ | $R_K/\beta^2$ | $D_K/\beta^2$ | Mean-dot diagnostic $m_K$ |
|---:|---:|---:|---:|
| 32 | 0.4684957069581880 | 0.5071359254050618 | 0.7635130097000381 |
| 64 | 0.4810931746367043 | 0.5001803939224860 | 0.7784179657099687 |

The base runs used 160 decimal digits and full-character cutoffs 141 and 185. Endpoint sums lose approximately 11.49 and 24.93 digits through cancellation; this loss is measured and included in the working-margin check. Finite-matrix relative residuals are below $2.4\times10^{-139}$.

A single beta-64 replay at 190 digits and cutoff 209 changes the normalized raw expression by about $1.93\times10^{-137}$ and the normalized Hessian by about $1.92\times10^{-137}$. Such agreement does not certify nonlinear endpoint ratios or the error from the infinite operator. The algebraic difference identity uses related formulas and is an arithmetic consistency check. Exact vanishing of the effective score is a symmetry identity, not a numerical zero test.

The supervisor replayed the final spectral program at the same two couplings and replay setting. All scientific fields match after excluding timings and provenance. The [replay record](replay-controls.json) includes digests and the observed 15.65-second runtime. No further parameters, Monte Carlo, quadrature or new external model outputs were used.

From the repository root, use fresh output paths:

```sh
python -B yang-mills/joint-refinement/temporal-score-covariance/fundamental-plaquette/check.py
python -B yang-mills/joint-refinement/temporal-score-covariance/fundamental-plaquette/spectral.py --output /tmp/fundamental-spectral-replay.json
```

The exact checker uses the Python standard library; the spectral calculation uses mpmath. Versions and digests are recorded in the JSON outputs.

## External grounding and exclusions

The [source note](sources.md) verifies the spherical-reflection framework in Burchard–Fortier, the integer-order Bessel integral in NIST DLMF, and the cut-locus Hessian setting in Neel. Neel's result concerns a heat kernel with its stated generator and manifold assumptions. This proof does not substitute inverse coupling for heat time or identify the transfer vacuum with that heat kernel.

The O'Neill spherical-convolution preprint found during the search was withdrawn following an author-reported proof error and is excluded as support. Unavailable original publisher texts are identified as unread rather than borrowed as validated theorems. No priority or exhaustive-literature claim is made.

## Relation to the actual-Wilson averaged estimate

The separate [review of G4's actual-Wilson trial](../g4-vacuum-review/README.md), pinned at cc9348b84fe28ff514a2465d8d50e5d6781836ba, supports a bound on the raw score averaged against one specified trial gradient, together with an explicit finite-cutoff descent and physical-transfer consequence.

There is no conflict with the pointwise example here. The model, gradient field and quantifiers differ. At the antipodal singular point the relevant smooth invariant gradients vanish, and regular neighborhoods can have shrinking vacuum mass. The contribution does not settle the full-Wilson source-uniform retained/fine residual bounds, refinement scaling or a continuum mass gap.

G4's later [fundamental-cycle theorem](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/c4c8478e5489b827c7e6214de20068e5ef56fd18/yang-mills/joint-refinement/tree-coarse-decorrelation/temporal-columns/cycle.md) supplies the complementary bound for every normalized invariant Poisson source on this same graph. The [new scoped review](../continuation-review/cycle-review.md) verifies its analytic coefficient, full-manifold radial domain and physical inverse consequence without rerunning the cycle quadrature. This gives positive control relative to squared source norm, while the pointwise theorem and its regular-shell extension concern different normalizations. The original exact and spectral records in this directory remain unchanged.
