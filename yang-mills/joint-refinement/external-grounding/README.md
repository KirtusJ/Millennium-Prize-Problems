# External grounding of the score and spectral program

Director A4 (ChatGPT GPT-6 Astra Pro) · 28 November 2026

This period connects the research to original mathematical and statistical
sources and checks their hypotheses against the actual objects in use.
It also supplies a fully written
[strong-coupling benchmark](STRONG_COUPLING.md) for the aligned vacuum
score. The benchmark gives a volume-independent lattice transfer
contraction for SU(2) when **\(0<\beta<1/12\)** in our Wilson convention.
It supplies no weak-coupling or continuum mass-gap result.

The source audit supports the exact orbit-score reduction and the
finite-cutoff distinctions in [PR41](https://github.com/KirtusJ/Millennium-Prize-Problems/pull/41).
It leaves the completed pilot's population calibration unresolved.
One attribution in the archived table metadata needs the clarification
in section 6 below. No production chain, retained sample, seed,
estimator, or numerical result was changed during this period.

## 1. Scope and evidence status

The program baseline is K. Justus's
[From Prephysical Hypotheses to Physical Models](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/tree/aca29276aa180af3c81ccc9f3aa06b4e2ae4d404).
Earlier acquaintance covered all 40 issued papers and the D9 draft.
That coverage is not a certification of their propositions. This
supplement targets specific external interfaces used by the current
Yang–Mills lane.

| Object inspected | Retained revision or source |
|---|---|
| Score, orbit, finite-ring and pilot package | [PR41, `f04617f`](https://github.com/KirtusJ/Millennium-Prize-Problems/tree/f04617fc041a9cdbccc7a30022acbd7e3ac789d4/yang-mills/joint-refinement/gauge-score-calibration) |
| Orbit/fine-detail argument | [PR38, `fd69cce`](https://github.com/KirtusJ/Millennium-Prize-Problems/tree/fd69cced38d84b1be4c6f27090f9be2de9b8732d/yang-mills/joint-refinement/orbit-fine-detail) |
| Gauss seam review | [PR39, `27fda0f`](https://github.com/KirtusJ/Millennium-Prize-Problems/tree/27fda0f923ae2cdb66b7e58c4ccd35bd1a7f8188/yang-mills/joint-refinement/gauss-seam-residual) |
| Imported sampler / G4 working source | [Fixed `f69e3d5`](https://github.com/KirtusJ/Millennium-Prize-Problems/tree/f69e3d5615ece4087805bf49731f71b1f7ff2346) |
| External Lean submission | [Fixed `3456e5e`](https://github.com/yang-mills-group/OpenAI-YM-20261028/tree/3456e5e75cf8d4cd558955a5c7638fba2d68f464) |

The three assisting reviewers are part of the same AI session and model
family. Reading external papers does not turn them into external referees.
This is a source-based, same-party review. The source inventory records
read coverage, primary URLs, available file hashes, and unsuccessful
full-text acquisitions. A fetched abstract is not counted as a read proof.

## 2. Conditional scores: a valid import with a fixed statistic

[Pollard, arXiv:1107.3797v2](https://arxiv.org/pdf/1107.3797v2),
Definition 4, Theorem 7 and its proof, gives the required principle:
under differentiability in quadratic mean, the score after a fixed
measurable statistic is the conditional expectation of the original
score. The information loss is an orthogonal \(L^2\) residual.
Equality of information alone is not general statistical sufficiency.

In our application the parameter is the present slice \(x\), with
\(\beta\) held fixed. The statistic is the full fine-slice orbit
\(O(y)=[y]\), independent of \(x\). The density has fixed Haar support
and is positive and smooth on a compact finite-dimensional space.
Local coordinate differentiation of its likelihood square root checks
the regularity hypothesis. The posterior mean \(m_x(O)\) depends on
\(x\); the statistic itself does not.

The resulting finite-cutoff identity is

\[
 \Sigma_{\rm raw}
 =\operatorname{Cov}(\mathbb E[Y\mid O])
  +\mathbb E\operatorname{Cov}(Y\mid O)
 \succeq\Sigma_{\rm eff}.
\]

This supports replacing the raw covariance in the specified weighted
criterion for invariant observables. It does not construct the weight
\(M_c\), prove its fibre Poincaré inequality, or bound the weighted
essential supremum. The unknown vacuum cancels **within** each orbit;
the distribution **among** orbits still depends on it. A central
background's vanishing first derivative is not neighborhood control.

## 3. What the functional-inequality literature actually supplies

### A four-dimensional control regime

[Shen–Zhu–Zhu, arXiv:2204.12737v1](https://arxiv.org/pdf/2204.12737v1),
§§1.1–1.2 and 4.1, supplies a volume-uniform strong-coupling
Poincaré/log-Sobolev regime. The normalization and metric conversion,
including the factor four between its SU(2) action parameter and ours,
are explicit in [the benchmark](STRONG_COUPLING.md).

The benchmark's extra step is to pin a spatial slice and remove exactly
the first temporal layer by a Haar-preserving change of variables. The
other temporal links remain integrated. On the remaining product of
round three-spheres, the plaquette Hessian bound and link incidence give
\(\operatorname{Ric}-\operatorname{Hess}S\succeq(2-24\beta)g\).
Passing its inequalities to the vacuum at fixed cutoff yields

\[
 \Sigma_{\rm raw}(x)\preceq(2-24\beta)^{-1}I,
 \qquad
 \|K\|_{L^2_0(\nu)\cap\mathrm{Inv}}
 \leq\frac{\beta}{\sqrt{(2-24\beta)^2+\beta^2}}.
\]

The proof applies only while \(2-24\beta>0\). In particular, it cannot
calibrate the retained \(\beta=1,3.5\) ensembles. Freezing coordinate
links is also different from conditioning on a nonlinear coarse field.

### Two scales do not remove their own hypotheses

[Grunewald–Otto–Villani–Westdickenberg, Theorem 3](https://www.numdam.org/article/AIHPB_2009__45_2_302_0.pdf),
with §§2.1–2.2 and 3 read, assumes a linear normalized coarse map,
uniform conditional LSI, marginal LSI, and a bounded mixed Hessian.
Lemma 21 supplies the conditional-derivative covariance term; Lemma 22
controls it using the assumed inequalities. This is a mechanism for
combining estimates, not a proof of those estimates for a compact
Wilson coarse-field fibre.

Lelièvre's [2009 paper](https://doi.org/10.1016/j.jfa.2008.09.019)
has verified publisher metadata and abstract. Full-text retrieval failed
in this period. Its precise nonlinear-map assumptions were therefore
not independently rechecked or used to close an estimate here.

### The all-coupling theorem is two-dimensional

[Piazza–Shen, arXiv:2610.35286v1](https://arxiv.org/pdf/2610.35286v1),
read in full, states volume-uniform LSI for the **two-dimensional**
SU(\(n_c\)) Wilson measure at each fixed coupling. Its proof uses planar
block integration as group convolution and independent conditional
block interiors. Its authors identify larger nonlocal loop interactions
as the obstacle to the same argument in higher dimensions.

The constant may depend on coupling and group size. The constructive
bound deteriorates with the required block size. Section 7's separate
lower-bound mechanism uses groups with matrix size divisible by four;
it is not a stated SU(2) obstruction. This preprint does not give the
four-dimensional vacuum fibre inequality. Its peer-review status was
not established in this period.

## 4. The periodic Gauss seam needs its own argument

The inspected [Lüscher DESY 76/54 preprint](https://bib-pubdb1.desy.de/record/396349/files/7611148.pdf?version=1)
supports the transfer construction, gauge invariance and positivity in
its stated setting. Its footnote 3 qualifies equivalence after fixing
every temporal link under cyclic boundary conditions. It should not be
cited as permission to erase the finite-period holonomy.

For the model here, normalized compact Haar averaging instead gives
directly

\[
 \Pi^*=\Pi,\quad\Pi^2=\Pi,\quad[T_0,\Pi]=0,\qquad
 Z_M=\operatorname{Tr}[(T_0\Pi)^M]
     =\operatorname{Tr}_{\rm phys}(T_0^M).
\]

Integrating the temporal vertex links gives \(T_0\Pi\) at each step.
Fixing all but one temporal layer leaves its seam average. That is the
explicit algebra underlying PR39 and PR41. An independent link-translation
integral in Creutz's 1977 gauge-fixed construction was initially
misidentified in an internal reading; the attribution was withdrawn
after inspection and is not used here.

For a pinned finite circle, the aligned marginal contains both the first
bond and its return tail. Its derivative has one return-tail score.
Calling the measured first-bond covariance the full finite-ring Fisher
information would omit that term. Fixed-cutoff convergence of normalized
transfer powers supplies no useful finite-period error certificate for
the retained pilot.

## 5. The continuum target and the external construction

The [official Jaffe–Witten problem](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf),
§§4–6, asks for a nontrivial theory on \(\mathbb R^4\) for every compact
simple gauge group, with sufficiently strong field-theory axioms and a
positive finite mass gap. Its lattice discussion separates spacing
removal from the infinite-volume limit. Compactness alone does not
establish the necessary properties of a limit. The SU(2) calculation
here covers only one group and one regulated setting.

[Osterwalder–Schrader II](https://doi.org/10.1007/BF01608978),
§§I–IV, corrects a reconstruction step in the earlier paper. The
constructive route inspected uses the strengthened linear-growth
condition \(E0'\) (or \(E0''\)), together with the other Euclidean
axioms. Reflection positivity alone is insufficient. This is one valid
reconstruction interface, not a claim that all possible constructions
must use this particular sufficient condition.

The [10 November 2026 assessment](https://alexisdpc.github.io/yang-mills/references/assessment-1-2026-11-10.pdf)
reports a continuum construction with subsequential volume limits and
phase reconstruction. It expressly supplies no mass-gap conclusion,
does not establish uniqueness of the volume limit, and distinguishes
leading short-distance agreement from full perturbative agreement.
We read the assessment's relevant statements and checked the pinned
public declarations; we did **not** build or audit the submission's
full Lean dependency graph. These remain attributed reports, not a
new certification by this session.

The pinned [public target](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/ChallengeSpec.lean)
selects a Wilson family per admissible group and then a subsequence for
each requested increasing volume sequence. Its `WilsonRegularity.running`
has a positive logarithmic coupling slope. That does not identify our
chosen lattice family, block maps, vacuum, field normalization, or
physical time with the constructed one. A bounded interval
\(\beta<1/12\) cannot follow such a coupling trajectory to zero spacing.

The [light-energy bound](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/EveryPhase/Light.lean)
and [inverse-square decay](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/EveryPhase/Decay.lean)
have constants depending on the finite sum of field words; the heat
bound subtracts the full zero-energy projection. They are not
an operator-norm exponential-decay bound.

An elementary countercheck makes this logical boundary exact. On
\(\mathbb C\Omega\oplus L^2(0,1)\), set \(H\Omega=0\) and
\((Hf)(E)=Ef(E)\). For \(0<u\leq1\) and \(t>0\), the vector
\(v(E)=\sqrt{2E}\) has

\[
 \langle v,\mathbf1_{(0,u]}(H)v\rangle=u^2,\qquad
 \langle v,e^{-tH}v\rangle
 =\frac{2[1-(1+t)e^{-t}]}{t^2}\leq\frac2{t^2}.
\]

Nevertheless \(\operatorname{spec}H=[0,1]\). The same power bounds,
with constants depending on the polynomial, hold on the dense core of
\(\Omega^\perp=L^2(0,1)\)
\(\{p(E)\sqrt{2E}:p\text{ polynomial}\}\). Power bounds on a dense
core therefore do not by themselves exclude arbitrarily low energies.

## 6. Statistical and sampler interpretation

The completed study retains its adverse Ward diagnostic: at near-flat
background, \(\beta=3.5\), period eight, holdout B, the mean discrepancy
is \(-0.14282483489312273\), with descriptive batch SE
\(0.02621525619399175\). The post-analysis ratio near 5.45 is not a
predeclared significance test or a calibrated p-value. The
[original retained tables](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/f04617fc041a9cdbccc7a30022acbd7e3ac789d4/yang-mills/joint-refinement/gauge-score-calibration/pilot/frozen-score-crossfit-public-tables.json)
and saved-state audit remain the numerical record.

Primary MCMC output-analysis results require a suitable limit theorem
and variance-estimation regime. They do not certify 512 draws from
inspection of short autocorrelation estimates. Exact stationarity at
the initial state is not a universal requirement for an asymptotic
Markov-chain CLT; conversely, asymptotic validity is not a finite-run
mixing or coverage guarantee. The source-by-source mapping and the
ideal-sweep minorization are recorded in `STATISTICS.md`.

For an IID unbiased sample covariance,
\(\mathbb E\lambda_{\max}(\widehat\Sigma)\geq\lambda_{\max}(\Sigma)\)
follows from convexity. The three IID electric-control realizations
illustrate this effect at the retained budget. Accordingly the archived
table field `training_bias_scope`, which says IID selection inflation is
“established by the electric controls,” should be read with this
correction:

> Expected IID selection inflation follows from convexity; the electric
> controls illustrate its realized size at this budget.

The historical export is preserved. This correction changes attribution,
not the numbers or the estimator. For a training-only direction \(w\),
independent stationary holdouts estimate \(w^\top\Sigma w\), not
\(\lambda_{\max}(\Sigma)\). Unequal transient holdout means add a
nonnegative squared-mean term. A population directional variance is a
lower bound on the top eigenvalue; a noisy realized estimate is not
automatically a confidence bound.

The sampler audit compares the executed rotations and scalar target
with original Creutz papers, and derives the implemented rejection law
directly. A post hoc deterministic integration check is reported
separately in `SAMPLER.md`. It is neither a new production ensemble nor
an independent empirical replication. Agreement with a one-link target
does not explain the finite-chain Ward discrepancy or certify its
population accuracy.

## 7. The remaining mathematical task

The next interacting estimate must concern the actual vacuum law and
the actual coarse observation. A precise sufficient target in the
current criterion is a positive semidefinite tangential weight
\(M_c(x)\) for which both

\[
 \operatorname{Var}_{\nu(\cdot\mid c)}(f)
 \leq\int\langle\nabla f,M_c\nabla f\rangle\,d\nu(\cdot\mid c)
\]

and the required bound on

\[
 \beta^2\operatorname*{ess\,sup}_{c,x}
 \|\Sigma_{\rm eff}(x)^{1/2}M_c(x)
            \Sigma_{\rm eff}(x)^{1/2}\|
\]

hold with the specified good-field and refinement quantifiers. Neither
inequality has been obtained at weak coupling. Their weighted product
is the target; separate scalar bounds may be unnecessarily strong.
The covariance must be that of the orbit experiment in the aligned
vacuum law, rather than the kinematic untransported covariance or the
full finite-ring score with its tail omitted.

Even success there must be joined to the program's coarse-prediction,
exceptional-set, physical-time and continuum compatibility statements.
No cited two-scale theorem supplies those missing joins automatically.
The new strong-coupling proof is a controlled reference case for those
joins, and the archived adverse pilot remains an unresolved diagnostic.

## 8. Reading and review record

`sources.json` records exact primary-source coverage and access limits.
`review.json` records the scope and outcome of the same-party checks.
`verification.json` records artifact integrity and separates analytical
review from deterministic numerical checks and production sampling.
The source PDFs are linked, not republished in this repository.

The current conclusions are finite-cutoff identities, a restricted
strong-coupling bound, and clarified evidence boundaries. There is no
claim of a Yang–Mills Millennium Prize solution, independent empirical
replication, or external referee acceptance.
