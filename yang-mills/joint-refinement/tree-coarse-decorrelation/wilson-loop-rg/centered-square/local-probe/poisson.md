# The vacuum prediction in the three-color quadratic comparison

Use three independent Maxwell colors and the Pauli normalization in the [separated square calculation](../quadratic.md). The leading centered term of the interior trace is $-g^2\sum_{a=1}^3 :(X_\tau^a)^2:/2$. Here $X$ is the one-color line flux. At finite mesh the colons subtract its own mean square. The separated mirror norm has leading coefficient $3v^2/2$, where $v=d(R,2\tau)$ and $d$ is the one-color separated covariance. This computation takes the leading term in a trivial-background comparison at a fixed regulator and then removes the regulator in that coefficient.

## Prediction and a compact spatial patch

In the spatial vacuum Gaussian Hilbert space the inner product for one color has weight $d^3k/[(2\pi)^3\,2|k|]$. The oriented current $J$ of the square is transverse with $|J(k)|\le4R$ and $J(0)=0$. At positive time the seam prediction for the linear interior flux has multiplier $h=e^{-\tau |k|}J$. This follows by taking the ratio of mixed and equal-time covariances of each transverse momentum. The squared norm $\|h\|^2=v$ is finite even though the unsmeared equal-time line flux has divergent variance. The spatial convolution kernel for $e^{-\tau|k|}$ is $P_\tau(z)=\tau/[\pi^2(\tau^2+|z|^2)^2]$. [Upper half-space Poisson kernel](https://www.math.stonybrook.edu/~daryl/harmore.pdf)

The finite Wilson observable in the [main note](README.md) has linear vector $gY$ in this comparison. Each connector acts by the identity at zeroth order and its derivative multiplies the zero imaginary part at the identity. For one color $Y$ has multiplier $u=\widehat{P_\tau\chi}J$, variance $v_Y=\|u\|^2$ and mixed covariance $c=\langle h,u\rangle$. To estimate the omitted tail take $L_0=4R$ and $f=P_\tau(1-\chi)$. Radial integration of $\tau/(\pi^2 |z|^4)$ gives
$$
 \|f\|_1\le4\tau/(\pi L_0),\qquad
 \|f\|_2^2\le4\tau^2/(5\pi^3 L_0^5).
$$
Split at momentum $1/L_0$. The integral of $1/(2|k|)$ on the low ball with the stated measure is $1/(8\pi^2 L_0^2)$. On the high region apply Plancherel and $1/(2|k|)\le L_0/2$. Therefore
$$
 \|h-u\|^2\le 16R^2\,\frac{\tau^2}{L_0^4}
              \left(\frac2{\pi^4}+\frac2{5\pi^3}\right).
$$
At $\tau=R/2$ we have $v=d(R,R)\ge1/(6\pi^2)$. The relative squared error is bounded by $3/(16\pi^2)+3/(80\pi)<1/30$. Projection onto the line spanned by $u$ minimizes the error there. Hence $v_Y>0$ and $\rho^2=c^2/(v v_Y)>29/30$.

## Smooth response and binary response

The smooth tilt becomes $\exp[-\sum_a (Y^a)^2/(6v_Y)]$ divided by its mean. It reduces each $Y$ variance to $3v_Y/4$. The conditional variance of each $X$ given $Y$ is unchanged by a reweighting depending only on $Y$. Thus $\mathbb E_{\rm tilt}(X^a)^2-\mathbb E(X^a)^2=-c^2/(4v_Y)$. Inserting the **minus** sign in the quadratic defining trace gives a positive change with coefficient
$$
 D/g^2\ \longrightarrow\ 3c^2/(8v_Y)\ >\ 29/(480\pi^2).
$$
The arrow denotes the weak-field coefficient in the specified comparison, followed by its cutoff and volume limits. The vacuum variance of a single unsmeared continuum loop flux is never used on its own. With fixed Gaussian regulator the normalized weights converge under the trivial-background expansion by bounded convergence and the finite Gaussian moments. This calculation gives no control of the similarly normalized random variable $B/\mathbb E B$ in the full Wilson measure.

For the event $A=\{\sum_a(Y^a)^2\ge 3v_Y\}$ let $Z=\sum_a(Y^a)^2/v_Y$, a $\chi^2$ variable with three degrees of freedom, $s=3$ and $p=\mathbb P(Z\ge s)$. The Gaussian regression of the centered sum of $X^2$ on $Y$ is $(c/v_Y)^2\sum_a[(Y^a)^2-v_Y]$. Integrating the chi-square density $f_3$ by parts gives $\operatorname{Cov}(Z,\mathbf1_{\{Z\ge s\}})=2s f_3(s)$. The squared norm captured by this event, divided by the full leading mirror norm, is
$$
 \rho^4\,\frac{[2s f_3(s)]^2}{6p(1-p)}
 \ \ge\ (29/30)^2\,\frac{36}{\pi e^3}\ >\ \frac12.
$$
Indeed $f_3(3)=\sqrt{3/(2\pi)}e^{-3/2}$, $p(1-p)\le1/4$, $\pi<22/7$ and $e^3<21$. The fraction for an untruncated optimal linear seam predictor followed by this threshold is about 0.59864. A second partition bit can only improve the projection. The same conclusion about the first bit requires no approximation to the discontinuous sign of the unsmeared entrance square.

## Order of limits and periodic return

On a finite cubic torus of physical period $T$ in each direction and mesh $a$, use the exact discrete current of [PR #47](../quadratic.md), in physical units $aJ_{\rm lattice}$. Write $\eta=2\operatorname{arsinh}(\sqrt{\sum_i\sin^2(ak_i/2)})$ and $N=T/a$. The one-color time kernel in physical Fourier normalization is
$$
 K_j(k)=\frac{a}{2\sinh\eta}\,
        \frac{e^{-j\eta}+e^{-(N-j)\eta}}{1-e^{-N\eta}} .
$$
In the thermal law the optimum linear multiplier from *one* seam is $K_j/K_0$. At finite period $K_{2j}-K_j^2/K_0=K_0\sinh^2(j\eta)/\cosh^2(N\eta/2)>0$ on each nonzero mode for $0<2j<N$. Using both fixed planes recovers the half-slab prediction. Projection onto the actual first seam remains a lower test. In the infinite-time limit $K_j/K_0$ tends to the vacuum multiplier at the corresponding fixed mesh.

First fix $T>12R$ and take $a\downarrow0$ with the square and displacement on the grid. For the smooth compact spatial kernel $w$ the discrete Fourier coefficient of $a^3 w(az)$ (with $z$ an integer spatial index) is the sum of $\hat w(k+2\pi l/a)$ over reciprocal aliases, by periodization. Its absolute value is bounded by $C_b(1+|k|)^{-b}$ on the centered Brillouin zone for any fixed $b>3$, uniformly for small $a$. This follows by integration by parts in the compact kernel and summation over $l\in\mathbb Z^3$. The current is bounded by $4R$. Away from the zero mode the time kernel is at most a constant times $1/|k|$ at fixed $T$. Its positive-time factors give exponential damping uniformly in the zone. These bounds justify the limits of the smoothed variance, mixed covariance and separated mirror contraction. Then let $T\to\infty$. Near zero, $|J(k)|=O(R^2 |k|)$ cancels the possible singularity, using $K_0\lesssim |k|^{-1}+(T|k|^2)^{-1}$ in the continuum torus. Large momenta are summable with the same smearing or positive-time factor. Riemann sums converge to the vacuum integrals. Division by $v_Y$ is legitimate in the limit by the explicit projection bound.

Five finite Fourier replays with $T/R=12,16$ and up to six links per square side gave binary fractions between 0.5695 and 0.5941. The compact-patch majority bound above follows from the integrals. Spatial-only operators also appear in gauge spectroscopy, where temporal smearing changes the correlation measurement. Sakai and Sasaki analyze a different spatial gradient-flow construction numerically. Their calculations provide context for preserving a time slice and do not estimate this mixed response. [Numerical study](https://arxiv.org/abs/2211.15176) · [Replay](probe_replay.py)
