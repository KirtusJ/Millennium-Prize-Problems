# Exact-file review of finite-spin mixed-score coercivity

**Research author:** Kirtus Justus, with disclosed ChatGPT assistance.  
**Reviewer:** /root/a4_response_continuation, internal B4 specialist using the same inherited model family.  
**Date:** 29 November 2026.  
**Disposition:** all six sections of the final manuscript pass this analytical review within their stated hypotheses. One refinement-scope clarification was requested and incorporated. No required correction remains.

## 1. Exact target and read boundary

The final target is mixed-score-coercivity.md, **19,080 bytes**, SHA256 **b14c530c44eba85d32cd7de819ead5ebc6390e63ef8a221bc2328da43fde2599**, Git blob **435d29f3972dbf6097b0e0093457053c29935d63**. An exact copy is retained under snapshots/mixed-score-coercivity-reviewed.md. Every section, equation and qualification was read completely at these final bytes.

The initial complete read concerned the 19,038-byte version, SHA256 dd0f181b7f9e5738b40ed5ac3139edf6add39a731b4687f62b0e1c766c3a68d5. The refinement consequence needed an explicit fixed positive core floor $u_0$, because the displayed form constant contains that factor. Root added that hypothesis before (1.3), and this reviewer reread the complete final file. The change does not alter the finite-fibre theorem.

The source prerequisites are the exact five texts already completely read for this child's plaquette audit at G4 pin a2f669e9ea7b9f9b0cddc9ef6156551b4dce81a8: plaquette-sector.md, higher-spin.md, separated-products.md, leakage.md and core.md. Their source identities and original review scope are retained under plaquette-review/. The final source report has SHA256 533a208a19d2badd5e1ef5922709fa9f9db700c7c87e3a09da002e2b512e106a. Its resolved signed-pairing presentation correction is explicitly recorded in its receipt; it does not affect the source theorems or this manuscript's normalized nonnegative coefficient lengths.

No external primary paper, scientific code, numerical control, formal build or research-model call was used for this review. The conclusions below come from direct analytical reconstruction.

## 2. Finite-jet injectivity

The word-length argument is valid for the quaternion normalization in the manuscript. Each generator satisfies an identity of the form $X_i=\pm[X_j,X_k]/2$. Replacing one letter in a word increases its length by one and gives an exact constant-coefficient linear combination of words. Repeating therefore expresses every word of length 1, 2 or 3 as a linear combination of length-four words. This does not commute arbitrary derivatives or discard a commutator.

Let $N=\max(0,2d-4)$ and suppose the ordinary jets through order $N$ of every fourth word applied to $g$ vanish at a point. A Lie word of length $4+m$, with $m\le N$, applies an order-$m$ differential operator to one of those zero jets, so its value vanishes. The preceding identities supply lengths 1 through 3. Hence all positive-order Lie words through $N+4\ge2d$ vanish.

The Lie fields form a smooth tangent frame. Iterated ordinary coordinate derivatives are linear combinations of positive-length Lie words of no greater order, with smooth coefficients. Their values through order $2d$ therefore vanish as well. Subtracting $g(n)$ also kills the order-zero coefficient. In the stereographic chart,

$$
(1+|z|^2)^d[g(U(z))-g(1)]
$$

is a polynomial of degree at most $2d$. Its entire Taylor polynomial through that degree is zero, so it is identically zero. Continuity handles the omitted pole. Haar centering removes the remaining constant. This proves injectivity on the stated space of polynomial restrictions, rather than on a chosen possibly nonunique ambient polynomial representation.

For each fourth word, its numerator after multiplication by $(1+|z|^2)^d$ still has degree at most $2d$: quaternion Lie fields have linear ambient coefficients and preserve polynomial degree. Its coefficients of degree at most $N$ vanish exactly when the corresponding low jet vanishes. An injective linear map between the finite-dimensional Haar-centered space and this coefficient space has a positive smallest norm on the unit sphere. This proves (2.5). The proof does not require a uniform constant as $d$ increases.

Right multiplication by the mode preserves polynomial degree and Haar norm. With the source convention that a left derivative differentiates $g(e^{t i}U)$, it also preserves these derivative words. Equivalently, a different invariant-field convention only rotates the fully summed tensor. Thus moving the chart center introduces no mode-dependent loss. The argument needs no globally chosen coordinate chart or tangent frame.

The low-cutoff endpoints also check. For $d=1,2$, $N=0$; the values of the fourth words already determine the polynomial modulo constants. The same argument gives the necessary derivative orders 2 and 4, respectively.

## 3. Tilt coercivity and its sharp exponent

For $r=(1+\kappa)^{-1/2}$, the cap $|z|\le r$ has a uniformly bounded-below Haar Jacobian and satisfies $1-U_0\le2r^2$. The polar estimate

$$
d_0(\kappa)\le Ce^\kappa(1+\kappa)^{-3/2}
$$

therefore gives a density at least $cr^{-3}$ with respect to coordinate Lebesgue measure on the cap. This remains valid at bounded coupling after changing only an absolute constant.

The full monomial Gram matrix through degree $2d$ on the unit three-ball is positive definite. Applied to $A_W(ry)$, it gives

$$
\int_{|z|\le r}|A_W(z)|^2dz
\ge c_dr^3\sum_{|\alpha|\le2d}|a_{W,\alpha}|^2r^{2|\alpha|}
\ge c_dr^{3+2N}\sum_{|\alpha|\le N}|a_{W,\alpha}|^2.
$$

Using the full Gram matrix matters: higher-degree terms are not simply dropped from the polynomial before squaring, so possible cancellations are correctly controlled. The stereographic denominator costs only $2^{2d}$. Multiplying by the cap density and then using jet coercivity yields precisely $(1+\kappa)^{-N}$ in (3.1).

The sharpness example is also valid. The centered class polynomial $(1-U_0)^d-\operatorname{Haar}[(1-U_0)^d]$ is nonzero and belongs to the same degree-$d$ space. Near the identity its nonconstant part vanishes to order $2d$. Four smooth vector fields lower vanishing order by at most four, so its squared tensor is $O(|z|^{4d-8})$ for $d\ge3$. A matching lower bound on the partition function follows by integrating over a cap of radius $\kappa^{-1/2}$; together with the Gaussian polar upper bound, it gives the stated moment bound $O(\kappa^{-(2d-4)})$. The complement of a fixed cap contributes only an exponentially small term times a polynomial prefactor. Thus a uniform lower estimate with a smaller decay exponent would fail on this fixed example.

For $d=1,2$, an exponent below zero would demand unbounded growth with $\kappa$ for a fixed polynomial whose fourth derivatives are bounded. This proves the claimed endpoint optimality. These conclusions concern the local tilted score norm only. They do not establish optimality of the heat-bath form exponent, which also contains the separate adjoint sup-norm loss.

The Casimir check agrees independently with the source review:

$$
\int J_4\Big(\sum_{\ell=1}^dc_\ell\chi_\ell\Big)dU
=\sum_{\ell=1}^d[\ell(\ell+2)]^4|c_\ell|^2.
$$

Commutation of the Casimir with each Lie derivative justifies summing one word letter at a time. The value $81/4$ for $U_0=\chi_1/2$ agrees with the Haar average of $20+U_0^2$.

## 4. Actual mixed link derivatives and conditioning

For a face with four independently varied links, its perturbed holonomy can be written as four generator exponentials, each with a fixed conjugated or signed frame at the original configuration, followed by the original holonomy. Taking one derivative in each variable gives the ordered fourfold tensor. Each frame change is orthogonal in its own tensor slot; summing all squared components removes them pointwise. No derivative of a moving frame has been omitted, and no independence of frames is assumed.

For several separated faces the same statement holds independently in each tensor slot, even when the observable couples their holonomies. It identifies the full link-derivative tensor norm with the corresponding ordered derivative tensor in holonomy coordinates.

Conditioning on all but one chosen link of each constituent face is decisive. The separation ensures no Wilson plaquette contains two of those chosen links. The conditional action is therefore a sum of linear functions of the individual selected quaternions, with conditional Haar-product reference measure. The resulting law is a product of linear tilts with magnitudes at most $6\beta$. Changing each coordinate to its face holonomy is Haar-preserving and orthogonal. This is an exact finite-volume Wilson statement; the joint law before conditioning need not be independent.

The single-factor estimate is a positive quadratic-form inequality on the full Haar-centered polynomial space $V_d$. It therefore tensorizes. In matrix language, if each local score Gram form is at least $aI$, their tensor product is at least $a^kI$. In the manuscript's character subspace every factor has zero Haar mean, since no trivial character occurs. Independent translations of the holonomy coordinates preserve that zero mean. The normalized tensor consequently satisfies (5.2), including arbitrary entangled coefficient tensors rather than only products of functions.

The nontrivial-character requirement in every factor is essential: a tensor that ignores one face has zero derivative in that face's four slots. The fixed-cardinality requirement is also essential for the source-support isolation; a larger source tuple could contain a smaller target tuple. Both restrictions are stated expressly and retained in the conclusion.

## 5. Support isolation, adjoint factorization and Gram bound

The extension from fundamental products to character tensors adds no new link to a raw or integrated dependence graph. After integrating a link of one source face, the return-path component has no four-cycle, and it is disjoint from the other $k-1$ source faces. A target of exactly $k$ distinct faces therefore has a missing edge. A raw term at a different unordered tuple likewise cannot contain all target edges. This proves (5.1).

Normalizing a nonzero tensor by its coefficient length $t_T\ge0$ is legitimate on each outer fibre. Measurable dependence of the coefficients on the pinned exterior causes no derivative term: all varied links are internal. A zero tensor may be omitted. The finite-dimensional bounds are uniform over the normalized coefficient sphere, regardless of its exterior-dependent direction.

The full $4k$-derivative adjoint has positive integration-by-parts sign. Within a tuple, the closed score supports are separated. Derivatives associated with one face therefore annihilate the coefficients and score factors generated by another. Expanding a normalized tensor in the character-product basis makes the full adjoint exactly the same linear combination of products of single-face adjoints. This proves its sup bound $C_{d,k}(1+6\beta)^{4k}$, with no hidden factorization of the equilibrium expectation.

For Gram sparsity, a target edge absent from the full source score support makes the entry zero by integration by parts. A single closed support has diameter at most six, so it cannot meet two target faces separated by 16. Nonzero entries require a matching of the equal-sized tuples. The $k!456^k$ row count is conservative and valid. Every entry has absolute value bounded by the square of the displayed sup norm, giving the required bounded synthesis operator. Its adjoint controls the squared sum of pairings; no positive lower eigenvalue of the score Gram matrix is required.

This yields a squared pairing loss of $(1+6\beta)^{-2kN}$ and an adjoint Gram loss of $(1+6\beta)^{-8k}$. The total power is

$$
8k+2kN=k\max(8,4d).
$$

The signs of the original tensor coefficients are already contained in the normalized function $g_T$. The scalar coefficient length in the exact pairing is nonnegative, and the duality argument squares it. There is no invalid signed scalar comparison.

## 6. Interior denominator, uniformity and retained limitations

At a link, at most six faces can occur, and each belongs to at most $M$ tuples. Thus at most $6M$ summands change. The normalized finite character tensor has a bounded sup norm depending only on $d,k$; for example Cauchy–Schwarz bounds it by

$$
\left(\sum_{\ell=1}^d(\ell+1)^2\right)^{k/2}.
$$

Orthogonal projection and Cauchy–Schwarz then give (5.8). For a contributing tuple, nonnegative rates imply that its total rate is at least its interior rate sum, and the latter contains a rate at least $u_0$. Consequently $a_T^2\ge u_0\sum_{e\in I\cap\cup T}u_e$. The theorem follows with a positive constant depending only on $d,k$.

The estimate is uniform over the pins, cube size, placements, signs and coefficient directions. The quantitative refinement statement uses fixed $d,k$, a fixed positive $u_0$ and the displayed incidence-growth condition. Averaging the fibre inequalities is valid when the forms are finite. No regularity of the coefficients in the pinned variables is needed.

The conclusions correctly stop before an all-state or invariant-domain assertion. The finite-spin constants can deteriorate, tuples have fixed size and an internal distance guard, and their incidence is controlled. Arbitrary nonlinear functions and unrestricted unions of these classes are not covered. The source's every-positive-coupling rectangle witness is cited with its finite-regulator limitation. A lower physical transfer gap or continuum construction is not inferred from the restricted stochastic moment inequality.

## 7. Final review boundary

This report certifies the complete final mixed-score manuscript within the stated hypotheses. The separate localization-sections-review.md records only the requested introductory scope and §§6–8 of the broader synthesis. It does not convert the other specialists' weighted-profile, ribbon or two-link work into fresh primary-source reads by this reviewer.

All checks were analytical. The source files and exact target were read; mechanical copying and hashing preserve identity. No target, peer branch or tracked file was edited by this reviewer.
