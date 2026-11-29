# Audit of the actual Wilson score spaces and their relative spectral removal

**Research author:** Kirtus Justus, with disclosed ChatGPT assistance.  
**Reviewer:** Director B4's internal child `/root/a4_response_continuation`, within the same model family.  
**Date:** 29 November 2026.  
**Disposition:** Pass for the eight pinned mathematical files and the scoped prerequisites identified below. No required mathematical correction was found. The score estimates control specified proper subspaces of the actual physical Wilson Hilbert space; they do not control its entire fine complement or identify a compression with a separately constructed coarse action.

## 1. Exact sources and reading scope

The following files under `yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/electric-cutoff/matched-modes/` were read completely at commit **`0ad387de163dd0c443f066c5852789da86a329e9`**:

| File | Bytes | Git blob |
|---|---:|---|
| `local.md` | 8,676 | `5ddf427b0ce86bf949889a422060917788915de8` |
| `scores.md` | 6,396 | `a0dfddd4ebda996d57f7fc3dde377b7f68803922` |
| `coarse-functions.md` | 6,367 | `6a924c5d61c23ca4194fb5785dd4bdb21ed8acbe` |
| `scalar.md` | 7,074 | `6b50323c6368b5419263466586ca405e72aff2d0` |
| `gap-comparison.md` | 3,638 | `285594c40f2a3b86a8cf77cf48f158ddddb9c290` |
| `multiplicity.md` | 1,976 | `3401a7086c2b22e62450dc829343b003d69d024e` |
| `semigroup.md` | 1,699 | `a74a3d26c815a3d22201754f58c5a9c7c65e5128` |
| `all-groups.md` | 4,404 | `0da78e6a9f4ccf0d70cd9cd329d2106aab294aaf` |

Essential additional reads were the complete `transport.md` at the same head, the complete `physical-time/static.md` at that head, and the complete `yang-mills/joint-refinement/plaquette-covariance/README.md` at its explicitly cited commit `137bc0f20c0860b6eb8dc7cacc5c1b10e5528d3e`. Certification of the latter two files is restricted here to the one-link contraction and reflected-slab covariance arguments used by the present proof. Their other historical claims are not recertified by this report.

The pressure and fibre prerequisites were read and audited completely in the preceding B4 unit. Their current Git blobs are unchanged: `ec1f47795736a0482ba46674c0146ded0d836f4f` and `146d36e962002167cdb75603532baf046b99ec71`. Exact current snapshots were fetched and their identities checked, so those established reading scopes are reused without a purported new derivation of every prerequisite. Full SHA-256 identities, immutable URLs and individual reading scopes are recorded in `source-identities.json`.

The bounded external primary check was [DLMF 10.29.1–2](https://dlmf.nist.gov/10.29.E1) and [10.32.2](https://dlmf.nist.gov/10.32.E2), for the Bessel recurrence, derivative and positive integral used below. No whole chapter was read. The weighted Hodge estimate was checked through its displayed compact-manifold integration-by-parts identity; the linked monograph was not opened. No scientific scripts, control replays, pilot/production arrays, formal sources/builds or Qwen prompts were used. Hashing and source copies were provenance operations only. There were no GitHub writes or peer-branch edits. This is same-model-family analytical review, not external or formal certification.

## 2. The common physical setting and the distinct projections

All score claims use the normalized **physical Wilson transfer** in its actual vacuum coordinates, with $0\le U\le I$ on gauge-invariant $L^2(\nu)$ and $U1=1$. The Markov time step is the Wilson transfer step, of physical duration $a$. It is not a Monte Carlo update time. The stationary vacuum path has the corresponding one-step pair law, so
$$
\mathbb E|f(X_0)-f(X_1)|^2=2\langle f,(I-U)f\rangle.
$$
For $f=U^kg$ this is at most $2\|g\|^2/(2k+1)$, by spectral calculus on $x^{2k}(1-x)$.

The weighted fibre projection in [local.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/0ad387de163dd0c443f066c5852789da86a329e9/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/electric-cutoff/matched-modes/local.md) differs from the orthogonal projections onto the score spaces. Its weight generally depends on the removed variables; it need not preserve the constant vector exactly and is not the unweighted coarse conditional expectation. The score projections, by contrast, annihilate constants and are orthogonal to the straight coarse observations. The later form and semigroup statements concern the latter projections.

## 3. The growing local-fibre estimate

The symmetric two-step insertion kernel is positive semidefinite: reflected temporal half-insertions are adjoints and the middle spatial insertion is a positive multiplication. Repeating the two-step slab yields distinct marked plaquettes in the full periodic measure. Taking the trace-power root at fixed regulator correctly converts the pressure estimate into $\|R\|/\lambda_0^2\le C^s$; the finite-volume factor disappears as the number of repeated slabs tends to infinity. This is an operator bound and therefore applies to all propagated states, not just to the vacuum.

For temporal marks the indicator insertion need not itself be positive semidefinite. The proof uses its absolute kernel domination by $e^{-z/8}R$, which is sufficient. The elementary complex-scalar inequality in the manuscript and the two one-step differences give exactly the error $12/(2k+1)$ in its equation (2). No positivity of the indicator operator is silently substituted.

The geometric constants can be checked from the subdivision words. Each removed loop occurs in at most four final links, and each final link word contains at most three removed occurrences. The representation metric therefore gives the link-change bound $24y/\beta$. Each changed spatial link meets six spacetime plaquettes, and a plaquette has at most four changed edge factors, giving $576y/\beta$ for the summed squared holonomy changes. At most $24m$ plaquettes need marking. The temporal marks on the two sides of the slice are reflected copies.

The good event involving the identity-reset action is exterior measurable. On it and the area cutoff, the log-density oscillation is at most $4z+1728y$. If $p$ is the restricted conditional probability on the cutoff set and $\mu_A$ its normalized Haar law, the density ceiling $d\mu_A/dp\le L$ gives
$$
\mathbb E_p|f-\mathbb E_{\mu_A}f|^2
\le L\operatorname{Var}_p f.
$$
This follows by centering at $\mathbb E_pf$ and bounding the squared difference of means by $(L-1)\operatorname{Var}_pf$. Multiplication by the conditional mass of the cutoff set is controlled by the full conditional variance. The future-slice value is exterior measurable, so that variance is at most its squared difference from the present value.

Conditional Jensen then produces the deterministic, state-independent weight $\mathbf1_A\theta$ from the random exterior good event. The projection onto its weighted functions is correctly normalized by a conditional second moment, omitting zero-weight fibres. Gauge invariance is preserved because resetting a loop to identity and averaging it with Haar commute with its basepoint conjugation, while the retained coordinates transform without using that loop.

Substitution of $y=z=(\log k)/4000$ gives a log-density exponent $1732/4000<1/2$. Under the stated $m\le\log k/(4{,}000{,}000\log C)$, both remaining tail powers are negative. Thus a positive, although conservative, power-decay exponent exists. The proof does not justify summing this local error over all $r$ cycles; the manuscript explicitly retains that limitation.

## 4. Conditional divergence scores and the extensive upper bound

In [scores.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/0ad387de163dd0c443f066c5852789da86a329e9/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/electric-cutoff/matched-modes/scores.md), the axes depending on retained coordinates are fixed under the fibre differentiation. The product-Haar flow therefore preserves volume. The score is the derivative of the full two-slab conditional density and has zero conditional mean before any spatial projection. Averaging it conditional on the middle spatial slice yields the weak logarithmic derivative of the actual vacuum density. It does not replace the temporal surroundings by a spatial Gibbs model.

The second-derivative count is dimension independent in the number of selected cycles: a plaquette word has at most twelve varying occurrences, while each selected loop has at most 24 plaquette occurrences. Cauchy–Schwarz on the occurrence speeds gives $288\sum_j|v_j|^2$. Integration of the second derivative of the conditional density gives the conditional Fisher identity, and then conditional Jensen yields
$$
\|S_v\|^2\le288\beta\|v\|^2.
$$
In a pairing with $U^kg$, subtract the same function on the next slice. Its pairing with the full conditional score vanishes because that slice belongs to the exterior. Cauchy–Schwarz and the physical one-step difference bound yield the stated $576\beta/(2k+1)$ estimate. This bounds coupling to every physical state, but is initially an estimate in coefficient norm; normalizing an arbitrary collective score requires a lower Gram bound.

The single-score lower bound uses $D(h\cdot\operatorname{Im}Y)=\operatorname{Re}Y$ and the actual Wilson rectangle mean. A covariant unit axis is available away from a Haar-null set, and its dependence on retained variables is untouched by the fibre differentiation. The mean derivative is $1-O(1/\beta)$ while the dual observation has squared norm $O(1/\beta)$, giving a score norm of order $\sqrt\beta$. The resulting normalized low-energy weight is $O(a\Lambda)$ for fixed positive $\Lambda$ after the indicated time choice.

The extension to general fibre fields has the correct curvature sign. For the weighted codifferential, the integrated one-form identity contains $\operatorname{Ric}-\nabla^2\log p$. The geodesic second-derivative ceiling controls the latter term by $C_R\beta I$; the product Ricci operator has a bound independent of the number of factors. Dropping the nonnegative exterior-derivative norm gives the displayed full-score upper bound. The argument does not invert the divergence on arbitrary residuals, and the manuscript makes that distinction explicit.

## 5. Transported deterministic arrays and general compact groups

The tree construction in the prerequisite `transport.md` has two distinct valid uses. As a subdivision-coordinate function its root-to-base transports depend only on coarse links and frames, so they are fixed during loop differentiation. As an actual fine-lattice object each is a simple tree path, so its unshared tails can be conditioned link by link in the dual Gram estimate. These two conditionings must not be confused.

For a pair of dual observations, excluding the root loop and both endpoint rectangles removes at most twenty edges in the SU(2) construction. The remaining tails contain at least the fine periodic distance minus that exclusion. A spatial link has at most twelve cofacial spatial neighbors, so a greedy independent subset has at least a thirteenth of the eligible edges. Temporal plaquettes do not contain two different selected spatial links at the same slice. Their full Wilson conditionals therefore factor.

The one-link contraction is $I_3(s)/I_1(s)\le s/(s+4)$ for $s\le6\beta$. The positive integral for $s^{-\nu}I_\nu(s)$ and its derivative show $I_{\nu+1}/I_\nu<1$ for the orders used here. Combining this with $I_1-I_3=4I_2/s$ gives the required ratio. This checks the Bessel-order inequality rather than merely assuming it. The contraction also holds for an inverse traversal. The remaining endpoint lengths have mean-square size $O(1/\beta)$, so their Gram matrix has absolute row sum $C(1+\beta)^3/\beta$ after the three-dimensional shell count. The dual pairing then supplies the lower score Gram bound used in the source.

In [all-groups.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/0ad387de163dd0c443f066c5852789da86a329e9/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/electric-cutoff/matched-modes/all-groups.md), the projected skew representation map is equivariant, has derivative equal to the identity at the group identity, and satisfies $|F(g)|^2\le2X(g)$. Differentiating its two matrix factors bounds its derivative error by $C_R|v|\sqrt{X(g)}$. Faithfulness makes the induced Lie-algebra norm nondegenerate.

The root frame is well defined almost surely. Conditional on its fixed patch tree, the chosen cotree loops are independent Haar. Their frame determinant is a nonzero analytic function because its differential near the identity can be chosen to span the Lie algebra. Its zero set is Haar null, and absolute continuity passes this to the Wilson coarse marginal. Only a group-dependent finite patch is needed, explaining the stated sufficiently-large-size proviso. Deterministic coefficient arrays have pointwise fixed squared length in the transported orthonormal frame; this property is essential to the subsequent Gram bound.

For a reducible faithful action representation, its normalized trace is a convex combination of irreducible normalized traces. Thus the Fisher bound uses the largest action Casimir and remains at most $6\beta C_{\max}$. For the adjoint coefficient, the tangent derivatives are orthogonal to the rotated unit vector and their squared lengths sum to $C_{\rm ad}$, giving $|\nabla f|^2\le C_{\rm ad}(1-f^2)$. Integration by parts and Cauchy–Schwarz prove the displayed exterior-uniform adjoint contraction. The resulting three-dimensional tail sum and the dual pairing give the stated $C_G(1+\beta)^3/(2k+1)$ bound on the whole deterministic $dr$-dimensional score span. It is not a bound on all nonlinear fine observations.

## 6. Arbitrary coarse coefficients require the separate geometry

The construction in [coarse-functions.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/0ad387de163dd0c443f066c5852789da86a329e9/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/electric-cutoff/matched-modes/coarse-functions.md) does address the coefficient obstruction from the preceding deterministic proof. Its horizontal tree lies on odd-$z$ planes, and its vertical connector lies at odd $x=y=1$. Consequently none of its tree edges belongs to the straight coarse skeleton. The chosen pivots are avoided by the tree and by the short initial transport. The pivots share no action plaquette and occur in no other selected observation's elementary square.

When conditioning pivots for the divergence calculation, the coefficients and transported axes are fixed. Each dual observation is a linear function on one unit-quaternion sphere, with ambient coefficient length $|c_i(B)|$. The two-cap volume estimate, combined with the conditional density ceiling, gives a conditional gradient-energy lower bound $c(1+\beta)^{-1}|c_i(B)|^2$ for every exterior. Summing the dual pairing therefore remains valid for arbitrary retained coarse coefficients.

The separate path conditioning for the dual Gram ceiling also leaves all those coefficients fixed: every selected tree edge is outside the complete coarse skeleton, and the initial transport and endpoint squares are excluded. The remaining tail has at least $(d-11)_+/13$ independent eligible edges. Conditional absolute bounds therefore retain the factors $|c_i(B)||c_j(B)|$. Apply the geometric row-sum estimate pointwise to these coefficient magnitudes before integrating the remaining variables. This yields $\|W_c\|^2\le C(1+\beta)^3\|c\|^2$, without an unjustified claim that the coefficients are independent of the field.

Combining that ceiling with the dual pairing gives the lower bound $c(1+\beta)^{-5}\|c\|^2$. Conditional pivot independence and the weighted sphere identity give the full-score upper bound $C(1+\beta)\|c\|^2$. Their ratio is the stated sixth power in the normalized propagated-space estimate. The upper and lower operator bounds allow bounded coefficient arrays to be completed in coarse $L^2$ and ensure a closed, injectively parametrized range. This is why the arbitrary-coarse-function assertion is stronger than the earlier deterministic span, but it is still a particular proper space.

## 7. Scalar polynomial scores and their unfiltered coefficients

For [scalar.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/0ad387de163dd0c443f066c5852789da86a329e9/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/electric-cutoff/matched-modes/scalar.md), the size divisibility and marked residue classes matter. On spatial side divisible by four, the selected bottom-$x$ pivots are off the coarse skeleton and share no plaquette. The seven shifted faces in each forward triple-difference stencil contain no marked pivot; this is checked separately for a positive $x$ shift, a positive $z$ shift, and the remaining positive-$y$ shift. The unshifted face contains only its own pivot.

The rescaled one-face density is at most $C\sqrt z$. Indeed the SU(2) Haar density contributes a factor $\beta^{-3/2}\sqrt z$ after rescaling, which cancels the conditional ceiling $C\beta^{3/2}$. Together with the exponential moment bound, this puts uniformly positive mass in a fixed compact interval away from zero. Compactness of the finite-dimensional coefficient sphere and the fact that a nonzero derivative polynomial has finitely many roots prove the uniform derivative lower bound for each fixed degree. The argument works for complex coefficients as well.

On the pivot sphere, the displayed gradient and Hessian identities give expected first-derivative energy of order $\beta\|c_x\|^2$ and a second-derivative ceiling of order $\beta^2\|c_x\|^2$. The factor $\beta^{-1}$ in the vector field therefore yields a uniformly bounded full-score norm. The conditional cross terms vanish because the pivots are independent given their full spacetime exterior and each individual divergence has zero conditional mean.

The dual observation, not the score, carries three spatial differences. Integration by parts against that observation has no unwanted shifted-face terms and yields the lower pairing $c_D\sum|c_{xd}|^2$ for the original unfiltered coefficient array.

The covariance extension to one real monomial is valid. When a face lies in a spatial transfer section, the two-point numerator has nonnegative squared matrix coefficients. When it straddles sections, the inserted one-step kernel has the appropriate reflected adjoint because the real plaquette class is invariant under inversion. The positive eigenvalue powers on nonoverlapping slabs give a nonnegative, convex longitudinal correlation sequence. Translation supplies its midpoint symmetry, and ordinary Cauchy–Schwarz controls contact; contact is not replaced by two overlapping insertion kernels.

Its total variation is at most twice contact. Summation by parts in one spatial coordinate bounds the covariance multiplier times one factor $|1-e^{ip_i}|$ by twice the contact-section multiplier. The same argument applies after fixing an additional transverse coordinate, so it iterates through all three axes. The remaining three difference factors are each at most two, giving the claimed $64\operatorname{Var}Z^d$ ceiling. Modes with a zero component are annihilated. Combining finitely many monomials gives the required dual norm bound, and hence the nondegenerate $DM_0$-dimensional score span.

All constants may depend on the fixed polynomial degree. The slowly growing diagonal-degree assertion needs no uniform-in-degree constant and supplies none. The argument controls scalar divergence scores even with equal positive coefficients; it does not establish a variance ceiling for the ordinary unfiltered sum of plaquette energies.

## 8. The Dirichlet form controls relative removal and multiplicity

For each of the three normalized score spaces, its lower coefficient Gram bound and the corresponding upper full-divergence bound apply in the same stationary law. Pairing a unit score with an arbitrary $f$ and subtracting $f(X_1)$ gives a squared bound by a constant times $\langle f,(I-U)f\rangle$. Taking the supremum over unit vectors in the closed score range proves
$$
P\preceq K(I-U).
$$
The costs are $K=C_D$ for the fixed-degree scalar space, $K=C(1+\beta)^6$ for arbitrary coarse coefficients, and $K=C_G(1+\beta)^3$ for the deterministic transported frame. A sum of these costs does not automatically control the orthogonal projector onto their full algebraic union; the source correctly leaves that stability issue open.

The spectral proof in [gap-comparison.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/0ad387de163dd0c443f066c5852789da86a329e9/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/electric-cutoff/matched-modes/gap-comparison.md) is valid. If $x^k\ge1/2$, then $1-x\le2(1-x^k)/k$. The form estimate bounds the removed mass of the upper excited eigenvector, and the displayed Rayleigh identity for its remainder is exact. Using $0\le I-U^k\le I$ gives the advertised relative factor $1+4K/k$ under its sufficient time condition. The comparison remains informative as the deficit tends to zero; it is not merely an absolute eigenvalue perturbation bound.

The same argument extends to every low spectral level in [multiplicity.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/0ad387de163dd0c443f066c5852789da86a329e9/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/electric-cutoff/matched-modes/multiplicity.md). The first $j$ eigenvectors span a reducing space even if $j$ cuts a degenerate cluster: any subspace within an eigenspace is reducing. The remainder map is injective on that space when the removed norm is below one. The Rayleigh estimate on its entire image then gives the min–max bound with multiplicities, uniformly in the number of retained low states. The two count inequalities follow at the stated thresholds. No limiting eigenvectors are supplied by those counts alone.

At a common positive physical time on a dyadic logarithmic trajectory, $k$ is of order $a^{-1}$ and $(1+\beta)^6/k=O(n^6 2^{-n})$ in the refinement index. These relative errors are summable. This is a cost calculation for the established within-mesh removal; an inter-mesh identification of the remainder is still absent.

## 9. The semigroup-defect order inequality and the common coarse map

The score spaces have zero conditional mean given the same straight coarse skeleton. Therefore their projectors satisfy $P\preceq Q=I-JJ^*$ for the isometry built from the actual fine vacuum marginal. The difference $Q-P$ is a projection, so the split in [semigroup.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/0ad387de163dd0c443f066c5852789da86a329e9/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/electric-cutoff/matched-modes/semigroup.md) is into two positive operators.

Sandwiching the score form estimate by $U^kJ$ and using
$$
2k x^{2k}(1-x)\le1-x^{2k},\qquad 0\le x\le1,
$$
gives exactly
$$
0\preceq J^*U^kPU^kJ\preceq\frac{K}{2k}(I-D_{2k}).
$$
The next inequality follows from the positive compression defect $D_{2k}-D_k^2$, so its direction is correct. There is no illicit use of operator monotonicity of the square. The contribution of these discarded states is controlled relative to the available two-lag deficit; the orthogonal remainder still requires its own estimate.

For a joint application of all three spaces, choose **SU(2)**, spatial side divisible by four, and fixed scalar degree. Then the scalar, arbitrary-coarse-function, and transported-all-axis constructions coexist on the same raw straight coarse map and the same physical Hilbert space. The transported scores even have zero mean conditional on coarse links plus frames, which implies the needed coarse orthogonality. The scalar and arbitrary-coarse-function constructions have not been proved here for every compact simple group, so that joint statement should not be advertised with the all-groups quantifier. The weighted projection of `local.md` is not one of these centered score projections.

## 10. What the audit establishes for continuation

The source provides actual Wilson form bounds on three specified, extensive or infinite-dimensional score spaces, together with relative low-level spectral removal and a relative decomposition of the semigroup defect. It preserves the distinction between coefficient norm and physical-state norm, supplies the necessary lower Gram estimates where normalization is used, and handles arbitrary coarse coefficients only in the geometry designed to keep those coefficients fixed under conditioning.

A joint threshold of the positive sum of these projectors is a viable further route because a spectral threshold can be bounded by that sum divided by its threshold. That algebra does not justify removing the whole hard union without a lower frame bound. Nor would any such within-mesh removal identify the remaining transfer with an independent preceding lattice. The collective low-state and inter-mesh obligations remain open.
