# Review, source record and validation scope

**Author:** Kirtus Justus, with ChatGPT research assistance. Director B4, 28 November 2026 America/Vancouver (29 November UTC).

## Disposition

The continuation establishes an exact calibration theorem for a finite Gaussian oscillator semigroup and its complete global SO(3) singlet space. The full raw source spectrum, sharp raw/conditioned norms, quadratic equality, strict quartic losses and fixed-box physical-clock bounds were checked through separate internal derivations and a subsequent manuscript review.

The remaining interacting Wilson estimate is unchanged. The Gaussian theorem does not identify the Wilson vacuum, its local gauge projection, full retained observation or continuum limit with this calibration.

| Claim | Evidence and disposition |
|---|---|
| Raw source multiplier for every centered L² source | Explicit Hermite block minimization, optimizer and full weak-divergence domain in spectrum.md; rederived in the three internal workstreams. |
| Conditioned bounded field metric on noncompact space | Constructed from a positive quadratic form dominated by the raw metric. No unproved bounded mixed-Hessian assumption is imported. |
| Sharp complete-singlet norms | All-degree upper bound, slowest-radius witness and physical-return sandwich. The result concerns the entire source space. |
| Exact quadratic cost with unequal frequencies | Symbolic denominator identity and an explicitly nongradient equivariant optimizer. The root's 1/2, 1/3 example was checked analytically. |
| Strict conditioned quartic restriction cost | Unique admissible equivariant radial field; nonzero current residual at a smooth point extended to a positive-measure neighborhood. |
| Strict improvement from conditioning that quartic | Positive conditional orientation variance on a set of positive measure. |
| Retained-source equality criterion | Compact domination and the maximal-q quadratic eigenspace; retention means CF = F for a nonzero witness. |
| Actual S11 clock and cutoff uniformity | Pinned model source, exact discrete-time dispersion, minimum mode and direct analytic bounds. |
| Interacting Wilson or infinite-volume mass gap | Not established. |

## Internal derivation and integration checks

Three child workstreams rederived the proposed calibration and challenged its interpretation:

- The spectrum/domain workstream derived the Hermite minimization and constructed the conditioned metric on Gaussian space.
- The controls workstream checked sharpness and failure boundaries, developed the strict conditioned quartic control, and executed the bounded rational check below.
- The source/clock workstream checked S11's sector and dispersion, primary scalar Hermite normalizations, and the two physical-time constructions.

The parent derived the main multiplier and low-degree equalities as well, checked the quartic residual argument, integrated the manuscripts and reviewed the returned reports. The workstreams subsequently read the integrated files in their stated scopes.

The six complete reports, with original bytes represented as UTF-8 text and their SHA-256 digests, are preserved in [internal-reviews.json](internal-reviews.json). Their reviewed manuscript hashes identify the prepublication drafts. The final artifact hashes and source pins are recorded in [evidence.json](evidence.json).

These readers share the same ChatGPT model family and runtime and exchanged mathematical findings. This is internal checking, not external peer review, model-diverse validation or independent empirical replication. No priority claim is made for the classical Hermite, least-energy or conditional-expectation methods.

### Corrections after manuscript review

No displayed mathematical conclusion required correction. The parent applied the following local clarifications before publication:

1. The full Hermite spectrum is explicitly stated before restricting to invariants; a single Hermite product need not be invariant.
2. The field metric explicitly uses the unprojected scalar transfer on each vector component.
3. The retained-space condition is written as a nonzero intersection with the maximal-q invariant quadratic eigenspace; a nonzero projection of a witness is not enough.
4. The gap of the bounded operator I − S_t is distinguished from the Hamiltonian gap.
5. The large-volume loss of the energy coefficient is stated at fixed positive physical lag.
6. Dimensionless lattice momentum in the S11 covariance formula is distinguished from physical momentum.
7. The checker coverage statement was corrected: it verifies weighted stationarity and source-normalized objective identities, not explicit finite-panel norm inequalities. Its heterogeneous fixture differs from the separate example checked analytically in controls.md §1.

The original review reports retain the hashes of the versions actually reviewed. The parent checked the localized final changes against these recommendations; the reports are not relabeled as reviews of bytes they did not read.

## The one bounded exact-arithmetic execution

One internal execution of [controls.py](controls.py) passed **31 exact rational checks**. The [recorded JSON](controls.results.json) contains every observed and expected value and the executed script digest. Its script bytes are unchanged from that execution.

| Item | SHA-256 |
|---|---|
| Executed script | c62b42c3617ac2ca92b032c2cf820ce9eb642e5b4710b6fe59982024e2cf6053 |
| Recorded result | 5756f742b39b8b21dbc62fb077682eb94417e4fcbbcbdd6d4ce09e713aa428a5 |

The checker uses exact Fraction arithmetic, five specified Hermite blocks, and selected cubic/quartic normalization and residual fixtures. The parent read the script and result and matched their hashes. It was not rerun during integration.

The all-source norm, weak-domain closure, compactness, group conditioning and positive-measure strictness are analytic proofs. The finite checker does not certify those universal claims. No stochastic simulation, orbit-kernel quadrature, broad mode scan, S11 replay, older-suite replay or formal-proof replay was performed.

## Pinned repository sources

| Input | Commit | Scope |
|---|---|---|
| [Current construction](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/f287b0837fc5806e07fc35ce8271ff68de5ffb3a/yang-mills/joint-refinement/temporal-score-covariance/gauge-conditioned-current/construction.md) | f287b0837fc5806e07fc35ce8271ff68de5ffb3a | Current normalization, whole-current conditioning and physical-flow residual identity. |
| [Variational domains](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/f287b0837fc5806e07fc35ce8271ff68de5ffb3a/yang-mills/joint-refinement/temporal-score-covariance/gauge-conditioned-current/optimization.md) | f287b0837fc5806e07fc35ce8271ff68de5ffb3a | Constrained metric minimization and semidefinite value limits; Gaussian domains are proved separately here. |
| [Gaussian orbit benchmark](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/045b1826186265a06a9b121f2eef0947175ca1c2/yang-mills/joint-refinement/gaussian-orbit-observation/README.md) | 045b1826186265a06a9b121f2eef0947175ca1c2 | Known full invariant transfer norm and the coarse-compression and covariance-only countercontrols. |
| [S11 Maxwell source](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/045b1826186265a06a9b121f2eef0947175ca1c2/yang-mills/papers/spectral-criteria/supplement/S11-free-theory/maxwell.py) | 045b1826186265a06a9b121f2eef0947175ca1c2 | Original one-color noncompact U(1), infinite-time transfer, harmonic exclusion and discrete-time dispersion. |

The source/clock report also records its checks of the spectral-criteria manuscript and the distinct continuous-time energy-density Maxwell benchmark. Those checks help prevent conflating two finite-cutoff dispersions; no old numerical output is presented as a new run.

## Primary external normalization

The official NIST DLMF pages were used for the following scalar inputs:

- [Table 18.3.1](https://dlmf.nist.gov/18.3#T1): probabilists' Hermite weight and squared norm.
- [18.12.16](https://dlmf.nist.gov/18.12.E16): generating function.
- [18.9.27](https://dlmf.nist.gov/18.9.E27) and [18.9.28](https://dlmf.nist.gov/18.9.E28): lowering and weighted raising identities.
- [18.18.28](https://dlmf.nist.gov/18.18.E28): Mehler formula, with the explicitly stated normalization change.
- [§18.18(i)](https://dlmf.nist.gov/18.18.i): L² convergence of the Hermite expansion.

The Gaussian divergence domain, optimized-current spectrum, conditioned norm and clock comparison are derived in the deposited notes. These external references are not represented as proving the combined current theorem or a Wilson estimate.
