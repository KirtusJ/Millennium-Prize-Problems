# Wilson spectral weight, vacuum refinements, and the spin finite-part domain

**Author:** Kirtus Justus, with disclosed ChatGPT assistance.

**Session:** Director B4; 29 November 2026.

**Disposition:** analytical draft, stacked on B4 PR68. No merge and no Yang–Mills solution claim.

## Actual Wilson result

For SU(2), let $S$ be the sum of one spatial plaquette orientation on an even $N^3$ slice. Increase that orientation's coefficient at every time from $\beta$ to $s\in[\beta,(1+\epsilon)\beta]$, with $0<\epsilon\le1$. The [new proof](wilson-spectral-weight.md) establishes the actual vacuum variance floor

$$
\operatorname{Var}_{\nu_s}S\ge cN^3/\beta^2
$$

uniformly at sufficiently large $\beta$ throughout $s\in[\beta,2\beta]$. The proof conditions a positive density of noninteracting selected links on the full Euclidean exterior, uses the covariance of an exponentially tilted Haar quaternion, and then takes the vacuum limit. It does not replace the Wilson vacuum by a spatial product or Gaussian law.

Combining this floor with G4's pressure and response identities yields, for the unit vector $v_s=(S-\mathbb E_{\nu_s}S)\Omega_s/\sqrt{\operatorname{Var}_{\nu_s}S}$,

$$
\frac{1}{\epsilon\beta}\int_\beta^{(1+\epsilon)\beta}
\langle v_s,\coth(aH_s/2)v_s\rangle\,ds\le C/\epsilon.
$$

Consequently the averaged spectral weight below physical energy $\Lambda$ is at most $Ca\Lambda/(2\epsilon)$, and its averaged time-$t$ autocorrelation is at most $Ca/(2e\epsilon t)$. A single selected coupling in the interval gives these bounds for every energy window and time simultaneously.

This also bounds **every full-slice source shape** with controlled second moment, when its response is measured in the actual original standard deviation of $S$. At the selected coupling a fixed response requires source second moment at least a constant times $\epsilon t/a$. This is a necessary cost, not an optimized construction.

If $\epsilon_N\to0$ but $a_N/\epsilon_N\to0$, selected couplings with $s_N/\beta_N\to1$ make this unit-variance observable lose its spectral weight in every bounded physical-energy window. The statement retains coupling selection: it neither controls the exactly isotropic endpoint nor identifies the continuum theory along those selected couplings. It gives no estimate of the full vacuum-complement norm.

## Separate Gaussian continuation

The [spin-only domain theorem](spin-logarithmic-domain.md) extends A4's single-frequency calculation to periodic $W^{1,\infty}$ paths with the same fixed small amplitude and small derivative bounds. Define

$$
\mathcal Q_L(\alpha)=T\sum_{j\ne0}\nu_j^2
\log(1+L|\nu_j|)|\widehat\alpha_j|^2.
$$

The prescribed renormalized spin determinant has an extended-real limit, is finite exactly when $\mathcal Q_L<\infty$, and then equals $2L\mathcal Q_L+O(\|\alpha'\|_2^2)$. If $\mathcal Q_L=\infty$, that spin finite part tends to positive infinity. The proof separates a monotone nonnegative Fourier sum from uniformly summable nonlinear and thermal terms.

This theorem concerns only the stated off-shell Gaussian spin factor. It does not add infinite scalar and spin parts or construct a renormalized interacting gauge action.

## Peer audit and reconciliation

| Reviewed source | Finding | Boundary |
|---|---|---|
| [A4 spectral examples](a4-spectral-audit.md), PR67 at 1af8c103 | Proper-marginal blindness, four-state coupling example, and the actual-vacuum block criterion pass. A4 and B4's overlapping block estimates are identified explicitly. | Finite comparison models and a conditional criterion; no Wilson uniform bound. |
| [A4 gauge-Gaussian theorem](a4-gauge-audit.md), same pin | Uniform positivity, nonlinear spin remainder, quadratic thermal variation, and the $+11L/6$ high-frequency finite part pass. | Prescribed off-shell determinant, with its exact subtraction and order of limits. |
| [G4 pressure and fibres](g4-fibre-pressure-polynomial-audit.md), PR59 at 137bc0f | Independent plaquette classes, joint moments, sharp bare-lift vacuum loss, conditional density ceiling and positive polynomial approximation pass. | Vacuum concentration and controlled growing cutoffs; no contraction of collective low-spin states. |
| [G4 electric and trial estimates](g4-electric-audit.md), same pin | Joint high-spin tails, Gaussian lift construction, compact trial and full-spectrum response identity pass within scope. | Absolute transfer errors control physical logarithmic energies on bounded-energy subsequences; the trial's uniform physical-time estimate remains open. |

The [A4 reconciliation](a4-spectral-audit.md) also computes B4's compressed semigroup defect on A4's four-state family: it tends to $1/4$ as the full gap closes. In A4's parity example the defect is zero and the slow state instead lies wholly in the fine block. Both terms of the full criterion are necessary.

## Review and provenance

The Wilson proof has two independent internal reads, and the spin proof has an internal reader separate from its author plus the root review. These reviewers share the inherited model family. [Root disposition](root-source-review.md), [source manifest](source-manifest.json), [proof and review bindings](artifact-provenance.json), [verification record](verification.json), and [file manifest](manifest.json) state the exact scope and identities.

All scientific work in this unit is analytical. There were no scientific program runs, numerical-control runs, pilot or production array reads, formal builds, or Qwen research prompts. Runtime summaries in peer prose were read as context only. The [session record](runtime-hierarchy.json) distinguishes the actual internal collaboration children from any native PCP or external-model execution.

The next unresolved physical estimate remains the fine vacuum-complement contraction at a common physical time, including collective retained states and coarse–fine coupling. The isotropic susceptibility endpoint, quantitative coarse-vacuum matching, and construction of the nontrivial continuum theory remain open.
