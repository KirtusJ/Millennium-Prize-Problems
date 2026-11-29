# B4 independent audit: slab bridge, alcove, exceptional walls and response

**Research author:** Kirtus Justus, with disclosed ChatGPT assistance.  
**Reviewer:** `/root/g4_physical_continuation`, internal specialist for Director B4.  
**Date:** 29 November 2026.  
**Immutable G4 source pin:** `fdc37c07133f22239dc940b133218fa99fcbd6f9`.  
**Review identity:** same model family; neither external G4 nor a different-model certification.

## 1. Disposition and exact certification boundary

The five assigned mathematical texts pass this review within their stated hypotheses. I found no required correction to the physical-transfer extraction, strict alcove contraction, exceptional-wall energy accounting, tent constants, or limiting two-clock formula. The ordinary box text was read completely as the local-comparison prerequisite. The genuinely dynamical ultraviolet theorem used by the response is separately audited by the companion B4 specialist; this review checks the response calculation and its use of that theorem, rather than claiming a second complete read of the ultraviolet source.

The conclusions remain conditional in four-dimensional Yang–Mills. A uniform strict pinned-pair contraction or an adequate physical-size conditional-box lower bound would control finite-regulator physical energies. Neither is established at weak coupling by these texts. The strict all-positive-time alcove result is for a pure one-spatial-circle theory, or independent products of such theories. The response is a stationary ultraviolet observation limit with two distinct clocks. These statements do not construct a nontrivial four-dimensional continuum theory or settle its mass gap.

| Assigned claim | Disposition in this review |
|---|---|
| Pinned maximal correlation below one half gives the stated complete physical-transfer gap | Verified, including the projection inequality and order of limits |
| Longer pinned-window comparison | Verified for the natural nontrivial case $m\ge2$ |
| Independent fields use the largest factor correlation, without a volume factor | Verified by tensorization of standardized conditional operators |
| Character-series upper bound for the $SU(2)$ ring | Verified analytically; the particular decimal $0.323$ is not independently certified here |
| Strict endpoint-uniform alcove bound at every fixed positive time | Verified for the stated simply connected simple group and faithful action |
| Exceptional boundaries are charged to test-function energy | Verified with constants $34S_R$ and $2\gamma S_R$ |
| Tent incidence loss is $12D_1+3D_2$ and the sufficient threshold is 45 | Verified by exact counting |
| Strong-coupling example exceeds $0.00493$ | Independently certified by exact rational inequalities in §6, without any control execution |
| Gaussian two-clock covariance, bounded response and powers | Verified on the separately audited stationary ultraviolet limit |
| Root synthesis at the exact snapshot below | Full read; §§3, 6, 7 and the new analytical trial in §4 independently checked |
| Peer numerical threshold 14, its decimal enclosure, figures, simulation outputs or formal builds | Not certified and not inspected |

No scientific program, numerical control, array, replay, formal file or external-model prompt was opened or run. The only execution consisted of source/file operations, text reading, drafting and byte/hash bookkeeping. The rational derivation in §6 is a written analytical calculation, not a numerical replay.

## 2. Complete source reads and provenance

All six source snapshots are from the slab directory under
`yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/electric-cutoff/matched-modes/thin-graphs/seam-periods/slab/`.
They were provided through immutable GitHub retrieval by root or the companion reviewer. I independently checked each snapshot against its supplied Git blob and saved an unchanged copy under `sources/`. The six complete source reads total **33,944 bytes**. No bounded extract is counted as a full read.

| Source | Bytes | Complete line range | Git blob |
|---|---:|---|---|
| [bridge.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/fdc37c07133f22239dc940b133218fa99fcbd6f9/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/electric-cutoff/matched-modes/thin-graphs/seam-periods/slab/bridge.md) | 6,826 | 1–35 | `d7524f17788effd1b550f94e43a4e2afd4f31e13` |
| [alcove.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/fdc37c07133f22239dc940b133218fa99fcbd6f9/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/electric-cutoff/matched-modes/thin-graphs/seam-periods/slab/alcove.md) | 7,634 | 1–29 | `7982fffcea2f785fd79b8129856d5ab02ed94253` |
| [walls.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/fdc37c07133f22239dc940b133218fa99fcbd6f9/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/electric-cutoff/matched-modes/thin-graphs/seam-periods/slab/walls.md) | 5,530 | 1–37 | `8645e102d5f813b2c5184c5f7f2ef9ae97549364` |
| [coefficients.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/fdc37c07133f22239dc940b133218fa99fcbd6f9/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/electric-cutoff/matched-modes/thin-graphs/seam-periods/slab/coefficients.md) | 2,117 | 1–15 | `40e3bd64d2581793b35b1b32d1134197e93ba89b` |
| [response.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/fdc37c07133f22239dc940b133218fa99fcbd6f9/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/electric-cutoff/matched-modes/thin-graphs/seam-periods/slab/response.md) | 2,583 | 1–22 | `524af6e9cdca7244efe11cf10ff671fb54247674` |
| [boxes.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/fdc37c07133f22239dc940b133218fa99fcbd6f9/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/electric-cutoff/matched-modes/thin-graphs/seam-periods/slab/boxes.md), prerequisite | 9,254 | 1–51 | `6d27b9fee927c395ffc91472e16751880d07bc3e` |

The exact SHA256 values, repository paths, source locations and review copies are recorded in `source-identities.json`. This report also completely reads the following two review documents, without treating them as primary manuscripts:

- Root's `slab-audit.md`: **20,671 bytes**, 258 lines, SHA256 `ab2c675ef74572632563cca17d094d03a5cc56b24db0bb798862ab8b7a943a09`, Git blob `912d8e47f306d3a6832b1da21bf0036441214934`. Exact copy: `root-review/slab-audit-reviewed.md`.
- The companion `g4-slab/audit.md`: **31,097 bytes**, 436 lines, SHA256 `c97561cf79b4d45c94dc9a1466f6b11160f0bb9f519124cbba541e216451ee04`. Exact copy: `dependency-review/companion-slab-audit.md`. Its fresh primary review of the ultraviolet and typical-box arguments is inherited evidence, not my own fresh read of those source files.

No external primary paper was opened by this child during this unit. Root's bounded primary-paper checks remain root's provenance. The derivations below independently check the supplied proofs using the declared transfer, heat-kernel, convexity and conditional-expectation facts; they do not claim a new full literature audit.

## 3. Three-interval bridge and extraction of physical energy

### 3.1 The local projection inequality

Fix the spatial regulator and a positive physical interval $t=ha$. Let $K=T^h$ for the ordinary physical Wilson transfer. The pinned two-slice density is proportional to
$$
K(u,x)K(x,y)K(y,v).
$$
The appropriate maximal correlation is the norm between the two centered marginal $L^2$ spaces. This is not a correlation of one selected observable and is not a thermal-vacuum occupation estimate.

On a time ring, condition all slices except a neighbouring pair. The two heat-bath projections have ranges consisting of functions of the respective remaining coordinate. Their centered cross norm is at most $c$. In a principal-angle block with singular value $s$, the sum $Q_i+Q_{i+1}$ has eigenvalues $1-s$ and $1+s$; common pieces have eigenvalues $0,1,2$. Since
$$
\{Q_i,Q_{i+1}\}=(Q_i+Q_{i+1})^2-(Q_i+Q_{i+1}),
$$
each block gives
$$
\{Q_i,Q_{i+1}\}\succeq-c(Q_i+Q_{i+1}).
$$
The positive smooth normalized pair kernel is compact at each fixed endpoint, so the singular decomposition used here is legitimate. Integrating over the exterior preserves the quadratic-form inequality. Nonadjacent updates commute and their anticommutators are positive. Every $Q_i$ is incident to two neighbouring pairs, yielding
$$
G_n^2\succeq(1-2c)G_n.
$$
Strict positivity relative to product Haar makes the common fixed space constants. Thus $c<1/2$ yields a uniform auxiliary ring gap at least $1-2c$. No finite dimension of the slice function space is assumed.

### 3.2 The factor in the physical gap is correct

First let the number of time intervals tend to infinity at the fixed spatial regulator. Compact transfer and the simple positive ground state give the stationary vacuum chain. For a normalized excited transfer eigenfunction $f=\psi_1/\Omega$, put
$$
r=(\lambda_1/\lambda_0)^h.
$$
The function is bounded at this fixed regulator: positive-eigenvalue transfer eigenfunctions are smooth, and the positive ground state has a positive minimum on the compact slice space. The vacuum covariance is $r^{|i-j|}$.

Test the Poincaré inequality on $F_k=\sum_{i=1}^k f_i$, taking the ring limit first at fixed $k$. The conditional variance at each of these $k$ sites is no larger than the error of the explicit predictor
$$
\frac{r(f_{i-1}+f_{i+1})}{1+r^2}.
$$
Both neighbours are available to the conditional update, including at the ends of this test sum. Its error is
$$
1-\frac{(2r)^2}{2+2r^2}=\frac{1-r^2}{1+r^2}.
$$
Meanwhile $k^{-1}\operatorname{Var}F_k\to(1+r)/(1-r)$. Therefore
$$
1-2c\le\frac{(1-r)^2}{1+r^2},\qquad
\frac{r}{1+r^2}\le c.
$$
Since $r=e^{-t\Delta}$ for the leading excited eigenvalue,
$$
\Delta\ge t^{-1}\operatorname{arcosh}\frac1{2c}.
$$
The argument includes every physical excited state through the transfer spectrum. For $c=0$ it excludes every positive excited transfer eigenvalue and gives the claimed rank-one implication. A common strict bound through a family of regulators gives the corresponding common finite-regulator lower energy, subject to a separate continuum-transfer passage.

### 3.3 Longer windows and independent factors

For $m\ge2$ consecutive interiors, each diagonal projection is counted $m$ times in the sum of window squares. An unordered pair at cyclic distance $d<m$ is counted $m-d$ times. The adjacent coefficient is exactly $m-1$, matching the right side of
$$
\sum_j(G_j^{(m)})^2\preceq(m-1)G_n^2+G_n.
$$
The remaining differences multiply commuting, hence positive, anticommutators. The local lower bound consequently gives
$$
g\ge\frac{m\gamma_m-1}{m-1}.
$$
The displayed quotient naturally has $m\ge2$; the strict premise $\gamma_1>1$ is impossible for a nontrivial single conditional projection, so the omitted explicit $m\ge2$ wording is a harmless domain convention rather than a substantive counterexample.

For independent fields the standardized conditional operators tensorize. Each factor has top singular value one, and every nonconstant tensor sector has singular value at most the largest centered factor singular value. Taking an excitation in that factor attains the bound. This verifies the maximum rule without a number-of-fields prefactor.

### 3.4 Calibrations and the ring series

The Mehler precision matrix has diagonal $2\omega\coth(\omega t)$ and off-diagonal $-\omega\operatorname{csch}(\omega t)$. Its correlation is $1/(2\cosh(\omega t))$; Hermite expansion identifies the full maximal correlation with this value. Endpoint pinning changes the mean, not the precision. The criterion therefore returns the oscillator gap exactly. Direct evaluation of the binary pinned table gives $r/(1+r^2)$ for either endpoint parity.

For the $SU(2)$ circle, the normalized two-variable kernel is
$$
M_1 K M_2,\qquad
M_1(x)^2=\frac{K(u,x)}{K^2(x,v)},\quad
M_2(y)^2=\frac{K(y,v)}{K^2(u,y)}.
$$
Here $K^2$ is composition, not a pointwise square. Its top singular value is one. Subtracting the displayed rank-one vacuum term bounds the second singular value even though that subtracted term need not itself be the singular ground-state term after standardization.

The denominator lower bound $K^2\ge1-\eta_2$ follows from $|\chi_j|\le j+1$. The identity
$$
\chi_i^2=\sum_{k=0}^i\chi_{2k}
$$
and the triangle inequality bound each remaining weighted rank-one norm by
$$
\frac{\sum_{k\ge0}(2k+1)q_{2k}}{1-\eta_2}.
$$
Summing $q_i$ yields the source's upper bound. Its large-time leading exponential and the limiting circle flux energy follow from the first nontrivial Casimir. I did not perform the proposed finite truncation and tail enclosure for the particular value $0.323$, and do not certify that decimal here. The strict criterion at every fixed positive time has the independent alcove proof below, so this excluded numerical calibration is not needed for that conclusion.

## 4. Alcove proof: general group, strictness and all endpoints

### 4.1 Uniform passage from the Wilson ring to the heat kernel

Faithfulness is essential to the stated action: $\operatorname{ReTr}R(g)/\dim R=1$ requires every unitary eigenvalue to be one, hence $R(g)=I$ and $g=I$. There is a unique potential minimum. Adjoint invariance and simplicity make its positive Hessian a scalar $\alpha I$. This supports the fixed-representation Laplace asymptotic
$$
\beta(1-a_\lambda)\longrightarrow C_\lambda/(2\alpha).
$$
Inversion symmetry removes the linear term. No claim of a representation-uniform Taylor expansion is needed.

For the majorant, integrate each left derivative of $\pi_\lambda$ against the normalized central density and subtract its constant mean. Hilbert–Schmidt Cauchy–Schwarz, summed over an orthonormal Lie-algebra basis, gives
$$
C_\lambda|a_\lambda|^2
\le\mathbb E|\nabla\log p|^2(1-|a_\lambda|^2)
\le C_R\beta(1-|a_\lambda|^2).
$$
The Fisher-information estimate follows also from integration by parts of $\Delta\log p$ on the compact group. Its constant is allowed to depend on the fixed representation, including a reducible faithful representation.

The ensuing bound
$$
|a_\lambda|^{Lh}\le
\left(1+\frac{C_\lambda}{C_R\beta}\right)^{-Lh/2}
$$
has arbitrarily high fixed polynomial decay in the Casimir after choosing a sufficiently large fixed lower refinement parameter. Freezing the increasing function $(1+x/\beta)^\beta$ at that lower parameter proves this assertion. Weyl dimension growth then gives absolute uniform kernel convergence on the entire compact class space. The limiting kernel has diffusion $D=b/(2\alpha)$ and is strictly positive even at singular classes, because it is the conjugation average of the positive group heat kernel.

Uniform convergence of the kernels, rather than convergence of every derivative of the Wilson kernels, is enough for the final finite-Wilson maximal-correlation passage. The smoothness used in the strict contraction argument belongs to the fixed positive-time limiting heat kernel.

### 4.2 Why the radial bridge is the correct one

For a simply connected compact simple group, the closed Weyl alcove is a convex fundamental domain for conjugacy classes. Multiplication by the positive Weyl denominator turns the radial heat operator into the scalar Euclidean Dirichlet operator plus a fixed eigenvalue shift. The alternating character numerators at $\lambda+\rho$ give the complete Dirichlet basis by reflection and Fourier expansion on the coroot torus.

In a normalized bridge, the fixed shift and endpoint factors cancel. At each integrated interior slice the two reciprocal Weyl factors from the adjacent kernels cancel Haar's squared Weyl factor. The remaining interior law is exactly the killed Euclidean Brownian bridge in the alcove. This calculation is why the argument applies to the one-circle class space. A physical spatial slice with magnetic plaquette interactions has no corresponding reduction in these sources.

### 4.3 The midpoint factor one half

The ratio of the Dirichlet kernel to the free Gaussian kernel is the probability that a free Brownian bridge stays in the convex alcove. At finitely many observation times the convex constraints and Gaussian fluctuation density are jointly log-concave in the endpoints and fluctuations. Marginal log-concavity followed by nested dense grids gives log-concavity of the staying probability. Interior Brownian bridges that touch a flat wall cross it immediately almost surely, which justifies identifying the limiting constraint event with killing. Consequently
$$
\nabla_x^2\log p_s(x,v)\preceq-\frac{I}{2Ds}.
$$
For a bridge of duration $T=2t$, the Doob drift is $2D\nabla\log p_{T-s}$. Couple two interior starts synchronously. The difference has no noise term, and the Hessian inequality gives
$$
\frac{d}{ds}|Y_s^{x'}-Y_s^x|^2
\le-\frac{2}{T-s}|Y_s^{x'}-Y_s^x|^2.
$$
The convexity of the alcove keeps the comparison segment in the domain. Localization handles the smooth interior drift, and each pinned Dirichlet path avoids the boundary before the final time. Integration yields the asserted factor $1-s/T$, hence one half at the midpoint.

Difference quotients and Taylor's formula now give, for a smooth radial test,
$$
|\nabla P_v k|(x)\le\frac12 P_v|\nabla k|(x).
$$
The positive smooth class-kernel formula extends this inequality to limiting endpoint classes, including walls; continuity extends the Lipschitz bound over the closed alcove.

### 4.4 Strictness cannot be replaced by a merely non-strict contraction

The strict step in the source is valid. Each conditional map at positive time sends an $L^2$ input into smooth Weyl-invariant class functions. Positivity and compactness bound its marginal denominators away from zero. At identity the gradient of such a function is a Weyl-invariant covector. The simple root representation has no nonzero fixed covector, so that gradient vanishes.

For a nonconstant smooth radial $k$, its positive Lipschitz norm is therefore strictly larger than its gradient norm on a relatively open neighbourhood of identity of positive class-Haar measure. At fixed endpoints, the midpoint class density is positive and continuous over the compact initial class space. It places uniformly positive mass on a smaller such neighbourhood. Hence
$$
\operatorname{Lip}(P_vk)<\tfrac12\operatorname{Lip}(k).
$$
A centered positive-eigenvalue eigenfunction of the back-and-forth conditional operator lies in the smooth range. Its nonzero intermediate image is nonconstant. Applying the strict bound twice gives $s_2^2<1/4$. The zero-singular-value case needs no strictness argument.

Finally, the standardized pair kernel varies continuously in Hilbert–Schmidt norm over the compact pair of endpoint class spaces. The marginal denominators remain uniformly positive, including at walls. Thus the maximum endpoint correlation is attained and stays strictly below one half. Uniform convergence of the finite Wilson kernels transfers this fixed-time margin to sufficiently fine lattices.

This proves a separate margin for **each fixed $t>0$**. It does not assert a margin uniform as $t\downarrow0$, does not remove the simply connected/simple/faithful hypotheses, and does not include magnetic interactions on a three-dimensional slice.

## 5. Exceptional walls: the energy loss is accounted for

### 5.1 A uniform conditional refresh bound is the needed hypothesis

Let $P_z$ be the product of an independent exterior class of conditional heat-bath projections. Its factors commute, and it is conditional integration over that class. For $v=Q_e f$,
$$
\|\mathbf1_{H_z}v\|^2
\le2\|\mathbf1_{H_z}P_zv\|^2+2\|(I-P_z)v\|^2.
$$
Because $P_zv$ is measurable with respect to the unresampled links, the hypothesis $P_z\mathbf1_{H_z}\le\epsilon$ bounds the first term by $2\epsilon\|v\|^2$. For commuting projections,
$$
I-P_z\preceq\sum_{j\in A_z}Q_j,
$$
which gives the source's second term. An unconditional probability estimate for $H_z$ would not justify this step, particularly for a function concentrating its energy on that event.

For a far pair, $Q_j$ and $Q_e$ commute, so
$$
\|Q_jQ_e f\|^2=\langle f,Q_jQ_e f\rangle\ge0.
$$
The near pairs are charged directly using $U_R$. An ordered far pair gets at most $2S_R$ after the factor two above, since each translate weight is at most one.

### 5.2 The constants 17, 34 and the denominator shift

Let $F$ be the sum of ordered far-pair products. Expanding the full square gives
$$
F=G^2-G-\sum_{\{e,j\}\text{ near}}\{Q_e,Q_j\}.
$$
The inequality $\{Q_e,Q_j\}\succeq-(Q_e+Q_j)$ and degree at most 18 imply
$$
F\preceq G^2+17G.
$$
Thus the total exceptional update energy is at most
$$
(2\epsilon W_1+U_R+34S_R)\langle f,Gf\rangle
+2S_R\|Gf\|^2.
$$
The event is exterior-measurable, so its multiplier commutes with each interior update. Multiplying the good-fibre local gap, summing translates, and comparing with the upper box expansion gives
$$
g\ge
\frac{\gamma[(1-2\epsilon)W_1-U_R-34S_R]-L_R}
{W_2+2\gamma S_R},\qquad L_R=12D_1+3D_2.
$$
Using $18D_R$ instead of $L_R$ recovers the displayed source version. The denominator term is necessary: it comes from moving the exceptional $G^2$ loss to the other side. The numerator term $34S_R$ is likewise not an arbitrary probability penalty.

The geometric estimates are consistent. An included link adjacent to an exterior pivot lies within one layer of a face, so its tent weight is $O(R^{-1})$ over $O(R^3)$ translates, giving $U_R=O(R^2)$. A shell of fixed thickness $b$ has $O(bR^3)$ possible translated positions for a fixed-direction link, giving $S_R=O(bR^3)$. A finite union of masks can be charged by adding these energy losses.

### 5.3 The explicit Wilson markers have the stated conditional scope

For independent exterior pivots private to their assigned faces, the conditional laws factor. The exact spherical normalizer at concentration at most $6\beta$ bounds a pivot density relative to Haar by $C(1+\beta)^{3/2}$. Multiplication by its fixed three-link staple preserves Haar. Since the normalized $SU(2)$ trace density is bounded by $2/\pi$, an interval of length $\delta$ has conditional probability at most $C'(1+\beta)^{3/2}\delta$. Intervals may depend on nonpivot links. Conditional independence and a uniform individual ceiling give the stated binomial Chernoff bound even for unequal individual probabilities.

For the second marker, write the full staple sum as $S_{\rm out}+S_{\rm miss}$ with $|S_{\rm miss}|\le m$. Then
$$
|S_{\rm out}+S_{\rm miss}|-U\cdot(S_{\rm out}+S_{\rm miss})
\ge |S_{\rm out}|-U\cdot S_{\rm out}-2m.
$$
The left side is nonnegative. This proves the claimed domination of the positive-part exterior marker by the full conditional innovation. Its half-exponential moment is
$$
e^{\kappa/2}\frac{d_0(\kappa/2)}{d_0(\kappa)},
$$
uniformly bounded by the quoted exact spherical asymptotic. Other selected pivots must be absent from the staple sets, and every tested event must remain exterior-measurable. These are substantive conditions preserved by the source. No proof is given that these particular markers detect every slowly mixing boundary.

The necessary-scale observation also passes: a fixed positive normalized physical correlation $q$ and the box filter imply
$$
g\le18^2\sinh^2\left(\frac{\log(2/q)}{2k}\right),\qquad
k=\left\lfloor\frac{d-1}{16}\right\rfloor.
$$
At a fixed physical separation, $d$ grows like $a^{-1}$, giving $g=O(a^2)$. This uses a time-uniform auxiliary gap and a surviving physical signal. It does not convert an auxiliary upper bound into a physical mass-gap statement.

## 6. Exact tent constants and a rational strong-coupling certificate

### 6.1 Nested cubes and incidence counting

Write the tent as $c$ times the sum of indicators of nested integer cubes, with $c=2/(R+1)$ and $n_j=R-2j>0$. Pairs of nested cubes have intersection given by the smaller cube; there are $2j+1$ ordered pairs with maximum index $j$. Consequently
$$
W_1=c\sum_jn_j^4,\qquad
W_2=c^2\sum_j(2j+1)n_j^4.
$$
A one-unit displacement in any selection of coordinates still leaves a strictly smaller cube inside the larger one. Only equal-size pairs lose intersection volume. For $s$ displaced coordinates this gives exactly
$$
D_s=c^2\sum_j[n_j^4-n_j^{4-s}(n_j-1)^s].
$$
For a fixed direction-$\mu$ link and a transverse direction $\nu$, its two faces have neighbour-tail displacements consisting of one zero, four one-coordinate shifts and one two-coordinate shift. Summing the three transverse directions gives three zero, twelve one-coordinate and three two-coordinate terms. Thus the loss is $L_R=12D_1+3D_2$, with no additional factor from directions or ordered pairs.

The exact sums or their elementary Riemann limits give
$$
\frac{W_1}{R^4}\to\frac15,\quad
\frac{W_2}{R^4}\to\frac1{15},\quad
\frac{D_1}{R^2}\to\frac12,\quad
\frac{D_2}{R^2}\to1.
$$
Hence $L_R/R^2\to9$, and the sharpened comparison has
$$
R^2g\ge3(R^2\gamma_R-45)+o(1)
$$
when the scaled local gap stays bounded. The sufficient threshold 45 belongs to this particular proof and weight. Replacing every loss by the maximum $D_R$ gives the coarser threshold 90, so 45 is not obtained from $18D_R$ alone.

Combining an independent ultraviolet global upper bound $g\le C_f/w^2$ with this local lower comparison gives
$$
\inf_{\rm walls}\gamma_R
\le\frac{L_R+C_fW_2/w^2}{W_1}.
$$
Thus $R=o(w)$ excludes a fixed strict excess over 45 for that worst-boundary scaled gap. This algebra is correct on the embedding and ultraviolet hypotheses. It does not include a physical-size cube $R\asymp a^{-1}$.

### 6.2 Exact analytical verification of the source's $0.00493$ example

This subsection certifies the strong-coupling example in **coefficients.md**, not the unrelated numerical ring bound in bridge.md. No scientific code or numerical-control file was used.

Let $R=2m$ and $S_j=\sum_{k=1}^m k^j$. With $g_0=1-18\tanh\beta$, the minimum-weight local bound and the exact coefficients give
$$
g\ge
\frac{g_0S_4-9S_3+\tfrac34S_2}{(2m+1)S_4-2S_5}.
\tag{6.1}
$$
For $0\le x\le1/2$, $\tanh x\le x$ implies
$$
\tanh x\ge x-x^3/3\ge3x/4.
$$
Therefore
$$
x-\tanh x=\int_0^x\tanh^2t\,dt
\ge\frac{3x^3}{16}\ge\frac{x^3}{6}.
$$
At $\beta=1/25$ this gives the purely rational lower bound
$$
g_0\ge\frac7{25}+\frac3{15625}=\frac{4378}{15625}.
$$
For $m=64$, the standard exact power-sum formulas give
$$
S_2=89440,\quad S_3=4326400,\quad
S_4=223224352,\quad S_5=11997107200.
$$
Thus
$$
(2m+1)S_4-2S_5=4801727008,
$$
and substitution into (6.1) yields
$$
g\ge\frac{369924338056}{75026984500000}.
$$
The comparison with the claimed decimal is an exact integer comparison:
$$
\frac{369924338056}{75026984500000}-\frac{493}{100000}
=\frac{41304471}{75026984500000}>0.
$$
Accordingly the particular source claim $g>0.00493$ is independently certified analytically. This does not certify the linked `box_check.py`, any finite-matrix control, other decimal margins, or the source's separate stronger direct strong-coupling estimate.

## 7. Two-clock response and normalization

The companion source audit identifies the actual stationary update limit with covariance
$$
\langle\Pi f,e^{-|s-t|\Delta/6}k\rangle.
$$
It checks the genuine six-staple conditional drift, conditional covariance, the additional squared-drift contribution to the raw second moment, and the two-star concentration needed for this normalization. I fully read that companion report. I have not freshly read its primary ultraviolet proof in this unit, so the dynamical theorem is an explicitly attributed dependency.

On that limit, the $F_{12}$ projector entry is $(k_1^2+k_2^2)/|k|^2$. Squaring the Gaussian smearing multiplier and inserting the stochastic heat factor gives $A=\sigma^2+s/6$, with $\sigma>0$. The Euclidean separation is in the fourth direction, orthogonal to components 1 and 2. The Schwinger parameter then gives
$$
\begin{aligned}
C(s,\tau)
&=\int_A^\infty\int\frac{d^4k}{(2\pi)^4}
(k_1^2+k_2^2)e^{-u|k|^2+ik_4\tau}\,du\\
&=\frac1{16\pi^2}\int_A^\infty u^{-3}e^{-\tau^2/(4u)}\,du.
\end{aligned}
$$
Each transverse second moment contributes $1/(2u)$, so their sum contributes $1/u$. At zero lags this gives $C(0,0)=1/(32\pi^2\sigma^4)$.

For $x=\tau^2/(4A)$, substitution into the integral yields
$$
\rho=\frac{C(s,\tau)}{C(0,0)}
=\frac{\sigma^4}{A^2}\frac{2[1-(1+x)e^{-x}]}{x^2},
$$
with the bracketed quotient extended continuously to one at $x=0$. This extension avoids a spurious singularity at zero Euclidean separation.

After one-component variance normalization, the three colours are independent standard Gaussian components, and the cross-covariance of the two colour vectors is $\rho I$. For $Y=e^{-|Z|^2/2}$,
$$
\mathbb EY=2^{-3/2},\quad
\mathbb EY^2=3^{-3/2},\quad
\mathbb E(Y_sY_0)=(4-\rho^2)^{-3/2}.
$$
The last expression follows from the two-variable Gaussian determinant for each colour. It gives the source's normalized connected response exactly. Its numerator has expansion
$$
(4-\rho^2)^{-3/2}-\tfrac18
=\frac{3\rho^2}{64}+O(\rho^4).
$$
At zero Euclidean displacement, $\rho\asymp s^{-2}$ as the limiting stochastic time tends to infinity, so the connected response is of order $s^{-4}$. At zero stochastic displacement, the covariance integral is asymptotic to $1/(\pi^2\tau^4)$, hence $\rho\asymp\tau^{-4}$ and the response has order $\tau^{-8}$.

The order of limits is part of the claim. Truncate the test smoothly in all four Euclidean coordinates, take the stationary Wilson ultraviolet limit at each fixed truncation, and then remove the truncation in the limiting $L^2$ law. The radial readout is bounded and globally Lipschitz, which supports the final moment passage. The large-lag limits above are taken only after this scaling. They do not identify the original four-dimensional infrared spectrum. The general periodic window hypothesis retains growth of all four torus periods; a fixed short temporal circumference is outside that foundation. In the relevant logarithmic-refinement window the original physical size $aw$ shrinks to zero.

No sampled Gaussian pairs, curved-staple quadrature, plot inputs, SVG rendering, Rust digest or dynamics replay were read or certified.

## 8. Separate exact-byte review of root's synthesis

The root synthesis was read completely at the exact 20,671-byte hash in §2. It is preserved unchanged under `root-review/`. The requested source-based checks of §§3, 6 and 7 pass. Their tent and exceptional-wall constants, physical bridge extraction, alcove group/time qualifications, and two-clock normalization agree with the checked sources. Section 6 properly keeps the magnetic-slice problem open and does not identify the one-circle result with four-dimensional Yang–Mills. Its exclusion of the particular numerical **ring** bound remains appropriate even though §6.2 of this review separately certifies the **strong-coupling tent** example.

I also independently checked the new analytical trial in root §4. Let
$$
b(x)=\prod_{j=1}^4u(x_j)\,dx_1,\qquad u(x)=\sin^2(\pi x)
$$
on the unit cube, extended by zero. Its value and first derivatives vanish at the faces, so it belongs to $H^2_0$ and admits smooth compact interior approximants in $H^2$. Put
$$
A=\int u^2=\frac38,\quad B=\int(u')^2=\frac{\pi^2}2,
\quad C=\int(u'')^2=2\pi^4,\quad D=\int u''u=-B.
$$
There are three nonzero components of $db$, giving
$$
\|db\|^2=3BA^3=\frac{81\pi^2}{1024}.
$$
The first component of $\delta db$ is minus the sum of the three transverse second derivatives. The other three components are mixed derivatives involving direction 1. Hence
$$
\|\delta db\|^2
=3CA^3+(6D^2+3B^2)A^2
=\frac{81\pi^4}{128}.
$$
For three independent Gaussian colours of variance $\sigma^2=\|db\|^2$ and $\Phi_\eta(Z)=e^{-\eta|Z|^2/(2\sigma^2)}$,
$$
\frac{\mathbb E|\nabla\Phi_\eta|^2}{\operatorname{Var}\Phi_\eta}
\longrightarrow\frac2{\sigma^2}\quad(\eta\downarrow0).
$$
The conditional energy coefficient is $1/6$, and $0\le w_*\le1$. The limiting trial quotient is therefore at most
$$
\frac{\|\delta db\|^2}{3\|db\|^2}
=\frac{8\pi^2}{3}<\frac{80}{3}<27<45.
$$
Choose a sufficiently close compact smooth approximant first and a sufficiently small fixed positive $\eta$ next. The strict margin survives. On the separately source-audited conditional ultraviolet convergence, the variational principle gives
$$
\mathbb P_{\rm Wilson}\{R^2\gamma_R(\xi)<27\}\longrightarrow1.
$$
This is an independent analytical certificate sufficient to defeat the proposed threshold 45 on those typical ultraviolet boxes. It does not certify the source's stronger threshold 14 or its decimal enclosure. The underlying conditional compact-curl limit is covered by the companion source audit; my independent contribution here is the full trial and normalization calculation, not a second fresh read of that primary source.

Root §§2 and 5 were fully read. The box/filter prerequisite was fully read here, and its support/time-order use is consistent with the synthesis. The detailed moving-star and generator proof in §5 belongs to the companion's fresh primary audit. Its two-star fourth-moment and squared-drift conclusions were read in that exact companion report. Full reading of the synthesis is not represented as fresh primary coverage of every theorem it summarizes.

## 9. Remaining mathematical obligations and review closure

No required source or synthesis correction was found. The harmless $m\ge2$ convention for the longer-window quotient may be made explicit in a later editorial pass, but it supplies no counterexample to the asserted nontrivial criterion.

The analytically useful next target is a bound that survives a **fixed physical** window. The bridge route needs an endpoint-uniform maximal correlation strictly below one half for the interacting three-interval physical pair. The box route needs a sufficient weighted local gap, or its exceptional-wall energy version, for physical-size Wilson boxes. A low unconditional frequency of bad boundaries cannot replace the explicit energy control in §5. The one-circle alcove argument does not yet control magnetic blocks, and the ultraviolet upper trials do not supply the missing lower bound.

Even a common finite-regulator physical energy lower bound would still need a nontrivial continuum construction and a justified transfer of its spectrum or semigroup inequalities to the target continuum Hilbert space. These texts preserve that obligation. Their useful contribution is a collection of exact conditional criteria, calibrations and obstructions with correct normalizations and scopes.

The package consists of this report, six exact primary snapshots, an exact root-synthesis snapshot, an exact companion-review snapshot, and the identity/read-scope/receipt JSON files. No tracked source, peer source or external application was modified.
