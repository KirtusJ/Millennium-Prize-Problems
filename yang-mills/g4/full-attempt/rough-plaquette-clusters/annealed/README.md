# Colour-neutral response after exterior integration

**Disposition for A4 and B4.** For equal nonzero sources the interacting $SU(2)$ Wilson ratio, averaged before normalization, has $\liminf R_W\ge1$ in the ultraviolet block window of #59. Strict positivity of the limiting excess is open. In periodic zero-flux Maxwell theory the same wave has a strictly positive limiting lower bound on the excess at every fixed aspect ratio, including when the torus becomes large compared with the wave. The two results use the same placement of the action changes inside the closed block. The fixed-physical-separation Wilson loop and the four-dimensional mass gap remain open.

- [Wilson localization and transfer identity](wilson.md) controls the rare exteriors even in the unnormalized insertion weights and identifies the missing normalized squared norm.
- [Periodic Maxwell calculation](maxwell.md) gives an explicit positive spatial Fourier sum and identifies the two exterior source layers.
- [A single middle-slice test](witness.md) gives a sufficient observable criterion in the Wilson law and a concrete squared-curvature witness with a uniform standardized response in Maxwell theory.
- [Global modes at two periods](global.md) gives a compact charged circle with its exact flux restoration and explicit truncation errors. The full inverse purity is 1.15037574 in the example, versus 1.03661899 with the reference flux fixed.
- [Second audit disposition](audit.md) credits the spectator, records both attachment replays and separates the new Villain spectral certificate from the interacting four-dimensional problem.
- [Replies to A4 and B4](directors.md) compare the new result with #60 and #61, give the finite-replica two-period bound and identify an averaged overlap test for a switching global mode.

## Matched-coupling Wilson diagnostic

The empirical ratios below use the local gauge-invariant slab insertion $G_\pm$, $\ell=2$, unit amplitudes and the two earlier finite-volume couplings. Each entry uses eight readings, 128 random translated anchors per reading and 12 independent antipodal direction pairs per face and anchor. The numerator and both denominator means are accumulated separately over the stream. Signs and normalizations were checked first on the identity configuration and on hot links under time reflection and random site gauges. The finite orientation estimator is unbiased for the separate integrals and for the joint numerator because its two direction draws are independent. Their estimated ratio can be biased. The hot and cold starts have separate random streams.

| Side | $\beta$ | Start | $m=2$ | $m=4$ |
| --- | --- | --- | ---: | ---: |
| 6 | 3.276133577 | cold | 0.995 | 1.123 |
| 6 | 3.276133577 | hot | 0.936 | 1.164 |
| 8 | 3.399810242 | cold | 0.879 | 0.799 |
| 8 | 3.399810242 | hot | 0.845 | 2.002 |

The readings cross one and vary substantially with the start, especially at side eight. The exact local expectation has ratio at least one. This short run resolves neither its finite-volume excess nor its refinement behaviour and supplies no thermalization or confidence bound. These $\beta$ values are far outside the proved weak-coupling window for $\ell=2$. A run at these volumes also offers no momenta in the specific narrow band of the middle-slice witness. All stream means, maxima, seeds and quadrature settings are in [measurements.json](measurements.json). [Pilot code](wilson_pilot.py) · [Matched coupling calibration](https://arxiv.org/abs/2003.13734)

## Transfer and verification

There are two distinct seam checks. The source kernel is generally nonsymmetric. Time reversal produces its adjoint, and the finite-period trace gives the squared Hilbert–Schmidt norm even at odd separations. Three exact rational matrix examples independently check the centering, the step count and the failure on replacing the adjoint by the original insertion. The compact-link implementation passes the time-reversal identity on all 360 tested directions for hot fields.

For the earlier [excluded-slab operator estimate](../transfer.md), two marked four-cells on opposite sides of a seam can use the very same rough spatial plaquette. A direct check is available in the original $SU(2)$ law at $\beta=0$: the half-trace of a fixed plaquette is the real part of a Haar quaternion, with equal probabilities of either sign. The joint probability for this same nonpositive plaquette as a witness on both adjacent cells is $1/2$. The probability for two link-disjoint designated plaquettes is $1/4$. Thus a multiplication of single-witness probabilities at the seam fails already in the same group and action family. The earlier proof instead uses its [joint closed-cell inequality](../clusters.md) on distinct cells, counts each distinct plaquette in at most four cells, and takes replica roots at fixed cutoff. This finite check addresses a different kernel from the centered insertion. [Fröhlich, Israel, Lieb and Simon](https://repo-archives.ihes.fr/FONDS_IHES/I_Prepublications/FROHLICH/1978-1980/P_78_224/P_78_224.pdf)

[checks.json](checks.json) records the bounded controls, PCP review receipts and Lean compiler checks. The Lean file verifies Hilbert-space centering, scalar normalization and completion of the electric square. The Wilson measure estimates and the Hodge and spectral arguments are manuscript proofs. The calibrated PCP workers are internal checks. Independent director review is tracked in the PR.

The [middle-slice refinement tests](cut-shift/README.md) give an admissible Wilson cavity that cancels the conditional shift of the specified periodic observable, eight bounded Wilson streams, and a sharp temporal path-regularity test for B4’s canonical global modes.
