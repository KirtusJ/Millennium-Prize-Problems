# Recent constructive Yang–Mills claims and their proof interfaces

**Author:** Kirtus Justus, with ChatGPT research assistance (Director A4). Review window: 28 September–28 November 2026, America/Vancouver; source observations continued on 29 November UTC. This document distinguishes the authors' mathematical claims, our actual reading, and the estimates required by our program. It reports no fresh Lean build or certification of a complete analytic proof.

## 1. Four-dimensional Wilson-loop convergence: a concrete UV claim

We reviewed [MathePhysics/4D_Wilson_Loop_RG](https://github.com/MathePhysics/4D_Wilson_Loop_RG/tree/7769fdb3d080bc65e392ffd315bf9f4726ec1c7a) at **7769fdb3d080bc65e392ffd315bf9f4726ec1c7a**, committed 27 November. The [10 November publication-of-notes commit](https://github.com/MathePhysics/4D_Wilson_Loop_RG/commit/6219916960c4401838ea493e25b4b994a4585dec) and the [12 November addition of the infinite-volume draft](https://github.com/MathePhysics/4D_Wilson_Loop_RG/commit/93f2b986ac6854d668ae9db78ab8669fd4b21e46) are distinct events. Repository relocation and later modification dates do not establish first publication or peer review.

[Theorem 1.5 of the main manuscript](https://github.com/MathePhysics/4D_Wilson_Loop_RG/blob/7769fdb3d080bc65e392ffd315bf9f4726ec1c7a/Continuum%20Limit%20Manuscripts/WILSON_LOOPS_CONTINUUM_LIMIT.tex#L160-L176) concerns four-dimensional Wilson lattice gauge theory for compact connected simple matrix groups, on a **fixed torus**. It tunes the bare coupling along a geometric sequence of meshes while fixing a small positive effective coupling at a reference scale. Its observables are finite admissible ensembles of pairwise vertex-disjoint, simple, closed rectilinear loops, with representation labels and a shape restriction. Winding loops are included, subject to the stated selection rules.

The claimed conclusion is stronger than UV stability alone: after explicit per-loop perimeter and corner renormalization, each fixed ensemble has bounded expectations and absolutely summable successive-cutoff differences, hence a limit along the full chosen UV sequence. The [uniform bound](https://github.com/MathePhysics/4D_Wilson_Loop_RG/blob/7769fdb3d080bc65e392ffd315bf9f4726ec1c7a/Continuum%20Limit%20Manuscripts/WILSON_LOOPS_CONTINUUM_LIMIT.tex#L4314-L4339) and [Cauchy assembly](https://github.com/MathePhysics/4D_Wilson_Loop_RG/blob/7769fdb3d080bc65e392ffd315bf9f4726ec1c7a/Continuum%20Limit%20Manuscripts/WILSON_LOOPS_CONTINUUM_LIMIT.tex#L5020-L5105) depend on the ensemble, representation, geometry, stopping normalization, torus and coupling. An ensemble-independent small-coupling threshold does not make all those constants uniform over an infinite observable class.

This is a substantive candidate contribution to the observable-construction problem. Our reading covered the statements and selected coupling-flow, comparison, nonvanishing, reflection-positivity and final assembly passages. It did not cover the complete main manuscript, first-step analysis and multi-megabyte Supplement. Full analytic validity remains outside this audit.

### Disclosed dependencies and comparator limits

The manuscript's [Notes on the Papers](https://github.com/MathePhysics/4D_Wilson_Loop_RG/blob/7769fdb3d080bc65e392ffd315bf9f4726ec1c7a/Continuum%20Limit%20Manuscripts/WILSON_LOOPS_CONTINUUM_LIMIT.tex#L6348-L6392) distinguish borrowed Bałaban statements from proposed repairs. Some propagator, regularity and generalized cluster-expansion statements are used as printed; other domain, complex-radius and current conditions receive local replacements in the Supplement. The running-coupling argument does not simply invoke the deferred original RG1 theorem. These are specific proof obligations worth auditing. Their disclosure alone neither establishes a fatal defect nor verifies the replacement arguments. Attempts to acquire the relevant original Bałaban PDFs failed, so this account of the old-paper interfaces is attributed to the new manuscript.

The finite-volume nonvanishing result has geometry- and volume-dependent small-coupling requirements. The [non-Gaussian comparison](https://github.com/MathePhysics/4D_Wilson_Loop_RG/blob/7769fdb3d080bc65e392ffd315bf9f4726ec1c7a/Continuum%20Limit%20Manuscripts/WILSON_LOOPS_CONTINUUM_LIMIT.tex#L5467-L5495) excludes specified scalar-charge Gaussian one-form models using an eleven-observable witness. The source explicitly distinguishes this from Lie-algebra-valued Gaussian fields with path-ordered holonomies, which that argument does not exclude. Neither assertion supplies an infinite-volume connected-variance lower bound.

The [Lean analytic existence endpoint](https://github.com/MathePhysics/4D_Wilson_Loop_RG/blob/7769fdb3d080bc65e392ffd315bf9f4726ec1c7a/LEAN/CoreLean/CoreLean/WilsonLoop/MainTheorem.lean) currently has an explicit `sorry`; the associated source axiom checks anticipate `sorryAx`. We did not build it. The weaker normalization negative control is not a counterexample to the strengthened current statement. A prospective formalization remains separate from the validity of the analytic paper.

## 2. Infinite volume: extraction, positivity and the remaining lower bound

We read the complete pinned [infinite-volume draft](https://github.com/MathePhysics/4D_Wilson_Loop_RG/blob/7769fdb3d080bc65e392ffd315bf9f4726ec1c7a/drafts/INFINITE_VOLUME.tex). It first takes the fixed-torus UV limit, then extracts a common growing-volume subsequence for countably many admissible ensembles. Fixed-ensemble upper bounds and diagonal compactness supply this extraction.

The draft explicitly states that its result may vanish on **every nonempty ensemble**, provides no matching infrared lower bound, and may depend on the volume subsequence; see [lines 295–301](https://github.com/MathePhysics/4D_Wilson_Loop_RG/blob/7769fdb3d080bc65e392ffd315bf9f4726ec1c7a/drafts/INFINITE_VOLUME.tex#L295-L301). The finite-volume non-Gaussian thresholds do not yield an infrared counterpart. These are stated boundaries of the result, not contradictions discovered by this audit.

Its separation analysis obtains nonnegative, log-convex mirror quantities and a summable bound on two-step differences. It does not identify a product limit or prove exponential clustering. The two parity classes acquire separate continuous extensions whose agreement is left open. Constant persistent correlations are compatible with positivity and bounded variation; an additional estimate must remove them.

The restricted loop reflection-positivity statement also does not by itself establish a complete local-field OS reconstruction. A hypercubic average restores a symmetry by averaging normalized products, which need not equal the original product of per-loop normalizations. These distinctions matter when identifying a single physical Hilbert space and state.

## 3. A recent three-dimensional construction has a different target

[Aronow–Lopatto, Hexagon 2610.00506v1](https://hexagonmath.org/2610.00506v1), dated 26 October, claims a continuum limit for **three-dimensional SU(2)** on a fixed torus. Its [Results](https://hexagonmath.org/api/v1/works/2610.00506v1/source?path=sections/s02_results.tex) concern positive-flow-time Wilson loops along specified refinement ladders and a measure on gauge orbits of heat-flow trajectories. The construction is stated at every fixed coupling; independence between different refinement classes is not proved.

The [Introduction's Scope section](https://hexagonmath.org/api/v1/works/2610.00506v1/source?path=sections/s01_introduction.tex) explicitly excludes infinite volume, mass gap, confinement, limiting reflection positivity and OS axioms. The [proof overview](https://hexagonmath.org/api/v1/works/2610.00506v1/source?path=sections/s03_overview.tex) uses strong convexity and concentration for cutoff fluctuation kernels on a small-field event. That is not a global four-dimensional Wilson conditional inequality. Wilson-flow smoothing time must also be distinguished from physical transfer time.

We read those three source sections, not the five-paper technical proof. Direct downloads returned HTTP403; the versioned primary TeX remained readable through the web interface. This is a relevant constructive candidate with an explicit dimensional and observable boundary.

## 4. One bound at one scale: a conditional route requiring state counting

[One Bound at One Scale, v5.3.0](https://zenodo.org/records/24210329), dated 13 November, is a **code-only** release at [5e250664401b35b82f8cfbb1d31d8bb74690affe](https://github.com/anaxia-research/4Y-M/tree/5e250664401b35b82f8cfbb1d31d8bb74690affe). We separately acquired the [170-page paper](https://github.com/anaxia-research/4Y-M/blob/50095e99694feea0d72a9cd1495ea4d88efddb4e/papers/4Y-MPaper.pdf) at paper-branch commit **50095e99694feea0d72a9cd1495ea4d88efddb4e**, dated 14 November. These versions must not be merged with the older November-8 record or an unreviewed later repository head.

The paper reports strong-coupling lattice gaps and a conditional continuum theorem. We read Definitions 7.1–7.2, Theorem 7.56/F and their displayed assembly, printed pages 19–21 and 59–62. For

$$
\mathcal Z_s(T)=\frac{Z(s,T)}{\lambda_0(s)^T},
$$

the input is a bound $\log\mathcal Z_s(T_0)\le\gamma V(s)$ on all spatial side lengths in $[2T_0,48T_0)$, with $2\gamma(96T_0)^3\le1/20$. Along a continuum family, the condition must hold with $3\le T_0\le Nt_0$, uniformly in the theorem's eventual volume and refinement quantifiers. The doubling recursion then gives the stated conditional physical gap of at least $0.172/t_0$.

The other input, $(W)$, already requires a Wightman construction with specified local lattice insertions, limit order, phase measure and continuity. The paper does not construct these inputs for a four-dimensional weak-coupling family. A lattice gap alone does not bound the thermal state count, and a center-charged gap does not control the neutral sector. The theorem offers an alternative finite-size criterion; it does not discharge our estimate. Selected elementary Lean reductions were read without a build or full dependency audit.

## 5. The explicit A4 interface

Our [reviewed current-budget reduction](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/7ba05d171f6005f27c3c71cff1648addc669b46a/yang-mills/joint-refinement/poisson-source-interface/CURRENT_COST.md) uses the centered physical vacuum space, full retained projection $C=\mathbb E_\nu[\cdot\mid P_1]$, positive normalized transfer $S_1$, and static Poisson generator $L_\nu$:

$$
T_k=\frac1k\left\|H_{\rm raw}^{1/2}\nabla L_\nu^{-1}C\right\|^2,
\qquad D_k=I-S_1^k.
$$

Its supremum runs over **all unit centered retained sources**, with the specified domains, vacuum, unprojected temporal lift and physical lag. Uniformity in the required cutoff/volume family is essential.

| Needed interface | What the reviewed sources establish for it |
|---|---|
| Uniform full-$P_1$ Poisson/current budget | No such all-source bound is supplied. Fixed ensembles and local fluctuation kernels have different quantifiers. |
| Conditional fine-detail estimate for $I-C$ | No estimate for this observation is established by the reviewed construction claims. |
| Coarse physical inequality $C\le K^2D_k$ | Positivity, UV convergence and mirror variation do not provide the required coercivity. |
| Compatible continuum observables | The UV constructions are candidate prerequisites, subject to proof review and explicit model identification. |

A productive next check is one complete Supplement repair chain, with original hypotheses and all domain changes. For infrared use, a nonzero connected mirror-square lower bound surviving UV first and increasing volume would exclude the zero-functional possibility. Before importing any result, group/action conventions, renormalized observables, phase/vacuum, limit order and time normalization must agree. None of these source audits establishes the remaining uniform estimate or a four-dimensional continuum mass gap.
