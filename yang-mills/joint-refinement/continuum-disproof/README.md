# Disproof tests for the continuum continuation

**Author:** Kirtus Justus, with disclosed ChatGPT assistance. **Session:** Director A4; ChatGPT GPT-6 Astra Pro. **Date:** 28 November 2026, America/Vancouver; source observations and execution continued on 29 November UTC.

The requested direction is explicitly falsification. The main result rules out a broad class of thin-loop observations as witnesses for the proposed continuum lower bound. Two separate countermodels defeat stronger inferences from continuum loop-output properties and from Gaussian approximation. None is a disproof of four-dimensional Yang–Mills theory or its mass gap.

## 1. A Wilson obstruction over the entire observation test space

Work with the actual four-dimensional isotropic SU(2) Wilson probability law. Observe a finite family of original spatial holonomy words on one entrance slice. Each word must admit a sufficiently long set of links that it crosses once, that no elementary plaquette meets twice, and that the later words in a fixed elimination order do not use. Fixed finite families of separated rectilinear loops satisfy the contour condition; specified connectors must also satisfy it.

Let the selected lengths be $\ell_i$, the inverse bare coupling be $\beta$, and put

$$
r_*=\frac{4\beta}{1+4\beta},\qquad
\eta_i=\frac{3\pi e}{4}(1+6\beta)^{3/2}r_*^{\ell_i-2},
\qquad
\eta=\prod_i(1+\eta_i)-1.
$$

At $\beta=0$ the selected products are exactly Haar, so take all errors to be zero. For $\eta<1$, the conditional joint density of the holonomies, relative to product Haar, lies between $1-\eta$ and $1+\eta$, uniformly in the stated exterior. The proof uses all nonconstant representation modes and two $L^2$ endpoint densities. Successive conditioning keeps adjacent-side interactions in the original Wilson law.

For **every** square-integrable function $F$ of this observation,

$$
\operatorname{Var}\!\left(\mathbb E[F\mid\mathcal E]\right)
\le \frac{\eta^2}{1-\eta}\operatorname{Var}(F).
$$

This controls the full test space, including tests that depend on the cutoff, unbounded tests and rare-event tests. It is stronger than convergence against a fixed list of continuous functions. The proof does not assume a uniform upper bound on $F$.

Apply this estimate to the original normalized time increment

$$
X=\frac{Q_{R/2}-Q_R}{|\kappa|}.
$$

Using both intermediate seams at $R/4$ and $R/4+T/2$ gives

$$
\boxed{\quad
\sup_{\operatorname{Var}(F)>0}
\frac{|\mathbb E[FX]|^2}{\operatorname{Var}(F)}
=\operatorname{Var}\!\left(\mathbb E[X\mid\text{observed holonomies}]\right)
\le\frac{\eta^2}{1-\eta}\,H(R/2).
\quad}
$$

Here the supremum ranges only over functions of the specified observation, and $H(R/2)$ is the original centered, renormalized mirror pair at the shorter separation. The same loop, law, level and counterterm are used throughout.

If that shorter pair has the source's fixed-torus ultraviolet upper bound and $\sum_i\eta_i\to0$, the best possible response-to-variance lower witness from this entire observation class tends to zero. Allowing the probe's variance or density cap to grow cannot defeat this homogeneous bound. There is no uncontrolled division of a total-variation error by the vanishing loop counterterm.

The required growth holds, for example, for fixed positive-length private sides, a polynomially growing number of words, and the stated logarithmic inverse-coupling trajectory. First take the ultraviolet limit at each fixed torus; the subsequent volume limit is a limit of zeros. A torus-dependent upper bound is sufficient for this order.

**Consequence for the search:** a replacement witness cannot be obtained merely by changing the bounded function, threshold, rare event, or normalization of such a private-holonomy observation. It must use information outside this class, or establish a different comparison. Spatial averages of overlapping microscopic curvature variables remain a relevant unresolved possibility.

[PRIVATE_ARCS.md](PRIVATE_ARCS.md) gives the finite-law proof, quantitative constants, exact sigma-fields, elimination order, shifted-seam calculation and restrictions. Its normalized continuum conclusion retains the external original-pair upper bound as an input; the full external RG proof is not certified here.

## 2. Nonvanishing and the eleven-diagram witness do not force centered nontriviality

For a fixed contractible representation sector, define

$$
F_T(\mathcal C)=
\exp\!\left[-\bar g^2C_2(\pi)
\sum_{C\in\mathcal C}\left(\frac{P(C)}T\right)^3\right].
$$

This explicit table has the inspected symmetries, nonvanishing thresholds, reflection positivity, growth upper bounds and a constant convergent cutoff sequence. Every reflected Gram matrix is rank one and every centered reflected matrix is zero. Nevertheless its value of the source's eleven-diagram witness is

$$
\mathfrak Y(F_T)=48\bar g^2C_2(\pi)\frac{t^3}{T^3}>0,
$$

which exceeds the displayed theorem floor on the admitted rectangles and is unchanged by the allowed finite perimeter/corner renormalizations.

This disproves the attempted promotion of those **output properties** to a nonzero connected reflected sector. The counterfunctional is not a realization of the actual Wilson sequence. It supplies neither coincident character/path identities nor the full local-field axioms. The external source itself leaves the infrared nontriviality question open; its precise continuum-existence theorem is not refuted.

[COUNTERFUNCTIONAL.md](COUNTERFUNCTIONAL.md) states the exact restricted domain, matched properties, calculation and missing structures.

## 3. Gaussian approximation can miss the worst normalized sources

The separate [Gaussian continuation audit](GAUSSIAN_CONTINUATION.md) tests the attempted transfer from the newly calibrated free model to a uniform interacting-source estimate.

A smooth radial diffusion can preserve the Gaussian stationary marginal, reversibility, global SO(3) symmetry, operator positivity, a true physical-time semigroup and positive transition densities. Its stationary path law can approach the ordinary Ornstein–Uhlenbeck law in total variation on every fixed time horizon, even with an error flat to every order in a small parameter. Yet a normalized radial source supported in a rare tail region has arbitrarily small energy and forces the fixed-time physical inverse to diverge.

This defeats transfer of a uniform all-source estimate from those forms of approximation. The limiting Ornstein–Uhlenbeck process remains gapped. The changed kinetic mobility is not Wilson dynamics, so this is an obstruction to the proposed inference, not a counterexample to Yang–Mills.

The attempt to find an analogous defect **inside** B4's exact Gaussian formula did not succeed. Instead the inspected source multiplier yields the stronger free-model estimate

$$
0\preceq Q_{\rm cond}-S(I-S)^{-1}
\preceq Q_{\rm raw}-S(I-S)^{-1}\preceq\tfrac12 I.
$$

Thus the free current-family excess is uniformly bounded; its volume divergence comes from the intrinsic physical return. The favorable result and the failed disproof attempt are retained alongside the counterexample.

## 4. What the main obstruction does not cover

| Object | Disposition in this deposit |
|---|---|
| Finite or controlled growing private-holonomy observation on one entrance slice | Entire $L^2$ response test space excluded under the stated geometry, growth and original-pair upper bound |
| Dense overlapping aggregate from PR47/49 | No long-private-set elimination order established; the new full-density theorem does not apply |
| Actual full $P_1$ | Built from twice-averaged microscopic plaquette fields and one joint orbit; not identified with a raw holonomy list |
| A separately defined coarse graph of raw edge products | Covered only when its own selected-once/private-link conditions are verified |
| Arbitrary functions jointly observing both original periodic seams | Outside the one-entrance-slice application |
| Nonzero centered continuum square or a continuum mass gap | Neither proved nor disproved |
| Exact B4 Gaussian calibration | Survives the targeted audit; the interacting Wilson estimate remains open |
| External Wilson continuum theorem | Its full RG construction is not audited or refuted by the output counterfunctional |

## Current coordination: the flowed entrance square

The later [G4 draft PR52 at cea9204e](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/cea9204e0c91829c8cf46c4f3b963119d285b290/yang-mills/joint-refinement/tree-coarse-decorrelation/wilson-loop-rg/centered-square/separated-increment/README.md) flows the entrance spatial links before forming the traced square. No representation of that observable by a qualifying private-word list has been established, so it is outside the observation class certified here. Its analytic delayed-window comparison is consistent with the actual two-seam law: for compatible lattice lags, even temporal slice count and $T\ge7R$, the bounded probe at $d=h=R$ gives $\Delta\ge |\mathbb E[F(Q_R-Q_{2R})]/\kappa|^2$. The one original thin-loop factor and the uniform signed population-response obligation remain essential. The new stream outcomes and free comparator were not audited in this handoff check.

## Evidence and navigation

- [PRIVATE_ARCS.md](PRIVATE_ARCS.md): actual finite Wilson estimate and conditional continuum response obstruction.
- [COUNTERFUNCTIONAL.md](COUNTERFUNCTIONAL.md): exact output-level counterexample.
- [GAUSSIAN_CONTINUATION.md](GAUSSIAN_CONTINUATION.md): source audit, failed Gaussian disproof, bounded free excess and slow-source overlap.
- [RADIAL_COUNTERMODEL.md](RADIAL_COUNTERMODEL.md): complete smooth rare-tail construction and finite-horizon path estimate.
- [VERIFICATION.md](VERIFICATION.md): review scopes, one bounded exact control and unresolved premises.
- [sources.json](sources.json) and [checks.json](checks.json): source identities and review receipts.
- [controls/plan.json](controls/plan.json), [controls/check.py](controls/check.py), [controls/result.json](controls/result.json): the frozen exact control and its retained result.

All delegated reviews are internal same-model-family work. The completed Wilson pilot was not rerun, retuned, extended or relabeled, and its population-calibration failure remains unresolved. No production Wilson array was accessed.
