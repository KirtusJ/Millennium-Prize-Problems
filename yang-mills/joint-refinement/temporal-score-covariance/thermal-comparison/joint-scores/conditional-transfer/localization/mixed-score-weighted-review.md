# Independent finite-jet and weighted-synthesis review

Author: **Kirtus Justus**, with ChatGPT assistance disclosed as Director B4 analytical review.

Reviewer: /root/a4_rotor_continuation, an internal same-model child. This is not external Director A4 certification.

Date: 2026-11-29.

## 1. Exact artifacts and scope

The root manuscript mixed-score-coercivity.md was fully read at the final 19,080-byte version, SHA256 b14c530c44eba85d32cd7de819ead5ebc6390e63ef8a221bc2328da43fde2599, Git blob 435d29f3972dbf6097b0e0093457053c29935d63. It has 290 lines. The assigned independent analytical certification is **Sections 2–3, lines 65–173**, including the finite-jet injectivity, uniform tilted estimate, sharpness and normalization. The remaining sections were read for context; their separate plaquette-graph, score-support and tuple-isolation dependencies belong to the other reviewers' source scopes.

An earlier 19,038-byte version, SHA256 dd0f181b7f9e5738b40ed5ac3139edf6add39a731b4687f62b0e1c766c3a68d5, was hashed before a preliminary bounded read of lines 1–245. The final version was separately hashed and reread completely. Its explicit fixed positive core floor in the refinement consequence is present. No claims here are bound only to the preliminary version.

Root's localization-audit.md was read completely through Sections 1–4, lines 1–174; Sections 5–8 were not fully read in this unit. The final artifact has 28,125 bytes and 366 lines, SHA256 c8bce28815de9c1d165e34bf9eaefac4a9d20ecb68793fe17bbc743dff191a6a, Git blob 497774eca207256a8065a9d130982c53ea237e5a. The initial, intermediate and final identities are recorded below:

- Initial SHA256: 80de095aa72a9221b0dcb3e890debc60852b28f35e64a00a07eb49deccc9d00e.
- Initial Git blob: 442d5cfd15b3d0303d7a228630024bf8f964823b.
- Intermediate 28,075-byte SHA256: 303a41126eacb46e51287160d5440b6911828cd72ad506b038c2d13b5811dc00.
- Intermediate Git blob: f9f7356f70845dddbb63250176acd6aa1abd98f7.
- Final SHA256: c8bce28815de9c1d165e34bf9eaefac4a9d20ecb68793fe17bbc743dff191a6a.
- Final Git blob: 497774eca207256a8065a9d130982c53ea237e5a.

The intermediate artifact was checked to equal the initial snapshot with exactly one sentence replaced, and that corrected paragraph was reread. A subsequent final change was confined to one sentence in Section 5, line 257: it replaced an exterior-coefficient selection assertion by the qualification that unconditional bad-event probability alone does not control the coefficient-weighted error. The full text difference was inspected, including its two neighboring context lines, and Sections 1–4 were verified byte-for-byte unchanged. This bounded check does not turn the remaining Section 5 argument into an independent source audit. All three exact snapshots are retained. The qualification in Section 5 below is resolved.

No mathematical source was changed by this reviewer. No scientific program, numerical quadrature, simulation, formal build, external model or external publication was used. File hashing, copying and deterministic text replacement checks establish byte identity only.

## 2. Finite-jet injectivity passes

The derivative convention is quaternion generators i,j,k without the representation-theory factor 1/2. Their commutators have coefficients of magnitude two. Using the left-multiplication derivative convention, right translations commute with the derivative fields; the opposite invariant-field naming convention would merely rotate the generator bases and leave the summed tensor estimates unchanged.

Let V_d be the finite-dimensional space of degree-at-most-d polynomial functions on S³ with Haar mean zero, and let

$$
N_d=\max(0,2d-4).
$$

The target data are the coordinate jets through order N_d of the 81 **raw fourth-word derivatives** Wg. They are not the jets of their squared absolute values.

Each generator is a constant multiple of a commutator of the other two. Replacing a letter by this commutator increases every resulting word length by one. Iterating expresses any word of length one, two or three as a linear combination of words of length exactly four. The identity is an operator identity, with constant coefficients; it does not presume that the fields commute.

If every raw fourth-word coordinate jet through N_d vanishes at a point, applying any at most N_d further fields gives vanishing of all words of lengths four through N_d+4 at that point. Smooth coefficients cause no problem: a differential operator of order at most N_d annihilates a zero coordinate jet of that order. The commutator replacements also give all word values of lengths one through three.

Because N_d+4≥2d, all positive-order Lie derivatives through 2d vanish. An invertible smooth tangent frame expresses coordinate derivatives as combinations of Lie derivatives of no greater order, including lower-order terms from differentiating the frame coefficients. All those positive-order derivatives have just been shown to vanish.

In the stereographic chart,

$$
U(z)=\frac{(1-|z|^2,2z)}{1+|z|^2},
$$

the function

$$
P(z)=(1+|z|^2)^d[g(U(z))-g(1)]
$$

is a polynomial of degree at most 2d. This remains true for a representative of lower ambient degree after multiplying its denominator up to the d-th power. The zero value at the origin and the vanished positive-order coordinate derivatives make every Taylor coefficient of P through degree 2d zero. Hence P vanishes identically. Continuity at the omitted stereographic pole makes g constant on all S³, and its Haar mean zero makes it the zero member of V_d.

This proves injectivity at a point. Left Lie differentiation preserves ambient polynomial degree because its ambient vector-field coefficients are linear. For

$$
A_W(z)=(1+|z|^2)^d(Wg)(U(z))
      =\sum_{|\alpha|\le2d}a_{W,\alpha}z^\alpha,
$$

multiplication by a smooth nonvanishing denominator identifies the low coefficient jet with the low raw-derivative jet. Thus the map

$$
g\longmapsto(a_{W,\alpha}:|\alpha|\le N_d,\ W\text{ a fourth word})
$$

is an injective linear map on a fixed finite-dimensional normed space. Compactness of its Haar-unit sphere gives

$$
\sum_W\sum_{|\alpha|\le N_d}|a_{W,\alpha}|^2
\ge c_d^{(0)}\|g\|_{\rm Haar}^2
$$

with a strictly positive constant depending on d. There is no asserted uniformity as d grows.

Quaternion right multiplication is an orthogonal map in the ambient four-dimensional coordinates, so it preserves polynomial degree and Haar norm and moves the chart center arbitrarily. The same constant therefore works for all centers. The pointwise derivative/jet argument, including d=1 and d=2 where N_d=0, is sound.

## 3. The tilted estimate and its exponent pass

Put

$$
r=(1+\kappa)^{-1/2},\qquad
\nu_{\kappa,1}(dU)=d_0(\kappa)^{-1}e^{\kappa U_0}\,dU.
$$

On |z|≤r≤1, the Haar chart Jacobian has an absolute positive lower bound and

$$
1-U_0(z)=\frac{2|z|^2}{1+|z|^2}\le2r^2.
$$

For κ≥1, the polar integral and the elementary inequalities

$$
1-\cos t\ge2t^2/\pi^2,\qquad \sin^2t\le t^2
$$

bound its normalization above by Ce^κ κ^{-3/2}. Enlarging C handles 0≤κ≤1, so

$$
d_0(\kappa)\le Ce^\kappa(1+\kappa)^{-3/2}.
$$

Since κr²≤1, the probability density in this chart ball is consequently at least c r^{-3} against Lebesgue measure.

For a polynomial numerator A_W of degree at most 2d, scale z=ry. The monomial Gram matrix on the unit three-ball is positive definite, because a polynomial vanishing almost everywhere on a ball is zero. Its smallest eigenvalue gives

$$
\int_{|z|\le r}|A_W(z)|^2\,dz
\ge c_d r^3\sum_{|\alpha|\le2d}|a_{W,\alpha}|^2r^{2|\alpha|}.
$$

This step controls possible cancellation between low and high degrees; an informal retention of only low monomials inside the square would not suffice. Since r≤1, the right-hand side is at least

$$
c_d r^{3+2N_d}\sum_{|\alpha|\le N_d}|a_{W,\alpha}|^2.
$$

The denominator relating |A_W|² to |Wg|² is at most 2^{2d} on this ball. Multiplying by the density lower bound, summing the 81 words and using the injective coefficient estimate proves

$$
\int J_4(g,U)\,\nu_{\kappa,n}(dU)
\ge c_d(1+\kappa)^{-N_d}\|g\|_{\rm Haar}^2
$$

uniformly in κ≥0 and the center n. This is the claimed exponent, with the stated fixed-degree dependence of the constant.

For d≥3, the proposed sharpness test

$$
g_d(U)=(1-U_0)^d-\int(1-U_0)^d\,dU
$$

has fixed nonzero Haar norm. The constant subtraction disappears after differentiation. Its nonconstant part vanishes to order 2d at the tilt center. Four smooth first-order fields can reduce vanishing order by at most four, giving Wg_d=O(|z|^{2d-4}). Its squared score is therefore O(|z|^{4d-8}) locally.

A lower bound d0(κ)≥c e^κ κ^{-3/2} follows by integrating a centered ball of radius κ^{-1/2}. Combined with the Gaussian polar upper bounds, it gives the matching upper moment bound C_d κ^{-(2d-4)} for the local score integral. Outside a fixed neighborhood, bounded polynomial derivatives and the strict loss in U0 make the contribution exponentially small after normalization. Thus an asserted uniform lower estimate with exponent p<2d−4 contradicts this fixed g_d as κ grows.

For d=1,2, exponent zero cannot be replaced by a negative exponent: for any fixed nonzero g, the score is bounded on compact S³, while such a right-hand side would grow as a positive power of κ. These observations prove sharpness of the **tilted fourth-score exponent**. They do not prove that the later squared-duality or heat-bath form exponent is optimal.

## 4. Casimir and quaternion normalization pass

With the chosen generators, the positive Casimir −Σ_aX_a² acts on spin ell/2 as ell(ell+2), and commutes with every X_a. Haar integration by parts and summing one word letter at a time therefore give

$$
\sum_{a_1,\ldots,a_4}
\|X_{a_1}\cdots X_{a_4}g\|_{\rm Haar}^2
=\sum_{\ell=1}^d[\ell(\ell+2)]^4|c_\ell|^2
$$

for the stated class-function expansion.

The fundamental normalization can also be checked without using a cited score formula. A product of four quaternion basis units from {i,j,k} is, up to sign, one of {1,i,j,k}. There are 21 scalar products: three words using one unit four times, and 18 permutations of two copies each of two distinct units. The remaining 60 products are distributed equally among the three imaginary axes, twenty each. Acting on g(U)=U0 therefore gives

$$
J_4(U_0,U)=21U_0^2+20(U_1^2+U_2^2+U_3^2)
=20+U_0^2.
$$

Since the Haar mean of U0² is 1/4, its integral is 81/4. This agrees with chi_1=2U0, Haar norm squared 1/4 and Casimir 3, whose fourth power is 81.

No required change to Sections 2–3 was found. The limited certificate here should not be expanded to a fresh source audit of the tuple-graph and score-adjoint constructions in later sections.

## 5. Weighted synthesis review and one resolved wording error

The assigned Sections 1–4 of localization-audit.md agree with the complete four-source audit in the companion audit.md. In particular:

- The ordered-product square completion cancels all possibly noncommuting residual coefficients before positivity is used.
- The common kernel and original linear-tent form domination are applied before squaring.
- The new profile is admissible and has exact A=23/105, B=2953/37800 and L=1747/3360.
- Its new threshold L/A=1747/736 and A/B=8280/2953 are correct.
- The strict exterior-axis quotient below 183/100 is analytically certified.
- The squared-taper boundary obstruction, its limit order and the first-chaos-only Gaussian core calibration retain the required qualifications.

Root gives a slightly sharper pointwise upper bound than the companion proof: q(1+r)≤q+r≤1−m implies

$$
u\le m[1+(1-m)/2]\le1.
$$

For the first derivative, m+r≤1 implies m(1+r)≤m(2−m)≤1, so u_m≥1/2. The displayed derivative and moment calculations recompute correctly. The unusual expanded gradient expression in root's Section 3 simplifies to

$$
1+\frac14\left(\frac2{15}+\frac2{105}+\frac1{140}\right)
=\frac{1747}{1680},
$$

and its half is the required L.

One required wording correction was reported in the initial root synthesis. Its Section 2 said that the unnormalized comparison had a numerator margin δA/R². Under γ_R=(L/A+δ+o(1))/R², W1=AR⁴+o(R⁴) and D1=LR²+o(R²), the actual numerator is

$$
\gamma_RW_1-D_1=\delta A R^2+o(R^2).
$$

The displayed resulting gap and physical-energy formulas were already correct. Root replaced that sentence with “a margin δ>0 above L/A in the scaled local gap.” The entire 28,075-byte intermediate file was verified to equal the initial snapshot with that one sentence replaced; the corrected paragraph was reread. The subsequent final Section 5 wording change left all of Sections 1–4 byte-for-byte unchanged. This finding is **resolved**, with no remaining displayed-equation or constant change required.

The root synthesis's statements about its own wider reading and other reviewers remain root provenance. This reviewer certifies its Sections 1–4 against the four assigned source texts and retained prerequisite audit. The isolated final wording change and adjacent lines in Section 5 were inspected only for the stated bounded delta; the rest of Sections 5–8 is outside this reading and analytical scope.

## 6. Final disposition

Both assigned root reviews pass at their final exact bytes:

1. mixed-score-coercivity.md: finite-jet and tilted fourth-score Sections 2–3; complete manuscript read for context.
2. localization-audit.md: bounded complete read and analytical check of Sections 1–4; initial numerator-scale wording corrected and final replacement verified.

The constants are fixed-degree constants. Neither review supplies a growing-cutoff bound, invariance of a restricted interacting observable class, an all-state Wilson core estimate, a continuum construction or a Yang–Mills mass gap. These limits are substantive parts of the acceptance.
