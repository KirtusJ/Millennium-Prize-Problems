# A test on the middle time slice

For even $m$, write $k=m/2$. In the finite periodic Wilson law let $\mathcal B$ contain both time slices fixed by the reflection, and put $H=\mathbb E[G_-\mid\mathcal B]$. For every real square-integrable gauge-invariant cut observable $F$ of nonzero variance, conditional independence and Cauchy–Schwarz give
$$
 R_{\rm loc}-1=\operatorname{Var}(H)/c^2
 \ \ge\
 \frac{(\mathbb E[G_- F]/c-\mathbb E F)^2}{\operatorname{Var}(F)} .
$$
Thus a single observable with a nonvanishing standardized change of mean would certify strict survival. It requires only one changed end. The full two-cut test space attains equality by taking $F=H$ when it fluctuates.

## A witness that works in the periodic Gaussian reference

In the notation of [the Maxwell calculation](maxwell.md), restrict momenta to the symmetric spatial band $\mathcal W=\{p:1/2\le\ell |p_i|\le1,\ i=1,2,3\}$ in principal coordinates, and let $\hat\psi_1=\mathbf1_{\mathcal W}\hat S$, $\psi_2=\psi_3=0$. This real spatial wave has a smoothness advantage for the estimate below because all its momenta have physical order $1/\ell$ in lattice units. On the middle slice pair its spatial curl $d_s\psi$ with the spatial curvature, separately in each real colour, obtaining $X\in\mathbb R^3$. Use $F=|X|^2$. Write $v$ for the unperturbed variance of one component and $b$ for the magnitude of its induced shift for a unit source in that colour.

Here the insertion must use the **actual boundary-link change**. A change of variables to the harmonic filling would also move links on the observation slice. In one colour the raw action shift uses $h_{\rm raw}$ equal to the full periodic curl of the spatial link sheet $S\delta_{t=0}$ minus the omitted exterior $01$ face array $S\delta_{t=-1}$. All transverse rim values vanish, and all interior links away from the perturbed end remain unchanged. The periodic exact sheet has zero inner product with the spatial test on the middle slice. Gaussian tilting shifts the observed component by $-\langle q,\Pi_{\rm ex}h_{\rm raw}\rangle$, with $q=(d_s\psi)\delta_{t=k}$. The omitted sheet therefore gives the entire overlap.

Let $g_p(t)$ be the periodic scalar Green factor from the spatial Fourier sum and let $\lambda=\sum_i\lambda_i$, $\lambda_\perp=\lambda_2+\lambda_3$. The covariance of curvatures may be computed from four independent vector-potential components with scalar covariance $\Delta^{-1}$, because taking curls removes the longitudinal part. Pairing with the temporal difference $A_1(0)-A_1(-1)$ gives
$$
 b=N^{-3}\sum_{p\in\mathcal W}|\hat S|^2\lambda_\perp [g_p(k)-g_p(k+1)],
 \qquad v=N^{-3}\sum_{p\in\mathcal W}|\hat S|^2\lambda_\perp\lambda\,g_p(0).
$$
The $A_0$ term has zero covariance with the spatial observable. The spatial current $d_s^*d_s\psi$ has first component $\lambda_\perp\hat\psi_1$ and squared Fourier norm $\lambda\lambda_\perp|\hat\psi_1|^2$, giving the two numerators. The Gaussian one-face mean is independent of direction. Under its normalized tilt $X$ has unchanged covariance $vI$ and its mean moves by a vector of length $b$. Hence the change of $\mathbb E F$ is $b^2$, $\operatorname{Var}(F)=6v^2$, and
$$
 R_{\rm Maxwell}-1\ge b^4/(6v^2).
$$

For fixed $j$, even $m=j\ell$, and $N/\ell,P/\ell\to\infty$, this witness alone gives a positive uniform lower bound. The phase of the positive wave spans at most three radians on the chosen band, so $c\ell^2\le|\hat S|\le C\ell^2$. The number of grid points is comparable to $(N/\ell)^3$, $\lambda,\lambda_\perp\asymp\ell^{-2}$, and $g_p(0)\asymp\ell$. In the exact difference
$$
 g_p(k)-g_p(k+1)=\frac{(1-e^{-\omega})(e^{-\omega k}-e^{-\omega(P-k-1)})}
 {2\sinh\omega(1-e^{-\omega P})}
$$
the first exponential stays bounded below at fixed $j$ and the second tends uniformly to zero. Thus $b\asymp_j\ell^{-1}$ and $v\asymp\ell^{-2}$. The fourth power of the overlap and the variance have the same scaling. [Direct projector check and finite-band readings](witness.py)

For the Wilson test, a concrete candidate at the same regulator transports the traceless anti-Hermitian part of each oriented spatial plaquette to one root on the middle slice along specified spatial tree paths, pairs with $d_s\psi$, then squares the colour-vector norm. All summands transform by the same root conjugation. Choose the same paths and normalization in both means. The tree transports and the interacting covariance can change the standardized overlap. A uniform lower bound for this Wilson witness, or any other admissible cut observable, remains open. The Gaussian calculation gives a specific observable, signal size and denominator for testing that step.
