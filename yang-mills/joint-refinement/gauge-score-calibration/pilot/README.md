# Bounded finite-period covariance pilot

**The locked pilot is complete, with an unresolved adverse Ward diagnostic.** All 24 Wilson chains, nine IID electric arrays, and the fixed held-out analysis completed. Geometry, local-draw calibration and data-integrity checks passed. These passes do not establish that the Wilson observations represent their target population covariance. The adverse diagnostic is retained below; no chain was rerun, extended or tuned to change it.

The analytical results in the parent note do not depend on acceptance of these Wilson samples. No effective-orbit covariance, weighted fibre estimate, vacuum approximation or mass gap is measured here.

## 1. Fixed design and audit sequence

The original global manifest was fixed at **2026-11-28T23:54:55.819988Z**, SHA-256 `0f097a573a7ebb55bd64ad48927c401e143de555c9e6885bd2e0780b24b27ebc`. The public `planned-settings.json` gives a portable view. The original global manifest, manifest lock, calibration receipts and completion records are in `frozen-score-pilot-20261128/`; the complete original run is retained in the private checkpoint described below.

Eight Wilson conditions use spatial side 3, beta 1 or 3.5, time period 4 or 8, and identity or deterministic `nearflat` background with amplitude parameter 0.1. Each condition has a cold training chain, hot holdout A, and cold holdout B with distinct declared initialization/update seeds. Each chain has 256 warmup sweeps, 512 retained draws, thinning 2, batch length 32, and one overrelaxation per heatbath sweep. The tangent dimension is 243. Nine IID electric-product arrays use the same sample count and dimension at beta 0, 1 and 3.5.

The deterministic nearflat background has mean spatial normalized plaquette trace **0.9721251487**, minimum **0.8986332575**, and maximum link angle **0.1647935378** radians. A noncentral plaquette witness excludes gauge equivalence to an all-central field. These are geometric facts about the frozen input, not sample statistics; see `frozen-score-background-geometry.json`.

The analysis rules were fixed at 23:56:17.374888Z, and their pre-production acknowledgement confirms that no electric or Wilson array existed then. The implementing code was separately hashed before its assessor opened outcomes. A preserved pre-outcome wording amendment corrected an overly general claim of upward bias: IID direction selection inflates the expected top of an unbiased covariance estimator, while correlated or transient chains can have opposing covariance bias. It changed no estimator, direction rule, sample, condition or budget. The executed v2 hash is `52828d3c74dad987b954288288d6528e4d96734938b87082d6b20b9e2c7463ba`.

All 24 Wilson chains completed by **2026-11-29T00:01:19.798795Z**. The date in the study identifier remains its start date. Reported timestamps are UTC. Source and algorithm files are preserved as executed; their historical docstrings can still call the sampler a private draft.

## 2. What passed, and what did not follow

| Check | Observed result | Scope |
|---|---|---|
| Geometry and algebra | 69 predicates passed | Frozen masks, odd-side coloring, transport, gauge covariance, time reflection, update geometry and Haar controls |
| IID local-draw calibration | 152 moment predicates and eight unit-norm checks passed | 65,536 quaternions at each tilt 0, 1, 1.999, 2, 2.001, 3.5, 8, 24, with tolerances fixed before draws |
| Planned execution | 24/24 Wilson chains and 9/9 electric arrays completed | No rerun, extension, replacement or changed budget |
| Analysis integrity and linear algebra | 2,712 checks passed, zero defects | Hashes, shapes, states, checkpoint reconstruction, means/traces, eigen residuals and declared settings |
| Wilson population calibration | **Unresolved** | Ward discrepancies and descriptive errors do not certify stationarity or mixing |

The calibration tolerances use the bounded-moment Bernstein rule recorded in the manifest; the high-precision moment references are not interval enclosures. Integrity checks are not statistical tests of the Wilson law. No Ward significance threshold or acceptance gate was prespecified, so the observations below are not assigned a retrospective formal pass/fail level.

## 3. IID electric control: selection is visible at this budget

For independent electric links the tangent population covariance is exactly $c(\beta)I$, with $c(0)=1/4$ and $c(\beta)=I_2(\beta)/(\beta I_1(\beta))$. The direction is fitted on the training covariance only. Its evaluation uses the independent A/B statistic $\tfrac12\{w\cdot(Z_A-Z_B)\}^2$.

| Beta | Population variance | Training selected top | Independent holdout estimate | Descriptive batch SE |
|---:|---:|---:|---:|---:|
| 0 | 0.250000 | 0.697548 | 0.250035 | 0.014618 |
| 1 | 0.240194 | 0.673927 | 0.242933 | 0.008518 |
| 3.5 | 0.176424 | 0.488378 | 0.183184 | 0.010609 |

The zero-coupling row is shown unscaled: multiplying it by beta would hide both the Haar variance and the selection effect. A training maximum about 2.8 times the population variance already occurs in this exactly known IID model. It is not evidence for a larger physical covariance. Batch SE here and below is the standard deviation of 16 consecutive batch means divided by four; it is reported descriptively, without a confidence-bound interpretation.

## 4. Complete Wilson condition table

The table records **observed finite-chain quantities**, with the adverse diagnostic in §5 unresolved. Each condition selects its own training direction. Therefore columns from different conditions do not automatically evaluate the same observable.

| Frozen field | Beta | Period | Aligned training $\beta\widehat\lambda_{\max}$ | Aligned holdout $\beta\widehat V$ | Descriptive batch SE | Untransported holdout $\beta\widehat V$ |
|---|---:|---:|---:|---:|---:|---:|
| Identity | 1 | 4 | 0.671146 | 0.255875 | 0.010248 | 0.252586 |
| Identity | 1 | 8 | 0.652835 | 0.235640 | 0.013268 | 0.224949 |
| Identity | 3.5 | 4 | 1.599228 | 0.832220 | 0.058554 | 0.930963 |
| Identity | 3.5 | 8 | 1.645356 | 0.802755 | 0.037174 | 0.822112 |
| Nearflat | 1 | 4 | 0.681231 | 0.270514 | 0.019318 | 0.262495 |
| Nearflat | 1 | 8 | 0.654954 | 0.249656 | 0.015544 | 0.305580 |
| Nearflat | 3.5 | 4 | 1.574257 | 0.753364 | 0.047863 | 0.934665 |
| Nearflat | 3.5 | 8 | 1.651770 | 0.775082 | 0.047095 | 0.858094 |

The untransported target variance is known kinematically: its scaled value is beta/4, namely 0.25 or 0.875. Its training selected tops were 0.6816–0.7082 at beta 1 and 3.1588–3.1920 at beta 3.5. Those maxima cannot be read as estimates without sampling/selection qualifications of the known target top. The independently evaluated directions and all associated errors are retained in the full-precision tables.

At identity the *effective invariant first-order score* is exactly zero by the parent note's stabilizer argument; these nonzero aligned raw values are a different quantity. The generic-background raw values likewise do not evaluate posterior orbital means. Side 3 is not the dyadic two-link coarse construction, and no fibre weight is applied.

The analysis also transfers each period's training direction to both periods' independent holdouts. For example, the identity beta-3.5 direction trained at period 4 gives scaled values 0.832220 at period 4 and 0.751167 at period 8, a difference 0.081053 with descriptive batch SE 0.057528. The nearflat direction trained at period 4 gives 0.753364 and 0.870725, a difference -0.117361 with descriptive SE 0.062648. All 16 predeclared period comparisons are retained; neither these examples nor period agreement would certify a vacuum limit.

## 5. Adverse Ward diagnostic and retained limitations

For the prespecified one-site gauge generator, the exact target identity is

$$
\mathbb E[\beta q^2-r]=0.
$$

The largest absolute mean in units of its descriptive batch SE occurred for **nearflat, beta 3.5, period 8, cold holdout B**:

| Quantity | Recorded value |
|---|---:|
| Mean of $\beta q^2-r$ | **-0.14282483489312273** |
| Descriptive batch SE | **0.02621525619399175** |
| Naive draw SE, comparison only | **0.04190095186205618** |
| Mean of $q^2$ | 0.1884471801045668 |
| Mean of $r$ | 0.8023899652591064 |
| Mean of $q$ | 0.026176073431245252 |

The mean/SE ratio of about 5.45 is a descriptive ranking selected after examining all 24 retained Ward rows. It is not a preregistered significance test; neither the batches nor the draws have been proved independent. Fourteen of its 16 batch discrepancies are negative. At identity, beta 3.5, period 8, the training-chain discrepancy is also retained: **-0.0915373973**, with descriptive batch SE **0.0340261031**. The complete table includes every role, not just these exceptions.

Independent re-derivation confirms that the physical finite-ring tail is gauge invariant in the aligned future argument and the coefficient is beta. For the chosen local generator, $\|G_\xi X\|^2=6$ for either background, and $r$ is the average of $X_e\cdot Y_e$ over the six incident links. Changing that single time-zero temporal link induces the same local gauge action on the aligned future slice. Thus the identity can also be derived by conditioning on every other spacetime link; no vacuum identification is needed for it.

The completed post-outcome audit checked **102 saved states** across all six chains at beta 3.5 and period 8. Recorded endpoint diagnostics reproduced exactly. Independent incident-link and temporal-staple expressions for $q,r$ agreed within $4.5\times10^{-16}$; deterministic finite-angle action changes agreed within $1.18\times10^{-12}$. Every audited temporal link was active and changed across its 17 saved states. No concrete measurement, frame, staple, frozen-state or update-mask defect was identified. The program, fixed audit plan, complete results and separate implementation review are included.

For the worst chain, post-outcome batch lengths 16, 64 and 128 give descriptive SEs about 0.04082, 0.02880 and 0.03360. These are additional diagnostics; they do not replace the original batch-32 result. Selected lag correlations are small and mixed in sign, so the audit has not demonstrated that dependence explains the discrepancy. Finite-chain bias, sampling fluctuation and unresolved dependence remain possibilities, not established causes. The independent source review also found a nonblocking future failure-reporting limitation: some preflight errors stop before creating a structured failure JSON; none occurred in this run.

Absent a demonstrated explanation, these chains must not be described as validated population-covariance evidence. A local-draw implementation check, a short-chain autocorrelation diagnostic, and a full mixing argument are different obligations. No outcome was discarded and no further Wilson samples were generated to make the discrepancy disappear.

## 6. Files, data access and reproduction

`frozen-score-crossfit-public-tables.json` retains all 11 primary conditions, all 24 Ward rows, all 16 unchanged-direction period comparisons, all 33 seed/input-hash records and their full-precision mean/batch-SE/naive-SE values. `frozen-score-crossfit-selected-directions.json` retains all 19 selected vectors and canonical float64 hashes. The complete detailed analysis has SHA-256 `05a00f0e038e0d6cb67a802add523feb4df640eb57ad707dc47e7eeb972043cd`.

The raw arrays, every saved state/RNG checkpoint, complete chain receipts and detailed analysis are retained in the researcher's private checkpoint. **They are not publicly distributed in this GitHub package.** The public code and every seed permit regeneration, but this package does not claim that readers have direct public access to the original raw data. Paths in historical manifests identify the original run and are intentionally not rewritten.

For a fresh reproduction, use Python with NumPy, SymPy and mpmath. The original geometric controls record NumPy 2.3.5 and SymPy 1.14.0; the continuous controls record their Python/mpmath versions. Run from this pilot folder in the repository. The following creates a separate run workspace and never overwrites the historical data:

```sh
A4_NOTE=$(pwd)
A4_REPO=$(git rev-parse --show-toplevel)
A4_RUN=$(mktemp -d /tmp/a4-score-replay-XXXXXX)
mkdir "$A4_RUN/reading"
cp frozen_slice_probe.py frozen_slice_controls.py frozen_score_pilot_executor.py "$A4_RUN/reading/"
git -C "$A4_REPO" fetch origin f69e3d5615ece4087805bf49731f71b1f7ff2346
git -C "$A4_REPO" worktree add --detach "$A4_RUN/g4-latest" f69e3d5615ece4087805bf49731f71b1f7ff2346
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
python -B "$A4_RUN/reading/frozen_slice_controls.py" --source-checkout "$A4_RUN/g4-latest" --output "$A4_RUN/reading/frozen-slice-controls.json"
python -B "$A4_RUN/reading/frozen_score_pilot_executor.py" prepare-calibration
python -B "$A4_RUN/reading/frozen_score_pilot_executor.py" calibrate
python -B "$A4_RUN/reading/frozen_score_pilot_executor.py" lock-study
python -B "$A4_NOTE/frozen-score-crossfit-relocate.py" --new-study-manifest "$A4_RUN/reading/frozen-score-pilot-20261128/global-manifest.json" --destination "$A4_RUN/analysis"
python -B "$A4_RUN/reading/frozen_score_pilot_executor.py" run-electric
python -B "$A4_RUN/reading/frozen_score_pilot_executor.py" run-wilson
python -B "$A4_RUN/analysis/frozen-score-crossfit-analysis-v2.py" run --out "$A4_RUN/analysis/frozen-score-crossfit-summary.json"
python -B "$A4_RUN/reading/frozen_score_pilot_executor.py" inventory
```

The relocation helper checks identical settings, seeds and source hashes, requires that fresh production outputs are absent, and changes only metadata bindings and their digest constant. It compares the estimator AST after normalizing that constant. It leaves original locks unchanged. Reference outcomes are already known: a reproduction is not a new blinded experiment. Full metadata hashes can differ because paths and timestamps differ; the program does not promise otherwise.

The original execution used at most three sampler subprocesses and one BLAS thread per process. The sum of per-chain elapsed times was about 768 seconds; this is not a benchmark for another machine. No production replay was performed for this contribution. The relocation helper itself was checked with metadata-only fixtures; its validation record expressly distinguishes this from executing another study.
