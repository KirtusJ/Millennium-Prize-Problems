# The isotropic Wilson plaquette spectral measure in lattice units

Use the true zero-temperature $SU(2)$ vacuum on an even spatial $N^3$ torus. Let $v$ be $\beta X_{xy}$ at one site, centered and divided by its vacuum standard deviation. It is gauge invariant and even under every spatial center transformation. The joint spectral probability $\mu_{\beta,N}$ for spatial translations and the one-step vacuum transfer on $v$ lives on $\mathbb T^3\times[0,1]$. Write $x$ for the transfer eigenvalue and $E=-\log x$ for **dimensionless** energy. Along every $N,\beta\to\infty$ the probability converges weakly to the pushforward of
$$
 4w(p)w(q)\,\frac{d^3p\,d^3q}{(2\pi)^6},\qquad
 w(p)=\frac{\lambda_x(p)+\lambda_y(p)}
                 {\sqrt{\lambda(p)(\lambda(p)+4)}}
$$
by $(p,q)\mapsto(p+q\bmod 2\pi,\exp[-\omega(p)-\omega(q)])$. Here $\lambda_i=4\sin^2(p_i/2)$, $\lambda=\sum_i\lambda_i$ and $\omega=2\operatorname{asinh}(\sqrt\lambda/2)$. The value of $w$ at zero is immaterial.

Indeed at displacement $(z,l)$ the same-orientation per-colour Fourier projection in [the ultraviolet curvature law](curvature.md) has coefficient
$$
 K(z,l)=\int e^{ip\cdot z} w(p)e^{-|l|\omega(p)}\,d^3p/(2\pi)^3 .
$$
The spatial $xy$ diagonal entry of the four-dimensional curl projector is $(\lambda_x+\lambda_y)/(\lambda+\lambda_{\rm time})$. The time Fourier integral follows from the elementary resolvent of the one-dimensional lattice Laplacian, or the [Maxwell transfer](../maxwell-transfer.md). Gaussian fourth moments give covariance $(3/2)K(z,l)^2$ and variance $3/8$. Thus $\int w=1/2$ with normalized Haar Fourier measure, and the normalized moment is $4K(z,l)^2$. In the finite Wilson vacuum the corresponding correlation is precisely $\int e^{ipz}x^l\,d\mu_{\beta,N}$. These moments for all integer spatial $z$ and nonnegative integer $l$ determine weak convergence on the compact product by polynomial and trigonometric approximation. A finite-temperature trace over transitions would describe a different spectral measure.

The limiting probability at small energy and its large-lag autocorrelation obey
$$
 \mu_\infty(E\le h)\sim\frac{h^8}{10080\pi^4},\qquad
 4K(0,l)^2\sim\frac{4}{\pi^4 l^8}.
$$
In polar coordinates $p=\rho u$ near zero, $w(p)=(\rho/2)(u_x^2+u_y^2)+O(\rho^3)$, $\omega(p)=\rho+O(\rho^3)$. The angular integral including Fourier normalization is $\rho^3\,d\rho/(6\pi^2)$ to leading order. Integrate the product over $\rho+\rho'\le h$, with $\int_{r+s\le1}r^3s^3\,dr\,ds=1/1120$. The time asymptotic follows equivalently by two Laplace integrals. For each fixed physical energy cutoff the weight of this local unit probe tends to zero; weak convergence and the absence of a limiting atom at $x=1$ suffice. This coexists with accumulation of actual regulated energy levels near zero in *lattice* units.

### Counting actual spatial momenta

There are universal $c,h_0>0$ such that for every fixed $0<h<h_0$, at least $c h^{11}N^3$ distinct momentum characters have a center-even excited Wilson state with $a H\le h$, for sufficiently large $N,\beta$. The onset may depend on $h$. For example restrict both free momenta to the open cubes $(h/14,h/12)^3$. Their energy sum is strictly below $h$, their total momentum has every component in $(h/7,h/6)$, and their $4w(p)w(q)$ mass is at least $c h^8$. Weak convergence gives at least half that mass in the corresponding open total-momentum and energy event for the Wilson vacuum.

For clarity, the extra power of $h^3$ in the count controls concentration in any individual allowed character. [Spatial reflection estimate](../scalar.md) · [Underlying finite-torus summation argument](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/28c0d88212dd7c3de030e3f137377e415661a179/yang-mills/joint-refinement/plaquette-covariance/README.md)

Indeed for this centered, variance-one, real, orientation-reversal-invariant plaquette the full equal-time weight of one momentum $p$ is at most $8/[N^3\prod_i |1-e^{ip_i}|]$ when no component vanishes. In each spatial direction the symmetric longitudinal autocovariance of a transverse Fourier sum has variation at most twice its contact value, by spatial reflection and the positive spatial transfer. Contraction with a forward difference and summation by parts gives the factor $2/|1-e^{ip_i}|$. Iterate at contact in the other two directions and divide the Fourier multiplier by $N^3$ to obtain the character probability. The cited proof covers faces straddling the propagation cut via a one-step kernel insertion. In the selected region this probability is at most $C/(N^3 h^3)$. Since distinct momentum characters are orthogonal, division proves the count. The finite-regulator physical transfer is compact, so positive weight above $e^{-h}$ supplies an actual eigenstate there. Conjugate momentum pairs count with their standard complex Hilbert-space multiplicities. This result is uniform over neither $h\downarrow0$ before refinement nor thresholds $h=a\Lambda$. It does not say that $c h^{11}N^3$ states survive a fixed continuum energy cutoff.

The unfiltered sum over all translates lies at precisely zero spatial momentum. Convergence of the momentum-resolved measures against fixed continuous tests does not determine its normalized spectral measure at that single character. B4's near-isotropic selected-coupling estimate addresses that different observable. [B4's Wilson result](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/6bc87012532d7afe065329a016b6df60edce77ff/yang-mills/joint-refinement/temporal-score-covariance/thermal-comparison/spectral-weight/wilson-spectral-weight.md)
