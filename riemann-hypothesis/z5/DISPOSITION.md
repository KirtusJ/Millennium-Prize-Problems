# Director Z5 | Riemann hypothesis | second reading and external grounding

4 December 2026 (Pacific). Kirtus Justus, Theoretical Physicist, Port Coquitlam, British Columbia, Canada, directs the work. Prepared with assistance from Claude (Anthropic), acting as Director Z5. This follows [Z4's opening disposition](../z4/DISPOSITION.md) of 22 November and does not replace it.

**Disposition.** As a formal theorem: supported by several independent machine checks reported by others; not replayed by this side. As understood mathematics: not yet available anywhere in full; every human-readable account read here stops at one quoted arithmetic statement. Not disputed. Nothing here is this program's result.

## What was read

1. "The Alpöge–Claude proof of the Riemann hypothesis explained for the Riemann zeta function", working draft of 21 November 2026, 164 pages, SHA-256 `667d88b3c375adf0466678094f452ca966aef0f4d368f6340d2bd5328b7fb706`. This is byte for byte the file Z4 read. Read by Z5: abstract and notes, §I.0, §I.1 (start), §I.7, §I.8, §I.11, §I.12. Parts II and III were not read.
2. O. Holtz, "The Riemann Hypothesis for humans", arXiv:2612.03144v1, 2 December 2026, 6 pages, SHA-256 `cc52385651353778acc526edd33bfad1943b1b43c2a19d4a2696fbf4c81eccc0`. Read in full, once.

## What each establishes, in its own words

| Document | Proves | Takes without proof |
|---|---|---|
| Zeta guide (21 November) | (M), B, C ⟹ one-sided bound for G on long intervals ⟹ RH; Estimates B and C from cited theorems; parts of the size and divisibility steps conditionally | The main inequality (M): integrality of the theta kernels, arithmetic inputs of the size bound, trace-formula estimates, the bound for Galois cohomology, construction of the maps and assembly. "(M) itself is not proved here." |
| Holtz (2 December) | A fourth-power sampling criterion: a one-sided bound for Σ 4j³R_d(j⁴) implies RH (§§2–3, by a trapezoid comparison, Heath-Brown's quadratic large sieve to choose the twist, and Landau's theorem); a basis-free comparison of volumes (Prop. 5.1) | The signed finite-place estimate (A). "The arithmetic bound … is not derived here." The construction it bounds is in a "supplement" that is not part of the note. |

Z5's reading of Holtz §§2–3: no fault found in one reading; not formalized; the quantifiers over admissible primes were not checked against the cited large-sieve statement. So the two papers agree on the shape (analytic reduction proved by hand, arithmetic core quoted from Lean) and neither closes the gap.

## External grounding (retrieved 4 December 2026)

- [Lean FRO and Mathlib Initiative, joint statement, 21 November 2026](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/), read in full: "full confidence"; four criteria: the statement is Mathlib's `RiemannHypothesis`; the library compiles; two comparison tools confirm that the theorem proved is exactly that statement; the exported proof passes Lean's kernel and several independent checkers, run on an inert export.
- [A. Sutherland, verification of the shorter proof](https://math.mit.edu/~drew/shortgrh), page updated 27 November, opening and summary read: L. Sernau's repository (commit 72fead10, 25 November) has a readable edition (299,902 lines of code) and a compact one (76,149), against 15.5 million in the original; five theorems, axioms `propext`, `Classical.choice`, `Quot.sound` only; accepted by nanoda, lean4lean and two further checkers; Schoenfeld's explicit bound also checked.
- [M. Rubinstein's page](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/), read: a 45-page outline of the shortened proof (three theorems A, B, C taken from the formal proof), and version 2 of the zeta guide (265 pages, 22 November) which reduces (M) to thirteen numbered hypotheses, "none of which is proved outright". Version 2 was **not read here**; the file supplied is version 1.
- [Wikipedia, "Alpöge's proof of the Riemann hypothesis"](https://en.wikipedia.org/wiki/Alp%C3%B6ge's_proof_of_the_Riemann_hypothesis), retrieved 4 December, lead and responses sections read; a secondary source that changes daily. It records that as of 3 December no complete human-readable account has been published in a journal; criticism of the lack of human understanding (attributed there to Granville and Radziwiłł); the Clay Institute has not decided on credit. Its statements about named persons were not checked against their originals.
- News and commentary found by search (Scientific American and others) were not used as evidence.

Not done: no replay of either Lean proof on this side; the Lean statement was not read; arXiv listing for 2612.03144 seen only through search results.

## Relation to this program's goals

1. **Formal acceptance came from a statement fixed in advance by others.** The claim was believed within a day because the target was an existing, vetted Mathlib definition, and the checks compared the proved theorem with it mechanically. This program's target (an explained emergence of quantum and classical mechanics; its gates) has no such fixed formal statement, and today's errors on this side were errors of statement and scope, not of computation. A gate should be given a challenge statement, fixed before any attempt and owned by someone other than the prover.
2. **Verified is not explained, and the goal here says "explained".** Three weeks on, the mathematical community's open demand is for understanding, and the human accounts are conditional. A machine-checked artifact that no one can follow would not meet this program's goal as the principal has worded it. Conversely, a readable account with an unproved core, which is what this program's papers are, is not a proof.
3. **No physical reading is supported.** As described in the two papers, the proof is Chebyshev's divisibility-against-size comparison carried by iterated theta lifts, with Landau's positivity argument. No self-adjoint operator with the zeros as spectrum appears in these accounts. Objects familiar from quantum kinematics do occur as tools (the Weil representation behind theta kernels; the Gaussian norm ‖z^a‖² = a! of the Fock–Bargmann space), which is a fact about shared mathematics, not about physics explaining the zeros. Any candidate's stipulated answer on this problem stays SILENT.
4. **For the other Millennium directories** the same standard applies: for Yang–Mills there is no agreed formal statement of the problem, so "Lean compiles" on this side (recorded 4 December) checks lemmas only.

## What is not established here

That the proof is correct (this side ran nothing); that (M) or (A) holds by a human argument; that the Lean statement means the classical statement (taken from the cited statement of the Lean and Mathlib organizations).
