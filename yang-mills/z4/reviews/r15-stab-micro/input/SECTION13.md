## 13. Stability with a small constant (proved; and what the constructive literature supplies)

Theorems G.7 and G.15 ask the renormalisation group for a *structure*: a chain with bounded, exponentially decaying interactions. Constructive work instead proves *stability bounds*: two-sided bounds on a partition function relative to a reference theory. This section shows that a stability bound suffices, provided its constant is small per unit of time and the reference satisfies Hypothesis Z.

**Proposition G.17 (stability with a small constant).** Let `Z(n)` and `Z₀(n)` be the partition functions of the box and of a reference theory in the same spatial box, with `n` coarse time steps.

*Hypothesis.* Suppose there are a real `c` (any value, which may depend on the mesh), a `δ ≥ 0` and an even `n₀` such that, for `n ∈ {n₀, 2n₀}`,

`| log Z(n) − log Z₀(n) − c n | ≤ δ n`.

*Conclusion.* With `R = Z(n₀)²/Z(2n₀) − 1` and `R₀` the same quantity for the reference,

`log(1 + R) ≤ log(1 + R₀) + 4δ n₀`.

*One-sided form.* If instead `Z = Z₀(1 + E)` with `0 ≤ E_n ≤ e^{ε_n} − 1`, then `log(1 + R) ≤ log(1 + R₀) + 2ε_{n₀}`. Only the upper bound at `n₀` and the lower bound at `2n₀` are used.

So if, uniformly along the refinement, `R₀(n₀) ≤ r₀` and `(1 + r₀)e^{4δ n₀} < 2`, then Hypothesis Z holds, and Proposition G.5 gives a gap of the box that is uniform in the regulator.

*Proof.* Expand `2 log Z(n₀) − log Z(2n₀)` as the same expression for `Z₀`, plus `2[log Z(n₀) − log Z₀(n₀) − cn₀]`, minus `[log Z(2n₀) − log Z₀(2n₀) − 2cn₀]`. The linear terms cancel exactly, and the two brackets contribute at most `2δn₀ + 2δn₀`. The one-sided form uses only the upper bound at `n₀` and `E_{2n₀} ≥ 0`. Machine-checked as `Stability.ratio_shift`, `Stability.criterion` and `Stability.one_sided`. ∎

The proposition is elementary. Its content is in which inputs it accepts:
- **No structure is required.** Nothing about a chain, a compact spin space, self-adjointness or locality is needed. Only the size of the remainder, per unit of time, relative to a reference counts.
- **The extensive parts need not cancel term by term.** It is enough that the remainder is *small per unit of time*. In a box of fixed physical size, with a fixed number of blocks at the stopping scale, `δ n₀` is a fixed number, and it is small when the coupling at the box scale is small.

**Proposition G.13 (Villain U(1), 2+1) is an instance.** Take as reference the photon and flux factor `GΘ` of Lemma G.12 and `Z = GΘ·M`, with `1 ≤ M ≤ 1 + E` (§11). The one-sided form gives `1 + R ≤ (1 + R₀)(1 + E_{n₀})²`, which is the upper half of the two-sided bound used there. So G.13 is G.17 with `ε_{n₀} = log(1 + E_{n₀})`. Here `2ε_{n₀}` is at most the monopole term `4τN³e^{−u}/(1 − e^{−3u})` of G.13, which tends to zero along the refinement.

**What the constructive literature states.** I read the overview text of arXiv:2204.07201; the full proofs are in arXiv:2009.01156 and the papers it cites, and were not read.
- *Theorem 1 there (QED in d = 3, Wilson fermions with a background mass `m̄ > 0`).* The lattice is a torus of unit volume with spacing `L^{−N}`. For small charge `e`, one can fix the gauge and choose mass and energy-density counterterms so that `K₋ ≤ Z_N(e)/Z_N(0) ≤ K₊` uniformly in `N`.
- *Constants.* `K±` are not given explicitly in the overview.
- *Theorem 2 there.* The overview presents it as "something like the following", that is, informally. In the global small-field region, the effective density at scale `k` has remainder polymers bounded by `e_k^{1/4} e^{−κ d_M(X)}`, with running coupling `e_k = L^{−(N−k)/2} e`, and counterterms `|ε_k| ≤ e_k^{1/4}` and `|m_k| ≤ e_k^{3/4}`.
- *Volume and limits.* The overview says the method works equally well for any finite volume. The infinite-volume limit would pose new difficulties. Large fields are treated in the cited papers and described there as complicated.
- Bałaban's papers for pure Yang–Mills theory in d = 3 and 4 (cited there) were not read. Their status is not assessed here.

**What G.17 would need from such a result** (open; none of it is supplied by the text read):
- (S1) **Two tori with the same spatial box.** The bound is needed on tori of time periods `T` and `2T` with the same spatial box and the *same bare action*: the same counterterms on both. The paper's torus is a unit cube.
- (S2) **A small constant per unit of time.** The bound must have the form `e^{±(cn + δn)}`, with the remainder `δ` small. The quoted small-field bounds have this form, with `δ` of order `e_K^{1/4}` per block at the stopping scale; I have not seen a statement that `K±` themselves tend to 1. The large-field contributions would have to obey the same kind of bound.
- (S3) **A trace.** `Z` must be the trace of the transfer operator of a positive self-adjoint Hamiltonian, so that Proposition G.5 applies to it. With axial gauge fixing on trees, a non-compact gauge field and Grassmann fermions (antiperiodic in time for a trace), this has to be checked.
- (S4) **A reference that satisfies Hypothesis Z.**
  - For QED, it would be free photons and free massive fermions. The photon's constant modes need care; compare §9, which excluded them, and §11, which handled them for a compact field.
  - For SU(2) Yang–Mills the free reference does not suffice. In a small box the dynamics of the flat connections (torons), with energies of order `ḡ^{2/3}/L` (Lüscher; van Baal), differ at leading order from those of the free theory. The reference must contain an effective Hamiltonian for these modes, and the remainder relative to it must be small per unit of time. That is a quantitative Born–Oppenheimer statement in the box, not supplied by any source read.

So G.17 turns Hypothesis Z into a question of the kind constructive renormalisation answers, namely stability bounds, but with a small constant and on two tori. For an abelian gauge theory in d = 3 the needed input appears close in form to published results (items S1–S3 to be checked). For SU(2) in d = 4 it needs, in addition, the effective dynamics of the torons as reference (S4).
