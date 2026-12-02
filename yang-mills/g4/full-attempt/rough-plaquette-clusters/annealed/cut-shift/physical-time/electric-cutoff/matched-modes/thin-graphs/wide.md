# Averaging parallel transports over a growing spatial cross-section

Consider a spatial side of a fundamental $SU(2)$ loop. On longitudinal layer $j$, let $q_{j,x}$ be the parallel axial links at transverse spatial displacements $x$, in a disk or square of radius $b$ in lattice units. Join them to the central endpoints by deterministic paths made entirely of transverse links on the two endpoint planes. Write $g_{j,x}$ for each transported quaternion. Define the observed link $h_j=S_j/|S_j|$ where $S_j=\sum_x w_{j,x}g_{j,x}$ with nonnegative deterministic weights summing to one and distinct axial links. Finite sums are used at each cutoff. Alternatively use the raw central link on some layers. At vanishing $S_j$ take an arbitrary convention; with at least one nonzero weight, conditioning on a single raw link gives probability zero. The unit directions transform as gauge-covariant links. This prescription includes one step of spatial APE on a straight link with the usual staple transports.

Use $n$ layers where all the observed link factors outside the selected set, *including corner factors*, are measurable after removing the private parallel links below. For a rectangle with paths and weights supported within distance $b$ of the observed side take the corner neighborhoods of width $4(b+2)$ bare, or choose the interior pivots farther than $4(b+2)$ from every turn of the whole observation. Separate different tubes in the periodic metric and retain $n=P-O(b+1)$ for a fixed number of sides with $b=o(P)$. For every such regulator
$$
 |\mathbb E\,\operatorname{Re}\prod_j h_j|
 \le \exp\!\left[-v_\beta\,\frac12
                      \sum_{j=1}^n\sum_x w_{j,x}^2\right],
 \quad
 v_\beta=\inf_{0\le s\le6\beta}\frac{a_1(s)}s,\qquad
 \lim_{\beta\to\infty}\beta v_\beta=\tfrac16 .
 \tag{1}
$$
Use the continuous value $1/4$ at $s=0$. In each transverse plane take the checkerboard parity class carrying at least half the total squared weight. Tori have even sides. No two selected parallel links share a Wilson plaquette within that layer or between axial layers. Given all other links the selected variables are independent, including from layer to layer. Each transported $g$ in the selection has unit-sphere conditional density proportional to $\exp(s\,m\cdot g)$ for a fixed unit $m$, $s\le6\beta$. Its covariance in each tangent direction to $m$ is $a_1(s)/s$: rotational symmetry and integration of the derivative of $\sin^3\theta\,e^{s\cos\theta}$ give $s\,\mathbb E\sin^2\theta=3\mathbb E\cos\theta$. At $s=0$ use spherical symmetry. For any unit quaternion $u$, orthogonal projection to $u^\perp$ therefore captures centered variance at least $2v_\beta$, the dimension of the intersection with $m^\perp$. For the infimum asymptotic use $a_1(s)\to1$ at infinity and strict positivity of $a_1(s)/s$ on compact intervals, then evaluate at $s=6\beta$ for the reverse inequality.

Since $|S_j|\le1$, for every fixed $u$,
$$
 1-\mathbb E[u\cdot h_j\mid\xi]\ \ge\
 \tfrac12\mathbb E|\Pi_{u^\perp}h_j|^2
 \ \ge\ \tfrac12\mathbb E|\Pi_{u^\perp}S_j|^2
 \ \ge v_\beta\sum_{x\ {\rm selected}} w_{j,x}^2 ,
$$
where the expectations in this display are conditional on the common exterior. The last inequality sums independent variances; unselected links and all transverse transports are fixed. The bound holds at the maximizing $u$, giving a bound on the norm of the mean quaternion. Multiplication of independent quaternions in the prescribed order multiplies their means; the quaternion norm is multiplicative. This proves (1), also for a product of traces on slabs with separated selections, with the exponents added.

In particular a nonzero limiting *absolute* mean for uniformly weighted cross-sections with $M$ longitudinal paths per layer requires $M\gtrsim P/\beta$. For squares of radius $b$ with full layers this requires $b\gtrsim\sqrt{P/\beta}$. The argument also covers inhomogeneous weights directly through their summed squared norms. This necessary width in lattice units still corresponds to a vanishing physical radius on logarithmic refinement. No uniform positive lower signal is obtained at or beyond the threshold.

The spin convention below is the unit-quaternion one, with $l=2j$ and $C_l=l(l+2)=4j(j+1)$.

**Fixed-width coefficient.** Suppose the shape and weights $w$ are fixed along each side and all transverse paths remain in a fixed box. In the [conditional layer integral](tube.md) choose a larger fixed transverse cube $D_r$ containing this support. At flat exterior the derivative of the normalized sum at the minimizing field, in imaginary quaternion components, is $\sum_x w_x u_x$. Near that minimum the denominator is uniformly separated from zero for all sufficiently good exteriors, and outside its chart the observed representation is bounded. Thus the duplicate variance calculation for any fixed irrep gives the leading singular-value loss $C_l \langle w,L_{D_r}^{-1} w\rangle/(2\beta)$ as exterior tolerance tends to zero. Apply the same joint bad-layer estimate and ordered limits. The lower coefficient of the absolute log perimeter cost in (1) of the tube proof becomes $C_l\langle w,G_3 w\rangle/2$ (or the perimeter-weighted sum over the sides). Here $w$ occupies one spatial transverse plane in three transverse spacetime dimensions.

For equal weights on a square of width $b$ (side comparable to $b$), $\langle w,G_3 w\rangle\asymp1/b$ as $b\to\infty$. For example, Fourier-transform the square average in the two spatial transverse variables $p_1,p_2$ and integrate over the remaining frequency. With $A=2\sum_{i=1}^2(1-\cos p_i)$ the kernel is $[A(A+4)]^{-1/2}\asymp1/|p|$ on the square Brillouin zone. On $|p|\le c/b$, the squared normalized Dirichlet sum is bounded below by a constant, giving the lower bound. For the upper bound use the unit bound there, and $1/|p|\le b$ outside; Parseval gives total squared-weight integral $O(b^{-2})$. This is a statement about coefficients obtained by refining at **fixed** width first. A uniform bound of order $P/(\beta b)$ on a simultaneously growing width would require new control. Equation (1) alone gives order $P/(\beta b^2)$ in that regime. A surviving renormalized correlation or a positive gap on the source-free Hilbert space requires further estimates.
