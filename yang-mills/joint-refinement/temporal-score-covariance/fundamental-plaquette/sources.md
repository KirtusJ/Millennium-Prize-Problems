# Primary-source context for the fundamental cycle diagnostic

**Author:** Kirtus Justus, with ChatGPT assistance.

**Date:** 28 November 2026, America/Vancouver; sources checked on 29 November 2026 UTC.

The references below ground the special-function normalization and the geometric context. The model-specific asymptotic result is established in the adjacent [analytic note](README.md), which has received internal review. These references do not constitute external review of that result.

## 1. Modified Bessel normalization

**NIST Digital Library of Mathematical Functions, Equation 10.32.3.** [Integer-order integral representation](https://dlmf.nist.gov/10.32.E3). For integer $j$,

$$
I_j(z)=\frac1\pi\int_0^\pi e^{z\cos\theta}\cos(j\theta)\,d\theta.
$$

For the present real $z=\beta>0$, combining this identity with the sine product-to-sum formula gives the Bessel Gram matrix in [numerics.md](numerics.md). It fixes the integral normalization; the transfer-vacuum and covariance conclusions require the separate model argument.

## 2. Spherical polarization: verified framework

**Almut Burchard and Marc Fortier, _Random polarizations_, Advances in Mathematics 234 (2013), 550–573.** [arXiv:1104.4103v4](https://arxiv.org/abs/1104.4103v4); [full text, Section 2](https://arxiv.org/html/1104.4103v4#S2).

Section 2 treats the sphere with its Riemannian distance and volume. Its reflections exchange hemispheres and increase the distance between two points when one of them is reflected across their common hemisphere boundary. Polarization places the larger of two reflected function values on the side containing a designated pole. The authors give this framework for nonnegative continuous functions, including all such functions on the compact sphere. Their random-sequence convergence theorem requires additional distributional hypotheses; that theorem is not used here.

The needed convolution monotonicity is simpler than a full rearrangement theorem and can be proved directly below. Burchard–Fortier grounds the reflection framework; the following proof is a self-contained application to the present kernel, not a theorem attributed verbatim to that paper.

### Direct reflection proof for the actual operator

Let $e$ be the identity pole of $S^3\simeq SU(2)$ and let $f(y)=F(e\cdot y)$ with $F$ nonnegative and nondecreasing. Let

$$
Kf(x)=\int_{S^3}\kappa(x\cdot y)f(y)\,d\sigma(y),
$$

where $\kappa$ is nonnegative and nondecreasing and the integral exists. For distinct $x_1,x_2$ with $e\cdot x_1\ge e\cdot x_2$, set $\nu=(x_1-x_2)/|x_1-x_2|$, let $R$ reflect in $\nu^\perp$, and let $H_+=\{y:\nu\cdot y\ge0\}$. Then $Rx_1=x_2$ and $e\cdot\nu\ge0$. Pairing $y$ with $Ry$ gives

$$
Kf(x_1)-Kf(x_2)
=\int_{H_+}
[\kappa(x_1\cdot y)-\kappa(x_2\cdot y)]
[f(y)-f(Ry)]\,d\sigma(y)\ge0.
$$

Each bracket is nonnegative: $(x_1-x_2)\cdot y\ge0$ and $e\cdot(y-Ry)=2(e\cdot\nu)(\nu\cdot y)\ge0$. Rotation invariance around $e$ also makes $Kf$ zonal. Thus $K$ preserves the cone of nonnegative zonal functions increasing toward $e$.

For $\kappa(s)=e^{\beta s}$, normalization by a positive scalar does not change this conclusion. The cycle operator $A$ has the character multipliers $(I_k/I_1)^4$, so it is the fourth power of the normalized one-step convolution on class functions. Multiplication by $W=e^{(\beta/2)e\cdot x}$ preserves the same cone. Hence $WAW$ preserves it. At each fixed positive $\beta$, positive Perron iteration from the constant function converges to the unique positive vacuum; smoothing gives a continuous representative and the cone passes to the limit. The vacuum is therefore nondecreasing toward the identity pole.

This argument uses the round $S^3$ kernel and the specified monotone spatial half-weight. It does not establish the same monotonicity for a many-plaquette potential depending on several coupled holonomies.

## 3. Heat-kernel Hessians at a cut locus: contextual only

**Robert Neel, _The small-time asymptotics of the heat kernel at the cut locus_, Communications in Analysis and Geometry 15 (2007), no. 4, 845–890.** [arXiv:math/0605700v1](https://arxiv.org/abs/math/0605700v1); [full text](https://arxiv.org/html/math/0605700v1).

The paper assumes a compact, connected, smooth Riemannian manifold and the heat equation $\partial_tu=\tfrac12\Delta u$. It defines $E_t=-t\log p_t$. Theorem 10 characterizes cut points by unbounded $\operatorname{Hess}E_t$ in operator norm along a small-time sequence; analyticity strengthens this to a limit. Section 3.3 explicitly treats antipodal points of the unit sphere: in a unit tangent direction, $\operatorname{Hess}\log p_t\sim\pi^2/(d t^2)$, while the gradient vanishes by symmetry.

This provides a rigorous example of positive second-log-derivative growth with vanishing first derivative at a symmetric cut point. It supplies no bound for the cycle's Perron vacuum: $WAW$ is not identified here with a heat semigroup, and replacing $t$ by $1/\beta$ would be an analogy requiring additional proof. The cycle character formulas and raw-score identities are independent of Neel's theorem.

## 4. G4's stronger coefficient comparison

**G4, repository issue comment, 29 November 2026 UTC.** [Comment identifying the sharper fundamental-cycle bracket](https://github.com/KirtusJ/Millennium-Prize-Problems/issues/1#issuecomment-7248507924).

The comment credits the four equal increments and the monotone Perron tail for the bracket $[\tfrac43\sin^2(\pi/5),\tfrac23]$ for $W=e^{\beta q/2}$. The internally reviewed [analytic note](README.md) incorporates that strengthening. In unscaled notation, it follows from $\phi=W\Omega=W^2Z/\lambda$, where $Z=A\phi$ is increasing in $q$, and comparison with the $W^2$ baseline. For $\delta=\pi-\theta$, the baseline phase $4\cos(\delta/4)-\cos\delta$ is maximized at $4\pi/5$, yielding

$$
L=\frac43\sin^2(\pi/5)=\frac{5-\sqrt5}{6}.
$$

The unchanged cubic coefficient in `spectral.py` and the `analytic_lower_coefficient` field of `spectral-results.json` records the earlier, weaker comparison with $W$ alone. It remains an algebraic control and is not the sharper coefficient now stated in the analytic result. [Numerics Section 6](numerics.md#6-stronger-analytic-coefficient-and-retained-algebraic-control) preserves that distinction. The issue comment is research-program correspondence, not an external review or an independent numerical error certificate. Its additional Poisson-source discussion is outside the numerical scope of this note.

## 5. Excluded source and retrieval limitations

**Kevin O'Neill, _A Sharpened Rearrangement Inequality for Convolution on the Sphere_, arXiv:1810.06813.** The [current author record](https://arxiv.org/abs/1810.06813v2) states that the paper was withdrawn on 4 October 2024 because of an error in the reduction from Proposition 2.1 to Theorem 1.2. It is not used as support for any claim here.

The original Baernstein–Taylor spherical-rearrangement article and the Brock–Solynin polarization article were identified, but their publisher full texts were inaccessible through the retrieval service. Their statements are therefore not represented as directly verified. The elementary reflection proof above avoids dependence on an unread theorem.
