# G4 physical-time proofs: source-first analytical audit

Research author: **Kirtus Justus**, with disclosed ChatGPT / Director B4 assistance. This review was performed by B4's internal `g4_physical_continuation` child, using the same inherited model family. It is an analytical review, not external or formal certification and not a native PCP/Qwen run.

## Disposition and exact scope

No substantive mathematical failure was found in the four completely read mathematical texts at **`ffdf5913998d0be4401699b31f5af7bd5e1f0637`**. The positive finite Wilson transfer, the single-period singular-value identity, the full fine-space comparison, the probability-cell enclosure, and the stated strong-coupling bound fit together consistently.

The conclusion is scoped: the proofs do not establish a uniform gap along the weak-coupling continuum trajectory, a four-dimensional continuum field theory, or the needed estimates on compressed neutral block operators. Embedded numerical values were not recomputed or certified. No linked scientific scripts, measurements, histories, checks logs or formal files were read or run.

All four files lie in `yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/`:

| Source | Bytes | Git blob | SHA-256 |
|---|---:|---|---|
| `refinement.md` | 6543 | `366bd8cabdce039cc0e67ffa5ab37262a1d8a1f6` | `e4a4c817ab72f0e64cbe6524f8ea9bd6e635363a00fedf10bb644d833916adea` |
| `cells.md` | 5233 | `c1ec6040a8cd971146a97a7396f4f6a6f6eb8c12` | `85f6d3049f5513453bd11e29b89b692bc9820ca21cfad549bad3356b79366c78` |
| `singlet.md` | 10530 | `400c5327ad271d25b8ef2bcf1c3f291a78cee4e0` | `12584a700790e47d95e88f63f214cb4caea37b51d278c3848500182d73e44856` |
| `strong-coupling.md` | 8629 | `6808253574e9f52ef07bae10f73353e33f67aa25` | `847afe51ddd6e3dd3ff7ec311cfa08045b9892d1badabc560b82ff4375eae6b7` |

The capture helper initially introduced one extra terminal newline in every local snapshot. This was detected from the byte counts and Git-blob comparisons. Exactly that extra byte was removed; all four original Git blob identities then matched before this record was finalized. This is a serialization correction, not a scientific test.

## 1. The full midpoint amplitude

For the real, symmetric, pointwise positive physical slab kernel, cutting the ordinary periodic torus at opposite slices gives

$$
p(x,y)=T^k(x,y)T^k(y,x)/\operatorname{Tr}T^{2k}.
$$

Its pointwise nonnegative square root is therefore exactly the normalized slab kernel, not an operator square root. This distinction matters. The positive-semidefinite transfer assumption then gives

$$
A=T^k/\sqrt{Z(2k)},\qquad
\|A\|_{HS}=1,\qquad
s_2(A)/s_1(A)=(\lambda_1/\lambda_0)^k.
$$

The vacuum optimizer in the affinity formulation follows because square roots of probability densities are precisely the nonnegative unit vectors in the reference `L²` space, and the positive vacuum realizes the operator norm. Neither a selected-loop marginal nor its square-root kernel is generally isospectral to this full operator.

The finite pure-gauge positivity-improving property is justified by the continuous strictly positive scalar kernel on a compact slice: Perron positivity gives a unique positive leading vector. The source's use of trace-class powers is sufficient; a bounded kernel on normalized Haar space is Hilbert–Schmidt and its square is trace class. `refinement.md` can also use a one-step slab because only `Z(2k)` is required there; the `k≥2` restriction in the long-time score proof serves the additional `R_k` trace sum.

### The full fine-space lift

If `B_*μ_f=μ_c` and `E[w|B]=1`, then

$$
(Ju)(x)=\sqrt{w(x)}u(Bx),\qquad
(J^*f)(z)=\mathbb E_{\mu_f}[\sqrt w f\mid B=z]
$$

define an isometry and its adjoint. Direct disintegration gives the kernel of `J A_c J*` as `sqrt(w(x)w(y)) A_c(Bx,By)`. Its nonzero singular values are those of `A_c`; the entire orthogonal fine complement is assigned zero in this comparison operator. Thus the operator-norm difference genuinely controls new fine states as well as retained coarse states.

With `d=η s₁(A_c)`, the singular-value perturbation inequalities yield

$$
s_2(A_f)\le s_2(A_c)+d,\qquad
s_1(A_f)\ge s_1(A_c)-d.
$$

The reported recurrence and product condition follow. The requirement on the total product is real: arbitrary summability of the defects without a small total loss does not force a ratio below one.

The Hellinger decomposition also checks exactly. Writing a fine density as its coarse-pair marginal times its conditional pair-of-fibres density separates the affinity into the coarse affinity and the conditional affinity. The factor multiplying the latter is the geometric mean of the two coarse-pair densities; replacing that by either ordinary coarse law would change the identity.

### Spectator challenge

For a spectator with amplitude eigenvalues `1/sqrt(1+v²)` and `v/sqrt(1+v²)`, its affinity with the independent stationary pair is `1/sqrt(1+v²)`. Tensorization therefore gives the stated Hellinger saturation. After operator normalization, the vacuum block agrees exactly and the largest complement eigenvalue is `v`, independent of the number of spectators. This example demonstrates a real weakness of a global probability-law estimate, not a failure of the spectral identity.

## 2. Actual endpoint-cell probabilities

The pointwise domination proof requires positivity preservation of the comparison kernel, not positive semidefiniteness. If `|B-bC|≤dC` pointwise, then for real or complex `f`,

$$
|(B-bC)f|\le d\,C|f|,
$$

and hence the claimed operator-norm estimate follows. This also applies when the matrix of entrywise square roots of bin probabilities has negative eigenvalues: the article correctly uses singular values.

For a spatial link in a three-dimensional endpoint slice, there are four spatial plaquette incidences, each with half action weight, and one temporal incidence with full weight. The normalized real `SU(2)` trace is one-Lipschitz in the unit-quaternion chordal metric under a change of one factor. Multiplication and inversion preserve the needed metric. The cost is thus `3βδ` for one endpoint link and `6βEδ` for both endpoints. Telescoping still applies when both changed endpoints belong to the same temporal plaquette of a one-step slab. Multiplicative inequalities survive integration over temporal and interior links.

Let the Haar mass of bin `i` be `μ_i`. In the orthonormal indicator basis the lifted matrix entry `sqrt(P_ij)` gives kernel

$$
\widetilde A(x,y)=\sqrt{P_{ij}/(\mu_i\mu_j)}.
$$

This is the root mean square of the true amplitude on that cell, not its mean. The cell oscillation bound therefore places the true amplitude between `exp(−d)` and `exp(d)` times this lifted kernel. Centering those multipliers at `cosh d` gives relative error `tanh d`. Applying the first two singular-value perturbation bounds and dividing the appropriate upper and lower denominators yields precisely the displayed ratio enclosure.

The estimated-table extension is also valid: if the entry errors are dominated by a nonnegative matrix `F`, then `||(G−Ghat)f||≤||F|f|||`, so `||G−Ghat||≤||F||`. A strictly positive lower bound for the estimated largest singular value is required before dividing. Statistical certification is an additional input and was not supplied by the pilot data. For fixed finite regulator the discretization error goes to zero with bin diameter; this is not a uniform cost or feasible-volume claim.

## 3. Universal bounded score and removal of thermal boundaries

The rooted spanning tree leaves a tuple of cotree holonomies modulo common conjugation. The `SO(3)` average acts only on the vector parts and retains oriented triple invariants. The orthogonal invariant tensor projections give a positive feature expansion with squared feature norm at most `e`. Averaging polynomial approximants on the compact product of spheres proves density of these feature coordinates among continuous orbit functions, and hence in the vacuum `L²` law. Multiplication by the strictly positive vacuum takes the centered dense set onto a dense subset of the physical vacuum complement.

Thus every nonzero top-excited eigenspace has a nonzero total feature overlap. The finite-regulator vacuum score has positive spectral weights and its exponential rate is the full physical gap, including winding sectors. This does not imply a regulator-uniform overlap size.

For the periodic score, centering at the actual one-slice thermal mean produces the exact nonnegative double sum. The two vacuum–excited orderings contribute `2D₀(k)` without a centering change. Centering first at the vacuum mean eliminates the `00` term; the remaining excited–excited block has squared matrix elements at most `4e`. Returning to the thermal mean subtracts a nonnegative correction. Consequently

$$
0\le z_{2k}D_{2k}(k)-2D_0(k)\le4eR_k^2
$$

has the stated direction on both sides.

Since every normalized spectral weight is bounded by the vacuum weight, `z_s≤Γ(s)`. Substituting this and `R_s≤Γ(s)−1` gives the purity enclosure. At fixed regulator, `R_k≤r₁^{k−s}R_s` makes its error smaller than the leading score. The prefactors may depend on the regulator when time tends to infinity first; a common physical decay exponent is the substantive hypothesis needed for a uniform gap conclusion.

The Dirichlet moment calculation is internally consistent. For a unit quaternion, the squared coordinates have Dirichlet parameters `1/2`, and the generating function `det(I−zM)^(−1/2)` gives the denominator `(d+1)!`. The exact-arithmetic truncation tail is bounded as stated. No floating-point evaluation or claimed pilot accuracy was checked here.

The continuum paragraph is explicitly conditional on a constructed vacuum Markov representation and a total bounded observation family. Under those assumptions the spectral theorem and totality make the connected score's rate equal to the bottom of the nonvacuum spectrum. The comparison of fair central signs correctly shows why finite-regulator totality alone need not preserve an observable's overlap through refinement.

## 4. Directional strong-coupling influence estimate

For two conditional single-link laws differing at another link, the log-weight difference has oscillation at most `4β n_ij`. The sharp elementary likelihood-ratio estimate is `TV≤tanh(osc/4)`, giving `c_ij≤n_ij tanhβ`. There are six plaquettes touching a four-dimensional link and three other links per plaquette, counted with multiplicity, so the comparison row sum is `18 tanhβ`.

Fixing the first spatial slice and comparing its two possible configurations gives the usual Neumann-series comparison on the remaining links. The marginal total-variation bound for the opposite slice follows by summing the coordinate oscillations of an arbitrary indicator. This argument takes place on raw links before gauge quotienting; it does not discard gauge-invariant correlations.

The time-weighted counts independently reproduce

$$
M_s=u\begin{pmatrix}
12+2\cosh s&4\cosh(s/2)\\
12\cosh(s/2)&6
\end{pmatrix}.
$$

A spatial target has twelve same-time spatial neighbours, two spatial neighbours displaced by one time step, and four temporal neighbours at half steps. A temporal target has six same-layer temporal neighbours and twelve spatial incidences at half steps. Lifting each walk to the covering time line handles the periodic seam. Every walk connecting opposite slices has displacement an odd multiple of `k`; the two exponential weights bound its indicator. Summing the resulting matrix series is legitimate when its Perron root is below one.

Expansion of the determinant gives

$$
\det(I-M_s)=1-18u+48u^2-2u(1+6u)\cosh s.
$$

The Perron root starts at `18u`, increases strictly for positive `s`, and first reaches one at the stated root. The slice-size prefactor disappears when time tends to infinity at fixed spatial volume. Thus the claimed bound is uniform over those finite spatial volumes at a fixed strong-coupling lattice spacing.

For the infinite-volume statement, finite-range specifications and the unweighted comparison condition provide uniqueness and cylinder convergence. Reflection positivity and positive time transfer then permit the same exponentially decaying cylinder correlations to exclude spectral weight above `exp(−s)` on the reconstructed vacuum complement. The density step is valid. A time-plane spatial plaquette with positive conditional variance supplies a nonzero centered lattice vector. None of these steps identifies a continuum limit at a changing bare coupling.

The weak-coupling counterconfiguration also checks. With transverse sides fixed to the identity, the six distinct parallel neighbours independently select the six staple poles. Five maximal-torus fifth roots sum to zero as quaternions. Choosing the last pole as `±I` gives the two opposite concentrated conditional laws. This works separately for every parallel neighbour, yielding a row lower bound tending to six. On a finite periodic lattice the corresponding adjacency operator has Perron eigenvalue six, so positive diagonal weighting cannot restore contraction once this lower bound exceeds one. This is a worst-case obstruction; it is not a statement about typical block conditionals.

## Primary-source spot checks

The following primary materials were consulted only in the bounded scopes stated:

- Rebeschini–van Handel, *Comparison Theorems for Gibbs Measures*, [author PDF](https://web.math.princeton.edu/~rvan/dobrushin130819.pdf): the definitions surrounding §2.3, Corollary 2.6, its total-variation specialization, and the row-norm alternatives in §2.4/Corollary 2.8. These supply the comparison theorem used above. The long proof and later applications were not fully read.
- Lüscher, *Construction of a Selfadjoint, Strictly Positive Transfer Matrix for Euclidean Lattice Gauge Theories*, [DESY preprint](https://bib-pubdb1.desy.de/record/396349/files/7611148.pdf): §II.B, equations (17), (20)–(23), and Proposition 1 in the available text extraction, plus the pure-gauge Hilbert-space definition. This checks the transfer positivity input. The full quark reconstruction argument was not audited. The DOI landing page was inaccessible through the web tool; the author-institution preprint was used instead. The source's broader fermionic discussion does not itself prove uniqueness of the pure-gauge vacuum; that was justified directly from the strictly positive scalar kernel here.

No raw-PDF byte identity is asserted for those bounded web reads. No result from a secondary search listing was used as evidence.

## Next analytic obligation

The useful next step is a vacuum-matched compression estimate that separates retained coarse dynamics, the omitted fine complement, and their coupling. It should not infer the fine gap from a coarse marginal alone.

For a selfadjoint positive vacuum Markov semigroup `P_t`, let `E` be conditional expectation onto the coarse variables and `Q=1−E`. Then the compressed family `C_t=E P_t E` satisfies the exact identity

$$
C_{2t}-C_t^2=E P_t QP_t E\ge0.
$$

In particular, `||E P_t Q||²=||C_{2t}−C_t²||`. The cross term is exactly the defect of the compressed family from the semigroup law at doubled time. A bound on the omitted fine block `Q P_t Q` is still necessary: an independent slow fibre can have zero cross term and an arbitrarily slow excitation. The matching reference vacuum is the coarse marginal of the fine vacuum; identifying it with an independently constructed coarse Wilson vacuum requires a separate comparison. These observations motivate the root's subsequent block theorem and do not supply the interacting Wilson bounds it needs.
