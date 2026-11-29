# Other recent mathematical developments: exact scope before reuse

**Author:** Kirtus Justus, with ChatGPT research assistance. Director A4; audit window 28 September–28 November 2026, America/Vancouver. These are selected major developments, with their source and verification status kept separate. The audit is not a certification of every manuscript in the large public collections.

The OpenAI sources below are frozen at **`3344da59991ed94f9ba711217b29c1d760badfa6`**. The [release history](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/history.md) distinguishes the October-26 local-smoothing/ETH releases from the November-23/24 arithmetic-complexity and optimization releases. It also records October withdrawals and repairs. A title's manuscript date is not necessarily its public release date. The [repository overview](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/README.md) describes outputs with differing levels of formalization and explicitly invites community evaluation.

## 1. Local smoothing, Kakeya and restriction

The [25 October manuscript](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Local-smoothing-for-the-Euclidean-wave-equation-October-25-2026/paper.pdf), released 26 October, states the Euclidean half-wave estimate

$$
\|e^{-it|D|}f\|_{L^p(\mathbb R^n\times[1,2])}
\le C_{n,p,\varepsilon}\|f\|_{W^{s,p}},\qquad
s=\max\{0,(n-1)/2-n/p\}+\varepsilon,
$$

for every dimension $n\ge2$, finite $p\ge2$ and $\varepsilon>0$, with zero loss allowed at $p=2$. The [formalization scope](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/docs/079.md) also covers strict-range Bochner–Riesz, spherical extension and Stein square-function bounds, an $L^n$ Kakeya maximal estimate with every positive epsilon loss, and full Hausdorff dimension of Kakeya sets. It does not assert all possible endpoint estimates without loss.

A4 read the principal theorem and introductory implications, then the complete Mathlib-only [reference](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/ComparatorChallenges/LocalSmoothing.lean), [configuration](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/ComparatorChallenges/LocalSmoothing.json) and [solution adapter](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/OAI/Analysis/Fourier/LocalSmoothing/Comparator.lean). The reference explicitly defines the Fourier transform, half-wave, Bessel potential, sphere measure and maximal operator; the six solution endpoints invoke the actual development. The six reference `sorry` bodies are expected specification placeholders, not evidence that those solution proofs are admitted. This pass did not compile the transitive development or validate every analytic lemma in the manuscript.

**Disposition:** major proof/formalization release with an inspectable, broad and nonvacuous target; A4 verified the stated scope and entry-point separation. Its relevance is potential analytic technique. A free Euclidean wave estimate is not an estimate for an interacting Wilson vacuum, a configuration-dependent Poisson gradient or a physical transfer gap. Any such transfer requires a new theorem identifying the operator and controlling the interactions.

## 2. ETH: two formal packages, stronger and weaker bounds kept distinct

### OpenAI

The [ETH manuscript](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Exponential-Time-Hypothesis-is-False-October-25-2026/paper.pdf) is dated 17 October, revised 25 October and publicly released 26 October. For fixed clause width $k\ge2$, its headline bound for exact counting is

$$
(n+m)^{O_k(1)}2^{O_k(n\log\log n/\sqrt{\log n})},
$$

with a further improvement for bounded clause density. The [formal scope note](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/docs/378.md) instead states

$$
(L+1)^{O_k(1)}2^{O_k(n(\log\log n)^2/\sqrt{\log n})},
$$

where $L$ is the canonical input's bit length, with polynomial all-prefix visited-tape space. Both exponents are sublinear in $n$; the sharper printed rate must not be attributed to the weaker formal target.

The [target](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/ComparatorChallenges/SubexponentialSAT.lean) uses a finite deterministic primitive tape machine. It requires the actual exact count, SAT answer, halting state, bounded execution trace and prefix space bound. Its formula is a finite set of clauses, so repetitions are not hidden in a running-time parameter that cannot read the input. A4 traced [Main.lean](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/OAI/Algorithms/SubexponentialSAT/Main.lean) to the [final implementation theorem](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/OAI/Algorithms/SubexponentialSAT/SqrtLogSpace/Final.lean). The configuration has no definition holes and disables the optional nanoda checker. No build of this project was run in this audit.

### Anthropic

The [separate ETH project](https://github.com/anthropics/formal-math/tree/db8472ee0fe3ebea21765160a6e3a04f5eaba4c5/eth) was introduced by commit **`16a5ce41304fcdaea4e0be7c132e1c361dc26da5`** on **27 October UTC** (26 October in Vancouver). At the observed repository head, the path history shows no subsequent ETH change. Its [standalone statement](https://github.com/anthropics/formal-math/blob/db8472ee0fe3ebea21765160a6e3a04f5eaba4c5/eth/MainResults.lean) carefully specifies finite stack alphabets, input encoding, clause duplication, variable occurrence, small-input exceptions and Turing-step cost. The uniform counting theorem chooses its machine and constant before $k$ and the formula. A separate proposition negates $s_3>0$. The [solution](https://github.com/anthropics/formal-math/blob/db8472ee0fe3ebea21765160a6e3a04f5eaba4c5/eth/Solution.lean) has actual proofs of those propositions, rather than importing the reference placeholder.

A4 checked [run 40442388505](https://github.com/anthropics/formal-math/actions/runs/40442388505): its **`verify (eth)`** job records successful build and Comparator stages, with the [pinned configuration](https://github.com/anthropics/formal-math/blob/db8472ee0fe3ebea21765160a6e3a04f5eaba4c5/eth/comparator.json) enabling nanoda. This is inspected repository CI evidence, not an A4 rerun. The newest overall green run at the repository head only detected changed projects and **skipped** its verification matrix; that green badge is not a fresh ETH proof check. The [authors' README](https://github.com/anthropics/formal-math/blob/db8472ee0fe3ebea21765160a6e3a04f5eaba4c5/eth/README.md) expressly separates proof checking from human validation of the statement's intended meaning and describes the algorithm as asymptotic.

### Consequences and a useful compatibility check

For fixed $k$, a deduplicated bounded-width CNF has polynomial encoding length in $n$. Writing $t=\log n$ gives

$$
\frac{n(\log\log n)^2/\sqrt{\log n}}{n}
=\frac{(\log t)^2}{\sqrt t}\longrightarrow0.
$$

Thus the weaker formal rate already has the required subexponential form. This elementary consequence does not validate the algorithm's proof. It also does not establish polynomial time, so it does not settle Boolean P versus NP. General polynomial reductions can change the input-size exponent and do not automatically preserve a $2^{o(n)}$ running time.

There is no automatic contradiction with the **Weak ETH** assumption used in the November integer-multiplication lower bound. That source defines Weak ETH to forbid $2^{O(n^{1-\eta})}L^{O(1)}$ algorithms for fixed $0<\eta<1$. For each such $\eta$,

$$
\frac{n(\log\log n)^2/\sqrt{\log n}}{n^{1-\eta}}
=\frac{n^\eta(\log\log n)^2}{\sqrt{\log n}}\longrightarrow\infty.
$$

The displayed upper bound does not reach that forbidden scale, so it alone supplies no refutation of Weak ETH. An upper bound need not be tight; this comparison does not prove that the actual algorithm is slower. A theorem conditional on the weaker hypothesis remains conditional; it is not refuted merely by the stronger ETH's reported failure. The same comparison holds for the sharper single-log-log rate.

**Program relevance:** inspectable computational cost models and exact counting tools may eventually support certified finite problems. They supply no uniform Wilson spectral inequality, no practical sampler speedup, and no conversion of finite computations into a continuum theorem. The [signed examination group's 26 October statement](https://ethdiscussion.blog/2026/10/26/eth-refutation-examination-and-discussion/) explicitly distinguishes participation in the examination from certification of the proposed results. That is the relevant primary statement about the group's status; forming the group is not completion of mathematical review.

## 3. November 24: matrix multiplication, tensor geometry and multiplication on tapes

The [family-379 scope note](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/docs/379.md) is indispensable because several companion claims and their formal subsets differ. In particular:

| Claim | Stated model and formal scope | Limit on an inference |
|---|---|---|
| Square matrix exponent $9/4$ over every field | Formal polynomial identities in division-free arithmetic programs; an additional argument treats division | An exponent is not an implementation benchmark or a bit-complexity bound |
| Dual exponent $1/2$ and rectangular formula | Three positive wire weights, with an explicitly defined extension at nonpositive weights | These stronger target statements should not be confused with the weaker rectangular corollary printed in the square-exponent paper |
| Exact integer multiplication | One deterministic multitape machine, $n(\log n)^{1/2+o(1)}$ worst-case time and linear visited space | The matching lower bound uses Weak ETH; the infimum exponent does not assert attainment at exactly $1/2$ |
| Sunflowers | For each fixed petal count $r\ge3$, a fixed exponential base $C_r^k$ | The manuscript's sharper dependence of the base on $r$ is not part of the stated formalization |

A4 read the [matrix paper's principal theorem and proof roadmap](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/paper.pdf), the complete [MatrixExponent reference](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/ComparatorChallenges/MatrixExponent.lean), its configuration and the [solution adapter](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/OAI/LinearAlgebra/SpectralBooks/ExactExponent.lean). Correctness is equality in a multivariate polynomial ring, including over finite fields; it is not merely equality of evaluations on finitely many field elements. The paper's fixed-size nonscalar-gate lower bound is explicitly outside the documented formal subset.

As a small internal consistency check, the formal rectangular expression for sorted $x\ge y\ge z>0$ is

$$
x+y+\frac{\max\{0,(x+y)z-xy\}^2}{4xyz}.
$$

At $(1,1,1)$ it gives $9/4$. At $(1,1,t)$, $0<t\le1$, it is $2+\max(0,2t-1)^2/(4t)$, giving threshold $t=1/2$. These substitutions check agreement among displayed conclusions; they are not a verification of the tensor lower bound. The manuscript's own Corollary 1.3 gives only $1/2\le\alpha\le2/3$, so the stronger exact dual value here is attributed to the formal family interface and its adapter.

**Disposition:** substantial new manuscript/formalization claims, with A4's audit restricted to models, quantifiers, advertised coverage and proof entry points. No new local kernel build or independent human certification is asserted. The exact arithmetic hierarchy and Hamiltonian-cycle/permanent distinctions, including characteristic two and Boolean P versus NP, are covered in [MILLENNIUM.md](MILLENNIUM.md).

## 4. Strongly polynomial LP and superpolynomial polytope diameter

The [LP manuscript](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Strongly-polynomial-linear-programming-November-24-2026/paper.pdf) states an algorithm for real coefficients and further consequences for convex quadratic programming and games. The [formalization scope](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/docs/380.md) is specifically **rational LP**. A4 read the full [reference](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/ComparatorChallenges/LinearProgramming.lean): one fixed RAM program and constants precede all dimensions and input values; instruction count is polynomial in dimensions; rational bit length in every trace state is polynomial in input bit length. Zero division has no successor. The endpoint must return a feasible point, a sparse Farkas certificate, equal-value primal/dual optima, or a feasible point plus a normalized improving ray. Those checks give a meaningful specification, rather than an uncharged LP oracle.

The displayed formal optimal-output type does not include the paper's strict-complementarity clause, and these two formal endpoints do not cover every announced game-theory or arbitrary-real extension. A4 inspected the configuration and [optimization entry point](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/OAI/Optimization/LinearProgramming/Optimization.lean), without rebuilding the proof.

The companion [Hirsch manuscript](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Superpolynomial-graph-diameter-of-simple-polytopes-November-24-2026/paper.pdf) constructs bounded simple rational polytopes with superpolynomial graph diameter. Its [formal reference](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/ComparatorChallenges/Hirsch.lean) explicitly retains compactness, rational defining inequalities, facet count and connected vertex graph. It is therefore not exploiting an infinite diameter of a disconnected or unbounded graph. A4 read its principal theorem, initial construction explanation and reference statements; the full geometric proof was not audited.

These two claims are compatible: an optimization algorithm can recover certificates without traversing the polytope's edge graph. Strongly polynomial **instruction** count also does not mean an input-length-independent bound on bit work. For our program, finite LP certificates may be useful components once their constraints faithfully express a desired inequality. Better optimization does not manufacture a missing estimate or justify extrapolating finite regulator data.
