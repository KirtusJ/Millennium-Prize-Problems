# B4 independent exact-byte review of the mixed-score theorem and localization synthesis

**Research author:** Kirtus Justus, with disclosed ChatGPT assistance.  
**Reviewer:** `/root/g4_physical_continuation`, internal same-model-family specialist for Director B4.  
**Date:** 29 November 2026.  
**Disposition:** The mixed-score theorem passes without a required mathematical correction. One scope sentence in the synthesis required narrowing; root accepted and applied the correction. The final reviewed synthesis passes within the primary-source boundaries stated below.

## 1. Exact input versions and read scope

The mixed-score manuscript was read completely first at **19,038 bytes**, SHA256 `dd0f181b7f9e5738b40ed5ac3139edf6add39a731b4687f62b0e1c766c3a68d5`, and then completely at its final **19,080-byte** version, SHA256 `b14c530c44eba85d32cd7de819ead5ebc6390e63ef8a221bc2328da43fde2599`, Git blob `435d29f3972dbf6097b0e0093457053c29935d63`. All 290 lines were read. The final change inserts only the 42-byte phrase making the positive core floor $u_0$ fixed during refinement; removal reconstructs the initial hash exactly. This is the needed interpretation for the stated diverging scaled margin.

The synthesis was completely read in two untruncated parts at **28,075 bytes**, SHA256 `303a41126eacb46e51287160d5440b6911828cd72ad506b038c2d13b5811dc00`, then checked against the final wording correction at **28,125 bytes**, SHA256 `c8bce28815de9c1d165e34bf9eaefac4a9d20ecb68793fe17bbc743dff191a6a`. The final snapshot is retained. The earlier attempt to read the 28,060-byte version had a truncated tool output; that attempt is not counted as a complete read. The later two-part reading covered the entire corrected 28,075-byte file, including the resolved scaled-gap-margin sentence in §2.

For the independent support and tensor review, I additionally read completely the pinned localization sources `plaquette-sector.md`, `higher-spin.md` and `separated-products.md` at `a2f669e9ea7b9f9b0cddc9ef6156551b4dce81a8`. Their exact identities are added to the manifest with the role “root-theorem prerequisite.” The root theorem was checked from these source proofs and independently reconstructed algebra, rather than by adopting another reviewer’s conclusion.

The separate `audit.md` records the eight original complete ribbon/core reads, the byte-identical pressure reuse, and the two new ribbon extensions. I did not newly read the primary threshold, profile, boundary or leakage files. Their statements in the synthesis remain attributed to root and the assigned companion source reviewers. Full reading of a synthesis is not represented as a fresh source audit of every summarized claim.

No mathematical computation program, formal build, replay, array, numerical quadrature or external model was used. File copying, line/byte counting and hashes are mechanical identity checks only. Neither Z4 Q1 nor Q2 was audited or adopted.

## 2. The finite-jet claim is coercive at the stated order

The key improvement is valid on the full finite-dimensional space $V_d$ of mean-zero sphere polynomials of degree at most $d$, not only on class functions. Put $N_d=\max\{0,2d-4\}$.

The Lie algebra commutator identities express each single generator as a constant multiple of a commutator of the other two. Replacing one letter at a time expresses every word of length 1, 2 or 3 as a linear combination of words of length 4. This is an operator identity with constant coefficients, so it can be used at one point; it is not an inference from a fourth derivative along just one direction.

If every fourth-word function has zero ordinary-coordinate jet through $N_d$, then applying up to $N_d$ further smooth vector fields gives zero for every Lie word of lengths 4 through $N_d+4$. The commutator identities supply lengths 1 through 3. Since $N_d+4\ge2d$, all positive-order derivatives through $2d$ vanish. The Lie frame is nonsingular, so the ordinary derivatives vanish as well, by induction on derivative order.

In stereographic coordinates the numerator of
$$
(1+|z|^2)^d[g(U(z))-g(1)]
$$
is a polynomial of degree at most $2d$. Its constant term and all remaining coefficients vanish. Thus $g$ is constant on the sphere; its Haar mean is zero, so it is zero. This proves injectivity of the low-jet map. Finite-dimensional norm equivalence then gives the lower bound on the sum of low numerator coefficients.

The argument includes $d=1,2$, where $N_d=0$: the values of all 81 fourth words already determine the nonconstant degree-at-most-two polynomial. It does not incorrectly discard lower derivatives, because the commutator step recovers them.

Right translation of the quaternion chart preserves degree and Haar norm. Under the source's left-insertion derivative convention it also preserves the words; equivalently, any alternative invariant-frame convention rotates the generator bases orthogonally and leaves the summed tensor norm unchanged. The coefficient lower bound is therefore uniform in the sphere center. No continuous global choice of local chart frames is required.

## 3. Tilt estimate, sharpness and normalization

Set $r=(1+\kappa)^{-1/2}$. On the chart ball $|z|\le r$, the Jacobian has a fixed positive lower bound, the tilt exponent loses at most two, and
$$
d_0(\kappa)\le C e^\kappa(1+\kappa)^{-3/2}.
$$
The tilted coordinate density is consequently at least $c r^{-3}$ there. For the fourth-word numerator $A_W$, positive definiteness of the monomial Gram matrix after scaling gives
$$
\int_{|z|\le r}|A_W(z)|^2dz
\ge c_d r^3\sum_{|\alpha|\le2d}|a_{W,\alpha}|^2r^{2|\alpha|}
\ge c_d r^{3+2N_d}\sum_{|\alpha|\le N_d}|a_{W,\alpha}|^2.
$$
This estimate allows cancellations among different polynomial degrees: it uses the smallest eigenvalue of the full fixed-degree Gram matrix, not orthogonality of monomials. The stereographic denominator is uniformly bounded on this ball. Combining the density, Gram and jet estimates proves
$$
\int J_4(g,U)\,d\nu_{\kappa,n}
\ge c_d(1+\kappa)^{-N_d}\|g\|_{\rm Haar}^2.
$$

The asserted sharpness concerns this tilt exponent only and is correct. For $d\ge3$, the mean-zero polynomial $(1-U_0)^d$ minus its Haar mean has fourth derivatives vanishing to order at least $2d-4$ at the tilt center. Gaussian polar moments give an upper bound $O(\kappa^{-(2d-4)})$, while the fixed polynomial has positive Haar norm. No smaller uniform exponent can hold. For $d=1,2$, a lower bound growing as a positive power of $\kappa$ is impossible because the fourth derivatives of a fixed polynomial are bounded.

The Casimir normalization also checks. With quaternion generators and no factor one half, the character eigenvalue is $\ell(\ell+2)$. Summing squared fourth-word norms gives the fourth power of this Casimir. For $U_0=\chi_1/2$, the Haar integral is $3^4/4=81/4$. The pointwise count has 21 scalar quaternion words and 20 in each imaginary direction, hence $J_4(U_0)=20+U_0^2$ and the same Haar average.

The resulting single-face form exponent is $8+2N_d=\max\{8,4d\}$. In particular the claimed improvement at $d=2$ is substantive; the fundamental $d=1$ power eight was already available in the pinned source and is not incorrectly claimed as new.

## 4. Mixed link derivatives and fixed-size tuple isolation

There is no hidden derivative-of-frame error in identifying the mixed face derivative with the holonomy tensor. Vary each of the four distinct link coordinates once. The varied plaquette can be written exactly as the ordered product of four generator exponentials with their original prefix conjugations, followed by the original holonomy. These four conjugated or signed bases are fixed for this parameterized product at the given configuration. Taking the mixed derivative gives an ordered fourfold Lie word. Summing the squared tensor over all choices removes the separate orthogonal basis changes pointwise.

For the missing-edge argument, deleting one link leaves six three-edge return paths with pairwise disjoint interiors. Their union has no elementary four-cycle. After integrating that link, the conditional mean depends only on this return-path graph and on the other $k-1$ source faces. The 16-step separation makes those faces disjoint from that graph and from one another. Thus only $k-1$ complete elementary face cycles remain. Every target $k$-tuple consequently has some active edge missing from this dependence graph.

A distinct raw source tuple also misses a target edge: its separated four-cycles identify its constituent geometric faces. This uses the source convention of one geometric face, with orientation irrelevant for an $SU(2)$ character; opposite oriented descriptions are not additional distinct faces. Coefficients and rates fixed by outer pins have zero derivatives in the active links. The displayed identity
$$
D_T(BF)=t_Ta_TD_Tg_T
$$
therefore holds pointwise, including when different tuple placements overlap.

The fixed tuple size and the exclusion of trivial character factors are necessary. With different tuple sizes, an integrated larger tuple could retain a target smaller tuple. With a trivial factor, the coefficient norm could include a component annihilated by all four derivatives in that coordinate. The manuscript explicitly excludes both shortcuts.

## 5. Conditional tensor positivity, probe overlap and exterior coefficients

### Product structure is used only after the correct conditioning

Choose one active link in each separated face and freeze all other links. No plaquette contains two selected links. The conditional density therefore factors into independent linear tilts with magnitudes at most $6\beta$, even though their parameters may depend on common frozen data. The transformation from each selected link to its face holonomy is separately Haar preserving. It does not mix selected variables.

The one-coordinate score inequality is a positive quadratic-form inequality on $V_d$. Summing it over an orthonormal coefficient basis gives the vector-valued version. On a tensor in $V_d^{\otimes k}$, the product of these positive form operators is bounded below by the product of their scalar lower bounds. This can also be proved by applying the vector-valued inequality successively. Each factor remains Haar mean zero because every character in it is nontrivial, including after a coordinate translation. Thus
$$
E[J_T(g_T)\mid\text{all other links}]
\ge c_d^k(1+6\beta)^{-kN_d}
$$
for coefficient norm one. This is valid for arbitrary tensors; it does not assume a rank-one coefficient array or unconditioned independence of plaquette holonomies.

### Adjoint and Gram estimates

All $4k$ raw derivatives concern distinct active links and commute with one another. Their number is even, giving the positive sign in the adjoint integration-by-parts identity. Separation ensures that derivatives on one face do not act on another face's density-score factors. Consequently the arbitrary tensor probe expands as the corresponding linear combination of products of single-face probes.

At fixed $d,k$, values and Lie derivatives through order eight on each face have bounded norms. Density differentiation contributes at most four powers of $1+6\beta$ per face. Hence the supremum bound $C_{d,k}(1+6\beta)^{4k}$ is justified with constants allowed to depend on $d,k$.

The Gram zeros are exact integration-by-parts zeros. If one active target edge is absent from the source score support, the corresponding target derivative annihilates the source probe, regardless of long-range Wilson correlations. A closed single-face score support has vertex diameter at most six, so it cannot meet two target faces separated by 16. A nonzero entry must therefore match the $k$ target faces bijectively to the $k$ source faces. For a fixed target face, choosing one of its four edges, one of at most 19 equal/cofacial links, and one of six incident faces gives at most 456 candidates. The row count $k!456^k$ is a valid overestimate.

The absolute Gram row sum bounds the synthesis operator from coefficient $\ell^2$ into the Hilbert space. Its adjoint has the same norm, so the squared sum of pairings with $BF$ is bounded above by that norm squared times $\|BF\|^2$. This is the required direction of duality; a lower Gram bound or independence of the probes is unnecessary.

### The denominator and pin-dependent coefficients

At most $6M$ tuple terms change under one link update. Conditional Cauchy–Schwarz and the contraction property of $Q_e$ give the stated denominator bound using the supremum norm of a normalized tensor. No extra factor four is needed from subtracting a conditional mean: $Q_e$ is an orthogonal projection in the relevant $L^2$ norm.

For every tuple contributing to the core denominator, its total rate $a_T$ is at least $u_0$ and at least its interior rate sum. Thus
$$
a_T^2\ge u_0\sum_{e\in I\cap\cup T}u_e.
$$
Combining this with the squared score pairing yields exactly the exponent $k\max\{8,4d\}$ and the factor $u_0/M$.

Arbitrary measurable dependence of coefficients on the pinned **outer** exterior is harmless here: all estimates are uniform and proved on every fixed outer fibre before averaging. Zero coefficient tensors may be omitted fibrewise. Finite forms can then be integrated. This differs from the typical-ribbon theorem, where a bad set is discarded and coefficient-weighted exceptional energy must be controlled. Coefficients depending on active links would invalidate the derivative-isolation argument and are not included.

## 6. Synthesis checks and the resolved correction

Sections 5 and 6 of the synthesis agree with the independently checked ribbon and two-link source proofs. In particular:

- The interval constants $2n$, $c_0/[4(6h+1)]$ and $c_0/76$ are correct.
- The exponent-five result retains the pressure factor's bounded $(\log\beta)/V$ regime, one-cell width, and the difference between typical and all exteriors.
- The deterministic signed-sum error and the new Hölder coefficient extension have the correct weighted exceptional expectation.
- The direct width-two summary accurately records the complete new proof in `audit.md`: two-rung blocks, correlated side integrations handled by joint positive kernels, two crossing cells, specified-block probability bound, and exponent ten. It correctly describes a method limitation rather than a true-gap upper bound.
- The two-link statement retains its normalized-kernel control and realizable bad exteriors. The score constants and new tensor exponent agree with the freshly read primary score sources and the theorem checked above.

One sentence required narrowing. The 28,075-byte synthesis said that without coefficient concentration control an outer-exterior coefficient could select the bad set. But $H$ is generally measurable in the whole strip complement, which is larger than the pinned outer cube exterior. The given argument does not establish that an outer-exterior coefficient can literally select $H$. The justified statement is that its unconditional probability alone does not bound the coefficient-weighted error.

Root replaced that sentence with:

> Without that concentration control, the unconditional bad-event probability does not by itself bound the coefficient-weighted error.

The exact replacement gives the final 28,125-byte hash recorded above. This resolves the scope issue without changing the result or any formula. The review does not assert an actual Wilson counterexample for all outer-exterior coefficient choices.

The introduction accurately distinguishes root's broader source inventory from each child receipt, excludes independent certification of the Z4 numerical handoff, preserves the external A4/G4 roster and identifies the reviewers as internal. Root's own complete-source readings and external-head observations remain root provenance; I did not independently refresh those external heads or read the Z4 handoff. My pressure operation was a new identity check and bounded reread with prior full-text reuse, and is recorded as such in my receipt.

## 7. Gaussian control, leakage algebra and the final interpretation

The Gaussian sparse-support control in synthesis §7 is directly supported by the complete control/core source reads. The maximal correlation $1/(6+\mu^2)$ yields the all-chaos conditional block gap, while the physical spatial zero-mode energy tends to zero at $\mu=a^2$. It is a logical obstruction to unrestricted inference from the restricted class, not a purported Wilson counterexample.

The additional finite-regulator closure argument is algebraically sound conditional on the pinned leakage witness, whose primary audit belongs to the other reviewer. Since the positive finite-volume Wilson density has a positive minimum, $W_{\rm rec}/\rho$ is in $L^2(\mu)$. Its continuous functional annihilates the closed additive-face span, and the nonzero witness supplies the displayed positive distance lower bound. This finite-regulator continuity does not give a uniform refinement bound on the representer norm.

The block identity
$$
PG^2P=(PGP)^2+(QGP)^*(QGP)
$$
is exact for the finite-regulator bounded self-adjoint generator. It explains why a restricted second-to-first moment margin can come from leakage rather than from a lower compressed energy. Controlling the sum $G$ on a proposed space also does not automatically establish the individual-projection closure required by the filter.

The new four-state example checks independently. The normalized vectors $v_+,v_-$ have energies $\delta,2-\delta$; $xy-\rho$ has energy 2. For the displayed readout the four values are
$$
\pm\sqrt{\frac{2(1-\delta)}{2-\delta}},\qquad\pm\sqrt2,
$$
so its supremum is $\sqrt2$ and its values distinguish all four states. Its first moment is $\delta(3-2\delta)$, second moment $\delta(4-3\delta)$, and the difference is $\delta(1-\delta)>0$. Its mass $1-\delta$ at energy $\delta$ makes the resolvent diverge as stated. In fact the squared leakage from its one-dimensional span is $4\delta(1-\delta)^3$, an immediate consistency check of the block identity. The source correctly restricts this example to the linear span, since arbitrary functions of the readout recover the full algebra.

Sections 2–4 of the synthesis were read completely, including the corrected statement about a margin in the scaled local gap. Their detailed new profile/boundary primary review is assigned elsewhere; no fresh certification of all their source derivations is implied here. The Gaussian paragraph in §4 and the transfer interpretation match the independently checked core calculation.

The final conclusions preserve the essential limits: fixed spin and tuple size, separated constituent faces, controlled incidence, restricted noninvariant observable spaces, and no useful uniform continuum leakage bound. Neither the mixed-score result nor the ribbon extensions establish the full interacting core estimate or a Yang–Mills mass-gap theorem.
