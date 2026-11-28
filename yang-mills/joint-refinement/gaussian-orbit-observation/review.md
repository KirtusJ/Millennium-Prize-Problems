# Review record for Gaussian orbit observations

28 November 2026. This records mathematical examination within the same research session. The proposer, challenger and integrating reader are ChatGPT agents from the same model family. Their separate derivations are **not independent external peer review**. No proof-assistant verification or Wilson simulation is claimed.

## Material and order of exposure

The challenger initially received the proposed global SO(3) norm statement, the conditional-expectation statement, and questions about local gauge groups, orientation, degeneracies and volume limits. It read the baseline [coarse-observation note](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/a7651cd942ff79f9c4917fe325eea281649f64b3/yang-mills/joint-refinement/nov28-restart/coarse.md) and [Gaussian residual argument](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/a7651cd942ff79f9c4917fe325eea281649f64b3/yang-mills/joint-refinement/physical-residual-hypotheses/gaussian.md). It did not read the scout's proposed derivation before returning its own proof and counterexamples.

After deriving its argument, the challenger compared the standard second-quantization identities with Maas and van Neerven, *Boundedness of Riesz transforms for elliptic operators on abstract Wiener spaces*, [arXiv:0804.1432v3](https://arxiv.org/pdf/0804.1432), section 3.3, equations (3.1)–(3.6). This is background for the tensor action, not an external review of the orbit result. The integrating reader separately checked the Hermite-rank bound in Nourdin, Peccati and Yang, Theorem 2.3, cited in the note.

The ergodic refresh model and the general compact-representation corollary were supplied later with their proposed arguments. Their reviews are therefore informed checks, not blind derivations. The initial radius-conserving countermodel was retained in the [model record](models.json).

## Global orbit and conditional expectation

The challenger derived the Gaussian conditional mean and covariance, the Wick-exponential identity, and its tensor action on each Hermite chaos. Absence of an invariant linear color vector removes first chaos; the invariant quadratic associated with a top eigenvector attains the resulting squared norm. Completeness of the orthogonal Hermite decomposition is essential to the all-function statement. A finite panel of polynomials would not establish it.

It separately derived equivariance of conditional expectation under an invariant law and an equivariant observation. Averaging over the compact group gives the full-orbit conditional identity. The integrating reader wrote this as the commuting-projection identity in equation (1). This applies to the actual local gauge group when the fine input is invariant under that same group. A formula that looks invariant is insufficient if the law is anisotropic.

The following qualifications were retained:

- Whiten on the nondegenerate covariance support; do not invert deterministic directions.
- A zero observation space has centered norm zero. At canonical correlation zero the Gaussian endpoints are independent; at one the norm is one.
- Gram-only O(3) and complete SO(3) observations have the same norm in this model, but not the same information. For three independent standard color vectors, the determinant has variance six and conditional mean zero given the Gram matrix.
- A general compact-group version needs the fixed-vector criterion. For a connected compact Lie group, adjoint fixed vectors form the Lie-algebra center. A disconnected group can act nontrivially on an abelian Lie algebra; no broader claim is made.

## A separately derived local-orbit counterexample

Without seeing the proposed local example, the challenger chose

$$
R=\begin{pmatrix}1/4&1/8\\1/8&1/4\end{pmatrix}.
$$

The canonical eigenvalues are $3/8$ and $1/8$, so the full simultaneous orbit norm is $9/64$. Conditioning on the two separate radii gives, on normalized quadratic radial coordinates,

$$
R\circ R=\frac1{64}\begin{pmatrix}4&1\\1&4\end{pmatrix},
$$

with top eigenvalue $5/64$. Every other nonconstant local radial chaos has degree at least four and norm at most $81/4096<5/64$. Thus the exact full local norm is $5/64$. This supplies a second parameter choice for the same strict-loss mechanism as equation (4), not a second independent empirical finding.

The globally invariant cross product $Z_1\cdot Z_2$ has zero conditional mean given the two radii. It is not invariant under separate rotations. Consequently this example does not contradict the conditional identity for genuinely locally invariant inputs.

## Ergodic refresh model

The integrating reader extended the challenger's radius-conserving process by adding whole-vector refresh at a positive rate. The subsequent challenge confirmed:

1. The three orthogonal projections in equation (5) give the semigroup law and strong continuity.
2. For $0<\epsilon\le1$, the displayed coefficients in the alternative Markov-mixture formula are nonnegative and sum to one.
3. Whole-vector refresh gives a unique stationary law. The only fixed $L^2$ vectors are constants; the centered spectral gap is $\epsilon$.
4. The complete stationary linear covariance is $e^{-|t-s|}\delta_{ij}$ for every lag, independently of $\epsilon$.
5. The orbit decay is $e^{-\epsilon t}$, whereas the covariance-matched jointly Gaussian Ornstein–Uhlenbeck process gives $e^{-2t}$.

Two presentation corrections were incorporated before publication. The nonnegative generator is $L$ in $S_t=e^{-tL}$; the probabilistic infinitesimal generator is $-L$. At the rational lag, $9/2$ and $3/2$ are cross moments of the **centered** squared radius. The uncentered moments are $27/2$ and $21/2$.

The process has jump paths and its endpoints are not jointly Gaussian. It is a countermodel to a covariance-only inference, not a construction satisfying the Wilson action or continuum field axioms.

## Executed controls and their scope

### Continuous diffusion successor

After the jump countermodel was settled, the integrating reader proposed the sum of an isotropic Ornstein–Uhlenbeck generator and an angular Casimir in §6.1. A second reader received that proposed construction and argument. Its subsequent examination was an informed review, not a blind derivation or a novelty search.

The reader independently checked the rotation factors, the Itô equation, Gaussian invariance, the explicit transition kernel and the radial norm. The unbounded operators strongly commute through their common finite Hermite-chaos blocks; a formal differential commutator alone would not prove that. The compact rotation mixture of nondegenerate Gaussian kernels establishes smooth strict positivity for every positive lag. Pointwise convergence of transition laws, followed by dominated convergence against any invariant probability, proves stationary-law uniqueness without a moment assumption.

The final text retains three qualifications from this review. The norm is centered; constants have eigenvalue one. The displayed drift is the Itô drift, while a Stratonovich form would have drift $-\alpha x$. The diffusion matrix has lower bound $\alpha I$ for fixed $\alpha$, but is unbounded above when $\alpha<1$, and its lower bound degenerates as $\alpha\downarrow0$. The zero endpoint is excluded from the ergodic positive-density assertion. These refinements do not identify the model with Wilson dynamics.

The integrating reader executed the separate exact-rational [diffusion checker](diffusion-check.py): 206 predicates, including the Itô differential expression on all 35 monomials of degree at most four. [Receipt](diffusion-check-results.json). The reviewer also reported thirteen symbolic normalization checks; they are not counted as a rerun of that checker or as an external certification.

### Gaussian and thermal arithmetic

The integrating reader inspected the exact-rational checker, replaced optimization-removable assertions with explicit checks, and executed it under Python 3.12.14. The [receipt](check-results.json) records 81 predicate checks. The same output was obtained under optimized Python. In a temporary copy, changing the expected local norm from $5/32$ to $1/4$ caused the optimized checker to fail; the original file was unchanged. [Control receipt](checker-controls.json).

A separate [Rust exact-arithmetic instrument execution](arithmetic-results.json) returned TRUE for $(3/8)^2+(1/8)^2=5/32$, FALSE for equality to $1/4$, and TRUE for the physical two-lag value $81/400$. This establishes those arithmetic expressions only. It supplies no independent validation of the spectral or gauge-theory arguments.

The final integration corrected an introductory link that had mislabeled the locally based baseline observation as a common-root observation. The mathematical note now keeps those maps distinct in its opening paragraph and in every application.

The subsequent [thermal comparison](thermal-review.md) began with a separate derivation of Gibbs normalization and occupation inequalities before its reviewer read the two pinned source notes. Later discussion with the integrating reader addressed the unbounded residual operator. Retaining the ground subtraction led to the stronger lower interval; the integrating reader supplied the simultaneous-enclosure variant. These are collaborative mathematical checks, with that later exposure explicit. The original trace and interval were not found erroneous. The [24 exact thermal controls](thermal-check-results.json) were then executed by the integrating reader, including a direct matrix trace that rejects the unsupported bounded-mark vacancy shortcut. No Wilson simulations, seam code or external compiler receipts were rerun.

## Disposition

Retain the conditional symmetry identity, the scoped Gaussian theorem and the stated countermodels as written mathematical results for examination. The checks support the finite calculations; the proofs carry the universal statements. No interacting Wilson decorrelation bound, refinement-uniform Gaussian comparison, infinite-volume positive gap, or complete Yang–Mills solution is established by this contribution.
