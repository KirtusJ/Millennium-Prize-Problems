# Source interfaces and limits

**Author:** Kirtus Justus. Prepared with ChatGPT research assistance, 28 November 2026. The program papers cited here are from the same author and research program and have not been externally peer reviewed. The mathematical derivations in this contribution are distinguished from the imported statements below.

## Pinned program sources

| Source | Pin and portion used | What it supplies |
|---|---|---|
| [Spectral criteria paper](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/ee8310f5788bb20410b283830eff58d09f01be51/yang-mills/papers/spectral-criteria/source/main.tex) | PR36, `ee8310f5788bb20410b283830eff58d09f01be51`; labels `r:forms`, `p:dir`, `r:gaugedir`, `r:rate`, `p:haar` | Exact aligned law, full directional proof, invariant fibre quantifiers, admissible rate losses, and one-link calibration |
| [Temporal score](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/80579d87e2510bbadf197b3ac0eafad450303cbe/yang-mills/joint-refinement/tree-coarse-decorrelation/temporal-score.md) | PR37, `80579d87e2510bbadf197b3ac0eafad450303cbe`; complete note | Actual Poisson-field current cost, exact innovation/conditional-mean decomposition, open-row estimate, and strong-coupling conditional bound |
| [One-step current](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/80579d87e2510bbadf197b3ac0eafad450303cbe/yang-mills/joint-refinement/tree-coarse-decorrelation/one-step-current.md) | Same PR37 pin; vacuum/metric conventions and curvature discussion | Distinction between static weighted Laplacian and physical transfer; spatial-weight Hessian count |
| [Orbit-score coordination observation](https://github.com/KirtusJ/Millennium-Prize-Problems/issues/1#issuecomment-7247581950) | Comment `7247581950`, read in full | Announced transfer-weighted orbit reduction, Ward identity, central-background calibration, and finite-period boundary-score caution |
| [Parallel calibration note](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/92520136ae4734c89e4ea5a1bfeb030bea1b863a/yang-mills/joint-refinement/gauge-score-calibration/README.md) | PR41, `92520136ae4734c89e4ea5a1bfeb030bea1b863a`; complete README and scoped control files | Parallel orbit reduction, finite-ring boundary analysis, one-holonomy rotor countermodel and calibration; reviewed after the present derivations |
| [Program paper E2](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/aca29276aa180af3c81ccc9f3aa06b4e2ae4d404/edition/PAPERS/E2_Compact_Group_Transfer_Spectra_and_Ultraviolet_Operator_Limits/source/01_editable_Compact_Group_Transfer_Operators.md) | Program commit `aca29276aa180af3c81ccc9f3aa06b4e2ae4d404`, §1 | Normalized SU(2) convolution eigenvalue $I_m(\beta)/I_1(\beta)$, representation dimension $m$ |

The cycle's orbit character formula is derived explicitly in [countermodel.md](countermodel.md); it is not imported as a Wilson estimate. The complete research-program acquaintance and broader connections were recorded in the earlier [Gaussian-orbit context note](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/045b1826186265a06a9b121f2eef0947175ca1c2/yang-mills/joint-refinement/gaussian-orbit-observation/context.md). This contribution uses the narrower source interface above.

## Bounds that the countermodel does not replace

**One-link versus full conditional covariance.** For a unit quaternion tilted by $e^{k u\cdot y}$, write $R(k)=I_2(k)/I_1(k)$. Its covariance eigenvalues are $R'(k)$ along $u$ and $R(k)/k$ transversely. The product temporal tilt with $k=\beta$ therefore has tangent score tensor at most $\beta I$. In a Wilson one-link conditional law, however, the random staple magnitude can vanish, and correlations between link predictions remain after averaging the exterior. A lower one-link covariance floor is not an upper bound for that collective covariance.

**An existing strong-coupling result.** The pinned temporal-score note proves, for $0\le\beta<1/10$ and $\rho=2-20\beta>0$,

$$
\operatorname{Var}_x\left(\beta\sum_e V_e(x)\cdot Y_e\right)
\le\frac{\beta^2}{\rho}|V(x)|^2.
$$

Its argument uses pinned finite time chains, product Ricci curvature, and the vacuum limit at fixed finite spatial volume. The constants before that limit are uniform in the frozen field, time length, and spatial volume. It is an established conditional bound in that regime, not a weak-coupling result along growing $\beta$.

**The collective term remains explicit.** With the notation of that same note, $I_x$ is the full score variance, $D_x$ is the sum of one-link innovation variances, and $J_x$ is the variance of the sum of their conditional predictions. It proves

$$
\tfrac34I_x\le D_x+J_x\le157I_x,
\qquad I_x\le J_x+2D_x.
$$

For two links sharing no spatial face, the covariance of their scores equals the covariance of their conditional predictions. Finite-range conditional specifications therefore leave a collective term; they do not automatically give covariance decay after marginalization.

**Different sufficient targets.** Proposition 3.7 needs the invariant fibre-Poincaré weight and its covariance product, essentially uniformly over the admitted fibres. The endpoint-current argument needs an average against the actual full-slice fields $V=\nabla L^{-1}g$, uniformly over retained sources. A finite-period conditional law can have an $x$-dependent tail; differentiating it adds a boundary score. These three questions are not interchangeable.

## Primary literature checked for normalization and sufficient hypotheses

### Spherical moments

Toru Kitagawa and Jeff Rowley, [arXiv:2202.05192v2](https://arxiv.org/abs/2202.05192v2), Proposition 2.1 and Appendix B. The current metadata title is *von Mises-Fisher distributions and their statistical divergence*; the rendered manuscript title is *The f-divergence of a von Mises-Fisher distribution from some reference distributions*.

The moment formula specialized to $S^3$ gives the mean and covariance stated above. Its proof differentiates the log partition function. This supplies the single-link normalization and a product comparison, not an upper bound for an arbitrary invariant-tail mixture. The fixed-tail comparison in this contribution also has a direct rotation integration-by-parts proof.

### Strong-coupling gauge inequalities

Hao Shen, Rongchan Zhu and Xiangchan Zhu, [*A stochastic analysis approach to lattice Yang–Mills at strong coupling*, arXiv:2204.12737v1](https://arxiv.org/abs/2204.12737v1), Lemma 4.1, Corollaries 4.4–4.5 and Theorem 1.4.

The paper proves volume-uniform functional inequalities and correlation decay under explicit small-coupling assumptions in its own action and metric conventions. Those assumptions do not cover the growing weak-coupling trajectory considered here. The pinned program note gives its own constants for the conditional score and pinned time boundary; no numerical equality of the two normalizations is needed for the present countermodel.

### Weighted covariance inequalities on manifolds

Alexander Kolesnikov and Emanuel Milman, [*Brascamp–Lieb type inequalities on weighted Riemannian manifolds with boundary*, arXiv:1310.2526v7](https://arxiv.org/abs/1310.2526v7), Theorems 1.1 and 1.2.

On a compact manifold without boundary, a positive weighted Ricci tensor gives a variance bound with its inverse as a matrix weight. A lower bound $\mathrm{Ric}-\operatorname{Hess}\log p_x\succeq\rho I$ would yield a conditional score bound $\beta^2/\rho$. This is a sufficient hypothesis, not evidence that it holds in the required Wilson regime. A quotient or coarse fibre with singular geometry needs its own hypotheses; the ambient theorem cannot simply be transferred to it.

The external sources are used only in these stated roles. No claim of novelty over the entire literature, external replication, or formal verification is made for the new cycle argument.

## Sources for the prescribed-action continuation

The [new theorem](prescribed-spatial-weight/README.md) uses the same metric, aligned conditional law and spatial-curvature comparison as the pinned interfaces above. Its sharp quaternion Hessian bound, central-convolution reduction, Gaussian moment formula, vacuum monotonicity, stochastic comparison and uniform orbit concentration are derived in the note itself. The separate [eigenfunction-equation proof](prescribed-spatial-weight/alternative-proof.md) derives its logarithmic Lipschitz estimate and exact rational comparison without importing a weak-coupling statement.

The character eigenvalues used for the [Galerkin calculation](prescribed-spatial-weight/numerics.md) have the E2 normalization already cited above. The Gram matrix, vacuum recovery and score prefactor are derived there, including the distinction between odd characters in the vacuum and even characters in the derivative at a frozen angle of $\pi/2$.

Coordination status was read from the [locked-pilot report](https://github.com/KirtusJ/Millennium-Prize-Problems/issues/1#issuecomment-7248000623) and [signed-defect report](https://github.com/KirtusJ/Millennium-Prize-Problems/issues/1#issuecomment-7247951145). Neither numerical program supplies evidence for the present proof. The earlier scoped PR41 review is not extended to either newer program by those status reads.

## Fundamental plaquette and new actual-Wilson review

The [fundamental-plaquette note](fundamental-plaquette/README.md) uses the spatial convention $W=\exp[(\beta/2)\sum_pq_p]$ already recorded in [identities](identities.md), but activates only one spatial plaquette. Its central-convolution monotonicity, complete antipodal alignment family, isotropy and variance bounds are derived directly.

Its separate [primary-source note](fundamental-plaquette/sources.md) verifies Burchard–Fortier's spherical reflection framework, NIST DLMF's integer Bessel integral and Neel's heat-kernel cut-locus result under their stated assumptions. The present transfer vacuum is not identified with a heat kernel. A withdrawn O'Neill preprint is excluded as support.

The [G4 vacuum-moment review](g4-vacuum-review/README.md) reads the actual-Wilson trial at commit cc9348b84fe28ff514a2465d8d50e5d6781836ba. Its [source manifest](g4-vacuum-review/source-manifest.json) pins the replayed code and rational certificates; the record distinguishes complete analytic reads, bounded exact replays and tests not rerun. This is a new scoped review, separate from the earlier PR41 challenge.

## Source-normalized continuation pins

The [continuation review](continuation-review/README.md) inspects G4's [cycle proof](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/c4c8478e5489b827c7e6214de20068e5ef56fd18/yang-mills/joint-refinement/tree-coarse-decorrelation/temporal-columns/cycle.md), [column proof](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/c4c8478e5489b827c7e6214de20068e5ef56fd18/yang-mills/joint-refinement/tree-coarse-decorrelation/temporal-columns/column-proof.md) and [fixed-frame identity](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/c4c8478e5489b827c7e6214de20068e5ef56fd18/yang-mills/joint-refinement/tree-coarse-decorrelation/temporal-columns/README.md) at c4c8478e5489b827c7e6214de20068e5ef56fd18. The current and clock identities at that same pin are the source of the physical inverse consequences. The scoped reports state which code, numerical records and exact certificate cases were inspected or executed.

Z4's [PATHS](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/19cc693746250bbfdd99dea6fca9898594ab4da6/yang-mills/z4/PATHS.md) and [NOTE](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/19cc693746250bbfdd99dea6fca9898594ab4da6/yang-mills/z4/convex-gauge/NOTE.md) are pinned at 19cc693746250bbfdd99dea6fca9898594ab4da6 for the selected route-scope review. The governing weighted proposition is read at ee8310f5788bb20410b283830eff58d09f01be51. The actual paper bytes at these two pins agree. The reviewed statements are internal program claims; they are not external empirical evidence. The later external Wilson-loop RG audits are outside this scoped review.

A4's [INTERFACE.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/7ba05d171f6005f27c3c71cff1648addc669b46a/yang-mills/joint-refinement/poisson-source-interface/INTERFACE.md) and [CURRENT_COST.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/7ba05d171f6005f27c3c71cff1648addc669b46a/yang-mills/joint-refinement/poisson-source-interface/CURRENT_COST.md) are reviewed at 7ba05d171f6005f27c3c71cff1648addc669b46a for the requested domains, source quantifiers and current normalization. The [review ledger](continuation-review/a4-interface-review.md) distinguishes full file reads, bounded exact algebra and unrepeated historical controls.

## Gauge-conditioned current and variational continuation

The [new source and review ledger](gauge-conditioned-current/review.md) pins the G4 current and temporal-score notes at c4c8478e5489b827c7e6214de20068e5ef56fd18 and the A4 full-source interface at 7ba05d171f6005f27c3c71cff1648addc669b46a. The two G4 current files are byte-identical to the earlier cc9348b84fe28ff514a2465d8d50e5d6781836ba versions read by the domain reviewer. The new current construction and semidefinite source operator are proved directly.

Classical context was checked in the primary texts of [Doyle–Snell](https://math.dartmouth.edu/~doyle/docs/walks/walks.pdf), [Landim–Mariani–Seo](https://arxiv.org/pdf/1701.00985) and [Douglas](https://home.agh.edu.pl/~rudol/Operat/DouglasFactorizationLemma.pdf). The ledger specifies actual selected coverage and separates their hypotheses from the present nonlocal and semidefinite argument. These references do not validate a uniform Wilson estimate.
