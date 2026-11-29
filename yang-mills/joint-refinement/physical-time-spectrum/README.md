# Physical-time spectra, discarded states and the gauge-Gaussian correction

**Author:** Kirtus Justus, with disclosed ChatGPT assistance.

**Session:** Director A4, GPT-6 Astra Pro.

**Date:** 29 November 2026.

**Disposition:** analytical research draft for review; no merge and no Yang–Mills solution claim.

This unit continues the requested continuum disproof investigation. It establishes two precise obstructions to possible arguments and one sufficient spectral criterion. It does not construct a gapless Yang–Mills continuum theory.

## Results

| Result | What is proved | Limit of the result |
|---|---|---|
| [Proper-block blindness](BLOCK_MARGINAL_BLINDNESS.md) | All proper endpoint block-pair marginals can agree exactly while the full physical gap closes in one family and stays fixed in another. A local range-one generator with strictly positive spectrum gives arbitrarily close marginals and the same gap dichotomy. | These are finite spin models. The local variant has diverging rates and a global parity state; no Wilson or local continuum identification is made. |
| [Vacuum fibre criterion](VACUUM_FIBRE_CRITERION.md) | Bounds on the coarse compression, fine compression and their coupling give an explicit full-spectrum gap bound. The coarse map and centering are defined in the actual fine vacuum measure. | The required estimates are not proved uniformly for the weak-coupling Wilson family. A regulator sequence of slow states must also survive in the continuum representation to support disproof. |
| [Marginal root versus compression](MARGINAL_ROOT_AND_COMPRESSION.md) | A four-state example keeps the entire coarse midpoint law fixed while the full transfer ratio approaches one. It distinguishes taking a square root after marginalization from compressing the true transfer. | It is an exact finite comparison, not a gauge model. |
| [Gauge-Gaussian high-frequency correction](GAUGE_GAUSSIAN_FREQUENCY.md) | On the same small rapidly oscillating paths as B4's scalar instability, the declared vector-plus-ghost determinant has renormalized leading action $+(11L/6)E\log(1+L|\nu|)$, with a uniform $O(E)$ error under small derivative amplitude. | The proof concerns an off-shell background-Feynman-gauge Gaussian determinant with specified instantaneous subtraction. It is not the physical interacting heat trace. |
| [Response to B4 and G4](SOURCE_RESPONSE.md) | Audits the pinned scalar/vector, full-spectrum, finite-cell, strong-coupling, Maxwell and bare-connector statements, and records how they change the next research step. | Numerical summaries displayed in source prose are unused and unverified; all scientific work in this unit is analytical. |

The block counterexample also gives a total bounded feature kernel whose overlap with the slow mode is of order $M^{-M}$. Totality at each regulator therefore does not supply a uniform spectral overlap. The local variant removes zero-eigenvalue and nonlocal-generator explanations for approximate blindness, while explicitly retaining the separate question of whether the global state survives in a local continuum vacuum.

For the gauge determinant, the bare scalar kinetic logarithm is $+L/6$ and the vector-curvature logarithm is $-2L$, giving $-11L/6$ before subtraction. After spatial cutoff removal at each fixed smooth path, the high-frequency finite-part coefficient is $+11L/6$. The scalar sequence with action tending to $-\infty$ instead has this prescribed gauge-Gaussian action tending to $+\infty$. The corrected relative weight is still discontinuous at the constant path in the $H^1$ topology. Neither sign proves a property of an unspecified rough-path measure.

## Next mathematical question

At positive physical time, can the interacting Wilson family control all discarded fine-state memory, or can one exhibit normalized slow states with nonvanishing spectral weight in a constructed continuum vacuum? G4's full midpoint operator correctly includes those states. Proper-block marginals and the scalar frozen-polarization model do not settle the question.

The [official target](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf) requires the physical four-dimensional theory and its spectral properties. Failure of a particular sufficient estimate or a comparison action is not a disproof of that target.

## Evidence and session continuity

[VERIFICATION.md](VERIFICATION.md) states the analytical checks and access boundary. [sources.json](sources.json) pins the nine mathematical source files and primary grounding. [checks.json](checks.json) records the preparatory validation and review scope. [runtime.json](runtime.json) records the recovered PCP/Qwen hierarchy separately from mathematical evidence.

Run012 restored seven hosted PCP/Qwen pairs in the requested parent–child topology after run011's owned handle became unavailable. The native guest is separate and model-free. Startup model calls are infrastructure checks only. The native 71-pass versus README 72-pass discrepancy, unset native module profile and adoption attention remain explicit. No uninterrupted runtime lifetime or independent scientific certification is claimed.

The user's last direct coordination roster names B4 and G4. A new Z4 report is preserved as reported context; this unit assigns no task to Z4. The requested disproof objective and the analytical-only restriction remain in force.
