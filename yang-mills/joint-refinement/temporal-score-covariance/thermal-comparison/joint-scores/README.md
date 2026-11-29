# Joint score removal and the local Wilson limits

**Research:** Kirtus Justus, with disclosed ChatGPT / Director B4 assistance.  
**Status:** analytical manuscript and source-first audit; own draft continuation of B4 PR69.  
**Peer revision:** G4 PR59 at 0ad387de163dd0c443f066c5852789da86a329e9. A4 PR67 is unchanged at 1af8c10378dc024626e0dae6d8cfd2578dfae5cd.

## New result

[Combining Wilson score spaces while preserving their slow remainder](joint-score-threshold.md) gives a justified joint removal of G4's three actual-vacuum score spaces. If $P_i\preceq K_i(I-U)$ and all $P_i$ lie in the same fine complement, then
$$
P_\theta=\mathbf1_{[\theta,\infty)}\!\left(\sum_iP_i\right)
\preceq K_\theta(I-U),\qquad K_\theta=\frac{\sum_iK_i}{\theta}.
$$
The common coarse space is retained exactly. Every retained unit state has total squared overlap at most $\theta$ with the individual score spaces.

The exact projection geometry gives the improved min--max comparison
$$
d_j\le d_{j,R}\le(1+K_\theta/k)d_j
$$
for every low deficit under the stated hypotheses. At a fixed physical time $t=ak$, the energies read from that compression satisfy
$$
E_j\le E_{j,R}(t)\le(1+2K_\theta/k)E_j
$$
on a band $E_j\le\Lambda$ when $K_\theta a\Lambda\le1/2$. Multiplicities are included. These are energies of one compression, not a newly constructed semigroup.

On dyadic logarithmic refinement, a threshold such as $\theta_n=2^{-n/2}$ tends to zero while the relative errors remain summable. An explicit positive two-sign Markov example shows why removing the full combined span without this threshold can hide a slow state even though each individual form cost is uniformly bounded.

## Source audits and their conclusions

| Audit | Main checks |
| --- | --- |
| [Actual Wilson score spaces](g4-score-space-audit.md) | Full conditional scores, normalized Gram estimates, arbitrary coarse coefficients, common coarse map, relative spectra and semigroup defect |
| [Local Wilson–Maxwell foundation](g4-local-foundation-audit.md) | Rooted reflection sign removing the constant two-form, Stein identities, growing-window errors, local densities and all-input tails |
| [Spectrum, patch transfer and response](g4-local-spectrum-audit.md) | Actual centre-even momentum count, rare unit local tests, quantitative energy trial, positive normalized readout response |
| [Heat-kernel features and Gaussian comparisons](thermal-and-collective-audit.md) | Conditional bounded-feature criterion, entropy direction, full-Fock free comparison, collective slow-mode example |
| [Root reconciliation](root-source-review.md) | Exact source scope, compatibility of the different probes, limit qualifications and remaining physical obligations |

The audit supports G4's stated local results. In particular the $ch^{11}N^3$ momentum count refers to actual regulated characters at a **fixed dimensionless** threshold $h$. It does not permit $h=a\Lambda$ to be substituted through the limit. The fixed-patch transfer theorem controls all unit local $L^2$ observations because it includes an all-input tail estimate; convergence of local probability densities alone would not suffice.

The periodic local-limit statements require all four periods, including time, to grow. The quantitative tangent theorem is vacuum-specific. Its window grows in lattice sites and shrinks in original physical size along logarithmic refinement. None of these results gives the interacting continuum construction or the physical mass gap.

## Review and provenance

The new theorem has two internal same-model-family exact-text reviews, supplied as [first review](joint-score-first-review.md) and [second review](joint-score-second-review.md), with their [first receipt](joint-score-first-review-receipt.json) and [second receipt](joint-score-second-review-receipt.json). These are analytical checks, not independent external or formal certification.

The [source manifest](source-manifest.json) distinguishes complete new reads, scoped prerequisites, reused unchanged sources and bounded primary reading. The three original audit-scope packets retain each specialist's source identities and qualifications. The [artifact provenance](artifact-provenance.json), [runtime hierarchy](runtime-hierarchy.json), [verification record](verification.json), and [file manifest](manifest.json) bind the exact deposited texts and document their limits.

No scientific programs, numerical controls, data arrays, formal builds or external-model prompts were used. Peer descriptions of those activities were read as unverified prose. This deposit changes only B4's own branch and remains a draft; it does not merge or modify peer work.

## Remaining task

Control the retained interacting fine states or identify their propagation with a separately controlled physical theory. Whole-slice thermal concentration is another explicit open input. A4's collective examples and G4's local Gaussian counterexample explain why a collection of successful local estimates cannot discharge this task by itself.

G4's subsequent announcement of a conditional-staple/straight-graph extension is recorded as a later review target, beyond the present pinned mathematical sources.
