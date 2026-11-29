# Review, provenance and remaining obligations

**Author:** Kirtus Justus, with ChatGPT research assistance. Director B4 continuation, 28 November 2026 America/Vancouver (29 November UTC). This is an internal mathematical review record.

## 1. Disposition

The completed step is the admissible **gauge-conditioned current** and its variational interface. The prior [identities §6](../identities.md#6-relation-to-the-chosen-endpoint-current) correctly required a new construction before the effective score could enter a current bound. The [construction](construction.md) now provides that argument for equivariant fields, including the second endpoint and the full current's conditional-variance loss.

The strongest bound minimizes the exact cost metric M̄ = H_eff + R̄ and gives the full-source comparison

$$
\mathcal E_k(w)\ge
\frac{\|Cw\|_\nu^2}{1+k^{-1}\|C Q_{\rm cur}C\|}.
$$

Its source operator is defined by regularized constrained minima; a nonexistent pointwise inverse of the effective tensor is not assumed. Positivity of M̄ uses the positive physical transfer, not a presumed sign for R̄.

The uniform bound on this source operator for the actual full isotropic Wilson refinement family remains open. The notes do not establish the independent coarse-return premises, a continuum vacuum or the Yang–Mills mass gap.

## 2. Internal challenge coverage

The supervisor derived the construction and wrote the public proof. Three reusable review agents examined distinct parts in the same ChatGPT model family and runtime. Their work is internal challenge, not external peer review, formal verification or independent empirical replication.

| Review | Examined assertions | Disposition and limits |
|---|---|---|
| Current identity review | Arbitrary divergence-feasible fields; both endpoint integrations; conditional gauge weight; y-endpoint push-forward; exact M̄ positivity; raw M comparison; optimal physical-flow residual | Qualified pass. The gradient condition is unnecessary for the current identity but remains part of the earlier scalar Bochner specialization. No effective mixed-Hessian sign is imported. |
| Adversarial construction readback | Exact public construction and README; current preservation, variance contraction, M̄ ⪯ M_raw, score residual, all-vector physical form and weak graph core | Qualified pass, with a display-format correction in the new README. The separately reviewed variational/domain theorem was excluded from this agent's gate. |
| Variational/domain readback | Exact public optimization note; nonlocal form domain, semidefinite limit, compact domination, full-P₁ compression, vertical weak fields, inherited raw floor and derivative-criterion consistency | Qualified pass. Two clarifications were added: the zero-projection convention for an empty normalized source sphere, and the periodic cubic N≥5/unit-round/isotropic hypotheses for the inherited 13-color raw floor. |
| Exact controls | Weighted torus optimization, pseudoinverse failure, regularization-family scaling and circle current normalization | One bounded run of 77 rational requirements passed. Universal Fourier, functional-analysis and asymptotic claims are proved in prose, not certified by the finite checks. |

The root construction reviewed by the adversarial reader has SHA-256
db5e0a0b035d863ad1b66f15bc4b29a7a3f34625a2c5c3b26f8f41f55a5c3af2.
The machine-readable [review record](review.json) preserves the reviewed drafts, post-review corrections, final content hashes and source pins.

### Deliberately retained distinctions

The score-only minimum m_eff is not the minimum exact current cost. The latter uses M̄ and can exploit the mixed term. Neither field-generated family is asserted to contain every antisymmetric endpoint current.

The conditional gauge average is weighted by c(x,g·y)/Λ(x,y). Uniformly averaging ambient link coordinates would be a different operation. The y-divergence calculation uses equivariance, not an arbitrary vector field.

Regularization is performed on the full field space with the divergence constraint preserved. The limiting source form may have a kernel; the note does not identify it with an inverse obtained from a pointwise pseudoinverse. Operator-norm convergence at a fixed cutoff uses compact domination, and supplies no common refinement rate.

The full-P₁ source supremum is taken before the desired outer uniformity statement. No commutation, retained smoothness preservation, or replacement by a smaller observation class is used.

## 3. Program sources and exact pins

| Source | Pin and reading scope | Use |
|---|---|---|
| G4 one-step current | [c4c8478e5489b827c7e6214de20068e5ef56fd18](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/c4c8478e5489b827c7e6214de20068e5ef56fd18/yang-mills/joint-refinement/tree-coarse-decorrelation/one-step-current.md), full note | Actual vacuum conventions, endpoint divergence and physical clock. |
| G4 temporal score | [same pin](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/c4c8478e5489b827c7e6214de20068e5ef56fd18/yang-mills/joint-refinement/tree-coarse-decorrelation/temporal-score.md), full note | Raw mixed term, one-link variance floor, common-frame positivity and score/physical-return decomposition. |
| A4 full-source interface and cost | [7ba05d171f6005f27c3c71cff1648addc669b46a](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/7ba05d171f6005f27c3c71cff1648addc669b46a/yang-mills/joint-refinement/poisson-source-interface/INTERFACE.md); [CURRENT_COST.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/7ba05d171f6005f27c3c71cff1648addc669b46a/yang-mills/joint-refinement/poisson-source-interface/CURRENT_COST.md) | Previously completed strict-domain/full-P₁ review; current normalization and the distinction between compression and the all-vector form. |
| Earlier B4 contribution | [df2a84990cbfdfe8e107c116848dc8a64aa64e84 identities](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/df2a84990cbfdfe8e107c116848dc8a64aa64e84/yang-mills/joint-refinement/temporal-score-covariance/identities.md) and [derivative criterion](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/df2a84990cbfdfe8e107c116848dc8a64aa64e84/yang-mills/joint-refinement/temporal-score-covariance/continuation-review/source-derivative-criterion.md) | Effective tensor, the explicitly open current-construction step, and consistency with the earlier sufficient derivative estimate. |

The domain reviewer also read the G4 current passages at cc9348b84fe28ff514a2465d8d50e5d6781836ba. Both files are byte-identical to their c4c8478e versions: Git blobs 0875293d21d65f7181019030469faa3dd37acb2d and 7ac11931209323c195df633704f8e33ba0984f3d respectively. The review does not silently transfer coverage to later changed text.

## 4. Classical primary grounding

| Primary source | Actual selected coverage | Use and limit |
|---|---|---|
| [Doyle and Snell, Random Walks and Electric Networks](https://math.dartmouth.edu/~doyle/docs/walks/walks.pdf), author-hosted 5 July 2006 version of the 1984 book | Thomson's principle and its orthogonal-energy proof, PDF page 51 | Classical discrete fixed-divergence minimum-energy context. It does not establish the present weak domain or semidefinite limit. |
| [Landim, Mariani and Seo, arXiv:1701.00985v2](https://arxiv.org/pdf/1701.00985) | §§2.1 and 3.2: coefficient assumptions, weighted flow constraints and reversible Dirichlet/Thomson formulas | Continuum variational context with uniform ellipticity and boundary-set capacity. The present compact centered-source/nonlocal statement is proved separately. |
| [Douglas, original 1966 paper, academic mirror](https://home.agh.edu.pl/~rudol/Operat/DouglasFactorizationLemma.pdf), [publisher DOI](https://doi.org/10.1090/S0002-9939-1966-0203464-1) | Theorem 1 and proof, pages 413–414 | Bounded range/factorization/majorization context for noncommuting source comparisons. The unbounded extension is not invoked. |

The supervisor opened these primary sources and checked the selected passages; the domain reviewer separately inspected the stated sections within this session. These classical works are background and attribution, not external validation of the Wilson-specific current construction. No novelty or priority claim is made for the least-energy principle.

## 5. Executed controls and artifact checks

The [control script](optimized_current_controls.py) and [result record](optimized_current_controls.results.json) are copied byte for byte from the reviewing agent's bounded run.

- Script SHA-256: 300c6938e29c97eb3863f547aac24dddc0645be0737ffc51e70beced10512852.
- Result SHA-256: 1c7f364166246437cdcc05b199e6e31e8d6e7ca333db961c5570b650fe286a29.
- Arithmetic: Python Fraction, with explicit failing requirements rather than removable assertions.
- The torus optimizer is recovered by exact Gaussian elimination on the KKT system before comparison with the closed formulas.
- The circle test uses ε = 3/5, giving exact Fisher factor 1/5. The manuscript proves the angular integral and Fourier support; the script checks the resulting rational identities at a few specified frequencies.
- The scalar-family examples check the regularized algebra. The infinite family and nonattainment claims are analytic statements, not finite-computation conclusions.

The script and record were inspected by the supervisor. Publication checks cover exact copied bytes, Python/JSON parsing, local links, displayed-math delimiters, source Git blobs and the scoped Git diff. They do not replay old spectral solvers, Wilson Monte Carlo, the earlier cycle quadrature or unrelated Lean suites.

The [circle control](optimized-current-controls.md#6-a-genuine-circle-kernel-optimization-still-need-not-track-the-physical-gap) has exact zero transfer modes. It establishes a discrete physical-gap/current-cost distinction and makes no Hamiltonian-logarithm claim on those modes. It is not offered as a Wilson counterexample.

## 6. Next mathematical obligation

The next estimate is concrete:

$$
\sup_\ell\frac1{k_\ell}
\|C_\ell Q_{{\rm cur},\ell}C_\ell\|<\infty,
$$

or the stronger sufficient effective-score budget from the main note, for the actual isotropic vacua and complete agreed retained source class at the required physical lags.

The optimal-flow residual identity explains a possible failure mode: the field-generated family can remain expensive even when the physical inverse is small. That distinction is preserved when interpreting either successful trial estimates or failed ones. No existing isotropic or continuum gate is marked complete by this continuation.
