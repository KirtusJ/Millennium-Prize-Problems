# Millennium problems: what changed, and what the evidence establishes

**Author:** Kirtus Justus, with ChatGPT research assistance. Director A4. **Window:** 28 September–28 November 2026, using the client date. This review covers selected developments outside Yang–Mills; [YANG_MILLS.md](YANG_MILLS.md) treats that problem. Manuscript dates, public releases, revisions and subsequent assessments are distinguished. The strongest evidence categories differ substantially across these results.

## Official status and the evidential distinction

Clay's [live problem list](https://www.claymath.org/millennium-problems/), inspected on 29 November UTC, labels Riemann and Navier–Stokes **Active**; BSD, Hodge, P versus NP and Yang–Mills remain **Unsolved**. Poincaré is **Solved**. This is a current observation, not a separately archived snapshot of the preceding day. “Active” does not mean that Clay has awarded a prize or completed a proof assessment. Its [rules](https://www.claymath.org/millennium-problems/rules/) separately require qualifying publication, at least two years and general acceptance before consideration.

That administrative distinction must not obscure substantive verification. The November Riemann release has unusually strong, explicitly credited external formal checks. The November unforced Navier–Stokes release instead leaves a decisive certificate unavailable. Neither should be described merely by a common label such as “AI claims a solution.”

## 1. Riemann: external formal verification, with an exact GRH scope

Alpöge's [20 November announcement](https://alpo.ge/remark.pdf) accompanies a Lean proof developed with Claude. The **21 November joint statement by Lean FRO and the Mathlib Initiative** reports statement review, successful proof builds, comparison with Mathlib's Riemann-hypothesis statement and independent kernel checks. This is an external expert assessment of the formal artifact, not simply a claimant's successful repository badge. [Primary joint statement](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/).

Andrew Sutherland's [MIT verification report](https://math.mit.edu/~drew/grh/), updated 27 November, records completed checks, archive provenance, independently checked proof exports and the exact statements tested. They include RH and **GRH for every complex Dirichlet character modulo every positive integer**, including a critical-strip formulation and a primitive-character specialization. They do not state GRH for arbitrary Hecke or automorphic L-functions. The nonvanishing version retains the trivial-character pole exception at $s=1$.

The [five displayed theorem types](https://github.com/leanprover-community/riemann-hypothesis/blob/4a819c082609705e4c93ddec4f32c86132d49113/src/Statements.lean) also make RH's treatment of trivial zeros explicit. This pinned repository is a later community cleanup; the original certified archive is identified separately in the MIT report. The condensed edition introduced on 25 November is maintenance and simplification, not another independent discovery.

**Assessment:** externally certified formal theorems, with substantially stronger public verification than an unchecked preprint announcement. A4 did not replay the large proof export or certify a readable natural-language proof. These limitations on this audit do not negate the named experts' checks; conversely, their checks do not establish a completed journal or Clay prize process.

## 2. Navier–Stokes: the missing unforced certificate and a different October audit

The [20 November unforced manuscript](https://github.com/tristanbuckmaster/navier-stokes/blob/ad53419de079eb8f95f60313473374624a348546/paper/finite-time-blow-up-navier-stokes.pdf) separates two steps. Theorem 1.1 assumes a nonzero smooth backward discretely self-similar profile, allowing an orthogonal transformation over its positive period, satisfying the similarity equations and the decay bounds

$$
|W(y)|\le C(1+|y|)^{-1},\qquad
|\nabla W(y)|\le C(1+|y|)^{-2}.
$$

It then constructs smooth compactly supported divergence-free data on $\mathbb R^3$, and smooth torus data, producing unforced finite-time blow-up. The paper normalizes viscosity to one and describes scaling to every positive viscosity. Theorem 7.1 and Corollary 7.2 supply the profile and blow-up **if a certificate satisfying the stated inequalities exists**.

The [release README](https://github.com/tristanbuckmaster/navier-stokes/blob/ad53419de079eb8f95f60313473374624a348546/README.md) and manuscript say that certificate data will be released. Its advertised hash does not supply its contents or verify the inequalities. The underlying 128-bit Arb/FLINT computation is outside the formalization and absent from this release. The authors also disclose that the Lean package was **not rebuilt after the November 20 patch**, which changes a cell bound and related admissibility conditions.

The [Lean documentation](https://github.com/tristanbuckmaster/navier-stokes/blob/ad53419de079eb8f95f60313473374624a348546/lean/README.md) records further scope distinctions: its certificate theorem directly yields a weak profile, with separate regularity/breakdown routes, and its Theorem 1.1 statements omit the paper's explicit blow-up rate and convergence conclusions. The public evidence therefore supports inspection of conditional statements, not A4 certification of the advertised unconditional unforced result. Missing evidence does not itself disprove those conditional theorems.

A different development is the **6 October** [Bastounis–Circelli–Hansen audit, v1](https://arxiv.org/abs/2610.08144v1), concerning OpenAI's **8 September forced** result, whose original release lies outside this window. The [pinned original project](https://github.com/openai/NavierStokesAndEuler/blob/f9e8bc5b38b6e212696e8a30e3e91517af887bbd/README.md) concerns the forced C/D alternatives. The audit identifies prose/formal mismatches: Example 3.1 compares $m+4$ input derivatives in a printed lemma with $m+5$ in Lean; Example 3.3 treats a pressure-flux discrepancy. Its page 2 disclaimer expressly declines to decide the natural-language proof's correctness. These are substantive translation findings, not a demonstrated disproof of the formal headline theorem, and not evidence for the separate unforced claim.

## 3. Hodge: substantial restricted theorems and a relevant withdrawal

The [OpenAI CM-abelian paper](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-rational-Hodge-conjecture-for-CM-abelian-varieties-October-6-2026/paper.pdf), revised and publicly released on 6 October after a September manuscript, states rational Hodge for **every complex abelian variety of CM type, in every codimension**. Equivalently, the rational cycle-class map is onto the rational Hodge classes. Products and powers of CM abelian varieties are included; arbitrary non-CM varieties are not.

There is separate mathematical support. Van Hoften and Sempliner's [selected v2 preprint](https://hexagonmath.org/pdf/2610.00259v2), dated 18 October in its [version history](https://hexagonmath.org/2610.00259v2), gives a variant proof. Its §1.3 explicitly does not claim a complete reading and validation of the original arguments; §1.4 discloses extensive ChatGPT assistance. Milne's [14 October primary note](https://www.jmilne.org/math/articles/abstracts.html), under his earlier Hodge/Tate work, treats the CM result as established. This supplies separate support without a line-by-line certification of the original artifact. The retained proofs are preprints; this audit did not establish journal acceptance.

The [selected formalization](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/docs/032.md), added later in October, targets the CM theorem. It does not include all announced Tate and Hodge-standard consequences. The [imported Hodge framework](https://github.com/Paul-Lez/HodgeConjecture) is described by its maintainers as work in progress; this is a review limitation, not by itself a counterexample.

Floccari–Fu's [23 November v2](https://arxiv.org/abs/2610.31740v2) is a meaningful strengthening of their 22 October v1. Theorem 1.2 and Corollary 1.3 now give rational Hodge for projective varieties of generalized Kummer type $\mathrm{Kum}_n$ with **even $n\ge2$** and all their self-powers, hence complex dimensions divisible by four. The earlier version imposed an additional prime condition for its unconditional conclusion. The strengthening uses Foster's [27 October v2](https://arxiv.org/abs/2512.04114v2) on the Lefschetz standard conjecture; Foster's original submission was December 2025. These are versioned research preprints, not a solution of general Hodge or a claim about arbitrary mixed products.

Adverse history is retained: the separate [K3-product construction was withdrawn](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-rational-Hodge-conjecture-for-products-of-K3-surfaces-October-4-2026/README.md) after a sign error invalidated its Weil-class construction and downstream claims. That failed proof is neither a counterexample to Hodge nor an automatic refutation of the CM or Floccari–Fu results.

## 4. BSD: a precise rank-zero converse versus broader low-corank claims

Burungale–Tian's [8 November v1](https://arxiv.org/abs/2611.11566v1), manuscript dated 7 November, proves the following restricted converse: for $E/\mathbb Q$ with **abelian two-division field** $\mathbb Q(E[2])/\mathbb Q$, vanishing $\mathbb Z_2$-corank of the full $2^\infty$-Selmer group implies $L(E,1)\ne0$. Their Theorem A and Corollary 1.1 also yield analytic-rank-zero density one-half in the stated quadratic-twist ordering. They explicitly use no OpenAI theorem, although the strategy follows an AI-proposed direction. This does not establish rank one, unrestricted two-division fields or the full BSD leading-coefficient formula.

The broader [OpenAI family-002 paper, revised 7 October](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Exact-Birch-Swinnerton-Dyer-Formula-from-Low-Selmer-Corank-October-7-2026/exact-bsd-low-selmer-corank.pdf), claims: for any $E/\mathbb Q$ and prime $q$, **full $q^\infty$-Selmer corank zero or one** implies equality of analytic rank, Mordell–Weil rank and that corank, finite Tate–Shafarevich group, and the complete BSD formula at every prime. Mordell–Weil rank at most one alone is not its hypothesis. Its proof uses companion low-corank, two-primary and density results; the narrower Burungale–Tian theorem does not validate this whole dependency chain. No main-result formalization or independent certification of this full claim was located in the inspected primary catalogue. The October citation revisions also do not turn all September companion results into new October discoveries.

The [15 October rank record](https://elliptic-rank.icarm.cloud/curve/4239), attributed to Elkies, Klagsbrun and Samuel Li, supplies one curve with 32 independent points: **rank at least 32**. The [subsequent commentary](https://elliptic-rank.icarm.cloud/curve/4239/commentary-history) keeps the analytic upper bound conditional on GRH and BSD. A Dirichlet-only GRH theorem does not automatically remove every L-function hypothesis. This record is not a proof of unbounded ranks or BSD; A4 did not recompute the point-independence certificate.

## 5. P versus NP: ETH and arithmetic separation retain their own scope

The October ETH releases give subexponential fixed-width counting claims, not polynomial-time algorithms or Boolean $P=NP$. Printed and formal rates, CI evidence, and the weaker hypothesis used in November multiplication lower bounds are treated in [MATHEMATICS.md](MATHEMATICS.md). The actual [26 October Impagliazzo–Paturi–Williams letter](https://ethdiscussion.blog/2026/10/26/eth-refutation-examination-and-discussion/) explicitly separates their participation in examination from certification. This review process is not the same evidential category as the completed RH checks described above.

On 23 November, [Anthropic's VP/VNP manuscript](https://github.com/anthropics/formal-math/blob/db8472ee0fe3ebea21765160a6e3a04f5eaba4c5/vp-vnp/paper.pdf) gives superpolynomial arithmetic-circuit lower bounds for Hamiltonian-cycle polynomials over every field, with thresholds depending on characteristic, and for the permanent outside characteristic two. It also states a Laurent-series approximation version. Its [README](https://github.com/anthropics/formal-math/blob/db8472ee0fe3ebea21765160a6e3a04f5eaba4c5/vp-vnp/README.md) says no human mathematician has checked the proof.

OpenAI's [24 November strengthening](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Circuit-lower-bounds-for-Hamiltonian-cycle-and-the-permanent-November-24-2026/paper.pdf) claims degree-component border size at least

$$
\exp\!\left(c\frac{(\log N)^2}{(\log\log N)^2}\right),
$$

with absolute $c>0$ and characteristic-dependent thresholds. Crucially, [formal scope 379](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/docs/379.md) leaves this quantitative border bound **unformalized**. Its exact-circuit target instead states: for every exponent $C$ and characteristic $q$, one threshold works over every field of characteristic $q$, beyond which Hamiltonian cycle needs more than $N^C$ gates; the permanent follows only for $q\ne2$.

These compute formal polynomials, not Boolean decision functions. Arithmetic $VP\ne VNP$ does not settle Boolean $P\ne NP$. In characteristic two the permanent equals the determinant, so its exclusion is essential. Exact circuits, border circuits and their quantitative rates must remain distinct; two public releases are not automatically two independently certified proofs.

## Reading and transfer limits

A4 inspected the cited theorem statements, version histories, decisive dependency passages, selected formal definitions and external assessments. Complete source files were retained, but their acquisition does not imply complete proof reading. No Lean development, interval certificate, rank computation or new numerical experiment was replayed. Unlocated acceptance notices and negative searches are not proofs that no further verification exists.

No result above has been identified as a theorem that directly supplies the missing uniform Wilson/continuum premises of our Yang–Mills program. The immediate reusable lesson is exact control of hypotheses, formal targets, dependencies and verification provenance. Any mathematical transfer still requires an explicit applicable theorem; a similarity of proof strategy is only an analogy.
