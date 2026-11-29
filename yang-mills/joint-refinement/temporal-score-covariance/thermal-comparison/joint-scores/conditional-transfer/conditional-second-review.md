# Second exact review of the conditional-transfer theorem

**Reviewer:** /root/g4_physical_continuation, an internal B4 specialist in the same inherited model family. This is a separate analytical review, not external G4 validation or a different-model certificate.

**Disposition:** all six sections pass within their stated hypotheses. No required mathematical correction was found. The proof was not edited.

## 1. Exact target and source scope

The reviewed target is /workspace/scratch/eb2486a1f4c4/research/b4-after71/conditional-transfer.md.

| Identity | Value |
| --- | --- |
| Bytes | 17,268 |
| SHA256 | d3476bbc8c59ea11b1f4d8e664051edabac54407ccfa3b845c5636ddae485441 |
| Read extent | Complete file: introductory claims, Sections 1–6, all displayed equations, sharpness constructions, qualifications, and evidence statement |
| Retained snapshot | sources/conditional-transfer-reviewed.md |
| Target changes | None |

The current snapshot includes the explicit assumptions $a>0$, $K_s\ge0$, and $\Omega^\perp\ne\{0\}$. These resolve the stated elementary boundary conventions.

The A4 input was freshly fetched at its immutable pin and read completely. G4's graph and directors texts were completely read in the immediately preceding thin-graph audit at their unchanged pin. B4's joint-score theorem was previously reviewed independently in full, and the linked published bytes were verified identical to that reviewed text.

| Input | Commit | Git blob | SHA256 |
| --- | --- | --- | --- |
| A4 GRAPH_CONDITIONAL_TRANSFER.md, 8,219 bytes | c85cb26051e63abd1552a738bb1ac7d2f1721811 | 3663390cb532ba5ec5cc5abe0a2121fb111fefac | d8eea427c5aae9638533b2348e97b3c85592fce5950f4c6f988d937e288cf3c2 |
| G4 graph.md, 6,983 bytes | 2e631d31df57a6b21ef0ac5afe327b3ccee07601 | 6552ff799b89623f6d16dde2952a8121ba4e84c3 | f7bb8e7e7a1d472647521b2e42d624a698eb780ea9a72f0d301dc5a4c0ca3be3 |
| G4 directors.md, 4,002 bytes | 2e631d31df57a6b21ef0ac5afe327b3ccee07601 | 3efe94075cf7533346bfd1efc53b0d7b21f080a4 | 6eec2f821c34ed538de328b82932cde1646b0ab193692ff93888f0573eef3787 |
| B4 joint-score-threshold.md, 18,638 bytes | f23da31a84331b387f042dce5cc876953b1f0b8e | bd77bd3946c8b06b29e324c1e7d069da69a4ca36 | 58cfe8e32c1d2c03801569ac455843a97496a862ae9ec7d8722b078645f0a0cf |

A4 explicitly assumes that the exterior contains the next slice and uses a single common reference for the complete joint observation. Its published sufficient constants are $\min(1,2\sqrt\epsilon)$ for conditional expectation and $\epsilon/\sqrt{1-\epsilon}$ in its density-based transfer estimate, with the additional inverse-square-root lag term. The target accurately identifies these as sufficient estimates that can be sharpened.

G4 already proves a direct one-step bound using Hellinger control and the tower property. Its joint deletion is also already explicit. The target properly attributes both points and claims the sharper abstract constants and the stated physical consequences of the existing deletion argument.

The external comparison-theorem citation is not used as a substitute for proof here. The relevant kernel and oscillation inequalities were checked directly. No scientific program, numerical diagonalization, control, formal build, or external-model prompt was run. Source copying and hash verification were mechanical provenance operations.

## 2. Positive conditional channel and the sharp TV constant

### 2.1 The $L^2$ lemma

The adjoint of the conditional channel is the posterior expectation, so $K=C^*C$ is a positive self-adjoint Markov contraction on $L^2(p)$. Both $C$ and $C^*$ preserve constants and the corresponding means. Thus the centered restriction is well-defined and

$$
\|C_0\|^2=\|K|_{1^\perp}\|.
$$

The row-diameter argument applies to bounded real functions. Mean preservation places zero between the essential lower and upper values of each centered $K^nf$. Oscillation contraction gives the source's $b^n$ ceiling on its sup norm. Its pairing with $f$ is consequently bounded by a fixed multiple of $b^n$.

Positivity is used correctly: the spectral measure of $f$ is supported in $[0,1]$. If it assigned positive mass above $b$, some interval bounded below by a number strictly larger than $b$ would contradict the pairing estimate as $n$ grows. Dense bounded centered real functions and complexification then give the full operator norm. At $b=0$, the first positive quadratic form is zero; at $b=1$, ordinary contraction supplies the endpoint. Singular conditional laws cause no problem.

The essential-row convention is adequate for these actual forward and posterior channels. A single exceptional set of exterior rows has zero probability, so its posterior mass is zero for almost every observation. Stationarity likewise keeps exceptional observation sets invisible to almost every forward row. The argument therefore uses full-measure versions consistently.

### 2.2 Common-reference TV

A row of $K$ is a mixture of the original $q_\xi$. Convexity of total variation keeps that mixture within $\epsilon$ of the same $\lambda$. Two such mixtures are at distance at most $2\epsilon$, and any two probability rows are at distance at most one. The lemma therefore yields exactly

$$
\|C_0\|\le\sqrt{\min(1,2\epsilon)}.
$$

This avoids the extra triangle comparison to the actual marginal before forming the row diameter. It improves the constant in the A4 input while retaining the necessary square-root dependence.

The three-valued observation example checks exactly. Its marginal is the stated $\lambda=p$, and each row has TV error $\epsilon$. The rare signed unit vector has squared norm one because its support has total mass $2\epsilon$. Its conditional mean is $\sqrt{2\epsilon}\,\xi$, giving equality. At $\epsilon=1/2$ it has norm one; that same example establishes sharpness of the capped bound for any larger allowed error. At zero error, the conditional channel is constant on centered inputs.

## 3. Sharp two-sided density constant

The density theorem is valid even when the reference $\lambda$ differs from the actual marginal $p$.

The forward row diameter satisfies

$$
\frac12\int|r_\xi-r_{\xi'}|\,d\lambda\le\epsilon.
$$

For the posterior channel, the ratio $r_\xi(z)/r_\xi(z')$ lies in $[R^{-1},R]$, where $R=(1+\epsilon)/(1-\epsilon)$. The normalization of a posterior row does not alter the interpretation as a normalized tilt of the other row.

I checked the tilt extremum separately. If $g\in[m,M]$ and $a=\mathbb E g$, then

$$
\operatorname{TV}\left(\frac{g\,d\rho}{a},\rho\right)
=\frac{\mathbb E(g-a)_+}{a}.
$$

The chord of the convex positive-part function gives

$$
\mathbb E(g-a)_+\le
\frac{(M-a)(a-m)}{M-m}.
$$

After division by $a$, the maximum occurs at $a=\sqrt{mM}$ and equals

$$
\frac{\sqrt M-\sqrt m}{\sqrt M+\sqrt m}.
$$

Substituting $m=R^{-1}$ and $M=R$ gives $(R-1)/(R+1)=\epsilon$. Thus both channel directions have row diameter at most $\epsilon$. The composition inequality gives $\alpha(C^*C)\le\epsilon^2$, and the positive-channel lemma gives $\|C_0\|\le\epsilon$.

The zero-error case follows directly or by continuity. The strict condition $\epsilon<1$ is correctly imposed before dividing densities. Joint measurability and Fubini supply the common full observation set needed for comparisons of posterior rows. Since the marginal density is bounded below by $1-\epsilon$, the reference and actual marginal have the same null sets.

The binary construction $r_\xi(z)=1+\epsilon\xi z$ has both marginals uniform. It sends the centered unit sign to $\epsilon\xi$, attaining the claimed constant. It also realizes the extreme forward and reverse row diameters. No factor depending on $(1-\epsilon)^{-1}$ is needed in the final norm.

## 4. Direct transfer, spectral overlap, and source cost

Reversibility identifies the backward conditional expectation given $X_1$ with the same operator $U$. Since $X_1$ belongs to the exterior, the tower identity (3.1) is exact. Conditional expectation then contracts the exterior norm, giving $\|UG\|\le\|C_0\|$.

The larger-lag consequence is only

$$
\|U^kG\|\le\|UG\|,\qquad k\ge1.
$$

It uses contraction of $U^{k-1}$ and does not assume invariance of the graph range. The target explicitly rejects multiplication of the small constant at each step.

For $U=e^{-aH}$, invertibility of $U$ on the bounded-energy spectral subspace gives the stated $e^{a\Lambda}$ overlap factor. Centering removes the vacuum contribution even though the spectral interval includes zero. The $k\ge2$ autocorrelation estimate follows by putting one $U$ on each input. Its absolute-value bound also follows from contraction; positivity is additionally appropriate to the physical interpretation.

For the nonnegative full-slice source, $\|w-1\|_2^2=M-1$. Since $U^kf$ remains centered,

$$
|\langle w,U^kf\rangle|
=|\langle w-1,U^kf\rangle|
\le\sqrt{M-1}\,g.
$$

The resulting lower cost on $M$ is necessary, as stated. It does not assert that an extremizing nonnegative source exists. When $g=0$, every finite-$L^2$ response of this form vanishes.

The product-density substitution has the correct lower as well as upper bound. If each conditional edge density lies in $1\pm\epsilon_{\rm edge}$, the upper product is $(1+\epsilon_{\rm edge})^m$. The elementary even-term binomial inequality gives the required lower product bound relative to the same joint error. The condition that this error be below one ensures the hypotheses of the density theorem. The comparison with G4's Hellinger estimate is fair: depending on edge count, either proved bound can be smaller. Separate marginal bounds would be insufficient, as the target explicitly says.

## 5. Joint deletion, physical energies, counts, and retained gap

The orthogonality assumptions imply $P=S+G$ is a projection. They preserve the vacuum and its complement. In the actual application, the source provenance supplies the essential geometry: score directions lie in $I-JJ^*$ and the aligned long graph is observable in that same induced-coarse $J$.

On the first-$j$ excited spectral subspace, the score form gives $K_s(1-x_j)$, and the graph bound gives $g^2/x_j^2$. Squared losses add because the removed ranges are orthogonal. If their sum is below one, projection into the remainder is injective on the whole $j$-dimensional space.

The exact projection calculation is the same valid geometry as in the independently reviewed score theorem:

$$
\frac{q-\|F_jPu\|^2}{1-q}\le q,
\qquad \|F_jPu\|^2\ge q^2.
$$

The lower Rayleigh bound uses $U^k\ge x_j^k$ on $F_j$ and nonnegativity on its orthogonal complement. Restriction of the min–max domain supplies the upper eigenvalue bound. This establishes existence of the indicated retained cluster and preserves multiplicity, without assuming commutation of $S$ or $G$ with $U$.

Taking logarithms of the multiplicative transfer bound gives (4.4). The deficit estimate uses $kx^k(1-x)\le1-x^k$ with the correct exponent and inequality direction. Its graph term is absolute.

### 5.1 Uniform bounded-energy band

The function

$$
K_s(1-e^{-aE})+g^2e^{2aE}
$$

is increasing for $E\ge0$, using the explicit $a>0$ and $K_s\ge0$. Thus $\eta_\Lambda\le1/2$ controls every state in the band. Combining $-\log(1-z)\le2z$ with $1-e^{-aE}\le aE$ gives the stated affine energy ceiling $cE+b$.

Every index counted by $N(L)$ therefore has its corresponding retained level below $cL+b$, proving the lower count inequality. Restriction gives the opposite count comparison at equal ceilings. Compactness makes these finite-band counts finite at a fixed regulator. None of the estimates assumes a fixed index as volume grows.

### 5.2 Retained-gap test and edge cases

If $\Delta\le\Lambda$, the first retained level exists and obeys $\Delta_R\le c\Delta+b$. Rearrangement gives the desired lower estimate. If $\Delta>\Lambda$, the clipped bound is immediate. The outer maximum with zero accounts for a negative rearranged right side.

If the retained centered space is empty, the stated $+\infty$ convention is consistent. Under $\eta_\Lambda\le1/2$, a full level at or below $\Lambda$ would force a nonempty retained subspace. Thus the empty case necessarily falls in the second branch and the bound gives $\Delta\ge\Lambda$.

At a common positive time, $K_s/k\to0$ implies $K_sa\Lambda\to0$, while $g\to0$ makes the graph term vanish. The exponential factor $e^{2a\Lambda}$ is bounded because $a=t/k$ and $k\ge1$. Hence the band hypothesis eventually holds, $c\to1$, and $b\to0$. Choosing $\Lambda=m$ proves the stated transfer of a uniform positive retained-gap lower bound to $\liminf\Delta\ge m$.

The source application retains B4's fixed degree, mesh parity, coupling range, threshold choice, and common induced coarse measure. The target supplies no lower bound on the retained interacting operator, no eigenvector identification across meshes, and no continuum or infinite-volume reconstruction.

## 6. Four-state obstruction checked independently

Let the graph observation be $Z$ on the four allowed states in the source. Its centered algebra has dimension two. Conditional expectation of $\xi$ given $Z$ is zero at $Z=0$ and equals the sign at the two rare values. Therefore

$$
\|G\xi\|^2=2e.
$$

The kernel $1+\ell\xi\xi'$ is strictly positive, integrates to one in each row, and is symmetric relative to the stationary law. Its eigenvalues are $1,\ell,0,0$. The full next-state conditional law of the preceding observation is exactly $p+\ell(q_{\xi'}-p)$, so its TV distance is $\ell e$.

On the centered space, $U^k=\ell^k|\xi\rangle\langle\xi|$. This gives

$$
\|U^kG\|=\ell^k\sqrt{2e}.
$$

For $k>1$ it is strictly greater than $\|UG\|^k$. The complementary centered space is one-dimensional, and the squared projection of $\xi$ onto it is $1-2e$. Thus its compressed eigenvalue is exactly $\ell^k(1-2e)$.

The additional deficit is $2e\ell^k$. Taking $1-\ell=o(e)$ and $e\to0$ at a fixed $k$ makes that error arbitrarily large relative to the original deficit, while the conditional TV error and graph propagation norm both tend to zero. With $S=0$ and the exact graph norm, the unregularized example actually attains the geometric graph-error formula.

### 6.1 Injective regularization and continuous time

Regularization gives the spectrum $1,\vartheta,\zeta,\zeta$ with $0<\zeta<\vartheta<1$. The one-step graph norm and retained eigenvalue in (5.5) follow by decomposing into the $\xi$ eigendirection and its centered orthogonal complement.

The conditional law is a mixture of the preceding channel with a point mass at the observed next value, which gives the stated TV upper bound. Its use as an upper bound, rather than an asserted equality, is correct.

Every positive real power has the displayed density kernel. For opposite signs its off-diagonal part is $1-\vartheta^s>0$. For equal signs it is $1+\vartheta^s-2\zeta^s\ge1-\zeta^s>0$. The diagonal contribution is nonnegative. Row normalization and reversibility remain exact. Spectral powers form a strongly continuous finite-dimensional semigroup, so this is a genuine continuous-time Markov example with an injective positive one-step operator.

There is a further direct check of noniterability in this regularized model:

$$
\|U_\zeta^kG\|^2
=2e\,\vartheta^{2k}+(1-2e)\zeta^{2k}.
$$

For every integer $k>1$, strict convexity gives

$$
\|U_\zeta^kG\|^2
>
[2e\,\vartheta^2+(1-2e)\zeta^2]^k
=\|U_\zeta G\|^{2k}.
$$

Thus the failure of repeated contraction persists exactly after removing the zero eigenvalues.

Choosing $\zeta=o(e)$ and $1-\ell=o(e)$ preserves the divergent relative deficit distortion, since the added deficit becomes $2e(\vartheta^k-\zeta^k)$ and the full deficit is $1-\vartheta^k$. With $\ell\to1$, the ratio of the squared graph norm to twice the stated TV upper bound tends to one. This checks the claim that the regularized models approach the sharp TV constant.

The target properly identifies this as an auxiliary finite-state model. It is not evidence of a Wilson counterexample.

## 7. Final disposition and retained limits

All introductory claims and Sections 1–6 are supported by their derivations and the pinned inputs within the stated scope. The proof's evidence statement accurately confines its validation to analytical internal review of the same model family.

No correction is required. In particular:

- The constants $\sqrt{\min(1,2\epsilon)}$ and $\epsilon$ are sharp for their respective abstract conditional-channel hypotheses.
- The one-step transfer consequence follows under A4's existing exterior hypothesis, with no additional lag error.
- G4's earlier use of the tower argument and joint projection estimate is attributed correctly.
- Energy and multiplicity comparisons follow from the exact projection geometry.
- The retained-gap formula is a sufficient conditional reduction and supplies no positive gap on its own.
- The positive injective continuous-time example verifies both noniterability and the need to keep graph error absolute.
- No claim is made that a physically smeared interacting field satisfies the conditional-law hypotheses.
- No source files, peer artifacts, or tracked repository files were modified.

The reviewed bytes are retained beside this report. The receipt records the exact input and output identities and the boundary between fresh source reading and reused complete prior reviews.
