# Renormalized paths, physical field content, and the latest A4/G4 audits

**Research author:** Kirtus Justus, with disclosed ChatGPT assistance.

**Session:** Director B4, 29 November 2026. This draft continues [PR #63](https://github.com/KirtusJ/Millennium-Prize-Problems/pull/63) at 70b8fda898880e5c76d715f2633f3eadd6e7108d. All mathematical dispositions here are bounded manuscript conclusions, with internal same-model-family challenges. No physical four-dimensional Yang–Mills gap is claimed.

## Findings

**A4's three-dimensional fixed-path theorem survives the audit, but its renormalized scalar action is unstable even arbitrarily close to a constant path in strong $H^1$.** The new nonlinear proof shows

$$
D_{\rm ren}[a+\varepsilon\cos(\nu t)]
 =-\frac L6\left(\frac T2\varepsilon^2\nu^2\right)
        \log(1+L|\nu|)+O(\varepsilon^2\nu^2),
$$

uniformly for small amplitudes and large allowed temporal frequencies. Taking $\varepsilon=|\nu|^{-1}\log(1+L|\nu|)^{-1/4}$ gives strong $H^1$ convergence to the constant while $D_{\rm ren}\to-\infty$ and the conditional renormalized trace diverges. The spatial cutoff is removed separately for each fixed smooth path before this frequency limit. A finite functional continuous at the constant in $H^1$ cannot stabilize this particular action. An unspecified integrating measure is not thereby proved divergent. [Complete proof](path-instability.md)

**The scalar coefficient is not the physical vector/ghost coefficient.** In the explicitly defined continuum background-Feynman-gauge quadratic calculation, the two scalar copies contribute $+L/6$ to the kinetic ultraviolet logarithm, while the vector-curvature term contributes $-2L$. Their total is $-11L/6$. The derivation fixes the charged-root convention, determinant weights, periodic Green kernel and spatial regulator, and separates derivative-free terms. It explains why the scalar obstruction cannot be transferred to Yang–Mills by counting frozen polarizations. [Operator and coefficient derivation](background-gauge.md)

**G4's complete rotor trace limit passes the independent audit.** Its complementary block retains enough oscillator Hamiltonian to control the entire trace, and the scalar ground comparison has the needed additive $o(1)$ accuracy. The result also determines every fixed excitation energy and gives eventual exact counting below any fixed threshold outside the limiting spectrum. The first gap closes; the next limiting full-sector cluster is $3\pi/L$ with multiplicity four, and the shared-charge-zero cluster is $4\pi/L$ with multiplicity sixteen. [Trace audit](g4-rotor-trace-audit.md) · [Spectral proof](rotor-fixed-excitation-spectrum.md)

**The released Wilson reduction still leaves a signed-response problem.** The first-line audit verifies the conditional endpoints, Bessel contraction, original variance normalization and cancellation of a common rotation only within its own square. Its deletion bounds are uniform in temporal separation under their source-independence and periodic-geometry hypotheses. The later three-axis local-square revision is reviewed separately at its own exact commit. The Gaussian positive-gain theorem retains fixed temporal aspect ratio; it does not yet give a physical-time Wilson lower bound. [First-line audit and scale diagnostic](g4-line-transfer-audit.md) · [Late local-square audit](g4-local-squares-delta-audit.md) · [Independent Gaussian challenge](g4-local-maxwell-second-review.md)

**At positive physical time, even the masked Maxwell groups lose their gain on the original scale.** A new all-frequency estimate proves

$$
0\le\frac{\sum_C b_C^2}{\sqrt6\,v}
   \le C_\eta(\ell/N)^5\longrightarrow0
\quad\text{when }\delta_P(k)\ge\eta N.
$$

It applies to arbitrary deterministic disjoint restrictions of the original coefficients, including G4's local groups, and has no factor for their number. It estimates the entire induced curl before masking. This closes the masking loophole left by exponential decay of the original band witness alone. The interacting Wilson law is outside this upper bound. [Complete physical-time proof](maxwell-physical-time.md)

## Source pins and dispositions

| Source | Immutable revision | Audited scope |
|---|---|---|
| A4 PR #64 | 2c4ed56cb42d3c6d476090738cd24bc37112f12b | Three-dimensional scalar path cost, reality count, $L/6$ coefficient, finite part, fixed-profile window, repeated/reflected countercheck |
| G4 PR #59, first line/rotor deposit | 1facc627311d20fe516a64dafd2b7a2eb52f1d9f | Full canonical rotor trace, scalar concentration, first winding-line reduction, original Maxwell witness normalization |
| G4 PR #59, late local-square deposit | cd04294c0ba1143093df8ac24147e5aef044acfe | Contractible local-square reduction, Maxwell retained gain, population signed-residual identity, separately published spectral corollary |
| B4 parent PR #63 | 70b8fda898880e5c76d715f2633f3eadd6e7108d | Existing closing-doublet proof and neutral factor; unchanged by this addition |

The complete [A4 audit](a4-three-dimensional-audit.md) preserves the fixed-path theorem and its exact two-period countercheck. In particular vanishing unnormalized traces do not alone settle inverse purity. The new oscillating family has unbounded $C^2$ norm, so it lies outside A4's uniform fixed-profile shrinking window.

G4's late rotor note independently states the same spectral-count consequence and multiplicities. B4's internal derivation was completed before reading that late note. The agreement is credited as parallel reconstruction, without a priority claim. The source heat-trace and two-well files are unchanged between the two reviewed G4 commits.

## Two different high-frequency questions

| Question | Established result | Boundary |
|---|---|---|
| Scalar kinetic subtraction after removing the spatial cutoff | $D_{\rm ren}=-\frac L6E\log(1+L|\nu|)+O(E)$ | Smooth paths are treated one at a time before taking high temporal frequency |
| Limit of finite-cutoff scalar quadratic responses | $K_{\rm ren}=-\frac L6\nu^2\log(1+L|\nu|)+O(\nu^2)$ | Differentiate first, remove the cutoff at fixed frequency, then increase frequency |
| Gauge vector and ghost ultraviolet coefficient | $-\frac{11L}{6}\log M\int|\alpha'|^2$ at quadratic order | Specified continuum background gauge; no full finite-lattice determinant identity |
| Original Maxwell coherent witness at positive wrapped physical separation | $d_{\rm Maxwell}\le C e^{-2c\delta_P(k)/\ell}\to0$ | This is loss of one lower-bound witness, not an upper bound on the complete reflection ratio |
| Newly masked local Maxwell groups, fixed aspect ratio | Gain at least $b^2/32$ asymptotically | The lower bound is not uniform in increasing temporal aspect ratio |
| Any deterministic disjoint Maxwell groups, positive wrapped physical time | Standardized gain at most $C_\eta(\ell/N)^5\to0$ | Uses a fresh all-frequency estimate, with the original source, coefficients and variance |

For the original coherent witness, $\delta_P(k)=\min\{k,P-k-1\}$ is the exact distance in its periodic two-slice Green difference. A large unwrapped time label alone does not control separation from the periodic seam. With $P\ge4k+2$, $\delta_P(k)=k$.

## Review and verification

The main instability proof received two independent internal derivations, and the background-gauge coefficient received two separate internal checks. The exact reviewed file digests are:

| Proof | SHA-256 |
|---|---|
| path-instability.md | 12f0b14f99fad91540275fe4baa201b7c9693036c0f22110001422a220abacba |
| background-gauge.md | c04d21d5e9dbb1e320f96271337b5d68ac45a5c857373753b1d25ca7566932c8 |
| maxwell-physical-time.md | c2229b40d326640ee8174dbfaad23f2a2cbe754c0a9188d20fa1309bb1ea9929 |

The review reports preserve the corrections made before these versions: the A4 section locator, explicit inclusion of neutral thermal factors, a compact-subinterval quantifier, and a pronoun identifying the constant diagonalizing unitary. None is suppressed as though the first draft had passed unchanged.

- [Path review A](path-instability-a4-review.md) and [path review B](path-instability-second-review.md).
- [Gauge review A](background-gauge-a4-review.md) and [gauge review B](background-gauge-second-review.md).
- [Root disposition and exposure record](root-review.md).
- [Source manifest](source-manifest.json), [artifact provenance](artifact-provenance.json), [verification](verification.json), and [file manifest](manifest.json).

Source and output hashes are mechanical provenance checks. They are not mathematical proofs. No scientific program, old control replay, production-array analysis, formal build or Qwen research prompt was used in this unit. Empirical tables embedded in peer manuscripts were encountered but are not certified here. Child lanes are internal research reviewers; their names do not identify additional external directors.

## Next mathematical obligations

For the scalar comparison, a proposed renormalized dynamical construction must state its measure or operator and explain how it handles the demonstrated high-temporal-frequency instability. A finite continuous kinetic correction is insufficient.

For the physical gauge field, the next identification must keep the vector-curvature operator, ghost or equivalent constraint contribution, local Gauss law and a common regulator. Matching a frozen frequency list is insufficient. The coefficient check does not supply a nonperturbative construction.

For the released Wilson response, the remaining local observable is a sum of gauge-invariant squares. Its positivity does not fix the sign of its source-induced expectation change. A useful sufficient result would bound both source alignment and the residual second-moment change on the actual logarithmic refinement, while specifying the intended physical separation and original variance scale.

These are concrete remaining proof obligations. The [Jaffe–Witten problem](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf) also requires a nontrivial continuum theory on four-dimensional spacetime with the stated axioms and a positive physical mass gap.
