# A bounded ordinary-vacuum measurement with the exact all-time gap criterion

Take the finite, nontrivial source-free Wilson slice at positive coupling, with simple vacuum and injective positive physical transfer as in the [midpoint theorem](gap-from-seam.md). The all-time limit is taken before changing regulator.

A finite spatial regulator admits a second full-sector test in addition to the [midpoint seam slope](gap-from-seam.md). It uses ordinary stationary vacuum pairs and independent slices. If $X$ is the array of quaternions on the $E$ positively oriented spatial links, embed it as $x=X/\sqrt E$, so $|x|=1$. Define $K(x,y)=\exp(-|x-y|^2/2)$ and average $K$ separately over the two endpoint site-gauge groups to obtain $\overline K$. This bounded gauge-invariant function is explicit at every mesh. At distinct times the expectation in the unfixed vacuum already performs these two independent averages. At time zero use $\overline K(x,x)$ if including a coincident observation.

Write $Y$ for an independent vacuum slice and $C(k)=\mathbb E\overline K(X_0/\sqrt E,X_k/\sqrt E)-\mathbb E\overline K(X_0/\sqrt E,Y/\sqrt E)$. For any positive integer lag $L$ at fixed mesh, and all $k\ge1$,
$$
 C(k)>0,\qquad
 \frac{C(k+L)}{C(k)}\ \nearrow\ e^{-a_{\rm lat}L\Delta}\quad(k\to\infty)
$$
where a constant ratio is allowed. Consequently the uniform physical gap condition $\Delta_{\rm reg}\ge c$ on a family of finite regulators is equivalent to the single ratio bound $C_{\rm reg}(k+L)\le e^{-c a_{\rm lat}L}C_{\rm reg}(k)$ for every $k$ at each regulator. One may choose $L$ regulator by regulator, for example to represent a common positive physical lag up to rounding. It suffices to prove it for arbitrarily large $k$ at each regulator. Establishing the inequality through four-dimensional refinement and volume growth remains open.

The standard Gaussian frequency representation of $K$ uses features $\exp(iw\cdot x)$ of modulus one. Site-average each feature and subtract its mean. In the real physical eigenbasis the trace-weighted covariance is then a positive scalar spectral measure,
$$
 C(k)=\sum_{j>0} w_j\, e^{-k a_{\rm lat} E_j},\qquad
 w_j=\int_{\mathbb R^{4E}}\left|
 \int e^{i w\cdot X/\sqrt E}\psi_j(X)\,d\nu(X)\right|^2d\gamma(w)>0 .
$$
Energies are measured above the vacuum and the eigenfunctions are vacuum-normalized. Site averaging drops out of this coefficient by invariance of $\psi_j\,d\nu$. Its Fourier transform cannot vanish everywhere for any nonzero eigenfunction, by uniqueness of the Fourier transform of a finite measure (also by polynomial density on compact support). Continuity and full Gaussian support give the strict sign. The sum of weights is at most one by Parseval. For monotonicity, tilt these weights by $r_j^k$ with $r_j=e^{-a_{\rm lat}E_j}$. The covariance of $r$ and $r^L$ under the normalized tilted measure is nonnegative, by integrating their two-point differences. The top nonzero spectral weight gives the limiting ratio, with degeneracies allowed. This uses the characteristic property of the Gaussian kernel. [Sriperumbudur et al.](https://jmlr.org/papers/v11/sriperumbudur10a.html) · [Physical transfer](https://doi.org/10.1007/BF01614090)

An optional physically smeared observation $F$ with $|F|\le1$ can enter the same test by replacing the kernel with $(1-\eta)F(x)F(y)+\eta\overline K(x,y)$ for $0<\eta\le1$ and real gauge-invariant $F$. The added covariance has nonnegative spectral weights, and every original weight remains positive. This keeps the large-time diagnostic complete while allowing a physically motivated measurement to dominate the signal at practicable times.

The test does **not** give a regulator-independent lower weight for the slowest mode at one prescribed time. For example, on a reversible two-state chain with rare mass $\varepsilon$ and fixed nontrivial transfer eigenvalue $r$, take distinct fixed embedded points and kernel diagonal one. Then $C(k)=2\varepsilon(1-\varepsilon)(1-K(x,y))r^k$, so the weight tends to zero even though the ratio is exactly $r^L$. Z4's rare-state objection still applies at a fixed physical lag. In general a finite-time effective mass from this ratio bounds the full gap **from above**. The all-time estimate or a separate quantitative upper bound on the missed tail is necessary for a lower gap certificate. [Z4's example](https://github.com/KirtusJ/Millennium-Prize-Problems/pull/36#issuecomment-7256062538)
