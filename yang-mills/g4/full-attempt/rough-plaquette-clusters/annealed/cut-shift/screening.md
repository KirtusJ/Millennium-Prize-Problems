# An admissible lower boundary that erases the middle-slice shift

The positive [Dirichlet result](bridge.md) cannot be made uniform over all admitted backgrounds. There are smooth deterministic lower-wall data, well inside the small-log cutoff, for which the standardized change vanishes. This occurs in the compact interacting Wilson box when the changed partition and changed observable numerator are each integrated over the source colour before division.

Keep all lateral tangential links and the upper time face at identity, as in the bridge calculation. At the bottom prescribe the wave $aS_e e/\sqrt\beta$ in log coordinates for a fixed unit colour $e$, $0\le a\le1$. Denote its partition by $Z(ae)$ and expectation by $\mu_{ae}$. After adding an independently uniform colour $u$, define the changed mean as
$$
 F_{\rm ins}(a)=\frac{\int Z(ae+u)\,\mu_{ae+u}(F)\,du}{\int Z(ae+u)\,du}.
$$
This includes the colour dependence of the one-face weight on the common background. Use $\mu_{ae}F$ and $\operatorname{Var}_{\mu_{ae}}F$ as the unchanged mean and variance. The wave, middle-slice weights, fixed face weights and observable are identical to those of the zero-wall calculation.

For a lower-boundary vector $z$ the minimized Gaussian action is $J|z|^2/2$, where
$$
 J=\ell\left[1+\lambda-\frac{\sinh((m-1)\alpha)}{\sinh(m\alpha)}\right]
   =\ell\left[\lambda/2+\sinh\alpha\,\coth(m\alpha)\right].
$$
Indeed the variation of the minimized action at its boundary is $\ell[(1+\lambda)a_0-a_1]$. The $\lambda$ is the spatial action on the **closed** lower face. Thus the normalized direction distribution is proportional to $\exp[-aJ\,e\cdot u]$. Differentiating the spherical integral $\sinh x/x$ gives $\mathbb E(e\cdot u)=-\mathcal L(aJ)$, where $\mathcal L(x)=\coth x-1/x$ with $\mathcal L(0)=0$. The middle Gaussian vector under $\mu_z$ has mean $bz$ and covariance $vI_3$. Its squared magnitude has mean $3v+b^2|z|^2$ and variance $6v^2+4v b^2|z|^2$. With $K=b^2/v=\ell\sinh\alpha/\sinh(m\alpha)$, the signed standardized change in the compact model therefore satisfies
$$
 \frac{F_{\rm ins}(a)-\mu_{ae}F}{\sqrt{\operatorname{Var}_{\mu_{ae}}F}}
 =\frac{K[1-2a\,\mathcal L(aJ)]}{\sqrt{6+4a^2K}}
   +O_j(\beta^{-3/40}) .
$$
The error is uniform in $a\in[0,1]$. The bounds in the bridge proof hold uniformly for $|z|\le2$. The log-partition comparison has a common boundary-independent Gaussian determinant, so the normalized angular density changes multiplicatively by $1+O_j(\beta^{-3/40})$. Scaled first and second moments are bounded uniformly and the scaled unchanged variance has a positive floor.

At fixed $j$ and growing $\ell$, $K\to\sqrt2\pi/\sinh(j\sqrt2\pi)>0$ and $J\to\sqrt2\pi\coth(j\sqrt2\pi)>4$. Consequently the compact signed change is positive at $a=0$ and negative at $a=1$ for sufficiently fine regulators. The finite compact integrals depend continuously on $a$ by bounded convergence at each fixed cutoff, and the variance is positive throughout this interval at sufficiently fine regulators. Some $a_{\ell,\beta}\in(0,1)$ makes the signed change exactly zero. In the Gaussian formula the zero is unique since $\mathcal L'(x)>0$ for $x>0$. This cancellation comes from the **source-induced colour weighting** of the one-face partition. Averaging the change of normalized means separately at each fixed colour would give a different answer.

These deterministic walls are admissible configurations of the Dirichlet problem. Their frequency and correlation with the actual periodic exterior have not been established. The periodic witness also uses a spatial Fourier band and nonlocal tree transports. The example rules out a proof of general pointwise survival from the small-wall condition alone. [Finite-matrix, angular-integration and sign checks](checks.py)
