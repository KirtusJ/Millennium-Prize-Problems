# Second independent review: background-gauge quadratic ultraviolet coefficient

## Exact version and disposition

**Reviewer:** Director B4's G4 heat-trace reviewer, acting independently of the first coefficient reviewer.

**Date:** 2026-11-29.

**Reviewed file:** /workspace/scratch/eb2486a1f4c4/millennium-b4/yang-mills/joint-refinement/temporal-score-covariance/thermal-comparison/renormalized-paths/background-gauge.md

**Final reviewed SHA-256:** c04d21d5e9dbb1e320f96271337b5d68ac45a5c857373753b1d25ca7566932c8

**Disposition: PASS for the explicitly stated continuum background-Feynman-gauge quadratic ultraviolet calculation. No mandatory mathematical correction found.**

The independently reconstructed coefficient is
$$
 W_{\mathrm{kinetic,UV}}^{(2)}
 =-\frac{11L}{6}\log M\,\varepsilon^2
                  \int_0^T|u'(t)|^2\,dt.
 \tag{R1}
$$
The scalar part is $+L/6$ and the vector-curvature part is $-2L$. The reality count, ghost weight, Lorentz block, logarithm sign, periodic Green coefficient, and three-dimensional lattice sum all support this value.

The file was first read at SHA-256 4599a8c6bf77e2cd23cb41e054a9124be12efc4a33a05fed862d3e19bf2007d5. A byte-level reverse replacement verifies that the final revision changes only “It is constant in time” to “The diagonalizing unitary is constant in time”. This clarification correctly attaches time independence to the unitary, while the spin shift remains time dependent.

An exact copy of the final reviewed source is saved as background-gauge-primary/reviewed-background-gauge.md.

## 1. Primary operator inputs

I read [Vassilevich, hep-th/0306138v3](https://arxiv.org/pdf/hep-th/0306138), the relevant part of §3.4 on printed pages 26–28. Equations (3.46), (3.49), and (3.51) were also checked visually on printed page 27. They supply the vector curvature term, the background scalar ghost operator, and the Feynman-gauge determinant with the vector taken on the full vector space. The surrounding discussion distinguishes this from the constrained determinant and notes off-shell gauge dependence. These inputs agree with the manuscript.

The PDF used for this check has SHA-256 e819f9131352f0df3f617be60d4c2fbf47a7d42fcb267aa558cee9c592a71153 and 762,978 bytes. The saved PDF and scoped extraction are under background-gauge-primary/. This is not a whole-paper audit. The van Baal–Koller and Jaffe–Witten citations were not independently reread for this bounded coefficient review.

## 2. Vector, ghost, and reality counts

Use $e=2\pi/L$ and one displayed charged label $(n,\sigma)$, with $\sigma=\pm1$. The anti-Hermitian convention gives
$$
 D_1=i e(n_1+\sigma\alpha),\qquad
 \operatorname{ad}F_{01}=i\sigma e\alpha'.
$$
Thus the minimal covariant Laplacian is
$$
 A=-\partial_t^2+e^2|n+\sigma\alpha e_1|^2.
$$
Up to the stated interchange of the two spin eigenvalues, the Lorentz $(0,1)$ curvature block is
$$
 \begin{pmatrix}
 A&-2i\sigma e\alpha'\\
 2i\sigma e\alpha'&A
 \end{pmatrix}
 =A\mathbf1_2+2\sigma e\alpha'\sigma_y.
 \tag{R2}
$$
The Pauli matrix has constant eigenvectors, so a constant unitary gives $A+v$ and $A-v$, with $v=2\sigma e\alpha'$. There is no derivative of a polarization frame to omit. The time dependence of $v$ does not obstruct this diagonalization.

The four real vector components have effective-action weight $+1/2$ each. The two untouched Lorentz components therefore contribute $+\operatorname{Tr}\log A$. The complex Faddeev–Popov ghost contributes $-\operatorname{Tr}\log A$, canceling these two components exactly. The remaining contribution is
$$
 W_{n,\sigma}
 =\tfrac12\operatorname{Tr}\log(A+v)
  +\tfrac12\operatorname{Tr}\log(A-v).
 \tag{R3}
$$

There is no additional reality factor. Complexifying a real self-adjoint operator preserves its eigenvalue multiplicities: its real trace equals the complexified trace. Summing all $(n,\sigma)$ includes both members of the conjugation orbit $(n,\sigma)\leftrightarrow(-n,-\sigma)$. Keeping the bosonic $1/2$ weight already counts the original real Gaussian field correctly.

A useful independent check is a single conjugation orbit at $v=0$. Its four Lorentz components give eight real Gaussian coordinates, with net vector weight $4\operatorname{Tr}\log A$; the ghost subtracts $2\operatorname{Tr}\log A$. The net $2\operatorname{Tr}\log A$ equals two scalar copies of the two real coordinates in that orbit. Equivalently, each displayed label contributes $\operatorname{Tr}\log A$, as in the manuscript.

The neutral adjoint branch has neither a background shift nor a curvature coupling in this Cartan channel. It does not contribute to the coefficient of $|u'|^2$.

## 3. Quadratic spin response and its sign

Write $\alpha=a+\varepsilon u$ and set
$$
 \omega=e|n+\sigma a e_1|,\qquad
 G=(-\partial_t^2+\omega^2)^{-1},\qquad f=2\sigma e u'.
$$
At each fixed smooth profile, relative determinants around the positive constant operator have trace-class variations on the time circle. Expanding (R3) gives
$$
 W_{n,\sigma}-\operatorname{Tr}\log A
 =-\frac{\varepsilon^2}{2}\operatorname{Tr}(GfGf)
  +O(\varepsilon^3).
 \tag{R4}
$$
The first-order terms cancel between the signs. The dependence of $A$ on $\varepsilon$ first affects this difference at cubic order. The quadratic trace is the ordinary second variation of the relative log determinant; simultaneous diagonalization of $G$ and multiplication by $f$ is not assumed.

Moreover,
$$
 \operatorname{Tr}(GfGf)
 =\|G^{1/2}fG^{1/2}\|_{\mathrm{HS}}^2\ge0.
$$
The negative sign in (R4) is therefore fixed even before the high-frequency expansion.

## 4. Periodic Green coefficient

The manuscript's periodic inverse kernel is correct:
$$
 G_\omega(s)=
 \frac{e^{-\omega s}+e^{-\omega(T-s)}}
      {2\omega(1-e^{-\omega T})},
 \qquad 0\le s\le T.
 \tag{R5}
$$
Direct integration gives the useful exact mass identity
$$
 \int_0^T G_\omega(s)^2\,ds
 =\frac{\coth(\omega T/2)}{4\omega^3}
  +\frac{T\,\operatorname{csch}^2(\omega T/2)}{8\omega^2}.
 \tag{R6}
$$
Hence the leading mass is $1/(4\omega^3)$, with an exponentially small correction. The first circular-distance moment is $O(\omega^{-4})$, as obtained by integrating $|s|e^{-2\omega|s|}/(4\omega^2)$ near the periodic diagonal. For fixed periodic $f\in C^1$ this proves
$$
 \operatorname{Tr}(G_\omega fG_\omega f)
 =\frac1{4\omega^3}\int_0^T f^2
  +O_f(\omega^{-4}).
 \tag{R7}
$$
Taking $f=2\sigma e u'$ in (R4) gives
$$
 -\frac{\varepsilon^2e^2}{2\omega^3}\int_0^T|u'|^2
 +\varepsilon^2O_u(\omega^{-4}),
 \tag{R8}
$$
which is the manuscript's spin term. There are $O(m^2)$ spatial labels on shell $m$, and $\omega\asymp m$. Thus the error sums as $\sum m^{-2}<\infty$ and cannot change the logarithmic coefficient.

## 5. Independent derivation of the scalar coefficient

The scalar coefficient can be checked without importing A4's earlier value. Put $p_1=e(n_1+\sigma a)$ and $b=2\sigma e p_1$. Then
$$
 A=A_0+\varepsilon b u+\varepsilon^2e^2u^2
$$
and the coefficient of $\varepsilon^2$ in $\operatorname{Tr}\log A$ is
$$
 e^2\operatorname{Tr}(Gu^2)
 -\frac{b^2}{2}\operatorname{Tr}(GuGu).
 \tag{R9}
$$
The first term is local and derivative free. On the centered time interval, the leading squared kernel has second moment
$$
 \int_{\mathbb R}
 s^2\frac{e^{-2\omega|s|}}{4\omega^2}\,ds
 =\frac1{8\omega^5}.
$$
For the autocorrelation $C(s)=\int_0^T u(t)u(t-s)\,dt$, periodicity gives $C'(0)=0$ and $C''(0)=-\int|u'|^2$. Its Taylor expansion therefore yields
$$
 \operatorname{Tr}(GuGu)
 =m_0(\omega)\int u^2
  -\frac1{16\omega^5}\int|u'|^2
  +O_u(\omega^{-7})
  +\text{exponentially small terms}.
 \tag{R10}
$$
Here $m_0(\omega)$ is the exact mass (R6). Smoothness of the fixed profile controls the fourth-order autocorrelation remainder. Multiplying the error by $b^2=O(\omega^2)$ still leaves a summable spatial remainder.

The derivative term in (R9) is accordingly
$$
 \frac{b^2}{32\omega^5}\int|u'|^2
 =\frac{e^2p_1^2}{8\omega^5}\int|u'|^2,
 \tag{R11}
$$
exactly the manuscript's scalar coefficient. These expressions use the coefficient of $\varepsilon^2$, not the second derivative without its Taylor factor $1/2$.

Subtracting the instantaneous zero-point energy changes only derivative-free local terms. Periodic thermal corrections are exponentially small at large $\omega$ and spatially summable.

## 6. Ultraviolet logarithm and normalization

Writing $q=n+\sigma a e_1$, the two coefficients per displayed label are
$$
 \frac{L}{16\pi}\frac{q_1^2}{|q|^5},
 \qquad
 -\frac{L}{4\pi}|q|^{-3}.
 \tag{R12}
$$
Both leading functions are homogeneous of degree $-3$ in three dimensions. Their angular integrals are
$$
 \int_{\mathbb S^2}\widehat q_1^2\,d\Omega=\frac{4\pi}{3},
 \qquad \int_{\mathbb S^2}1\,d\Omega=4\pi.
$$
A bounded shift changes each summand by $O(|n|^{-4})$, which is summable. The lattice-to-integral error is also bounded by the summable gradient estimate away from the excluded origin.

For the cubic cutoff, the radial upper endpoint is $M/\|\widehat q\|_\infty$. Integrating $dr/r$ gives $\log M$ with the same full angular coefficient; its direction-dependent endpoint contributes only a finite term. Fixed hard exclusions likewise affect only finite terms. Summing the two charged labels gives

| Part | Coefficient of $\log M\,\varepsilon^2\int|u'|^2$ |
|---|---:|
| Scalar copies | $2(L/(16\pi))(4\pi/3)=L/6$ |
| Vector curvature | $2(-L/(4\pi))(4\pi)=-2L$ |
| Total | $-11L/6$ |

For the stated Hermitian normalization, summing both antisymmetric tensor components gives $\operatorname{tr}F_{\mu\nu}F_{\mu\nu}=e^2|\alpha'|^2$. Multiplication by the spatial volume and by $1/(2g^2)$ gives the classical coefficient $2\pi^2L/g^2$. Thus compensating (R1) requires
$$
 \Delta(g^{-2})=\frac{11}{12\pi^2}\log M,
$$
with the positive sign stated in the manuscript. This check is obtained from the displayed action normalization, without using a known beta-function coefficient to determine the answer.

## 7. Scope and unresolved directions

The prescribed order of operations is adequate: fix a smooth periodic profile, take its amplitude expansion about a constant interior Cartan background, then examine the spatial ultraviolet coefficient. Small amplitude keeps the retained hard operators positive. No assertion about finite-amplitude determinant positivity or uniform control over profiles of growing temporal frequency is needed.

The calculation uses the full background-Feynman-gauge vector determinant and its ghost determinant. It is not the constrained determinant of another gauge, a gauge-invariant physical partition trace, a regulator-matching theorem for lattice Yang–Mills, or a nonperturbative construction. The manuscript states these limits explicitly and does not promote the scalar path theorem into a Yang–Mills no-go result.

Its coefficient is appropriate to the specified two charged adjoint eigenvalues and generator normalization. Additional gauge roots or matter would change the count. No such extra content is being implicitly included.

No numerical controls, spectral simulations, formal builds, public writes, or edits to the reviewed proof were performed. Mechanical work was confined to source retrieval, scoped PDF extraction/rendering, exact-version fingerprinting, and saving this review.
