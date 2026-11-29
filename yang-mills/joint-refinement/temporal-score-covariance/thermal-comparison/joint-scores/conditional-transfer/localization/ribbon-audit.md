# B4 source audit: localization on loops and full ribbons

**Research author:** Kirtus Justus, with disclosed ChatGPT assistance.  
**Reviewer:** `/root/g4_physical_continuation`, internal specialist for Director B4.  
**Date:** 29 November 2026.  
**Immutable G4 pin:** `a2f669e9ea7b9f9b0cddc9ef6156551b4dce81a8`.  
**Identity:** same-model-family internal review, not external G4 certification.

## 1. Disposition

The seven assigned mathematical texts and the core prerequisite survive this review. No required correction was found to the conditional block comparison, full-ribbon interval comparison, typical-ribbon exponent five, deterministic signed-sum estimate, two-link maximal-correlation limits or Gaussian restricted-observation control. The geometric and normalization qualifications are substantive and retained below.

The strongest physical-length statement concerns a strip of **one lattice spacing in width**. On a high-probability set of its actual Wilson exteriors, its conditional single-link heat bath has an all-observable gap at least $c e^{-5\beta}$. On the prescribed logarithmic bare sequence this beats the inverse-square scale for the restricted interior quotient. The width still shrinks to zero in original physical units. The support algebra is not preserved by neighbouring updates, and the result does not prove a physical-transfer energy lower bound or the full four-dimensional core estimate.

Two small analytical extensions are proved here, separately from G4's claims:

1. The averaged signed-sum estimate extends to outer-cube-exterior-dependent coefficients whose weighted bad-event mass, or an adequate $L^{2q}/L^2$ ratio, is controlled (§8).
2. A direct extension to a full two-row strip gives a typical conditional gap $c_K e^{-10\beta}$ (§9). This is a valid length-uniform estimate, but it does not beat the prescribed inverse-square scale. Its retained $e^{8\beta}$ interval-comparison cost identifies a limitation of this proof method; it is not an upper bound on the true gap or a universal impossibility statement.

| Claim | Result of this audit |
|---|---|
| Uniform block comparison for separated rectangles and bounded mixed-face components | Pass |
| Adjacent bare rails and one-cell closed outlines | Pass with the stated guards and support geometry |
| Full width-one strip, every rung active: $c_0 e^{-6\beta}/76$ | Pass, including interval constants and conditional tensorization |
| Typical full strip: $e^{-36\beta/7}$ and improved $e^{-5\beta}$ | Pass with the precise pressure regime and exceptional-event bounds |
| Arbitrary deterministic signed coefficients in the averaged quotient | Pass uniformly in their signs and dimension |
| Arbitrary exterior-dependent coefficients without concentration control | Not established by the source estimate |
| Typical two-link maximal correlation tends to $1/6$ | Pass for each pair uniformly in its location and allowed periods; this is not a simultaneous all-pair assertion |
| Essential supremum over two-link exteriors tends to one | Pass; explicit private-edge construction checked without a replay |
| Restricted rectangular algebras can retain strong core constants while physical energies vanish | Pass in the stated Gaussian vector control |
| Physical four-dimensional gap or continuum reconstruction | Remains open |

Only file/source identity operations and analytical reasoning were used. No scientific program, numerical control, recorded array, formal build, external model or external mutation was used. Z4 Q1 and Q2 were neither audited nor adopted.

## 2. Exact source boundary

Eight localization texts were newly read completely, totaling **39,247 bytes**. All were copied unchanged from root's immutable intake and independently matched to the supplied Git blobs. Their full repository URLs and SHA256 identities are in `source-identities.json`; snapshots are under `sources/`.

| Source | Bytes | Complete lines | Git blob |
|---|---:|---|---|
| loops.md | 5,274 | 1–18 | `78052b501b6f02c269eb718cba9714cc88d6ae85` |
| ribbons.md | 2,556 | 1–9 | `0f20aa12c1a349b5a164e155a94316a119399c6c` |
| two-links.md | 6,910 | 1–37 | `65729137d1b10ef7ed63ec511eb94810e35dd84d` |
| full-ribbon.md | 6,052 | 1–31 | `f719568230c0d44789e6d760c76e600ae8c65b1e` |
| typical-ribbon.md | 8,425 | 1–59 | `25c52dbcc5d074df6173a06f7ad6df5a07e50f34` |
| collective.md | 2,797 | 1–25 | `7cfb25778c24f8a2e140df78039ba7bf4de5e6aa` |
| control.md | 1,967 | 1–10 | `cfe1fd7a5c5f893e959b3b23c6e1ef3c21905156` |
| core.md, prerequisite | 5,266 | 1–32 | `7dc686be5e4c0a0475471f183786a8b1b7928f30` |

The common repository directory is `yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/electric-cutoff/matched-modes/thin-graphs/seam-periods/slab/localization/` at the immutable pin above.

The necessary [pressure prerequisite](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/a2f669e9ea7b9f9b0cddc9ef6156551b4dce81a8/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/electric-cutoff/pressure.md) was freshly fetched and identity-checked: **9,102 bytes**, Git blob `ec1f47795736a0482ba46674c0146ded0d836f4f`, SHA256 `3e7ea7e9db0675b7ba93a0bfe2c996d7a807797c3b1f65c30fc0159579740bb8`. It is byte-identical to this reviewer's complete earlier read at `2e631d31df57a6b21ef0ac5afe327b3ccee07601`, saved in `b4-after71/g4-thin/sources/prereq-pressure.md`. That full read is reused. The current unit newly reread equation (3) and its returned context, not the entire pressure file. The exact bounded line scope is recorded in the read-scope file.

In four spacetime dimensions pressure (3) has the factor
$$
\left[C_{1-4\alpha}\,\beta^{sd/(2V)}\right]^{|P|},\qquad 0<\alpha<1/4.
$$
Under a fixed bound on $(\log\beta)/V$, this is at most $C_\alpha^{|P|}$ for a constant depending on that regime bound. This is the precise meaning of the constant used in the typical-ribbon event estimate. No independence of Wilson plaquette actions is assumed.

The reflected translation coefficient $W_2-\alpha$ and loss denoted $D_1$ in core.md are treated here as the root/companion threshold audit's prerequisite. I read their use and independently checked the Gaussian core calibration, but did not newly read the unassigned threshold, boundary or leakage manuscripts. No primary paper or linked scientific replay was opened during this unit.

## 3. Sparse loops and their conditional block comparison

### 3.1 Geometry and product reference

For a nonwrapping coordinate rectangle with both side lengths at least three, a face containing two selected boundary links is one of the four corner faces. Each has exactly two selected links, and no selected link belongs to two such corner faces. The lower side-length bound separates the two corner edges on each side. The guard and nonwrapping assumptions exclude periodic identifications and opposite-side contacts. Different loops are required not to share a face or a link.

After conditioning every link outside the selected union, the remaining density factors into independent blocks: one-link blocks and the disjoint corner pairs. All faces containing only one selected link contribute unary staple tilts. Within a corner block there is just one remaining bounded factor $e^{\beta h}$, $-1\le h\le1$, relative to the product of its tilted one-link Haar laws.

If the actual block density relative to that product lies between $m_0$ and $M_0$, then $m_0/M_0\ge e^{-2\beta}$. The integrated conditional variance of an update is the infimum of $\int|f-g|^2$ over functions independent of that coordinate. Therefore its actual value is at least $m_0$ times the product-reference value. The total variance is at most $M_0$ times the reference variance, using the analogous infimum over constants. The product heat bath has gap one, so the actual block has gap at least $e^{-2\beta}$.

This argument works for all square-integrable block functions, not just linear traces or fixed representations. Tensorization applies only after conditioning the complement, where the blocks truly are independent. A lower rate bound $u_e\ge w_{\min}$ multiplies the gap by $w_{\min}$.

### 3.2 Passing from the selected generator to the full cube

For a function depending only on selected links $S$ and the pinned outer-cube exterior, every active update outside $S$ fixes the input. Consequently
$$
Bf=B_Sf,\qquad B_{\rm in}f=B_Sf
$$
when $S$ lies wholly in the core. The conditional block gap implies $B_S^2\succeq w_{\min}e^{-2\beta}B_S$. Integrating the other active cube links proves the displayed full-cube squared-norm inequality on each outer fibre.

This step does not require $B_Sf$ itself to stay supported in $S$. It generally does not: conditional means involve neighbouring links. The squared norm is evaluated after one application. Repeated projections, arbitrary intersecting sums or a physical-transfer argument cannot assume the original support algebra remains invariant.

For a mixed-face component with at most $k$ faces, the same relative-density oscillation is at most $e^{2k\beta}$, giving $w_{\min}e^{-2k\beta}$. The number of independent components is unrestricted. In particular one selected full plaquette has only one mixed face even though that factor involves four active links.

### 3.3 Adjacent rails and closed thin outlines

With $j$ adjacent rails and no intermediate rungs, the incidence graph splits by axial position: consecutive collinear links never share an elementary face. A column has $j-1$ mixed faces, giving $w_{\min}e^{-2(j-1)\beta}$. Periodic winding in the axial direction does not change that fact under the transverse guards.

Adding just the two end rungs of a width-one open rectangle changes each end block to three links in one face. It does not join successive cells, and the same $e^{-2\beta}$ factor applies. Adding every rung does join successive cells. The simple product-density comparison would then cost $e^{-2L\beta}$, so the separate longitudinal argument is necessary.

On the prescribed bare slope $c_*=11/(3\pi^2)$, a factor $e^{-\kappa\beta}$ beats $R^{-2}$ exactly when $\kappa c_*<2$, or $\kappa<6\pi^2/11$. This is a condition on the stated bare sequence. It does not establish physical matching of that sequence or normalization of limiting loop observables.

## 4. Two neighbouring links: typical and worst-wall results

### 4.1 The normalized operator, not weak convergence alone

Two distinct cofacial links on the stated nondegenerate torus share exactly one plaquette. Orthogonal quaternion changes absorb the two other edges and orientations, giving density
$$
e^{\beta(a\cdot x+b\cdot y+x\cdot y)},\qquad |a|,|b|\le5.
$$
After square-root marginal conjugation, the squared conditional kernel is exactly
$$
L(x,y)^2=
\frac{e^{\beta(a\cdot x+b\cdot y+2x\cdot y)}}
{d_0(\beta|a+y|)d_0(\beta|b+x|)}.
$$
The joint partition function cancels. This is the appropriate kernel for maximal correlation over all one-coordinate $L^2$ tests.

The pressure bound makes all eleven local face actions small in probability. The five private faces at each link and the common face then imply
$$
|a-5x|+|b-5y|+|x-y|\longrightarrow0
$$
in probability. Thus the exterior parameters approach the compact aligned set $a=b=5n$.

Along any deterministic sequence approaching that set, eventually $|a|,|b|\ge4$. The best-response maps $(a+y)/|a+y|$ and $(b+x)/|b+x|$ are $1/3$-Lipschitz on the closed unit balls. Their simultaneous map has a unique fixed point, which is the unique joint maximizer. The residuals in the exact kernel exponent control squared distance to this maximizer. In particular, using the polar normalizer asymptotic,
$$
L^2\le C\beta^3
e^{-c\beta(|x-x_*|^2+|y-y_*|^2)}.
$$
Scaled normal-coordinate Haar Jacobians contribute $\beta^{-3/2}$ each. Chord distance controls geodesic distance on the entire sphere chart, giving an integrable Gaussian majorant for the transformed squared kernels on $\mathbb R^6$. This is a global estimate, so rare-coordinate optimizing functions are not silently discarded.

The tangent precision converges to diagonal blocks $6I$ and off-diagonal block $-I$. Marginal normalization follows from the same polar asymptotic used in the exact formula. Dominated convergence gives Hilbert–Schmidt, hence operator-norm, convergence. The limiting Gaussian has three independent canonical correlations $1/6$; its nonconstant Hermite singular values are $(1/6)^{|\nu|}$. Therefore the full maximal correlation tends to $1/6$.

Compactness of the aligned set and the uniform pressure bound make the per-pair convergence uniform in location and the allowed periods. This is not a claim that all pairs on a growing torus simultaneously have that angle. Charging 18 neighbours separately at even this typical angle would lose three times the diagonal term, so it does not supply a collective coercivity estimate.

### 4.2 Manual realization of bad exteriors

The claimed exterior with $a=b=0$ is realizable without relying on an incidence replay. Write an oriented edge as `(tail, direction)`.

For parallel active edges $(0,1)$ and $(e_2,1)$ with common face in directions 1 and 2, the five private faces of the first edge admit opposite direction-1 pivots with tails
$$
-e_2,\quad e_3,\quad-e_3,\quad e_4,\quad-e_4.
$$
The five for the second edge admit tails
$$
2e_2,\quad e_2+e_3,\quad e_2-e_3,\quad e_2+e_4,\quad e_2-e_4.
$$
Each appears in just its assigned face among the eleven local faces.

For perpendicular active edges $(0,1)$ and $(0,2)$, use for the first edge the same five direction-1 pivots with tails $-e_2,\pm e_3,\pm e_4$. For the second use direction-2 pivots with tails $-e_1,\pm e_3,\pm e_4$. The direction and tail lists show that none is in another of the eleven faces. Periods at least six avoid the identifications relevant to these lists. Reflections and translations handle the other orientations.

Set the common face's other edges and all nonpivot exterior links to identity. Each chosen pivot independently sets its private staple target, up to the fixed orientation isometry. Choose five equally spaced unit quaternions on a great circle for each five-term sum. Both private fields vanish. The remaining joint law is proportional to $e^{\beta x\cdot y}$ with uniform marginals. Its centered linear-coordinate correlation is
$$
\frac{d_0'(\beta)}{d_0(\beta)}\longrightarrow1.
$$
At every finite coupling the relevant moments and positive variances vary continuously with the exterior. Strict positivity of the finite Wilson law gives positive marginal probability to each open neighbourhood of the constructed exterior. Hence the essential supremum of maximal correlation tends to one. This is compatible with the typical result and is a real obstruction to a worst-wall small-angle argument.

## 5. Full width-one ribbon: all constants and conditionings

### 5.1 The interval splice estimate

The full strip has $3L+1$ links. Relative to all unary staple tilts, its only mixed factors are its $L$ cell plaquettes. Order variables as rung, upper rail, lower rail, next rung, and continue. At any prefix cut at most one cell has active variables on both sides; pinned endpoint rungs cause no additional crossing factor.

For independent $X,Y\sim\mu$, let $Z_i=(Y_{\le i},X_{>i})$ and use the complementary splice. Unary factors and all noncrossing plaquettes cancel in the ratio of the two original densities to the two splice densities. A single crossing plaquette contributes at most $e^{4\beta}$. Integrating out the complementary splice gives $\mathcal L(Z_i)\le e^{4\beta}\mu$.

Consecutive splices agree outside coordinate $i$. Subtract the common conditional mean of $f$ under $\mu$ and apply the squared triangle inequality. Each splice law is dominated by $e^{4\beta}\mu$, so
$$
\mathbb E|f(Z_i)-f(Z_{i-1})|^2
\le4e^{4\beta}\|Q_i f\|^2.
$$
The endpoint difference is a telescoping sum of $n$ terms. Since $\operatorname{Var}f=\tfrac12\mathbb E|f(X)-f(Y)|^2$,
$$
\operatorname{Var}_\mu f\le2n e^{4\beta}\sum_i\|Q_i f\|^2.
\tag{5.1}
$$
This constant is valid for arbitrary positive unary tilts and arbitrary fixed endpoint rungs. No distributional replacement of the actual strip is made.

### 5.2 Forward and reverse contraction give maximal correlation

Integrating the two private rails of each cell gives a nearest-neighbour rung chain with cell kernels in $[e^{-\beta},e^\beta]$. For two rows of a transition kernel, any positive future tilt cancels in their row-ratio range. The maximum-to-minimum ratio is at most $e^{4\beta}$.

For a unit-mean likelihood ratio in $[m,M]$, its total-variation distance from one is at most $(M-1)(1-m)/(M-m)$. Maximization at fixed $M/m$ gives $(\sqrt{M/m}-1)/(\sqrt{M/m}+1)$. Thus the forward transition, with arbitrary future conditioning, has Dobrushin coefficient at most $q=\tanh\beta$. The same argument applies backward.

Across $h$ cells each direction contracts oscillations by $q^h$. The forward–reverse composition is positive self-adjoint on the appropriate marginal $L^2$, fixes constants, and contracts oscillations by $q^{2h}$. Iteration on bounded centered functions and the spectral theorem exclude spectral mass above $q^{2h}$; density extends this bound to all $L^2$. Taking the square root yields maximal correlation at most $q^h$. A one-direction total-variation assertion alone would not have established this exact all-$L^2$ result; both directions are available here.

Choose $h=\lceil2e^{2\beta}\rceil$. Since $1-\tanh\beta\ge e^{-2\beta}$, $q^h\le e^{-2}<1/4$. The marginal heat bath on selected separator rungs has gap at least $1-2q^h\ge1/2$ by the neighbouring-projection angle inequality. Nonneighbours commute.

### 5.3 Two layers, interval tensorization and the factor 76

Let $P_E,P_O$ be conditional expectations onto just the even or just the odd selected rungs. The degree-two sweep estimate gives
$$
\|P_EP_O\|_{\perp1}\le(1+1/8)^{-1/2}.
$$
Their ranges in the full strip have exactly the same angle as in the selected-rung marginal. Thus
$$
(I-P_E)+(I-P_O)\succeq c_0(I-\mathbb E),\qquad
c_0=1-(1+1/8)^{-1/2}>0.
$$
With at most one selected rung, one of the projections is already projection onto constants and this bound still holds.

Conditioning either selected colour splits the remaining links into independent intervals of at most $2h$ cells, including the ends. There are at most $6h+1$ active variables in an interval. Tensorization of (5.1) therefore gives each block variance at most $2(6h+1)e^{4\beta}$ times the full single-link energy. Adding the two colour bounds gives
$$
\operatorname{gap}_{\rm strip}
\ge\frac{c_0 e^{-4\beta}}{4(6h+1)}.
\tag{5.2}
$$
Since $h\le3e^{2\beta}$ for $\beta\ge0$, $6h+1\le19e^{2\beta}$. Equation (5.2) gives exactly
$$
\operatorname{gap}_{\rm strip}\ge(c_0/76)e^{-6\beta}.
$$
The loss is independent of strip length. Its exponent six fails the prescribed matched inverse-square test, as the source states. Disjoint strips tensorize only after conditioning their common complement and only when no face couples them.

## 6. Typical screening and exponent five

### 6.1 Cross-ratio contraction survives the actual rail integration

An interior rung has two strip faces and four private faces. Its unary field $b$ is exterior-measurable. Given the rails on both sides, integrating the middle rung gives
$$
M_b(u,v)=d_0(\beta|b+u+v|),\qquad |u|=|v|=1.
$$
The two side rail integrations are separate positive transformations of this kernel. A uniform cross-ratio bound is preserved: multiply two transformed kernels, apply the original pointwise inequality to four independent dummy variables, then interchange the right dummy variables. The resulting right side factors into the opposite transformed kernel product. No independence of the Wilson exterior is required.

If $|b|\ge s_0>2$, the argument stays at norm at least $s_0-2$ throughout the product of the two unit balls. The tangential Hessian eigenvalue of $\log d_0(\beta|z|)$ is at most $\beta/(s_0-2)$. The radial eigenvalue is bounded by an absolute constant when this lower norm is at least one: the polar integral gives $A'(k)\le C/k^2$. Integrating the mixed derivative over chords of length at most two gives
$$
|\log\operatorname{CR}(M_b)|
\le\frac{4\beta}{s_0-2}+C.
\tag{6.1}
$$
After any positive endpoint/future tilt, the row-ratio inequality above yields a total-variation deficit at least $c e^{-2\beta/(s_0-2)}$ in both directions.

For $s_0=15/4$, this is $c e^{-8\beta/7}$. Combining spacing $h\asymp e^{8\beta/7}$ with (5.2) gives exponent $4+8/7=36/7$.

### 6.2 Actual Wilson probability, including the shrinking threshold

If a rung field is below $s_0$, the sum of its four private actions is at least $4-s_0$ for every value of that rung. Private-face sets for distinct rungs are distinct: each private face contains exactly one strip link. Pressure (3) therefore bounds the probability that any specified $k$ rungs are bad by
$$
\left(C_\alpha^4e^{-\alpha\beta(4-s_0)}\right)^k.
$$
This is an exterior-measurable event bound under the actual Wilson law, obtained without independence.

For the improved estimate choose $K$ fixed so large that
$$
p=C_\alpha^4 e^{-\alpha K}<1/64,
$$
and call a rung bad if $|b|<4-K/\beta$. The specified-rung bound is now $p^k$. For $\beta\ge K$, the lower norm is $2-K/\beta\ge1$ and
$$
\frac{2\beta}{2-K/\beta}\le\beta+K.
$$
Thus each good two-cell block has a uniform forward and reverse contraction deficit $c_K e^{-\beta}$.

Choose $h$ divisible by four with $h\asymp A_K e^\beta$. Each full separator interval has $h/2$ tested middle rungs. If fewer than $h/4$ are good, a subset of at least $h/4$ is bad. The union bound is
$$
2^{h/2}p^{h/4}=(4p)^{h/4}\le e^{-c h}.
$$
There are at most $L$ intervals, so the failure event has probability at most $Le^{-ch}$. Choose $A_K$ large enough that at least $h/4$ good blocks make the product contraction less than $1/4$. Both directions have this bound after any conditioning of the separator endpoints. The argument of §5 then gives
$$
\operatorname{gap}_{\rm strip}(\xi)\ge c'_K e^{-5\beta}
\quad\text{off an event of probability at most }Le^{-ch}.
\tag{6.2}
$$
If there are no full intervals, the event is empty and the interval comparison directly suffices. The endpoint intervals still have at most $2h$ cells. The assumption $\log(L+1)=O(\beta)$ makes the displayed failure probability vanish.

At $L\asymp R$ on the prescribed slope, the scaled bound has exponent $2-55/(3\pi^2)>0$. All states in each good conditional strip fibre are covered. Uniformly over every exterior, the separately established exponent remains six.

### 6.3 Averaging loses an energy-weighted exceptional term

For $|f|\le M$ supported on the strip and outer-cube exterior, the identities $Bf=B_Sf$ and $B_{\rm in}f=B_Sf$ still hold. On good strip exteriors use the conditional gap before averaging. On bad ones use positivity of the squared norm. Every conditional update variance is at most $M^2$, and there are $3L+1$ links with rates at most one. Thus the missing energy is bounded by $M^2(3L+1)\mathbb P(H)$, exactly as in the source.

This additive error is not automatically a relative estimate for all unit-$L^2$ functions. A state can have its energy distributed very differently from the equilibrium probability of $H$. The deterministic signed-sum denominator supplies the needed comparison for the source's stated subspace.

## 7. Deterministic signed sums and the Gaussian control

### 7.1 Signed coefficients do not cancel the private-link energy

For $F_b=\sum_i b_i\phi_i$ with deterministic real $b_i$ and normalized plaquette traces $\phi_i$, each of the $2L$ private rails affects just one summand. Given all other links, its Haar-relative density is at least $e^{-12\beta}$, since the full field norm is at most $6\beta$. A unit quaternion linear coordinate has Haar variance $1/4$. The infimum-over-constants variance formula gives
$$
\langle F_b,B_{\rm in}F_b\rangle
\ge\tfrac12w_{\min}e^{-12\beta}\sum_i b_i^2.
$$
This lower bound is independent of the signs. Also $\|F_b\|_\infty^2\le L\sum_i b_i^2$. Hence the relative exceptional loss is at most
$$
2w_{\min}^{-1}e^{12\beta}L(3L+1)\mathbb P(H).
$$
With fixed positive $w_{\min}$, $\log L=O(\beta)$ and $\mathbb P(H)\le Le^{-ce^\beta}$, this tends to zero uniformly in all nonzero deterministic coefficient vectors, including their growing dimension. Subtracting a constant does not alter either form.

The denominator is a sum of conditional variances. It is not the susceptibility $\operatorname{Var}F_b$, so no spatial susceptibility or physical-transfer energy conclusion follows from this calculation.

### 7.2 The Gaussian control is a valid obstruction to unrestricted inference

For the Gaussian one-form precision $K=d^*d+\mu^2I$, the diagonal is $D=6+\mu^2$. On the selected rectangular supports the principal precision has singleton blocks and corner blocks with diagonal $D$ and off-diagonal $\pm1$. Conditional mean shifts do not affect its gap. The bivariate correlation is $\pm1/D$, with maximal correlation $1/D$ by Hermite expansion. The two-update gap is $1-1/D$: positive-degree Hermite ranges have overlaps $(\pm1/D)^n$, and their common orthogonal complement has eigenvalue two. Tensorization proves the claimed all-nonlinear-function restricted inequality with constant at least $(5/6)\theta^2$.

For $\mu=a^2$, the spatial zero-momentum polarized mode has physical energy
$$
2a^{-1}\operatorname{arsinh}(a^2/2)\longrightarrow0.
$$
Thus uniformly strong constants on all these sparse conditional algebras coexist with a vanishing physical gap in this specified Gaussian model. This is a counterexample to the inference from those restricted inequalities alone, not a counterexample to a Wilson theorem.

The core prerequisite's calibration also checks. The first-chaos update directions have Gram matrix $K_C/D$. Hence the squared generator controls $\mu^2D^{-1}\sum u_e^2|\langle n_e,f\rangle|^2$, which controls the core form by $\mu^2\theta^2/D$ for the squared tent. A compact gradient star near the wall obeys $K_Cv=\mu^2v$ and has ordinary weighted Rayleigh quotient $O(\mu^2/(DR))$, while its divergence covariance is contact. This explains why the core denominator avoids that boundary obstruction. The Gaussian first-chaos invariant-space reduction cannot be transplanted to the full interacting Wilson sector.

## 8. New extension: coefficients depending on the outer cube exterior

This is an additional analytical result proved from the audited ingredients, not a claim already established for arbitrary coefficients in collective.md.

Let $\eta$ denote only the pinned **outer cube exterior**, and let $b(\eta)\in\mathbb R^L$ be measurable with $0<\mathbb E\|b\|_2^2<\infty$. Put
$$
F=\sum_{i=1}^L b_i(\eta)\phi_i,\qquad r(\eta)=\|b(\eta)\|_2.
$$
Assume the strip is in the core, deterministic rates satisfy $w_{\min}\le u_e\le1$ there, and the typical-strip bound (6.2) holds with bad event $H$. Overall gauge invariance can be imposed when using the gauge-invariant core sector; the conditional strip proof itself holds on all $L^2$ functions.

The coefficients are fixed under every active cube update. Thus updates outside the strip still annihilate $F$. Given the full strip complement, $|F|\le\sqrt L\,r(\eta)$, so the conditional missing energy on $H$ is at most
$$
L(3L+1)\mathbb E[r^2\mathbf1_H].
$$
The private-rail argument also remains valid after conditioning: the affected coefficient is fixed under that rail update. Averaging gives
$$
D_F:=\langle F,B_{\rm in}F\rangle
\ge\tfrac12w_{\min}e^{-12\beta}\mathbb E r^2>0.
$$
Consequently
$$
\frac{\|BF\|_2^2}{D_F}
\ge c'_K w_{\min}e^{-5\beta}(1-\delta_b),
\qquad
\delta_b=
2w_{\min}^{-1}e^{12\beta}L(3L+1)
\frac{\mathbb E[r^2\mathbf1_H]}{\mathbb E r^2}.
\tag{8.1}
$$
This inequality is valid even when its right side is nonpositive. It is a useful relative bound when $\delta_b<1$.

For any fixed $q>1$, Hölder gives
$$
\frac{\mathbb E[r^2\mathbf1_H]}{\mathbb E r^2}
\le
\frac{(\mathbb E r^{2q})^{1/q}}{\mathbb E r^2}
\mathbb P(H)^{1-1/q}.
\tag{8.2}
$$
Thus a uniform family of coefficients satisfying
$$
\log\left[\frac{(\mathbb E r^{2q})^{1/q}}{\mathbb E r^2}\right]
=O(\beta),\qquad \log L=O(\beta),
$$
with fixed positive $w_{\min}$ has $\delta_b\to0$. More generally the combined logarithm of all prefactors in (8.1) may be $o(e^\beta)$. No independence between the coefficients and $H$ is used. The original deterministic-vector result is the case where the moment ratio equals one.

This does not prove the result for arbitrary outer-exterior coefficient choices. An unconditional bound on $\mathbb P(H)$ alone does not control the weighted expectation in (8.1). Nor does the argument cover coefficients depending on active links outside the strip: such coefficients produce additional terms in $Bf$, and the starting support identities fail. No actual Wilson counterexample for all outer-exterior choices is asserted here; the precise missing input is weighted concentration or a suitable uniform conditional event estimate.

## 9. New extension: direct comparison for a full two-row strip

### 9.1 Geometry and hypotheses

Consider a nonwrapping planar strip with **two rows of plaquette cells** and $L\ge1$ columns in directions 1 and 2. Include all three longitudinal rails and both vertical rung links at each of its $L+1$ separator columns. Thus every strip link is active, and their number is $5L+2$.

Work in the four-dimensional periodic $SU(2)$ Wilson law with even periods at least six, the fixed pressure regime bound on $(\log\beta)/V$, and sufficient unused layers and endpoint guard space that the planar strip and its incident plaquettes embed without periodic identifications. Pin every link outside this full strip. Each interior rung link belongs to two strip cells and four private faces in the other two transverse directions. Those private faces contain exactly one strip link. The two rung links at a separator are consecutive collinear links, so they do not share a plaquette. Private-face sets for distinct rung links are distinct. These properties, rather than a vague geometric separation, are the guards needed below.

The theorem derived here is: for $\log(L+1)=O(\beta)$, there exist constants independent of $L$ and the mesh such that
$$
\mathbb P\{\operatorname{gap}_{2\times L}(\xi)\ge c'_K e^{-10\beta}\}
\longrightarrow1.
\tag{9.1}
$$
The gap is for the conditional unit-rate single-link heat bath on all $5L+2$ links, over all square-integrable observables. Rates bounded below by $w_{\min}$ multiply the result by $w_{\min}$. This is a weak but genuine extension of the method; the proof follows.

### 9.2 Interval comparison: at most two crossing cells

Order the two rungs at a separator, then the outgoing three rails from bottom to top, then the next pair of rungs, and continue. While the two next rungs are inserted one at a time, one incoming cell closes as the corresponding outgoing cell opens. At every prefix cut, at most two cells have active variables on both sides. Pinned endpoint rungs can only remove crossings.

The two-copy splice ratio is therefore at most $e^{8\beta}$. The proof of (5.1) gives, for an interval of $n$ active links and arbitrary positive unary fields,
$$
\operatorname{Var}f\le2n e^{8\beta}\sum_e\|Q_ef\|^2.
\tag{9.2}
$$
An interval of $m$ cells has at most $5m+2$ active variables, with equality only when both endpoint separator pairs remain active. This bound accommodates free or pinned ends.

### 9.3 A separator is a two-rung block, not two independent effective chains

Integrate the three longitudinal rails in each column against their one-link unary tilts. The resulting separator chain has state space $(S^3)^2$. Its cell-column kernel lies in $[e^{-2\beta},e^{2\beta}]$, and the middle rail is shared by the two cell factors. It would be incorrect to declare two independent effective row chains.

For a two-column step, however, condition all six private rail variables on its left and right sides before integrating the middle separator. Since the two middle rung links share no plaquette, that integral factors exactly as
$$
M_{b_1}(u_1,v_1)M_{b_2}(u_2,v_2).
$$
The shared middle rail within each side makes the pair $(u_1,u_2)$, or $(v_1,v_2)$, correlated. That is harmless: the subsequent rail integrations are separate positive transformations on the two **joint** endpoint variables, and the cross-ratio preservation argument applies to joint kernels without component independence.

Call a middle separator good when both $|b_1|,|b_2|\ge4-K/\beta$. For $\beta\ge K$, let $r_*=2-K/\beta\ge1$. The Hessian estimate in §6 bounds the logarithmic cross ratio of the product by
$$
\frac{8\beta}{r_*}+C.
$$
This bound survives all rail integration. The normalized-row inequality, even with arbitrary positive future or past weights, therefore gives a total-variation deficit at least
$$
c\exp(-4\beta/r_*)\ge d_K e^{-2\beta},
\tag{9.3}
$$
because $4\beta/(2-K/\beta)\le2\beta+2K$. Here $d_K>0$ is independent of the remaining exterior. The same estimate holds in both directions for the full separator block.

### 9.4 Probability of specified bad separator blocks

Choose $K$ so large that
$$
p_0=C_\alpha^4e^{-\alpha K}<1/128,
\qquad p=2p_0<1/64.
$$
A bad separator has at least one bad rung. For any $k$ specified distinct separators, choose one of their two rung indices to witness each bad event. There are at most $2^k$ choices. In each choice all selected rung private-face sets are distinct, so pressure gives probability at most $p_0^k$. Thus
$$
\mathbb P\{k\text{ specified separator blocks are bad}\}\le p^k.
\tag{9.4}
$$
No independence across separators or between their two exterior fields is used.

Choose $h$ divisible by four with
$$
h=4\left\lceil A_K e^{2\beta}/4\right\rceil,
\qquad A_K\ge4\log(8)/d_K.
$$
Each full $h$-cell separator interval contains $h/2$ disjoint two-cell steps with distinct middle separators. Except on an event of probability at most
$$
2^{h/2}p^{h/4}=(4p)^{h/4}\le e^{-c h},
$$
at least $h/4$ of them are good. Equation (9.3) then makes the forward contraction at most
$$
(1-d_K e^{-2\beta})^{h/4}\le1/8<1/4.
$$
The reverse contraction has the same bound for arbitrary pinned interval endpoints. A union bound over all full intervals gives failure probability at most $Le^{-ch}$. If no full interval exists, this bad event is empty.

### 9.5 From separator block angles back to single-link updates

The forward–reverse argument of §5 applies on the block state space $(S^3)^2$, giving maximal correlation at most $1/4$ between adjacent selected separators after all other selected separators are pinned. The marginal single-block heat bath therefore has gap at least $1/2$. The degree-two sweep argument gives the same two-colour projection inequality with constant $c_0$.

In the full strip, conditioning one colour of selected separator **pairs** splits the remaining variables into independent intervals of at most $2h$ cells. Each has at most $10h+2$ active single links. Tensorizing (9.2), then adding the two colour bounds, gives
$$
\operatorname{gap}_{2\times L}(\xi)
\ge\frac{c_0e^{-8\beta}}{4(10h+2)}
\ge\frac{c_0}{4[10(A_K+4)+2]}e^{-10\beta}
\tag{9.5}
$$
on the good event. The last inequality uses $h\le(A_K+4)e^{2\beta}$ for $\beta\ge0$. The zero/one-selected-separator cases are covered because one colour projection is projection onto constants. This proves (9.1), including all conditional $L^2$ observables and the explicit interval constants.

The probability tends to one since $\log L=O(\beta)$ while $h\asymp e^{2\beta}$. For strip-supported functions with outer-cube-exterior coefficients, the support identity and any subsequent averaging require the same care as in §§6–8.

### 9.6 What this extension does and does not solve

On the prescribed slope, $R^2e^{-10\beta}=R^{2-110/(3\pi^2)+o(1)}$ decays. Even a hypothetically constant separator spacing would leave the current interval estimate's $e^{-8\beta}$ cost, already above the critical coupling exponent $6\pi^2/11$.

Thus improving only the screening distance while retaining this particular worst-configuration splice estimate cannot make the displayed two-row bound pass the matched inverse-square criterion. An improved interval comparison using more of the actual Wilson fields, a different update comparison, or stronger collective information would be needed. This statement concerns the cost of the proven comparison. It is not a lower limitation on all possible proofs, not an upper bound on the true strip gap, and not evidence that the actual width-two gap is small.

## 10. Remaining scope and closure

The full-ribbon proofs correctly distinguish conditional independence after pinning, marginal maximal correlation after integration, and equilibrium averaging before normalization. The source estimates do not silently tensorize the unfrozen Wilson law or replace a worst-wall statement by a typical-wall statement.

The unproved extension toward Yang–Mills must cover the coherent observables on supports enlarged by the required operator actions, or otherwise supply a valid sector closure. It must also handle the relevant physical-size cross-section and continuum passage. Strong restricted algebra bounds, typical one-pair angles, and deterministic signed-sum coercivity are useful verified inputs, but the explicit Gaussian control shows why none alone supplies the full physical energy inference.

The source packet, identity manifest, read-scope record and receipt preserve the distinction between new complete reads, the byte-identical pressure reuse, the independently proved extensions and excluded numerical/formal work. No source, peer file or external application was modified.
