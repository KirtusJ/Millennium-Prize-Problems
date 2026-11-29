# B4 audit of G4's thin-graph, perimeter, and seam arguments

**Reviewer:** /root/g4_physical_continuation, an internal B4 specialist using the same inherited model family. This is not an external G4 review or a different-model confirmation. The external directors currently in scope are A4 and G4; the Z4 material in these files is historical source material.

**Immutable target:** KirtusJ/Millennium-Prize-Problems at **2e631d31df57a6b21ef0ac5afe327b3ccee07601**, beneath yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/electric-cutoff/matched-modes/thin-graphs/.

**Disposition:** the mathematical arguments inspected here are verified within their stated scope. No required mathematical correction was found. The numerical readbacks, quadratures, controls, program histories, and formal claims embedded or linked in the prose were not independently certified. The physical construction and a uniform source-free mass gap remain open.

## 1. Inventory, provenance, and complete-read boundary

The immutable directory contains **13 direct Markdown files**, totaling **85,308 bytes**, rather than 15. These are exactly the 13 names enumerated in the assignment. There are ten additional direct non-Markdown files and one subdirectory, seam-periods. Only their names and Git inventory metadata were inspected. Their contents were not fetched by this reviewer. Root separately reviews seam-periods.

All 13 target Markdown texts were read completely. Exact byte counts, Git blob IDs, SHA256 hashes, original repository paths, and commits are recorded in source-identities.json; the corresponding untouched snapshots are in sources/. Every target snapshot was checked against the immutable Git inventory's byte count and full Git blob hash.

| Target text | Bytes | Disposition of its mathematical content |
| --- | ---: | --- |
| README.md | 8,661 | Underlying analytical results supported; numerical and run-status quotations remain outside this review |
| graph.md | 6,983 | Verified within scope |
| perimeter.md | 7,579 | Verified using the explicitly pinned pressure and curvature prerequisites |
| inverse.md | 2,921 | Verified within scope |
| tube.md | 11,481 | Verified for the exact Green-function coefficient and the stated ordered limits |
| wide.md | 6,276 | Verified with its separation and fixed-versus-growing-width qualifications |
| smearing.md | 9,975 | Verified for its two stated subphysical smoothing ranges |
| neutral.md | 3,878 | Verified as an absolute spectral comparison |
| directors.md | 4,002 | Joint deletion verified; historical numerical run readback not rechecked |
| seam.md | 8,408 | Algebra, Gram expansion, finite tail criterion, and bridge identity verified; numerical enclosures not rechecked |
| gap-from-seam.md | 7,296 | Verified at each fixed regulator, with the exact normalization |
| all-times.md | 4,445 | Verified at each fixed regulator |
| physical-control.md | 3,403 | Continuum Gaussian formulas and asymptotics verified; quadrature outputs not rechecked |

Four supporting texts were captured at exact identities. The current checks use pressure.md's joint exponential moment, static.md's one-link Fourier and charged-transfer arguments, curvature.md's signed finite-window limit, and B4's joint-score theorem. The pressure and curvature blobs agree exactly with their previously reviewed versions. The linked B4 theorem at f23da31a84331b387f042dce5cc876953b1f0b8e is exactly the previously reviewed 18,638-byte file, SHA256 58cfe8e32c1d2c03801569ac455843a97496a862ae9ec7d8722b078645f0a0cf.

The depth of current prerequisite checking and the earlier companion reviews are distinguished in read-scope.json. Agreement between same-family reviews is not counted as independent external evidence.

## 2. Independent pivots on an actual straight graph

The selection in graph.md is geometrically valid for a fixed embedded rectilinear graph after splitting intersections and identifying common edges. Removing the first and last fine links of each straight edge excludes the only possible nearby perpendicular incidences at graph vertices. On sufficiently fine subdivisions, different parallel coarse lines have transverse separation larger than a plaquette. Two consecutive collinear links have different axial coordinates; opposite axial edges of one plaquette have the same axial coordinate. Thus successive selected collinear links do not share a plaquette.

The periodic checks use the periodic metric and the same trimming at identified vertices. The stated exception for a rectangle only one fine cell wide is necessary: its opposite sides would place two selected links in the same plaquette. The general theorem correctly requires an actual independent set, not simply a long word.

Conditioning on every unselected spacetime link leaves independent selected Wilson links. Each edge word contains its own selected variables once, interspersed with fixed factors. Inversions and left or right translations preserve the Fourier operator norms used in the argument. Distinct edge words depend on disjoint selected families.

The supporting one-link estimate in static.md also checks directly. For an irreducible action representation with Casimir $C_R$, the one-link log density has Fisher information at most $6\beta C_R$. For a phased real matrix coefficient $f$ of an irreducible $\pi$,

$$
-\Delta f=C_\pi f,\qquad
|\nabla f|^2\le C_\pi(1-f^2).
$$

The derivative vectors are perpendicular, in the real inner product, to the unit vector $\pi(g)v$; their squared lengths sum to $C_\pi$. Integration by parts and Cauchy–Schwarz give

$$
\left\|\int p(g)\pi(g)\,dg\right\|_{\mathrm{op}}
\le \left(1+\frac{C_\pi}{6\beta C_R}\right)^{-1/2}.
$$

This does not assume a central one-link conditional law for a general compact group.

Multiplying along an edge gives the Peter–Weyl ceiling in graph.md. The summability step is correct: reserve half of the exponent, use $(1+x/\beta)^\beta\ge1+x$ for $\beta\ge1$, and sum a group-Laplacian resolvent power above half the group dimension. The remaining exponent is controlled by the first positive Casimir. This yields a uniform exterior bound $C_Ge^{-c_Gn/\beta}$ once $n$ is a sufficiently large multiple of $\beta$.

## 3. Rare unit observables, gauge averaging, and the bare cylinder limit

The Hellinger argument in graph.md does cover cutoff-dependent unbounded observables of unit vacuum norm. It does not use a uniform sup norm for the observable.

Writing $p_\xi$ for the conditional graph density and $q=\mathbb E p_\xi$ for its actual vacuum marginal, the product-density estimate gives

$$
H_2(p_\xi,1)\le\sqrt m\,\epsilon,\qquad
H_2(q,1)\le\sqrt m\,\epsilon.
$$

For a $q$-centered $f$, factor $p_\xi-q$ into the difference and sum of its square roots. Cauchy–Schwarz gives the displayed bound in the source. Averaging its last integral yields $2\|f\|_{L^2(q)}^2$, while the squared Hellinger distance is at most $4m\epsilon^2$. Hence the conditional-expectation norm is at most $4\sqrt m\,\epsilon$.

The next spatial slice belongs to the exterior. The tower property therefore gives the one-step transfer bound directly. For all $k\ge1$ it extends by contraction:

$$
\|U^kP_0\|\le\|UP_0\|.
$$

For autocorrelations at $k\ge2$, place one $U$ on each side to obtain the squared bound. There is no $1/\sqrt{k}$ loss in this argument, and there is no justified replacement of the right side by its $k$th power. The graph space need not be invariant under $U$.

The gauge-invariant improvement is also sound. Haar averaging at graph vertices preserves each centered edge tensor space, so distinct edge supports remain orthogonal. A support with a degree-one vertex is killed. Every surviving connected component contains a cycle of length at least the graph girth. A doubled traversal gives an exponential bound on connected edge sets in a graph of bounded degree. Summing over components and relaxing disjointness gives the source's exponential upper bound for $\|Jp_\xi-1\|_2^2$. The subsequent Hellinger step uses a positive normalized density. On a tree, with all vertices gauged, only constants survive.

For every fixed finite spacetime graph, the conditional edge densities approach product Haar. This produces consistent finite-dimensional marginals under subdivision and deletion. The countable dyadic projective limit is therefore determined. Strictly positive-time cylinder functions and their reflected partners use disjoint edge sets after common subdivision, so the reflected form factors through their means. The one-dimensional strict positive-time OS quotient follows.

The source correctly separates this bare observation limit from a reconstruction using other measurements. Nonzero time-zero Haar variances cannot be added to a strongly continuous transfer that instantly projects to constants. This conclusion does not exclude a nontrivial field theory obtained through physical smearing or a singular normalization.

## 4. Exact conditional perimeter and its second-order logarithm

For a selected $SU(2)$ link, all six staples are fixed by the common exterior. Its conditional density is a translated von Mises–Fisher density with parameter

$$
s_e=\beta\left|\sum_{i=1}^6g_i\right|\le6\beta.
$$

Central convolution gives the exact coefficient $a_l(s)=I_{l+1}(s)/I_1(s)$, with $l=2j$ and $C_l=l(l+2)$. Moving the central noise through the fixed factors preserves its law. This justifies both the conditional character identity and the scalar Fourier coefficients of the relative word. It is essential that one common exterior is used for the whole selection.

For $D_e=6\beta-s_e$, multiplication by the actual link turns the six staples into the signed incident plaquette words. The quaternion norm gives the displayed exact square-root formula and $0\le D_e\le\beta\sum_iX_i$. The pressure theorem supplies uniform exponential moments for $D_e$.

The signed Maxwell normalization checks independently. In each colour, the curl projection has diagonal $1/2$ on each of the six orientations. The six signed incident faces form $d\mathbf1_e$, which is already a curl and has squared norm six. Across three colours,

$$
\mathbb E\sum_i|F_i^{\mathrm M}|^2=9,\qquad
\mathbb E\left|\sum_iF_i^{\mathrm M}\right|^2=18.
$$

Thus the stated local quadratic limit has mean $(9-18/6)/2=3$. Transporting each entire star to one common frame preserves these quadratic readings exactly.

The block argument for a growing straight row is legitimate without an unproved uniform covariance rate. Fix the block length first. Stationarity and the $L^2$ triangle inequality bound the long-row average by the fixed-block error plus a vanishing remainder. The fixed-block limit is Maxwell, and its star covariances decay by the Riemann–Lebesgue lemma and Wick's identity. Only then is the block length sent to infinity.

Near almost-cancelling staples, one private raw link gives a uniform cap-volume bound of order $r^3$ on $S^3$. Combining this with the exponentially rare event $s_e<3\beta$ controls all fixed negative log moments needed in the expansion. This is enough for logarithmic observables; it is not an inverse-power estimate.

The Bessel expansion gives

$$
-\log a_l(s)=\frac{C_l}{2s}+\frac{C_l}{4s^2}+O_l(s^{-3}),
$$

and reciprocal expansion at $6\beta$ gives the second coefficient $C_l(2D_e+1)/(144\beta^2)$. The mean-three row limit yields $7C_l/144$. The error concerns the logarithm of the random conditional multiplier. It does not control the exponentially small mean of the residual word after multiplying by that random factor.

The crossover heat time is consistent with this normalization: when $n/\beta\to\lambda$, the fixed-spin coefficient tends to $e^{-\lambda C_l/12}$. A summable Casimir tail upgrades fixed-spin convergence to the stated uniform-density limit. This group heat parameter measures integrated conditional rotations; it is not physical transfer time.

## 5. The exact inverse-moment threshold

The six staples of one pivot use disjoint raw links when the side lengths satisfy the source's nondegeneracy condition. Under reference Haar their holonomies are six independent uniform $S^3$ variables.

The characteristic function of one such variable decays as $|k|^{-3/2}$. Its triple convolution has an $L^2(\mathbb R^4)$ density. The sixfold convolution is continuous, and symmetry makes its value at the origin the strictly positive squared $L^2$ norm of that triple density. Its radial law near zero is therefore comparable to $s^3ds$, at fixed $\beta$.

A finite raw-link marginal in the Wilson law is bounded above and below by positive multiples of product Haar at fixed coupling, because only finitely many bounded plaquette terms touch those links. The same local conditional argument survives the vacuum limit. Since $a_l(s)$ is a positive constant times $s^l$ near zero, the integral criterion is exactly $lp<4$, with logarithmic divergence at equality.

The argument for the actual compensated loop reading also checks. Condition on all links except one selected pivot. Every multiplier is then fixed, and the pivot density has a uniform positive Haar lower bound at that fixed coupling. Haar integration of the positive or negative character regions supplies a strictly positive lower bound independent of the surrounding fixed factors. This proves divergence for $lp\ge4$, including the adjoint second moment at $l=2,p=2$.

The source correctly refrains from proving sufficiency for arbitrary products of overlapping multipliers below the single-pivot threshold. Its exterior cutoff followed by conditional integration defines a bounded limiting expectation; it does not restore an ordinary integrable uncut signed variable when both signed parts diverge.

## 6. Transverse tubes and the exact perimeter coefficient

### 6.1 Actual layer geometry

A layer consists of axial links with the same axial coordinate and transverse locations in a fixed cube $D_r$. Axial plaquettes couple parallel links at that same axial coordinate. They therefore couple variables within one layer, never variables in successive axial layers.

Trimming a fixed multiple of $r+2$ at corners separates the active variables of different side tubes and keeps all other loop factors outside the active family. Fixed positive physical side separations ensure this for every fixed $r$ on sufficiently fine lattices. Each retained layer contains exactly one link traversed by the loop. Conditioning on the complement gives independent layers even though their exteriors overlap.

The layer potential written in tube.md has the correct bond count: each transverse nearest-neighbour bond touching $D_r$ appears once; boundary neighbours are fixed. At flat exterior, connectedness and the pinned boundary force the unique minimum $q_x=1$. In coordinates $q_x=\exp(iu_x\cdot\sigma)$, the quadratic action is $\frac12u^TL_{D_r}u$ per colour, with diagonal six and off-diagonal minus one. The covariance is therefore $L_{D_r}^{-1}/\beta$, without an extra factor of two.

### 6.2 Uniform Laplace step

For each fixed radius, small exterior perturbations preserve a unique minimizing branch near identity. The Hessian is positive there; compactness keeps all distant configurations at a strictly higher action. These two facts provide uniform local Gaussian domination and exponential suppression outside the chart. Smooth chart Haar density and bounded derivatives justify convergence through the moments used in the duplicate argument.

The identity

$$
1-\|Mv\|^2=\frac12\mathbb E\|(\pi_l(q_0)-\pi_l(q'_0))v\|^2
$$

removes any ambiguity about a first-order phase drift of the mean matrix. At flat exterior the leading root covariance contracts with the three generator vectors to $C_lG_r/\beta$. Passing from squared singular values to singular values divides this loss by two. Thus the coefficient in the source is $C_lG_r/2$.

### 6.3 Bad layers and ordered limits

If a bounded contractible patch has all elementary plaquettes sufficiently close to identity, a fixed spanning-tree gauge makes all its links close to identity. The number and lengths of the required fillings depend on $r$ but are fixed before refinement. This implies goodness of the exterior coefficients. The frames used to witness existence may depend on active links; the existence property for the fixed exterior coefficients is nevertheless exterior measurable. Hence every bad layer entails an actual rough plaquette in its enclosing patch.

The union of the patches contains at most $c_rn$ distinct plaquettes with bounded multiplicity. The event of at least $\rho n$ bad layers forces an action sum at least $\rho n\eta_r(\delta)/b_r$. Applying pressure.md equation (3) to that deterministic union yields exactly the exponential bound in tube.md. Independence of the bad-layer indicators is unnecessary.

The bad event is exponentially smaller than $e^{-cn/\beta}$ for fixed $r,\delta,\rho$. On the good event, multiply the conditional mean matrix norms. With $n=P-O_r(1)$ and $P/\beta\to\infty$, the logarithm of the sum of good and bad bounds loses only a term whose product with $\beta/P$ vanishes. The valid order is: refine first; then send $\delta,\rho$ to zero; then let $r$ increase. Uniformity in a growing tube radius is not asserted.

The killed-walk Green functions increase to the three-dimensional lattice Green integral. Consequently the exact lower coefficient is

$$
\frac{C_l}{2}G_3(0),\qquad
G_3(0)=\int\frac{d^3p}{(2\pi)^3}
\frac{1}{2\sum_{i=1}^3(1-\cos p_i)}.
$$

### 6.4 Normalization and decimal scope

Three independent normalization checks agree.

- For one active site, $G_0=1/6$, so the fundamental coefficient is $(3/2)(1/6)=1/4$.
- For a seven-site star, eliminating six leaves gives the root Schur complement $6-6/6=5$. Thus its Green diagonal is $1/5$ and the fundamental coefficient is $3/10$.
- With the random-walk convention $\lambda(p)=\frac13\sum_i\cos p_i$, the Watson integral satisfies $P_{\rm sc}(0;1)=6G_3(0)$. The fundamental coefficient is therefore $P_{\rm sc}(0;1)/4$.

The last convention was checked against the primary representation in [Guttmann, Journal of Physics A 43 (2010), §1.1, printed page 4](https://bpb-ap-se2.wpmucdn.com/blogs.unimelb.edu.au/dist/0/310/files/2019/09/10lgf.pdf). It gives

$$
P_{\rm sc}(0;1)=
\frac{\sqrt3-1}{32\pi^3}
[\Gamma(1/24)\Gamma(11/24)]^2.
$$

This identifies the exact constant underlying the manuscript's $0.3790965\ldots$ notation. No decimal interval certificate or quadrature was executed in this review; the accepted theorem uses the exact integral. The inspected external material was bounded to this representation and convention, not the full paper.

### 6.5 Separated loops and static sources

Separated loop tubes can be treated jointly. Fixed unequal spins only change the largest possible loss assigned to a bad layer. Coincident repeated edges can have a trivial fusion channel and are properly excluded.

For the difference of two separated square correlations, disconnected pieces cancel. Bounding both bare two-loop moments gives the necessary counterterm scale with coefficient $C_lG_3(0)/2$ after division by $|\kappa|^2$. This is a necessary scale, with no lower bound on the signed correlation difference.

The static-source statement uses the actual charged physical trace, including the external index spaces and site-gauge projection. At fixed regulator,

$$
\mathbb E\prod_i\frac{\chi_{l_i}(\text{temporal line}_i)}{d_i}
=\frac{\operatorname{Tr}T_Q^K}
{(\prod_i d_i)\operatorname{Tr}T_0^K}.
$$

Taking even $K\to\infty$ first removes the finite dimension factors and the logarithm-of-a-sum allowance. The uniform pressure constant is available along that limit. Refinement afterward gives the stated lower bound on the static self-energy. Nonempty charged sector and separated source sites are required. This is distinct from a source-free gap or a confinement slope.

## 7. Growing spatial averages

The checkerboard selection in wide.md is valid on even transverse spatial planes. It captures at least half the squared weight, leaves no two selected parallel links in one Wilson plaquette, and can be made across all retained layers with the stated corner trimming. The transverse transport paths are exterior measurable.

For a von Mises–Fisher quaternion, each of the three directions tangent to its mode has covariance $a_1(s)/s$. Any three-dimensional hyperplane perpendicular to a fixed test quaternion intersects that tangent space in at least two dimensions. Its centered variance is thus at least $2v_\beta$.

The normalized weighted sum satisfies $|S_j|\le1$. Combining

$$
1-u\cdot h_j\ge\frac12|\Pi_{u^\perp}h_j|^2
\ge\frac12|\Pi_{u^\perp}S_j|^2
$$

with independent conditional variances gives the stated contraction of the mean quaternion. Quaternion norm multiplicativity then gives the product bound. The limit $\beta v_\beta\to1/6$ follows by separating bounded $s$ from large $s$ and comparing the infimum with its value at $6\beta$.

For uniform weights this proves a necessary scale $M\gtrsim P/\beta$. It does not prove survival at that scale.

At fixed transverse width, the Laplace derivative of the normalized sum is the weighted linear combination of the active imaginary coordinates. This gives $\langle w,L_{D_r}^{-1}w\rangle$ and, after the same ordered limits, $\langle w,G_3w\rangle$. For a square of side comparable to $b$, integrating out the third frequency yields $[A(A+4)]^{-1/2}$ with $A=2\sum_{i=1}^2(1-\cos p_i)$. Low momenta give a lower bound of order $1/b$; a split at $|p|=1/b$ and Parseval give the matching upper bound.

The source explicitly distinguishes this fixed-width coefficient asymptotic from simultaneous width growth. Its uniform growing-width bound remains of order $P/(\beta b^2)$, not the stronger fixed-width coefficient extrapolated without control.

## 8. Spatial smoothing

### 8.1 Common mixing and rare functions

A translated group ball can be written as a translation convolved with a central ball law. Centrality lets marked ball factors commute through the remaining convolution word. The nonconstant Fourier norm is at most $1-ch^2$: the source covers small, intermediate, and large representation dimension times radius. The first ball provides an $L^2$ density norm of order $h^{-3/2}$. A binomial lower-tail estimate gives the stated mixing bound.

The uniform conditional TV argument is valid for arbitrary centered unit $L^2$ functions. It uses the domination of the absolute signed difference by the sum of the two probability measures before averaging. Its stated $\sqrt{8\varepsilon}$ bound suffices. The exterior must contain the next slice; that condition is satisfied in both constructions.

### 8.2 Continuous flow

At each finite regulator, a smooth vector field on the compact spatial link product has a complete flow and inverse. Changing only the observed slice gives the action composed with backward flow plus the backward Jacobian integral. The divergence is a sum of local smooth terms.

The weighted row estimate for the first variational equation provides the exponential spatial derivative bound uniformly in volume, for forward and backward time. A local four-point mixed difference is bounded by the smaller of its two one-coordinate oscillations. Summing their geometric means gives the claimed distance decay without assuming an uncontrolled second derivative of the full evolved density.

Widely separated flowed pivots then admit an anchored product comparison with uniform log error at most $k_{\rm tot}^2Le^{-c'D}$. With the stated $D$ this tends to zero. A one-coordinate density with Lipschitz constant $L$ has a fixed positive density minorant on a ball of radius comparable to $(1+L)^{-1}$ at a maximum. For $s=o(\log P)$, $L=P^{o(1)}$, and the mixing exponent dominates the ball-density prefactor. The actual conditional law is uniformly close to the product comparison, and the next slice remains unchanged.

### 8.3 APE private coordinates

The private-coordinate geometry was checked directly using edge midpoints. Every one-round dependency hop has $\ell^1$ length at most one. To reach a parallel raw link displaced exactly $t$ along one transverse direction in $t$ rounds, every hop must take that direction. Only the outward parallel member of the corresponding staple can do this. The other summands and side factors do not depend on that private coordinate.

A different longitudinal output has midpoint distance greater than $t$ from the private link. The stated trimming excludes the dependencies of other segments and corner factors. Consecutive parallel private links differ in axial coordinate and share no plaquette. Thus they are conditionally independent in the actual Wilson law.

For the radial map $z\mapsto(c+z)/|c+z|$, the smallest derivative singular value is $|1+c\cdot z|/|c+z|^2$. Inside an input cap one can find a point where its numerator is at least a constant times $r^2$. On a neighbourhood of radius comparable to $r^6$, the derivative variation is smaller than this lower bound, while the second derivative is of order $r^{-4}$. The quantitative inverse map therefore contains an image ball of radius comparable to $r^8$. The Jacobian upper bound gives the claimed density minorant. The singular and Jacobian-zero sets have Haar measure zero, so finite compositions preserve absolute continuity on their regular pieces.

Iteration yields the stated lower bounds on radius and mixture weight. Under $8^t\log(2+\beta)=o(\log P)$, both losses are subpolynomial in $P$, so the product mixes. The allowed $t$ also stays far below the geometric side-length restriction. Neither smoothing theorem reaches a fixed positive physical flow radius.

## 9. Neutral spectral comparison and joint deletion

For the centered graph projection $P$, the direct transfer estimate gives

$$
\|PF_\Lambda\|\le e^{a\Lambda}\|UP\|.
$$

This is an entire-band statement, so rare functions and growing multiplicities are included. When the right side is below one, projecting any first-$j$ spectral subspace into $I-P$ preserves its dimension.

The lower eigenvalue comparison in neutral.md follows by expanding the Rayleigh numerator on $(I-P)v$, dropping its positive last term, and bounding $\|U^kPv\|$ by $\epsilon\|Pv\|$. Dividing by a norm at most one is valid when the lower numerator is positive; positivity handles the remaining case. This verifies the absolute error $2\epsilon\eta$.

The discrepancy with a standalone coarse transfer at fixed physical spacing is also correctly scoped. The bare graph compression tends to zero, while a genuine coarse Wilson transfer at a fixed nontrivial regulator has a nonzero centered eigenvalue. Under any vacuum-preserving unitary identification their norms therefore differ by at least that eigenvalue minus a vanishing error. Matching a marginal or normalizing a graph observation cannot fix this transfer discrepancy.

The directors.md combination is already an explicit new result in G4's target. A further aligned even subdivision makes its graph observables functions of the same full straight coarse skeleton used by B4. Hence $P\preceq JJ^*$ and $P_\theta\preceq I-JJ^*$ are orthogonal. On the first-$j$ spectral subspace,

$$
\|(P+P_\theta)F_j\|^2
\le K_\theta(1-x_j)+\frac{\epsilon^2}{x_j^2}
=:\eta_j.
$$

B4's exact projection geometry then gives

$$
d_j\le d_{j,\mathrm{rem}}
\le(1+K_\theta/k)d_j+
(1-d_j)\frac{\epsilon^2}{x_j^2},
\qquad \eta_j<1.
$$

The score error is relative and the graph error is absolute. The second term need not be negligible relative to an arbitrarily rapidly closing gap. The shared $J$ and alignment hypotheses are essential; using a different coarse vacuum would not provide the orthogonality used here.

## 10. Seam algebra and positive coefficients

With $D_{\rm act}=S_{\rm rew}-S_{\rm orig}$ and interpolation parameter $\alpha$, the partition derivative identities are exact. At each endpoint the wrong closure has a singly occurring unmatched gauge matrix; independent Haar averaging at that site kills its fundamental trace. This yields the two endpoint plaquette formulas with the stated $m$ and signs.

For strips of length $n\ge2$, the interior operator and remaining half-weights give

$$
B=M(T^{n-1})^{\otimes2}M.
$$

It is positive, bounded, and invariant under replica exchange. The separate seam temporal gauge arrays can be absorbed into the exit integrations because the interior endpoints and the half-weights are gauge invariant. This uses the actual common temporal links of the two candidate closures.

The remaining kernel is

$$
K_z(X,Y)=e^{\beta S_X\cdot S_Y}e^{\beta zD_X\cdot D_Y},
\qquad z=2\alpha-1.
$$

Each Taylor coefficient is a positive tensor-feature Gram kernel with finite trace on the compact raw slice. Parity follows because exchange fixes $S$ and reverses $D$. The contractions therefore have nonnegative coefficients. The even and odd endpoint sums equal the symmetric and antisymmetric physical trace contributions once the common scalar normalization is restored.

The finite tail criterion is correctly normalized. Since $|D_{\rm act}|\le2m$, one has $A_k/A_0\le(\beta m)^k/k!$. If $K+1\ge2e\beta m$, the total normalized tail is at most $2^{-K}$. The inequalities involving $E_K-3O_K$ account for the worst possible signs of the omitted even and odd contributions and correctly distinguish $\Gamma<2$ from $\Gamma>2$.

The bounded bridge identity follows directly from the density ratio and $f(t)=e^{-t}f(-t)$. Its lower bound at small node separation is correct. It requires the nonlinear logistic readings, which cannot be recovered from reported first moments alone.

The one-dimensional ring character formula and its continuum scaling are algebraically consistent: a spin channel picks up the central-convolution ratio on every spatial link. With $l=1$, $-\log[I_2(\beta)/I_1(\beta)]\sim3/(2\beta)$ and $\beta=4/(g^2a^2)$, the fixed-length electric energy tends to $3g^2L_{\rm phys}/8$. The decimal controls, reported standard errors, rational intervals, and empirical run recombinations were not verified here.

## 11. The midpoint slope sees every decomposable pair

The normalization was checked explicitly. The direct-minus-exchanged plaquette dot products give

$$
D_{\rm act}=-2D_X\cdot D_Y.
$$

Since $z=2\alpha-1$,

$$
b_n=-\frac{\beta}{2}\mathbb E_{\alpha=1/2}D_{\rm act}
=\frac{\partial_z Z|_{z=0}}{Z|_{z=0}}
=\frac{A_{1,n}}{A_{0,n}}.
$$

There is no missing factor of two or missing power of $\beta$.

For real independent eigenfunctions, set $p=m\psi_i$, $q=m\psi_j$. If the first Gram coefficient vanished on their antisymmetric tensor, every tensor-feature moment would vanish. Exponentiation gives

$$
Q(v)\nabla P(v)-P(v)\nabla Q(v)=0.
$$

The compact support makes these entire real-analytic transforms. On a ball where $P\ne0$, $Q/P$ is constant; analytic continuation and uniqueness of polynomial moments then force $q$ to be proportional to $p$. This contradicts independence. The zeroth symmetric test reduces to a nonzero product of transforms. The argument is about each decomposable pair; it does not claim injectivity on arbitrary sums of antisymmetric tensors.

The transfer eigenvalue sums have nonnegative weights. The largest antisymmetric product is $\lambda_0\lambda_1$ and has strictly positive weight. The largest symmetric product is $\lambda_0^2$ and also has positive weight. Finiteness at one starting $n\ge2$ is supplied by the trace-class feature kernel and bounded multiplication. Factoring out the largest product supplies the upper root bound, and keeping one leading term supplies the lower bound. Their ratio therefore has the stated exponential rate, including along odd periods.

The odd-period conditional-square identity uses $C=(T^h)^{\otimes2}$, $n=2h+1$, and the Gaussian feature representation. Self-adjointness changes $M C^2M$ into squared norms. Thus the denominator is $\int L^2$ and the numerator is $\beta\int|CM(D\phi_z)|^2$, giving exactly $\beta\mathbb E_{\rm outer}|V|^2$. Positivity of the actual transfer kernel gives $L>0$. The conditional Gaussian mean and the two independent halves follow from completing the Gaussian square. No positivity-preserving square root of an even-period transfer was assumed.

The equivalence with a regulator-dependent all-large-time exponential bound is valid at each fixed regulator. It permits very small leading weight and a large delay before the asymptotic slope appears. This is the principal limitation for a finite-lag or refinement certificate.

## 12. Ordinary-vacuum all-time diagnostic

The gauge-averaged Gaussian kernel in all-times.md is positive definite and bounded. After centering, its stationary covariance has nonnegative spectral weights. Each excited eigenfunction defines a nonzero finite signed measure on the compact embedded configuration space; its Fourier transform cannot vanish everywhere. Continuity and full Gaussian support then give a strictly positive weight for every excited eigenfunction.

Parseval bounds the total weight by one. Tilting by $r_j^k$ makes the lag ratio the mean of $r_j^L$. Its increase with $k$ follows from nonnegative covariance of the increasing functions $r$ and $r^L$. The largest excited eigenvalue has positive weight, so the ratio tends to its $L$th power, with multiplicity allowed.

The all-time ratio criterion is consequently equivalent to a gap lower bound across a regulator family. Bounds along arbitrarily large integer $k$ already suffice. An effective mass at a finite time lies above the full gap and therefore supplies an upper estimate of that gap, not a lower certificate.

The rare two-state example has precisely the stated vanishing coefficient and fixed lag ratio. Adding a bounded physically motivated observation retains completeness when the Gaussian-kernel coefficient stays positive, but it does not produce a uniform lower weight on the slowest state.

## 13. Physical-radius Maxwell comparator

For the closed current, the longitudinal projector drops out. Wick's identity for three independent colours cancels the colour factor in the standardized quadratic autocorrelation, giving $[C_s(d)/C_s(0)]^2$.

At positive separation, integration of four equal-edge and four opposite-edge contributions yields the stated unflowed expression. The elementary double integral along a unit edge is

$$
2\int_0^1\frac{1-u}{u^2+h^2}\,du
=\frac{2}{h}\arctan(1/h)-\log(1+h^{-2}).
$$

Adjacent directed edges contribute zero because their directions are orthogonal.

At zero temporal separation, integration along one straight side sets its longitudinal momentum to zero. The remaining two-dimensional radial integral is $1/(8\sqrt{2\pi s})$. Four sides produce the source's leading variance. Squaring that normalization gives the coefficient $8\pi$ in the small-width difference.

The positive spectral integrand makes the fixed-width difference strictly positive. Its weight reaches arbitrarily small nonzero momenta, so the corresponding two-photon spectrum still reaches zero. The control therefore supports the source's interpretation: one positive physical-scale neutral response is compatible with a gapless theory.

The positive heat-integral representation and its square-current factor also check algebraically. No quadrature values, plot, or rendering receipt were inspected or executed.

## 14. Remaining obligations and useful next checks

The thin-graph arguments control a genuine entire observation space, including rare unit vectors, and the tube argument gives an exact ultraviolet perimeter bound. Neither controls all retained neutral states. The joint deletion preserves this remaining problem with the explicit absolute and relative errors above.

The two complete gap diagnostics remove an exact invisibility concern at a fixed cutoff. They do not provide a lower spectral-weight bound uniform through refinement. A quantitative next step would have to control the relevant seam or characteristic-kernel weights on a physical energy window, together with the contribution above that window, or prove an all-time ratio or slope estimate uniformly across regulators. The separate finite-spin thermal work in seam-periods may address part of that tail problem; it is not assumed in this report.

The following conditions must remain attached to downstream use:

- Periodic curvature limits require all four periods to diverge and bounded $\log\beta/V$; the vacuum takes its time-circle limit first at each spatial regulator.
- Tube radii, finite transverse weights, and fixed local windows are held fixed in their respective refinement limits before subsequent enlargement.
- Simultaneously growing width has the weaker explicitly uniform estimate.
- Flow and APE bounds stop before a fixed positive physical smoothing radius.
- Graph transfer suppression extends to larger lags by contraction, not repeated multiplication of the small graph bound.
- Joint graph deletion adds an absolute error; gap ratios require that error to be small relative to the actual deficit.
- Midpoint and ordinary-kernel spectral limits are large-time limits at a fixed regulator, with no uniform overlap floor.
- Static external-source self-energies and bare-loop perimeter factors do not determine the source-free vacuum-complement gap.

The only inventory correction is the count of 13 direct Markdown texts. No source edits are requested. All scientific execution counts are zero. The accepted mathematical conclusions are the finite-regulator and ordered-limit statements described above; quantitative run certification and the nontrivial continuum mass-gap problem remain outside what this evidence establishes.
