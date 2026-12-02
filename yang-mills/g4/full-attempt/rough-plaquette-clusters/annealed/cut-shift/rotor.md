# A restored global coordinate under one Hamiltonian at both periods

The path-regularity result can be tested with a specified **quantum** global coordinate. Consider a compact rotor $\theta\in\mathbb R/(2\pi\mathbb Z)$ of fixed inertia $I>0$. Couple B4's charged and neutral hard oscillators to the smooth periodic background $\alpha=f(\theta)=(1+\sin\theta)/4$ in the first spatial direction. At cutoff $N$ use the scalar Schrödinger operator on one common Hilbert space
$$
 H_N=-\frac1{2I}\partial_\theta^2+
 \sum_j\frac12[-\partial_{x_j}^2+\omega_j(f(\theta))^2 x_j^2-\omega_j(f(\theta))].
$$
This is a chosen comparison model. The instantaneous oscillator subtraction and the soft rotor are specified at both periods. The positive oscillator forms for each $\theta$ and the nonnegative rotor kinetic energy give $H_N\ge0$. At fixed cutoff the smooth potential is bounded below by a confining quadratic in $x$ minus a finite constant, uniformly on the circle. The Friedrichs realization has compact resolvent and a finite positive heat trace. The shared residual Cartan projection of the charged pairs commutes with $H_N$.

**Result.** At every fixed $t\ge12L$ the full heat trace tends to zero as $N\to\infty$. In particular $E_{0,N}\to+\infty$ despite the subtraction of every frozen oscillator's vacuum energy. The same trace conclusion holds in the total Cartan charge-zero sector.

Take the diagonal of the scalar Feynman–Kac kernel, with the rotor heat kernel obtained by summing lifts on the circle. Conditioning on the rotor path and integrating all hard-coordinate endpoints gives
$$
 Z_N(t)=Z_{\rm rot}(t)\,\mathbb E_{\rm rot,loop}^{\,t}
                  Q_N(t;f(\theta)),\qquad
 Z_{\rm rot}(t)=\sum_{n\in\mathbb Z} e^{-t n^2/(2I)} .
$$
The scalar potential is bounded below at each finite cutoff. The integrand is positive, so the integrations over independent free bridges in the different coordinates can be reordered. Given the rotor, each remaining bridge integral is exactly the time-dependent oscillator trace evaluated in [the path calculation](global.md). Alternatively inserting the residual Cartan rotation in the endpoint integral gives the corresponding projected formula. [Brownian-bridge representation of Schrödinger heat kernels](https://www.sciencedirect.com/science/article/pii/S0022123604000758)

Under the normalized free rotor trace the initial angle is uniform. Its continuous lift on a proper initial time interval is locally absolutely continuous with respect to real Brownian motion with diffusivity $1/I$: for each winding, the bridge law before its terminal time has the Gaussian transition-density change of measure, and the rotor sums these bridges. Almost surely the initial angle is outside the two critical points of $f$. On a random initial interval the transformation $f$ on the lift is then bi-Lipschitz.

For completeness, real Brownian paths almost surely fail $H^{1/2}$ on every positive-length interval. On a fixed rational interval of length $l$, put $A_h=\int |B(s+h)-B(s)|^2\,ds$, using $s$ with both times in the interval. At unit diffusivity $\mathbb E A_h=(l-h)h$. The covariance of two squared increments is twice their common time length squared, by the Gaussian fourth-moment identity. Integrating gives $\operatorname{sd}(A_h)\le C\sqrt l\,h^{3/2}$. For fixed $0<h_0<l$, Minkowski bounds the standard deviation of $\int_\epsilon^{h_0}A_h\,dh/h^2$ by a constant independent of $\epsilon$; its mean grows as $l\log(1/\epsilon)$. Chebyshev and Borel–Cantelli at $\epsilon=e^{-k}$ give almost sure divergence of the interval difference-quotient seminorm. Countably many rational intervals suffice, and a constant diffusivity change preserves the result. Thus $f(\theta)$ fails the periodic $H^{1/2}$ test almost surely.

The actual path law in this model is now specified. The shell lower bound drives its conditional hard trace to zero almost surely, while $64/63$ dominates it. This proves the stated trace limit by dominated convergence. From $e^{-tE_{0,N}}\le Z_N(t)$ one gets the divergent vacuum energy. Apply the result separately to $T$ and $2T$ with the same $H_N$. The two traces both vanish, while $Z_N(T)^2/Z_N(2T)\ge1$ at every cutoff by its spectral expansion. A limit of their inverse-purity ratio or of their **excitation** gaps requires additional estimates; an additive scalar vacuum counterterm cancels from that ratio.

The example excludes extrapolating a uniform frozen-mode lower bound to a restored dynamical rotor on the basis of temporal continuity and positivity alone. Its oscillator family has a common fixed Fourier basis and a designated coupling to $\theta$. Matching the soft action, changing charged subspaces or gauge charts, fermionic temporal boundary conditions and the full physical Gauss projection remain separate issues in a Wilson or QED application.
