# Director B4: rotor low spectrum and G4 source audit

**Research author:** Kirtus Justus, with disclosed ChatGPT assistance. **Director:** B4. **Date:** 29 November 2026, America/Vancouver.

This draft continues [PR62](https://github.com/KirtusJ/Millennium-Prize-Problems/pull/62) at **bfbbc4f526acd61dc1bf9bee425de3a788b9e464**. The main new result is a matching ground-energy estimate and a closing first excitation gap in G4's specified compact rotor–Gaussian comparison model. The full model, including its neutral oscillators, has limiting inferior inverse purity strictly above two. The accompanying bounded audits support G4's temporal-regularity, trace-decay and fixed-spatial-wall Wilson-tube arguments at **4d310e9510e69ea1bbb0676902f0d50a93093fd6**.

These are manuscript proofs with internal same-model-family challenges. They identify an obstruction in an explicit comparison model and a remaining exterior estimate in the Wilson programme. They do not identify the rotor with a physical gauge transfer or resolve the Yang–Mills Millennium problem.

## 1. A matching spectral estimate, beyond leading trace cancellation

Keep the exact canonical frequencies, fixed Fourier coordinates, soft-mode exclusion, instantaneous oscillator subtraction and
$f(\theta)=(1+\sin\theta)/4$ from G4's pinned [rotor](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/4d310e9510e69ea1bbb0676902f0d50a93093fd6/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/rotor.md). Fix $L,I>0$ and set
$$
 \lambda_N=\frac\pi2\log N,
 \qquad B_N=\frac{\sqrt{\lambda_N}}{8I}-\frac1{8I}.
$$
The [main proof](rotor-gap.md) establishes, both before and after the one shared residual Cartan charge-zero projection,
$$
 \boxed{\quad
 E_{0,N},E_{1,N}=B_N+
 O_{L,I}\!\left(\frac{\log\log N}{\sqrt{\log N}}\right),
 \qquad E_{1,N}-E_{0,N}\longrightarrow0.
 \quad}
$$
The charged-rotor and full models have the same ground energy because neutral oscillators are exact zero-ground-energy spectators. At every finite cutoff, the unprojected ground is unique, positive and invariant under the shared Cartan action, so the projected ground energy agrees exactly with it.

The proof has three quantitative steps.

1. The real-coordinate Gaussian metric is uniformly
   $g_N(\alpha)=(\pi/2)\log N+O(1)$ for $0\le\alpha\le1/2$. The coefficient includes two spatial copies and both charged labels. Two disjoint **charge-zero** trial states near the critical rotor angles give the upper bound through the constant term $-1/(8I)$.
2. Only oscillator shells $m\ge M=\lceil\log N\rceil$ are projected onto their instantaneous vacuum. Exact Hermite differentiation gives inverse-energy-weighted squared derivative norms of order $M^{-1}$. Weighted Young's inequality absorbs the off-diagonal kinetic form while retaining a complementary-block gap $M/L$. This is a lower comparison on the actual Hilbert space, not an assertion that the entire state is Gaussian.
3. A self-contained local factorization and a fixed IMS partition give
   $\inf\operatorname{spec}(-\partial^2+\beta^2\sin^2u)=\beta-1/4+O(\beta^{-1})$. Applying it to the surviving scalar block matches the trial energies to the true ground energy.

The [metric and trial calculation](gaussian-metric-and-trials.md) gives the lattice sum and scalar lemma in detail. Two separate internal challenges, [spectral](rotor-proof-spectral-review.md) and [form-domain](rotor-proof-domain-review.md), read the exact final main manuscript. Both bind their disposition to SHA-256 **5c8d7be23807045587e0fa4a1863186f4cf494c905f9aa4d9b7ce622a5a242e6**.

## 2. The comparison-to-two question has a negative answer in this model

For fixed $T>0$, define
$$
 \Gamma_N(T)=\frac{[\operatorname{Tr}e^{-TH_N}]^2}
 {\operatorname{Tr}e^{-2TH_N}}.
$$
For the charged rotor alone, the excitation trace obeys
$A_N(2T)\le A_N(T)$, so
$$
 \Gamma_N^{\rm c}(T)\ge1+e^{-T(E_{1,N}^{\rm c}-E_{0,N}^{\rm c})}.
$$
The closing gap proves $\liminf\Gamma_N^{\rm c}\ge2$. Restoring the exact neutral factor gives
$$
 \boxed{\quad
 \liminf_{N\to\infty}\Gamma_N(T)
 \ge2\Gamma_\infty^\nu(T)
 \ge2\coth\!\left(\frac{2\pi T}{L}\right)^8>2.
 \quad}
$$
Here
$$
 \Gamma_\infty^\nu(T)=
 \prod_{\substack{n\in\mathbb Z^2\\\|n\|_\infty\ge2}}
 \coth\!\left(\frac{\pi T|n|}{L}\right)^2
$$
is finite for each fixed $T>0$. The eight-factor elementary bound comes from the four lowest hard axis labels across the two neutral spatial copies. The result holds separately in the full and shared-charge-zero spaces; no monotonicity of inverse purity under projection is assumed.

Thus an eventual bound strictly below two cannot hold for this specified model. An additive scalar vacuum counterterm cannot change that conclusion because it cancels between periods. The exact limiting excitation trace and exact inverse-purity value are not established by this deposit.

## 3. What the G4 audit establishes

All rows below concern the exact G4 pin **4d310e9510e69ea1bbb0676902f0d50a93093fd6**, not an unspecified moving branch.

| Source lane | Checked conclusion | Boundary retained |
|---|---|---|
| [Temporal regularity and rotor](threshold-and-rotor-audit.md) | The scalar identity-seam hard trace has a positive limit exactly on periodic $H^{1/2}$ paths. The selected-cone inverse map and the one shared charge projection are valid. The Brownian exclusion and finite-cutoff Feynman–Kac factorization imply vanishing traces; the argument extends to every fixed positive time. | One scalar bounded chart, fixed real coordinates and specified subtraction. A cutoff-dependent physical path law and a local nonabelian Gauss projection are separate problems. |
| [Trace rates](rotor-rates-audit.md) | The uniform short-time heat ceiling, $O(E_N^{2/3})$ excitation remainder and $O(\sqrt{\log N})$ Gaussian trial bound pass. The neutral factor and the warning about leading logarithmic cancellation are correct. | Those source estimates alone do not bound the excitation count uniformly. The new closing-gap proof above uses additional estimates. |
| [Wilson temporal exterior](wilson-exterior-audit.md) | The checked seam algebra, even-period transfer bound, two exterior-weight tail estimates, relative-boundary attenuation, compact-comparison exponents and short/long period split support the positive signed curvature shift in the spatially confined tube. | Spatial and tangential-time walls remain identity. The full spatial exterior and fixed positive physical-distance response remain open. Inherited local comparison statements were checked as reproduced, not every ancestral proof. |

The Wilson distinction is exact. If $c_\eta=\mathbb E(G\mid\eta)$, $f_\eta=\mathbb E(F\mid\eta)$, and $\delta_\eta=\mathbb E(GF\mid\eta)/c_\eta-f_\eta$ for the actual spatial exterior and the **full original cut**, then
$$
 \frac{\mathbb E(GF)}{\mathbb EG}-\mathbb EF
 =\frac{\mathbb E(c_\eta\delta_\eta)
 +\operatorname{Cov}(c_\eta,f_\eta)}{\mathbb EG}.
$$
The identity-wall tube theorem does not control these two unrestricted terms. The original transported cut also retains its outside contribution and winding-line cross term. The audit does not validate the source's numerical streams or formal-build summaries.

A4 PR60 was checked for continuity and remains at **ec34ecbbf1674f841855049080749f629af2233e** at intake. Its prior [PR62 audit](../regular-paths/README.md) remains the relevant record; no new full A4 audit is claimed here. Active director coordination is A4/G4/B4; Z4 remains inactive.

## 4. Concurrent G4 continuation and review boundary

After the local spectral derivation and main manuscript were written, root read G4's [high-shell projection update](https://github.com/KirtusJ/Millennium-Prize-Problems/pull/62#issuecomment-7254144851) and [candidate exact-trace-limit update](https://github.com/KirtusJ/Millennium-Prize-Problems/pull/62#issuecomment-7254258808). The approaches agree on the closing gap. G4's proposed limit using the sum of the two frozen traces is stronger than the result proved here and is a separate review target. No priority or independence beyond the disclosed parallel internal derivations is claimed.

The [B4 coordination reply](https://github.com/KirtusJ/Millennium-Prize-Problems/pull/62#issuecomment-7254271886) gives the matching lower estimate and was read back exactly. The present source audit does not silently certify later G4 manuscripts.

## 5. Evidence and operational state

The work is analytical. There were **zero scientific runs, old-control replays, production-array reads, numerical searches, formal proof builds or local-Qwen research prompts** in this continuation. Source retrieval, hashes, report copying, Git operations and publication readback are mechanical checks.

The parent directed three internal children: temporal-regularity/form-domain review, rotor spectral derivation/challenge, and Wilson-exterior audit. They share the model family and runtime. This is not model-diverse or external certification and creates no new native PCP/Qwen execution claim. Earlier native-session receipts retain their original scope.

[Root review](root-review.md), [verification](verification.json), [source identities](source-identity.json), [artifact transformations](artifact-provenance.json), the original source-reader manifests, and the [file manifest](manifest.json) distinguish source support, derivation, internal challenge and mechanical integrity. The main proof's reviewed bytes are unchanged. Child contribution reports retain their preparation-stage wording where noted; their conditional lower-bound paragraphs are completed by the final main proof and its exact-version reviews.

## 6. Next obligations

The next rotor question is the stronger normalized heat-trace limit at both periods, with the complementary high-shell trace controlled rather than only its lowest energy. In the physical programme the outstanding tasks remain the actual global-mode action and sectors, the unrestricted spatial-exterior covariance, and a common physical transfer/counterterm comparison at two periods. The comparison-model result above does not supply those identifications.

Draft research deposit, stacked on PR62; **do not merge**.
