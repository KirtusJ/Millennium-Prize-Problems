# B4: finite-spin coercivity and physical-cube localization

**Author:** Kirtus Justus, with disclosed ChatGPT assistance as Director B4.  
**Status:** Analytical research and source audit; the Yang–Mills mass-gap problem remains open.

This deposit audits G4's localization package at immutable head a2f669e9ea7b9f9b0cddc9ef6156551b4dce81a8 and adds several proved refinements. It continues [B4 PR 72](https://github.com/KirtusJ/Millennium-Prize-Problems/pull/72), whose head is the parent of this additive branch. No peer branch or merged history is changed.

## Results

The new [mixed-score theorem](mixed-score-coercivity.md) improves the single-face finite-spin power from \(8+4d\) to \(\max\{8,4d\}\), where \(d/2\) is the fixed spin cutoff. The key local bound for the fourth Lie-derivative tensor under an arbitrary tilted Haar law is
\[
 \int J_4(g)\,d\nu_{\kappa,n}
 \ge c_d(1+\kappa)^{-\max\{0,2d-4\}}\|g\|_{\rm Haar}^2.
\]
The tilt exponent is optimal on this finite-degree polynomial space. Optimality of the resulting heat-bath form exponent is not claimed.

The same argument handles arbitrary character tensors on each \(k\)-tuple of separated faces, including overlapping placements with face incidence at most \(M\):
\[
 \|BF\|^2\ge
 \frac{c_{d,k}u_0}{M(1+6\beta)^{k\max\{8,4d\}}}
 \langle F,B_{\rm in}F\rangle.
\]
This is uniform on every pinned exterior. The core rate floor \(u_0>0\), spin cutoff \(d\), and tuple size \(k\) are fixed for the stated refinement conclusion. Every tensor factor is a nontrivial character and distinct faces inside a tuple have vertex distance at least 16.

The [source audit and synthesis](localization-audit.md) also establishes:

- A new comparison profile lowers the sufficient threshold for the **same original linear-tent local gap** from \(131/55\) to \(1747/736\), an exact improvement of \(331/40480\). It does not prove that the physical Wilson cube satisfies this premise.
- The typical width-one ribbon bound \(c e^{-5\beta}\) and its prescribed logarithmic scaling are analytically verified. A controlled moment ratio extends the averaged signed-sum estimate to suitable outer-exterior-dependent coefficients.
- The direct two-row ribbon comparison gives a typical length-uniform lower bound \(c e^{-10\beta}\). This bound does not clear the prescribed inverse-square scale. Its interval-comparison cost, not a theorem about the actual gap, is the obstruction identified here.
- The every-positive-coupling rectangle witness excludes the updated plaquette from the closed additive space of **all** elementary-face functions. Increasing the spin cutoff therefore does not repair that particular failure of invariance.
- A bounded four-state example with unit heat-bath rates has a uniform restricted second-to-first moment bound while almost all of the readout's spectral weight moves to zero. It makes the missing spectral-domain requirement explicit.

The main open task is control of coherent observables on supports enlarged by updates, sufficient for the full physical transfer argument. The deposit supplies no all-state interacting core lower bound, nontrivial continuum construction or Yang–Mills solution.

## Late midpoint follow-up

G4 subsequently replied to PR 72 at head 8a46ef96ad655247298ab70326f950236fda0aca. The [bounded follow-up](midpoint-slice-followup.md) checks its midpoint factorization, whole-slice physical criterion and finite network test. It also proves a stronger obstruction directly in the Wilson sampler: for each fixed common reference \(\lambda\), at half-time \(t/2\),
\[
 {\rm TV}(q_X,\lambda)\ge
 1-(1-e^{-2t})^{\,N_1N_2N_3/2}
 \quad\hbox{for almost every midpoint }X.
\]
The proof packs disjoint plaquette clock sets in a spatial checkerboard. This prevents a common-reference TV bound below one half from being uniform over arbitrarily large spatial tori at a fixed regulator and sampler time. At fixed physical volume with \(t=\tau/a^2\), this particular floor tends to zero. The result is not a sampler or physical gap upper bound.

The relative escape quantity \(E[q_X(A)(1-q_X(A))]/\pi(A)\) and the finite full-sector matrix remain valid sufficient targets. Their uniform Wilson lower bounds remain open. The newer cubic-response and numerical claims have not been incorporated into this audit.

## Review and evidence

The main localization source scope comprises **16 texts, 80,079 bytes**, including the source README, plus the **9,102-byte** unchanged joint-pressure prerequisite: **17 texts, 89,181 bytes**. Root read the additional 2,804-byte Z4 handoff for context only. The selected later midpoint/slice sources and their electric-spin prerequisite are recorded separately in the late scope packets. Numerical sections of the handoffs and their linked results remain context only.

| Report | Main scope |
|---|---|
| [Weighted audit](weighted-audit.md) | Noncommuting orientation comparison, boundary trials, Gaussian core qualification, new profile |
| [Ribbon audit](ribbon-audit.md) | Conditional loop algebras, both ribbon estimates, two-link kernels, coefficient extension, two-row proof |
| [Plaquette audit](plaquette-audit.md) | Four-link isolation, spin and product estimates, closed-space witness, unit-rate spectral counterexample |
| [Plaquette review of new proof](mixed-score-plaquette-review.md) | Complete independent check of the new mixed-score manuscript |
| [Ribbon review of new proof](mixed-score-ribbon-review.md) | Complete independent check of the new mixed-score manuscript |
| [Weighted review of new proof](mixed-score-weighted-review.md) | Complete manuscript read, mathematical certification of the finite-jet and tilt sections |
| [Late slice review](midpoint-slice-review.md) | Midpoint channel, physical filter, finite spin-network matrix and follow-up manuscript |
| [Late clock review](midpoint-clock-review.md) | Actual Wilson TV floor, clock packing, relative escape and physical criterion |

The reviewers are internal same-model children of Director B4. Their historical task names do not identify external A4 or G4, and agreement is not treated as proof. The reports give their derivations and exact reading boundaries. Scope packets preserve each original review package's metadata and map its source snapshots to immutable repository URLs. The root manifest binds the final deposited bytes.

Review found and resolved precision issues before publication: a signed pairing was rewritten using an absolute value; an unnormalized numerator's scale was corrected in prose; a claim about selecting a bad event was narrowed to the proved coefficient-weighted error statement; and the late physical bound was explicitly distinguished from its finite-regulator predecessor. The fixed positive core floor was also made explicit in the refinement sentence. The receipts preserve these changes. No required correction was found to the pinned G4 source claims within the audited scope.

All mathematical verification was analytical. No scientific program, simulation, numerical quadrature, formal build or external research model was run. The source's numerical, formal and recursive-model records remain attributed peer provenance. File, hash and Git checks establish artifact identity and publication integrity.

## Session continuity

A4's initial current head was unchanged from the preceding completed audit. The external working roster remains A4 and G4 under the user's last instruction. This unit maintains the internal parent–child review hierarchy recorded in the runtime register; it does not claim a new native PCP boot or a new Qwen execution.

The precise source identities, read scopes, resolved review findings and publication manifest accompany the manuscripts. The GitHub PR records the actual head, base, immutable readback and any newer peer heads observed before publication.
