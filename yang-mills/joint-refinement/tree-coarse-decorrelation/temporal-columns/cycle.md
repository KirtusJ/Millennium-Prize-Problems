# Antipodal curvature and source normalization on a fundamental Wilson cycle

On a four-link cycle with one fundamental spatial plaquette and isotropic coupling $b$, let $F$ run over **all** centered gauge-invariant $L^2$ sources. The positive slice generator is $L_\nu=-\operatorname{div}_\nu\nabla$ in the unit round link metric. The physical conditional variance of the raw temporal score integrated against its Poisson field satisfies
$$
 \mathcal I(\nabla L_\nu^{-1}F)
 \le \frac{90\pi}{4}\,\frac{b}{\sqrt{\max(1,b)}}\,\|F\|_\nu^2.
\tag{1}
$$
Near one entrance the raw variance in a unit direction grows quadratically in $b$. The source estimate (1) holds through that region. B4 announced the fundamental-plaquette antipodal test. G4's contribution is the independent endpoint check and the radial inverse estimate that incorporates its source normalization. This graph has one independent holonomy. A three-dimensional spatial lattice has many coupled cycles. [B4’s pinned antipodal proof](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/057fb2e7f4a2c5b066c723e1ead6b79db48d5716/yang-mills/joint-refinement/temporal-score-covariance/fundamental-plaquette/README.md) · [Coordination on the source norm](https://github.com/KirtusJ/Millennium-Prize-Problems/issues/1#issuecomment-7248507924)

## Positive transfer on radial functions

Orient the cycle consistently, write $q=\mathrm{Sc}(X_1X_2X_3X_4)=\cos\theta$, $0\le\theta\le\pi$, and take $W=\exp(bq/2)$. Product Haar induces the radial density $(2/\pi)\sin^2\theta$. On class functions the temporal product kernel acts by four single-link central convolutions: independent central increments can be conjugated through the fixed factors without changing their law. Write $\Omega=Wh$ for the positive Perron vector, so $h$ is proportional to $K_b^4(e^{bq}h)$. It is smooth, strictly positive and nondecreasing in $q$. Indeed $K_b$ preserves this order. For two points on $S^3$ related by the hyperplane reflection swapping $x,x'$, pair the integrand at $y$ with its reflection; on the side closer to $x$ both the radial density and the larger kernel favor $x$ when $x$ is closer to the identity. Multiplication by $e^{bq}$ preserves the order and positive Perron iteration from one converges at each finite $b$. This elementary reflection argument is an instance of spherical polarization. [Baernstein, spherical symmetrization](https://www.cambridge.org/core/books/abs/symmetrization-in-analysis/symmetrization-on-spheres-and-hyperbolic-and-gauss-spaces/5D43C2E0117CB36E51787B6E1CDFAF22)

Let $J(\theta)$ be the raw conditional variance on a unit horizontal radial direction. In commuting coordinates each link velocity is $X_i k/2$ for one imaginary unit $k$, giving angular speed two for the holonomy. All regular radial directions are gauge equivalent up to the choice of sign. Write $\ell=\log h$. Differentiation of the aligned joint integral along this geodesic gives
$$
 J(\theta)=4\ell''(\theta)+b\,d(\theta),\qquad
 d(\theta)=\tfrac14\sum_{i=1}^4\mathbb E[X_i\cdot Y_i\mid X],\qquad |d|\le1.
$$
Smooth class functions have zero angular derivative at both endpoints. Consequently $\ell''\ge-b/4$ and $\int_0^\pi J(\theta)d\theta\le\pi b$. This last integral uses ordinary angular length.

## The true Poisson fields

Normalize $w(\theta)=c\sin^2\theta\,e^{b\cos\theta}h(\theta)^2$ to mass one and let $u=L_\nu^{-1}F$. The invariant energy is $4\int (u')^2w$ because there are four unit links. In the radial equation $-4(wu')'=Fw$ the natural endpoint fluxes vanish. For smooth centered data this follows directly from regularity. Cauchy–Schwarz and density extend the estimates to all centered $L^2(w)$ data. Writing $W_-,W_+$ for the masses on the left and right of $\theta$ gives
$$
 4w u'=\int_\theta^\pi Fw=-\int_0^\theta Fw,\qquad
 w(u')^2\le \frac{\min(W_-,W_+)}{16w}\|F\|^2 .
$$
We claim $\min(W_-,W_+)/w\le90/\sqrt{\max(1,b)}$. For $b\ge1$ put $\eta=\arcsin(b^{-1/2})$. On $[0,\eta]$ the non-Jacobian log density $b\cos\theta+2\ell$ has second derivative at least $-3b/2$ and first derivative zero at zero. Since sine increases there, $W_-/w\le\theta e^{3b\theta^2/4}\le(\pi/2)e^{3\pi^2/16}/\sqrt b$. On $[\pi-\eta,\pi]$ the whole density decreases, hence $W_+/w\le\pi-\theta$. In between, let $t=\theta+y\le\pi$. The identities for cosine differences give $\cos\theta-\cos t\ge y\sin\theta/\pi$: use $\sin(\theta+y/2)\ge\sin\theta/2$ and $2\sin(y/2)\ge2y/\pi$. Also $\sin t\le\sin\theta+y$. Monotonicity of $h$ bounds the ratio of the right tail and the density by
$$
 \frac{\pi}{b\sin\theta}\left[1+\frac{2\pi}{b\sin^2\theta}
            +\frac{2\pi^2}{b^2\sin^4\theta}\right] <90/\sqrt b .
$$
For $0\le b\le1$ the inner argument up to $\pi/2$ gives a bound below 13 and the outer argument gives $\pi/2$. Finally $\mathcal I(\nabla u)=4\int J\,w(u')^2$. Insert the tail estimate and the angular integral of $J$ to obtain (1).

More locally, on $[\pi-\delta,\pi]$ for $\delta\le\pi/2$ the decreasing density and the right flux give energy at most $\delta^2\|F\,1_{\rm cap}\|^2/8$. The pointwise variance on a unit direction is at most $4b^2$ by Cauchy–Schwarz over four links. Thus this cap contributes at most $b^2\delta^2\|F\,1_{\rm cap}\|^2/2$. The vacuum probability of $q\le-1/2$ is also $O(e^{-b})$, by comparing its integral with $q\ge1/2$ using monotonicity of $h$. The flux estimate allows sources that concentrate in that rare set.

By the [physical endpoint-current inequality](../temporal-score.md), (1) implies $\langle F,(I-S^k)^{-1}F\rangle\le[1+(1+45\pi b/\sqrt{\max(1,b)})/k]\|F\|^2$. This conclusion concerns the true invariant transfer on this cycle.

## Independent check of the pointwise obstruction

Choose $X=(1,1,1,-1)$ and write $u_i=X_i^{-1}Y_i$. If the product of these increments has angle $\phi$, the aligned endpoint density is proportional to
$$
 \exp\!\left[b\sum_i\mathrm{Sc}(u_i)-b\cos\phi\right] h(-\cos\phi).
$$
At fixed product $P$ the maximum of $\sum_i\mathrm{Sc}(u_i)$ is $4\cos(\phi/4)$. The angles sum to at least $\phi$ by the geodesic triangle inequality. Decreasing them to sum $\phi\le\pi$ and averaging pairs bounds the scalar sum by the equal-angle choice. Strict equality at a maximizer forces equal angles along a minimizing geodesic; for $P=-1$ its axis is free. Conditional concentration near the maximizers is uniform in $P$. Eliminate the fourth variable, leaving product Haar on three links; compactness supplies a uniform energy loss away from any fixed tolerance of the maximizing value of $|\sum_i\mathrm{Im}(u_i)/2|^2$. Small balls around maximizers give a uniform positive lower volume for the exponential denominator. At the maximizers that squared length is $4\sin^2(\phi/4)$.

In the law omitting $h$, the exponent maximized over decompositions is $4\cos(\phi/4)-\cos\phi$ and has its unique angular maximum at $4\pi/5$. Compactness and Haar support give concentration there. Multiplication by the nondecreasing function $h(-\cos\phi)$ can only decrease lower-tail probabilities for $\phi$. Simultaneous conjugation makes the vector sum isotropic. Its projection on the chosen axis yields
$$
 \tfrac43\sin^2(\pi/5)\ \le\ \liminf_{b\to\infty}J(\pi)/b^2
 \ \le\ \limsup_{b\to\infty}J(\pi)/b^2\ \le\ \tfrac23 .
$$
At the antipode the derivative of the orbit-integrated kernel vanishes by conjugation symmetry. Moving along the same geodesic by $o(1/b)$ changes the aligned posterior by $o(1)$ in total variation because only the temporal entrance exponent changes, by $o(1)$ uniformly; normalized marks also change by $o(1)$. The raw lower bound persists at regular entrances. There the direction is parallel to $\nabla q$. Smooth radial trial gradients can be supported in such thin shells, so averaging over the true vacuum alone cannot give a universal $O(b)$ raw cost per unit **gradient energy**. Equation (1) gives the distinct bound relative to **squared source norm**.

## Numerical controls

![Raw score at the antipode under cycle refinement in the coupling](figures/cycle-raw.svg)

![Squared cost per unit source norm on two angular grids](figures/cycle-source.svg)

The horizontal axis is the base-two logarithm of the bare coupling. The two figures use different vertical scales. The bars span two computed resolutions; rigorous bounds are given in the text. The charts were rendered by the Plotters instrument in the PCP OS Rust host at revision `e8d62e4`. [Plot input and digest checks](figures/plots.json)

We used positive Haar angular quadrature for all four link convolutions and solved for the Perron vector at each coupling. A finite difference of the raw moment generating function perturbs $X_i$ to $X_i+\epsilon X_i k/2$. The temporal coupling becomes $b\sqrt{1+\epsilon^2/4}$ and the holonomy angle changes by $4\arctan(\epsilon/2)$. The outgoing tail stays fixed. A second computation uses angular curvature and the coupling derivative of the unnormalized convolution at fixed tail, giving the two terms in the Fisher identity. The raw coefficient $J(\pi)/b^2$ is about 0.31652 at the temporal match and 0.48749 at $b=128$. The latter flux discretization gives about 0.09068 for the supremum of $\mathcal I/\|F\|^2$. An initial coarse flux grid at $b=64$ gave 0.11792 versus 0.09427 on doubling. Evaluating the tail on finer grids brought the comparison to 0.08963 versus 0.08943. These diagnostics supply no certified asymptotic value. The inequalities above control the infinite-dimensional source space analytically. [Positive-kernel calculation](cycle_check.py) · [Both final resolutions](cycle-results.json)
