# A bounded colour-neutral response at one and two growing separations

Fix a real nonzero smooth compactly supported spatial profile $\varphi$. In the window of [the four-dimensional limit](tangent.md), define on a single Wilson slice
$$
 Y_L=L^{-1}\sum_{x\in\mathbb Z^3}\varphi(x/L)
       \sqrt{\beta}\operatorname{Im} H_{xy}(x),\qquad
 W_L=\int_{S^2}\cos(u\cdot Y_L)\,d\sigma(u)=\frac{\sin |Y_L|}{|Y_L|}.
$$
Use the continuous value at zero and normalized sphere measure. The spatial plaquettes are transported along deterministic spatial paths in the support box to the same root; use the coordinate-ordered paths. $W_L$ is bounded by one, gauge invariant and center-even. Consider two disjoint slices separated by $\lfloor \tau L\rfloor$ steps. For every fixed $\tau\ge0$, the true isotropic $SU(2)$ Wilson vacuum covariance has the limit
$$
 \operatorname{Cov}(W_L(0),W_L(\lfloor\tau L\rfloor))
 \ \longrightarrow\ e^{-v}\!\left[\frac{\sinh c_\tau}{c_\tau}-1\right],
 \qquad
 c_\tau=\int_{\mathbb R^3} |\widehat\varphi(p)|^2
       \frac{p_x^2+p_y^2}{2|p|}e^{-\tau|p|}\frac{d^3p}{(2\pi)^3},
 \quad v=c_0>0 .
 \tag{1}
$$
In particular the normalized difference between the *same* centered readout's autocorrelations at $L$ and $2L$ tends to
$$
 \frac{\sinh(c_1)/c_1-\sinh(c_2)/c_2}{\sinh(v)/v-1}>0 .
$$

For the proof, use the characteristic estimate (3) of [the tangent calculation](tangent.md) for finite linear combinations on the slices. These spatial tests have coefficient $\ell^1$ norm $O_\varphi(L^2)$ just as in the spacetime estimate. Taking a path from the original root to each slice root before following the prescribed spatial paths re-expresses each $Y_L$ by a common rotation which leaves $W_L$ invariant. Use that frame in the joint characteristic function. The relevant Gaussian covariance is the **magnetic** equal-time multiplier $w$ in [the lattice spectral calculation](spectrum.md), with $e^{-\lfloor\tau L\rfloor\omega}$ at separation. Under $p\mapsto p/L$ one has $Lw(p/L)\to(p_x^2+p_y^2)/(2|p|)$ and $L\omega(p/L)\to|p|$. The sampled test's Fourier transform is $L^2$ times the rapidly decreasing sum of continuum Fourier aliases, and the measure gives $L^{-3}$. The bounds $Lw(p/L)\le C|p|$ in the principal zone and rapid decrease justify dominated convergence, including at equal time. Thus the limit is an isotropic pair of three-component Gaussians with component variance $v$ and covariance $c_\tau$. Averaging their characteristic functions over two independent source directions gives (1). An electric face straddling the propagation slice has a contact term and this magnetic variance formula does not apply to it.

The original Wilson law can also be reweighted by the positive source $1+W_L(0)$ and normalized after averaging over the exterior and the colour. Its limiting denominator is $1+e^{-v/2}$, and its mean shift of the later readout is (1) divided by that denominator. This proves a signed, nonzero response at the mesoscopic scale for a specified neutral source. The PR #52 thin-loop difference, its renormalization, and fixed **original physical** separation are different observations and remain open.

The same readout yields an explicit physical trial. Set $j=\lfloor L\rfloor$, $w_L=W_L-\nu W_L$, and normalize $U^j w_L$. Its dimensionless mean energy is at most $\operatorname{Cov}(W_L(0),W_L(j))/(e j\,\operatorname{Cov}(W_L(0),W_L(2j)))=O_\varphi(1/L)$ by [the spectral trial inequality](trial.md). Rounding $2j$ instead of $\lfloor2L\rfloor$ leaves the covariance limit unchanged by the same Fourier computation. This is a bounded readout before propagation with a nonvanishing correlation signal on its own scale. At the logarithmic trajectory that scale still has $aL\to0$.
