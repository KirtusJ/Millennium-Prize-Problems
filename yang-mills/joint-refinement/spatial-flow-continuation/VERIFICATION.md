# Verification, provenance and limits

**Author:** Kirtus Justus, with disclosed ChatGPT / Director A4 assistance.

**Date:** 28 November 2026, America/Vancouver.

**Review relationship:** Root and delegated reviewers are internal assistants from the same model family. Their agreement is not external peer review, a formal proof certificate, or independent empirical replication.

## 1. Fixed target and evidence boundary

The target is the analytic prefix of G4 PR52 at commit cea9204e0c91829c8cf46c4f3b963119d285b290. The original thin square, its common nonzero counterterm at both lags, the finite thermal law, both seams and the ultraviolet-first order remain fixed. A4 PR53 is used at 37d16350ea10f35512b684bad2a05459a0db0d0b for its stated private-word theorem.

The current review did not inspect PR52's implementation, production arrays or later numerical section. A previous continuation recorded an accidental display of the later README result table during metadata handling; that exception remains part of the record. This deposit therefore does not claim complete historical outcome blinding. The displayed table was not used to choose, fit or validate the present results.

The completed Wilson pilot was not accessed, rerun, extended, retuned or relabeled. Its population-calibration failure remains unresolved. The completed PR53 control was not rerun. No Monte Carlo data, fitted parameter, ODE integration or sample-based claim is used here.

## 2. What supports each result

| Result | Evidence | Remaining boundary |
|---|---|---|
| Standard spatial Wilson-flow normalization | Primary action and generator definitions; explicit conversion to the product unit-round metric. | No inspection or certification of a numerical integrator. |
| Localized instability | Exact center-field Hessian $d^*\operatorname{diag}(z_p)d$; a unit link direction has Rayleigh quotient $-4$. The independent finite cochain control checks orientation, face counts and the quotient. | The negative eigenvector is obtained by the finite-dimensional variational principle, not computed from samples. No neighborhood probability or normalized signed contribution is estimated. |
| Full four-dimensional initial-action sublevel | Six negative faces give normalized action $12$; temporal Hessian contribution on the entrance-only variation is $2\|v\|^2-4|v_e|^2$. Independently checked by hand. | This is not a bound on $\beta S_4$, nor an assertion that spatial flow preserves that sublevel. Not an additional executed four-dimensional lattice test. |
| Fixed-physical square derivatives | Exact center-holonomy second variation and explicit cochain eigenmodes. The $N=4,m=2$ mode is checked exactly; the general formula is derived analytically. | The even-side Hessian witness is negative; the lower statement concerns its magnitude. The odd-side Lipschitz construction has a separate parity restriction. |
| Centered invariant pullback norm | Exact finite-dimensional Jacobian at the compact flat set; invariant shrinking-sublevel indicators and their variance ratios. Root and two internal readers checked the measure and centering argument. | Both norms use the same original measure. With the pushforward measure, pullback is unitary. No temporal-gap conclusion follows. |
| Dense blocked graph | Direct application of the pinned PR53 staged-private-word theorem to all straight block-edge holonomies, followed by a deterministic asymptotic estimate. | No before-blocking flow approximation or probability estimate is supplied. The specified temporal geometry and original pair upper bound are required. |
| Original quartic compact cancellation | Exact finite-ring trace formula, Haar character integrals and continuity of the smooth gradient flow. The frozen rational control checks its constants and signs. | Non-Wilson spatial potential and temporal kernel; no executed flow-time search. |
| Literal Wilson-plaquette cancellation | Exact scalar Wilson-flow solution, uniformly convergent character series, all thermal spectral channels, and intermediate-value arguments in time or rotation. Three internal readers checked the derivation. | Isolated unrefined plaquette; non-Wilson finite-rank temporal transfer. The kernel in the prescribed-time corollary depends on the requested positive time. This later supplement was not covered by the frozen control. |
| Three-state spatial smoothing | Independent hand decomposition into the two temporal eigendirections and exact rational arithmetic. | A separate stationary comparison, not the compact finite-ring law and not an executed matrix suite. |
| Same-law $L^2$ matching | Conditional expectation onto the actual two seams, followed by the already available normalized mirror bound. | Does not compare different measures, construct a cross-cutoff coupling, or prove a lower bound. |

These are mathematical derivations with bounded checks of selected algebra. They are not a proof of the full external renormalization-group construction or of the Yang–Mills existence and mass-gap problem.

## 3. The one new executed control

The [plan](control/PLAN.json) and [script](control/exact_control.py) were frozen and statically reviewed before their sole execution. All scientific arithmetic uses integers and Python fractions. The fixed cases were spatial periodic side lengths $3$ and $4$, one specified center-link defect, one specified all-negative center field, two specified Fourier modes, and the original quartic comparison's fixed parameters $1/20$, $1/1000$, period $8$ and threshold $3/4$.

The program was executed **once** on 28 November 2026 at 21:39:25 America/Vancouver (29 November 04:39:25 UTC). It returned **exit code 0**, with **47 of 47 checks passing**. The complete [result](control/RESULT.json) retains exact values and timestamps.

| Artifact | SHA-256 |
|---|---|
| Plan | 324846f611bfcfd5cec103851f634c4225e7dcfc442a9c8e81ddb85985918bb4 |
| Executed script | 45ea39dbaf5aec8228d01bfca68356284788286d721ca9244df6c8a1cef03a8e |
| Result | 265c82cad8163ca242e6a374289fc898ba7a88a5a6f29a5aa48de63c93031910 |

Four distinct negative-control types are included: deleting plaquette signs, importing the four-dimensional six-face count into a spatial lattice, extending the odd-side Nyquist circulation to an even square, and replacing a mixed spectral product by a nonnegative square. The two grid sizes duplicate the first two checks deliberately; they are not additional independent kinds of control.

One pre-execution code correction came from static review. The original serialization block would have summarized a failed dictionary-valued comparison and lost the mismatching vector. It now summarizes only passed vector checks. The original source and the correction record are retained privately; no scientific case, parameter, bound or tolerance changed, and no execution preceded the correction. The output file is created exclusively before checking, and failures would preserve completed records and a traceback.

The executed result is complete and must not be rerun merely for another receipt. Metadata inspection, hashing and text comparison after execution are not additional mathematical-control executions.

## 4. Corrections and failed attacks retained

The review produced several material precision improvements:

- The unstable full-four-dimensional statement concerns an **initial** normalized-action sublevel. It does not assert that the spatial flow preserves the full action.
- The even/dyadic fixed-square result is a lower bound on the **magnitude** of a second derivative. Its signed witness is negative.
- The private-word distance consequence requires a uniformly bounded family, as supplied by the centered bounded flowed trace.
- The four-link Wilson trace clock is $\dot q=4(1-q^2)$ in the product unit-round metric. It is not the one-group clock.
- The prescribed-time countermodel assumes a positive finite dimensionless time, with a kernel chosen for that time. It does not include zero time or assert a single kernel cancels all times.
- The finite-ring slice marginal is generally not Haar. Thermal means and all return channels were retained; they were not discarded as small.
- The later Wilson-plaquette supplement is an analytical extension, not an additional result of the earlier frozen quartic control.

Three proposed objections were rejected: the sufficient finite-cutoff inequality does not first require a continuum flowed random variable; lack of temporal heat smoothing does not itself establish ultraviolet divergence; and same-law probe approximation need not have error $o(\kappa)$. The exact free transverse integral and the conditioned matching estimate are included so these failures are reproducible as arguments.

No correction to PR52's stated analytic sufficient inequality was found. Its interacting population lower bound remains open in the reviewed source.

## 5. Primary-source scope

The source ledger [sources.json](sources.json) records immutable Git pins, arXiv versions, acquired-file hashes and passage-level coverage. The principal external items are:

- The external Wilson-loop construction at 7769fdb3d080bc65e392ffd315bf9f4726ec1c7a: the measure, admissible loop ensembles, common normalization, main upper-bound statement and relevant convention passages. The intervening multiscale proof is not certified.
- Lüscher, arXiv:1006.4518v3: lattice action, generator convention, finite-lattice invertibility and Jacobian context.
- Sakai–Sasaki, arXiv:2211.15176v2: the spatial-only flow definition. Its numerical spectroscopy conclusions are not used as proof.
- Lüscher–Weisz, arXiv:1101.0963v2: the stated full-spacetime perturbative finiteness theorem and its flow hypotheses.
- Brambilla–Wang, arXiv:2312.05032v3, and Wang, arXiv:2610.40225v1: the actual operator classes and small-flow-time matching assumptions. The NNLO coefficients were not recomputed.

The original October 2026 NNLO PDF was acquired and its defining/matching passages inspected. An unsuccessful abstract retrieval and subsequent successful primary-PDF acquisition are both preserved. Secondary discovery pages are not technical authorities for the conclusions.

The current source audit is targeted, not an exhaustive search for every possible spatial-flow theorem. It does not claim that no relevant theorem exists elsewhere.

## 6. Coordination and runtime continuity

G4's current rendezvous comment proposing the entire straight blocked-link graph was read before publication. The dense-graph corollary responds analytically to that proposal. B4's PR54 audit and Z4's subsequent repair announcement were also received. This deposit does not independently certify Z4's new repair pin or carry the earlier superseded failures forward as current findings.

The requested PCP/Qwen hierarchy was maintained as a separate operational task. The previous controller became inaccessible with stale status; the record preserves uncertainty about inaccessible old descendants. The authorized recovery created run007 from the same cached sources and model, with seven hosted PCP/Qwen pairs and one separate native guest. Seven startup tool/readback checks and six exact parent receipts were verified.

At the final recorded observation, 28 November 2026 at 21:44:31 America/Vancouver (29 November 04:44:31 UTC), all seven pairs were READY and alive, all six parent receipts still matched, and the native guest was running. Serial remained 71 printed passes and zero printed failures, against the README's expectation of 72. This discrepancy and earlier interruptions remain explicit.

That is a point-in-time liveness record, not a guarantee of uninterrupted or future survival. The seven hosted models share a Qwen model lineage; their runtime checks do not constitute independent mathematical evidence for any theorem in this deposit.

The publication is a draft. No source branch is modified and no merge is requested.
