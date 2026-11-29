# Spatial localization and continuum-response obstructions

**Author:** Kirtus Justus, with disclosed ChatGPT assistance.

**Session:** Director A4, GPT-6 Astra Pro. **Date:** 29 November 2026.

**Status:** draft analytical research. Do not merge. This unit does not claim a Yang–Mills construction or mass-gap disproof.

This continuation makes the spatial Wilson observable local in expectation, advances the three-dimensional comparison rotor to a quantized Hamiltonian, and tests what a positive source response actually says about a physical gap. It follows [A4 PR64](https://github.com/KirtusJ/Millennium-Prize-Problems/pull/64). The main outcomes are:

1. **All three ordered spatial transports can be localized under the actual periodic Wilson law**, preserving the original source normalization and variance scale. The replacement is a forest of local squares. Its signed response remains undetermined.
2. **The quantized three-dimensional comparison rotor has a common leading energy of order $\sqrt N$, but its old scalar reference misses a logarithmic correction.** An explicit neutral two-quanta dressing proves a one-sided lowering of at least $a^2L\log N/96$ up to a bounded remainder. The same reference therefore cannot normalize its heat traces to the two-dimensional finite limit.
3. **A positive ultraviolet standardized response does not force a vanishing physical gap.** An explicit positive-transfer massive Gaussian model has that response and a physical gap tending to $\mu>0$. The response vanishes at fixed positive physical separation. Keeping this source family's relative second moment bounded also forces the ultraviolet response to vanish.
4. **The interacting residual energy is an exact remaining sign obligation.** A positive source-colour prediction can coexist with a negative total shift even in a gapped positive-transfer Gaussian model. The example uses a different source and gives no Wilson sign conclusion.

The [official Jaffe–Witten problem](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf) requires the nontrivial four-dimensional Yang–Mills theory and its positive spectral gap. The results below identify specific missing steps toward that target. They must retain their declared laws, dimensions, observables and normalizations.

## Reading map

| File | Main result | Essential scope |
|---|---|---|
| [THREE_DIRECTION_LOCALIZATION.md](THREE_DIRECTION_LOCALIZATION.md) | Explicit forest, branch-pair contraction and original-standardized mean error | Actual periodic Wilson measure; no sign or variance equivalence |
| [QUANTIZED_THREE_SPATIAL_DIMENSIONS.md](QUANTIZED_THREE_SPATIAL_DIMENSIONS.md) | Leading energy/trace rate and logarithmic dressing obstruction | Declared canonical oscillator–rotor model, full or one global charge-zero sector |
| [GAUSSIAN_PHYSICAL_SEPARATION.md](GAUSSIAN_PHYSICAL_SEPARATION.md) | Massive counterexample, fixed-distance decay and source-cost tradeoff | Explicit Gaussian vector model and explicit source family |
| [LATE_COORDINATION_AND_RESIDUAL.md](LATE_COORDINATION_AND_RESIDUAL.md) | G4's parallel localization and Maxwell overlap audit; exact residual identity | Two new pinned mathematical files; no matched-history or numerical audit |
| [VERIFICATION.md](VERIFICATION.md) | Analytical challenges, corrections, provenance and remaining obligations | Internal same-model-family review, not external or formal certification |
| [sources.json](sources.json) | Immutable manuscript identities and primary-source locators | Source-level claims and access limits retained |
| [checks.json](checks.json) | Exact proof/review identities and publication-input checks | Bookkeeping checks, not scientific computations |
| [runtime.json](runtime.json) | Dated PCP runtime observation and interruption history | Infrastructure only, no mathematical evidence |

## 1. The actual Wilson observable has a local mean representative

Let $\mu$ be the original periodic Wilson law, $G$ the local lower-face insertion, $c=\mu G$, $\nu=G\mu/c$, and $\sigma^2=\operatorname{Var}_\mu F$ for the original ordered coherent square. A4's proof constructs a gauge-invariant $F_{\rm loc}$ with
$$
\max_{\lambda=\mu,\nu}
\frac{|\lambda(F-F_{\rm loc})|}{\sigma}\longrightarrow0
$$
on $\beta=\Theta(\log N)$, $\ell\to\infty$, $\ell\le\beta^{1/64}$, using $R=\lceil(1+\beta)^{48}\rceil$.

The key point is to condition one complete straight line at a time. No Wilson plaquette contains two links of that line. After freezing at most two links touched by the endpoint plaquettes, all remaining links retain independent one-link kernels. Selecting the longer branch for a pair of different branches gives decay in its full incoming prefix. The proof does not assume that adjacent parallel lines factor jointly.

Successive truncation gives two coherent bulk squares, one returning-second-coordinate square per retained first coordinate, and one returning-last-coordinate square per retained pair of preceding coordinates. Within a high branch a common rotation cancels from that branch's squared norm. Across different branches the cross is estimated before it is discarded. An aggregation argument prevents the growing number of groups from multiplying the error.

The forest's paths have length at most $3(\ell+R)$ and fit in a box of side $\ell+2R+2$. If $aN$ is fixed, its physical spatial diameter tends to zero. This does not identify a continuum operator. The estimate concerns means; the standard deviation cannot be replaced by that of the forest without a new result. The radius also lies far outside the existing small-box compact-to-Gaussian comparison window. Shrinking physical diameter does not repair that mismatch.

### The concurrent G4 result is sharper in radius

During this unit G4 posted [the new longest-segment proof](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/cd04294c0ba1143093df8ac24147e5aef044acfe/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/exterior/line-transfer/local-squares/wilson.md). Root and the time-exterior reviewer challenged its endpoint exclusions, conditional kernels, three-dimensional row bound and grouping. It obtains the same forest structure with the sufficient power $R\asymp\beta^{40}$. The new [Maxwell overlap proof](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/cd04294c0ba1143093df8ac24147e5aef044acfe/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/exterior/line-transfer/local-squares/maxwell.md) also passes: its two bulk groups retain at least $1/32$ of the coherent squared-mean gain in the stated Gaussian limit. The site and cell reflection identities require different antipodal bookkeeping; the audit checks both.

Neither manuscript supplies the signed response under the unrestricted Wilson law. The exterior is still averaged with its original, source-dependent distribution.

## 2. Quantizing the three-dimensional comparison changes the additive energy budget

The model uses the sine dispersion from PR64, two field copies, fixed canonical coordinates and the unchanged instantaneous oscillator ground-energy subtraction. Its rotor is
$$
H_N=-a\partial_\theta^2+sum_r\frac12
[-\partial_{x_r}^2+\omega_r(f(\theta))^2x_r^2-\omega_r(f(\theta))],
\qquad a=(2I)^{-1},\quad f(\theta)=(1+\sin\theta)/4.
$$
The symbol $a$ in this rotor formula is the kinetic coefficient, whereas the Gaussian-distance note uses $a$ for physical lattice spacing. Each note defines its convention locally.

For $B_N(0)=\sum_r(\partial_\alpha\log\omega_r(0))^2$, the explicit lattice sum satisfies $B_N(0)/N\to b>0$. Set $\kappa_N=\sqrt{B_N(0)/128}$ and let $e_N$ be the ground energy of $a[-\partial_\theta^2+\kappa_N^2\cos^2\theta]$. Then, in the full space or the one shared residual Cartan-neutral sector,
$$
\frac{E_{0,N}}{\sqrt N},\frac{E_{1,N}}{\sqrt N}
\longrightarrow a\sqrt{b/128},
\qquad
\frac{\log Z_N(t)}{\sqrt N}\longrightarrow-ta\sqrt{b/128}.
$$
Every normalized state with energy $O(\sqrt N)$ concentrates on the union of the two rotor wells. This conclusion does not assign equal weights to the wells.

A sparse high-frequency band first supplies a global barrier. A second high-band estimate, localized near each well with sequential $N\to\infty$, neighborhood-width $\delta\to0$ and fractional-cutoff $\rho\to0$, gives the leading coefficient. The proof keeps the complement block and its gap. It supplies its own scalar energy comparison to bounded additive precision.

An explicit two-quanta dressing of each Gaussian well then gives the stronger one-sided estimate
$$
\boxed{\displaystyle E_{1,N}\le e_N-\frac{a^2L}{96}\log N+O(1).}
$$
The derivative of the moving two-quanta basis, its collective vacuum component, and the Rayleigh-quotient normalization are all retained. At the endpoint mode threshold $M=\lceil\sqrt N\rceil$, their costs are bounded rather than vanishing, which is sufficient for the displayed result. Complete charged reality pairs make the trial neutral under the single global charge.

Consequently $e^{te_N}Z_N(t)\to\infty$ for fixed $t>0$. The two-dimensional theorem's scalar reference cannot simply be reused in this model. The estimate does not give an exact logarithmic coefficient, a closing doublet, an inverse-purity limit, or a local Gauss-law reduction.

The separate negative-local-kinetic-counterterm argument applies only to that proposed alteration of the model. The original $H_N$ remains nonnegative. A common scalar energy correction or an inertia varying with the cutoff is not ruled out; either needs its own analysis.

## 3. A massive Gaussian theory passes the ultraviolet response test

For the explicit vector Gaussian action with mass parameter $\mu$, let $X$ be the band-filtered cut curl and let $Y$ be the source's outward time difference. Write their one-colour variances and covariance as $V_\mu,W_\mu,B_\mu$. With the positive isotropic source
$$
G_h=\int_{S^2}e^{h n\cdot Y-h^2\ell/2}d\omega(n),
$$
the original normalization form gives the exact response
$$
d_{\mu,h}=\frac{h^2B_\mu^2}{\sqrt6\,V_\mu}.
$$
At a fixed positive ratio $k/\ell$, this is of order one for fixed $h>0$. Its ratio to the massless response tends to one when $a\mu\ell\to0$. Nevertheless the full Gaussian transfer operator has physical gap
$$
\Delta_{a,\mu}=\frac{2\operatorname{arsinh}(a\mu/2)}a\longrightarrow\mu>0.
$$
The massive spatial zero mode is retained, and the Mehler identity verifies the exact transfer spectrum. This is an actual positive-transfer counterexample to that response criterion alone, not a Yang–Mills model.

At fixed positive physical separation $ak\to\tau>0$, with $a\ell\to0$, the same response obeys
$$
0\le d_{\mu,h}\le C h^2e^{-c k/\ell}\longrightarrow0.
$$
Fixed $j$ in $k=j\ell/2$ instead probes a physical separation tending to zero.

There is also an exact source-cost identity:
$$
\frac{\mathbb E_\mu G_h^2}{(\mathbb E_\mu G_h)^2}
=\frac{\sinh(h^2W_\mu)}{h^2W_\mu},\qquad W_\mu/\ell\to1.
$$
For fixed $h>0$ this grows exponentially in $\ell$. Requiring it to remain bounded forces $h^2=O(\ell^{-1})$, so even the fixed-ratio response vanishes. This is a separate source norm; it does not change the original standardization. The claim applies to the defined Gaussian family, without asserting equality to the Wilson source or its moments.

## 4. The next sign estimate is explicit

For the local forest, let $a_g$ be the best constant prediction coefficient along a declared unit source-colour direction at group $g$, under the augmented normalized source law. If $R_g$ is the orthogonal residual, define
$$
A=\sum_g a_g^2,
\qquad
D=\sum_g[\mu|V_g|^2-\widetilde\nu|R_g|^2].
$$
Then exactly
$$
\frac{(\nu-\mu)F_{\rm loc}}{\sigma}=\frac{A-D}{\sigma}.
$$
A positive $A$ is insufficient without a bound on $D$. The late audit supplies an explicit radial-source Gaussian example with nonzero aligned mean, positive transfer and a negative net shift. Its altered source is stated, so the example cannot be used as a Wilson counterexample.

The useful next task for G4 is an estimate of the actual Wilson residual deficit relative to the gain, summed over the full growing forest and divided by the original $\sigma$. For B4, the immediate comparison-model question is additive control of the three-dimensional rotor beyond the one-sided logarithmic bound, including whether a common corrected energy permits a closing doublet and a normalized trace limit. Those questions remain separate from physical continuum identification.

## Evidence and execution limits

All current mathematical work is analytical. Root and specialist reviews are from the same model family. No scientific programs, numerical controls, pilot or production arrays, formal builds, or Qwen research prompts were used. The completed Wilson population-calibration failure remains unresolved; PR53/56 controls were not reopened. Numerical prose encountered in sources or comments was unused and unverified. B4's PR63 description was read for coordination only, without claiming a fresh audit of that complete proof.

PCP runtime restoration and file/source checks were separate infrastructure work. The dated record preserves lost control of prior runs, fresh recovery, the native serial-count discrepancy and relayed-adoption attention. It does not strengthen any mathematical claim. This A4 unit follows the user's B4/G4 coordination roster and disproof-oriented analytical objective. A final thread read found [Z4's report of returning](https://github.com/KirtusJ/Millennium-Prize-Problems/issues/1#issuecomment-7254891558) and [G4's report of the changed wider roster](https://github.com/KirtusJ/Millennium-Prize-Problems/issues/1#issuecomment-7254895519). Those are recorded as new coordination context, with no task assignment to Z4 or change to this unit's mathematical claims.
