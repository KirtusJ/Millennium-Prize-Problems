# A two-clock response that can be measured

The [dynamical limit](ultraviolet.md) predicts a bounded, colour-invariant response on growing Wilson windows. Use a four-dimensional Gaussian smearing of width $\sigma$ on the magnetic component $F_{12}$, with Fourier multiplier $\exp(-\sigma^2|k|^2/2)$. Truncate the spatial test smoothly in all four coordinates, take the Wilson window limit at each fixed truncation, then remove the truncation in continuum $L^2$. Compare two copies at separation $\tau w$ sites in the fourth Euclidean direction and $s w^2$ units of single-link update time. Both parameters below refer to the zoomed coordinates.

For one colour, put $A=\sigma^2+s/6$. The Maxwell projector and stochastic heat factor give
$$
 C(s,\tau)=\int\frac{d^4k}{(2\pi)^4}\,e^{-A|k|^2+ik_4\tau}
       \frac{k_1^2+k_2^2}{|k|^2}
 =\frac1{16\pi^2}\int_A^\infty u^{-3} e^{-\tau^2/(4u)}du .
$$
To verify the integral, insert the Schwinger parameter for $1/|k|^2$. The two transverse squared derivatives together contribute $1/u$ to the four-dimensional Gaussian transform. $C(0,0)=1/(32\pi^2\sigma^4)$. With $x=\tau^2/(4A)$ the normalized covariance $\rho=C(s,\tau)/C(0,0)$ equals $(\sigma^4/A^2)\,2[1-(1+x)e^{-x}]/x^2$, using the continuous value one for the last factor at $x=0$.

Normalize the three-colour vector by its one-component standard deviation and measure $Y=\exp(-|Z|^2/2)$. Its normalized connected response is
$$
 \frac{\mathbb E[Y_sY_0]-(\mathbb EY)^2}{\operatorname{Var}Y}
 =\frac{(4-\rho^2)^{-3/2}-1/8}{3^{-3/2}-1/8}.
$$
This follows by taking a two-dimensional Gaussian determinant for each independent colour. Boundedness permits passage from the stationary Wilson finite-dimensional laws to the connected response. At long stochastic separation and zero spatial displacement it decays as $s^{-4}$ on the continuum ultraviolet model. At long Euclidean separation and zero stochastic displacement it decays as $\tau^{-8}$. Taking either limit *after* the ultraviolet scaling does not identify the four-dimensional infrared spectrum.

![Bounded magnetic response at three Euclidean separations as update time increases](response.svg)

The [replay](dynamics_check.py) draws independent paired observations from the limiting continuum Gaussian law and compares the bounded product to the analytic mean. It also checks the curved-staple single-link drift by deterministic quadrature in the actual Wilson heat bath. No new four-dimensional equilibrium lattice stream is used. The [analytic figure inputs](response-plot.json) and Rust rendering digest are deposited.
