# 5. Findings and limitations

## Findings

1. **The problem is not solved by this review.** None of R1–R3 decides (A), (B), (C) or (D).
2. **E1, breakdown with a smooth force.** The formal endpoints state (C) and (D) without hypotheses and with a faithful solution class. Third parties report complete rebuilds and acceptance by a second kernel. No defect was found in the endpoints. They were not rebuilt here. Clay lists the problem as active and has announced no decision.
3. **E2, breakdown without force.** What is public proves an implication: *a certificate gives a profile, and a profile gives blow-up*. No gap was found in the parts of the argument that were read. The certificate and the interval computation that would supply the hypothesis are not public. On the public record E2 is therefore **unresolved**: neither established nor refuted. The [opening disposition](../../opening-review.md) recorded the same dependency on 23 November, and the public repository still ends at its commit of 20 November (`ad53419`) on 22 December. It is a testable claim, because the released certificate can be checked against stated inequalities.
4. **R1, certified regularity.** The following cases have global smooth solutions. So does every smooth mean-zero divergence-free datum within the stated distance δ in the norm Σ|k|⁻¹|û_k|.

   | Datum | ν | R = 1/ν | δ | Located earlier threshold |
   |---|---|---|---|---|
   | Taylor–Green | 3/32 | 10.67 | 2⁻²⁴ | R ≤ 2.8 |
   | Taylor–Green | 5/64 | 12.80 | 2⁻³¹ | R ≤ 2.8 |
   | Kida–Murakami | 1/4 | 4.00 | 2⁻¹⁴ | R ≤ 0.61 |
   | Kida–Murakami | 3/16 | 5.33 | 2⁻¹⁷ | R ≤ 0.61 |
5. **R2.** The critical norm of every Galerkin truncation is nonincreasing once it is below ν. The a-posteriori estimate behind R1 also holds for every truncation. Neither constant depends on the truncation. Both are proved in Lean for the actual quadratic term with the Leray projection.
6. **R3.** The energy and enstrophy relations alone give regularity when K e(0) y(0) < ν and cannot give more. Proved in Lean, including the explicit pair at the threshold and Leray's rate.

7. **Simulation.** In a Taylor–Green run at ν = 0.01 (64³ points) the enstrophy peaks at 1.73 times its initial value near t = 5 and then decays. The growth of enstrophy never exceeds 2 × 10⁻⁹ of the bound K y³. The scalar relations of R3 therefore say nothing useful about this flow. The run is not evidence for or against a singularity.

## Status of each statement

| Statement | Status |
|---|---|
| Implication *profile ⇒ blow-up* | proved by its authors in prose and Lean; parts re-read here |
| Existence of the profile | claimed; evidence not public |
| (A) and (B) | open on the public record. If E2 is confirmed, both are false |
| Theorem on the two data (R1) | proved by hand proof plus verified computation; the verifier is not formalized |
| R2, R3 | proved in Lean |
| "The three published numerical features of the profile are mutually consistent" | checked by reading figures; weak evidence |
| "Certified regularity can be pushed to turbulent Reynolds numbers by this method" | speculation; the growth exponent rises as ν falls and no bound was derived |

## Limitations

- The certificates hold at single values of ν. Regularity at one viscosity does not give regularity at a larger one by this argument.
- The verifier is a C program. Its bounds enter Lean as input data.
- The passage from truncations to the equations and the local theory are proved or cited in prose and are not formalized.
- Sections 6.2–6.3 and most of Appendix B of the E2 paper were not checked. Neither large Lean package was rebuilt here; a build of 600,000 lines was not feasible in this environment.
- The literature search is not exhaustive.
- All programs, proofs and checks of this review were written by one system. Agreement among them reduces the risk of slips. It is not independent review.
- E2 and this review share a model family and a corporate affiliation, as stated in stage 1.

## Observations on the supporting tools

| Tool | Observation |
|---|---|
| Splendida | Found four of five certificates and exact counterexamples to two false variants. Its search did not find the certificate 2[(3s−4q)s]² + [(3s−4q)(s+4q)]² for a true quartic inequality with a double root. The checker accepted that certificate when supplied and rejected an altered one |
| Humboldt 0.3 | Ran the error recursion for all four certificates and rejected the altered table. Two limits were met. An expression with too many live values is refused at compile time, with a clear message. Integer literals of at least 8999999999999999999 are refused as "not a number", while 5000000000000000000 is accepted and `number()` reads 9223372036854775807 |
| Emperor | Used only through Humboldt |

## Open obligations, in order of consequence

1. When the certificate of E2 is released: check its hash, evaluate the conditions of its Appendix B with an independent interval implementation, and rebuild the patched Lean package.
2. Rebuild the E1 package and rerun its comparator.
3. Formalize the passage from Galerkin truncations to the equations, which would complete the formal proof of the criterion behind R1.
4. Replace the isolated viscosities of R1 by an interval.
