# Thin-graph and winding estimates for every compact connected gauge group

Fix a compact connected Lie group $G$ of positive dimension $D$, a bi-invariant metric, probability Haar, and a fixed finite-dimensional unitary representation defining the usual real-trace Wilson action. All constants below may depend on these data and the lattice incidence. In four dimensions let $\beta$ bound the nonnegative couplings incident to the selected links. For a path with $m$ private plaquette-independent links traversed once, its conditional density relative to Haar, given all other links, obeys
$$
 \|p_{\rm path}-1\|_\infty
 \le C_G e^{-c_G m/(1+\beta)}
       +C_G(1+\beta)^{D/2}e^{-c_G m}
 \quad (m\ge C_G(1+\beta)).
 \tag{1}
$$
The expression is independent of the fixed exterior, including all intervening path factors. The proof applies to the Wilson density for any such group without a quaternion staple identity. It uses the group heat kernel as a component of the one-link law, with a probability bounded below uniformly in $\beta$.

## Extract smoothing at scale $(1+\beta)^{-1}$

Write $p=e^\ell/\int e^\ell$ for a single-link conditional law. Compactness, the fixed representation and the bounded number of incident staples give $\|\mathrm{Hess}\,\ell\|_\infty\le C\beta$ in operator norm. Indeed one derivative along a link geodesic inserts a Lie-algebra generator in a bounded trace; its second derivative inserts the square, uniformly over all other matrices. Polarization gives the full bound. Inversion and fixed left/right translations preserve it. Integration by parts in normalized Haar gives
$$
 \mathbb E_p|\nabla\ell|^2=-\mathbb E_p\Delta\ell\le DC\beta .
$$
The set $A$ where $|\nabla\ell|\le C_1\sqrt{1+\beta}$ has $p$-mass at least $3/4$ for a fixed $C_1$. Let $\nu$ be $p$ conditioned on $A$. For $z\in A$ and $d=d(z,x)$, a minimizing geodesic and Taylor's bound give $p(z)/p(x)\le \exp[C_1\sqrt{1+\beta}\,d+C_2\beta d^2]$.

The normalized heat kernel $k_s$ of $\Delta$ on $G$ is central. For $0<s\le1$ it satisfies $k_s(z^{-1}x)\le C_3s^{-D/2}\exp[-d^2/(C_4s)]$ by the compact Gaussian heat-kernel estimate. Put $s=\tau/(1+\beta)$ with a fixed small $\tau>0$. Absorb the quadratic loss above and then the linear loss into half of the Gaussian exponent, at fixed constant cost. The integral of $s^{-D/2}\exp[-d^2/(2C_4s)]$ is uniformly bounded, by the local ball volume growth and compactness (enlarge the Gaussian constant if needed). Hence $(\nu*k_s)(x)\le C_5p(x)$ everywhere. For a fixed $0<\alpha<1$ we can write
$$ p\,dg=\alpha(\nu*k_s)\,dg+(1-\alpha)\,\zeta $$
with $\zeta$ a probability law. Also $\|p\|_\infty\le C(1+\beta)^{D/2}$: around a maximum, the gradient is zero and a ball of radius $c(1+\beta)^{-1/2}$ retains a fixed fraction of the maximum density. The estimate allows competing maxima or a highly anisotropic exterior. [Li and Yau, heat-kernel estimates](https://archive.ymsc.tsinghua.edu.cn/pacm_download/117/6384-11511_2006_Article_BF02399203.pdf)

## A noncommutative product and a physical consequence

Reserve one unexpanded link density. Expand the remaining independent laws by the preceding positive mixture, absorbing all fixed path matrices as translations. The extracted heat kernels commute under convolution with any probability measure and combine to $k_{js}$ if $j$ choices succeed. Their count is binomial with parameters $m-1,\alpha$. For $j\ge\alpha(m-1)/2$ and $m\ge C_G(1+\beta)$ we have $js\ge1$ and $\|k_{js}-1\|_\infty\le C e^{-\lambda_1(js-1)}$, with $\lambda_1>0$ the first nonzero eigenvalue of the compact-group Laplacian. To see this last estimate, split off heat kernels of time $1/2$ at both ends and apply the $L^2$ spectral gap to the centered middle. Convolution with the remaining probability laws preserves that sup bound. The other branches have total probability at most $e^{-c(m-1)}$ and density bounded by the supremum of the reserved link, even when it lies in the middle of the product. This proves (1). Compact-group heat diffusion here is an auxiliary one-link estimate; its $\lambda_1$ is unrelated to a spacetime mass gap.

Replacing the $SU(2)$ parameter $\delta$ by (1) proves the [all-column removal and two-period comparison](thin-windings.md) and the [physical graph-space estimate](physical-thin-graphs.md) for each such $G$. In particular on any logarithmic Wilson trajectory, raw holonomies of an edge-disjoint fixed rectilinear graph converge jointly to independent Haar. Their entire conditionally centered physical fluctuation space has vanishing fixed-positive-time propagation, and has vanishing spectral weight below $c'_G m/[a(1+\beta)]$ for sufficiently small $c'_G>0$ when $m\gtrsim1/a$ and the number of paths is polynomial in $1/a$. These statements apply to every compact simple gauge group with a fixed choice of faithful Wilson representation. They do not identify a particular external continuum construction or its bare trajectory.

There is also a direct version for static charges. In an irreducible representation $\rho$ the heat kernel multiplier is $e^{-s\lambda_\rho}I$, where $\lambda_\rho>0$ for any nontrivial representation of a connected group. All Fourier transforms of probability laws are contractions. Thus the conditional Fourier norm of a single link is at most $1-\alpha(1-e^{-s\lambda_\rho})$ regardless of exterior. Repeating the temporal character projection of the [Gauss-law calculation](gauss-law.md) (complex-conjugating characters according to the seam orientation) yields an energy lower bound
$$
 \frac1a\sum_{x\in S}-\log[1-\alpha(1-e^{-s\lambda_{\rho_x}})]
$$
for any spatial independent subset of prescribed external local charges. In particular any violation of Gauss's law costs at least $c_G/[a(1+\beta)]$ above the true vacuum. For ordinary Wilson weights the unprojected central temporal convolution is positive semidefinite: expand the exponential of the real trace into positive coefficients of tensor products of the chosen representation and its dual. Gauge averaging and spatial multiplication give the usual physical transfer. The new bound on individual charge sectors does not exclude neutral continuum states of arbitrarily small positive energy.
