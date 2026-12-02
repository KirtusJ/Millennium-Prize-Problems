# The charged Gaussian determinant of a separated magnetic pair

For the center-pinned isotropic one-cell Wilson model use the explicit compact magnetic backgrounds and the full charged Hessian from the [core calculation](README.md). Let $H_A=\beta^{-1}\mathrm{Hess}_W S$ on complex link coordinates in the three extended directions. Its spectrum is in $[2/15,20]$ for the flat field, either isolated charge, and every displayed pair separated by $D\ge20$. The Hessian is finite range. The residual diagonal gauge group acts unitarily by pointwise phases on the charged coordinates. Complex conjugation of the original link matrices carries $A$ to $-A$ and conjugates the Hessian, up to a fixed isometry of the charged plane.

Compress the infinite-lattice Hessians to finite sets of links by principal restriction. All exterior background links appearing in a coefficient keep their chosen values. Exhaust the lattice by boxes. Then the relative Gaussian free energy
$$
 {\cal L}(A)=\lim_{\Lambda\uparrow\mathbb Z^3}
 [\log\det_{\mathbb C}H_{A,\Lambda}-\log\det_{\mathbb C}H_{0,\Lambda}]
$$
exists for the single core and for each pair. It is uniformly bounded for all these pairs and satisfies
$$
 {\cal L}(A_{+,-;D})\longrightarrow 2{\cal L}(A_+) .
$$
Thus the charged Gaussian integral has a finite positive weight relative to the flat background, tending to the product of the two single-core weights. The two real charged coordinates per link make the Gaussian factor proportional to the reciprocal complex determinant. The common power of $\beta$ cancels. This refers to the fixed-background quadratic integral with flat tangent measure. It does not include the neutral-field integral or replace the full compact-link measure at finite coupling.

## Localization without choosing a global small vector potential

Choose the pair connection to be the product of the positive single-charge link connection and the inverse of its translated copy. It gives exactly the face phases in the core construction. Any other realization of those plaquette phases on the infinite contractible lattice is gauge equivalent.

Define the local contribution $\ell_e(A)$ to be the real $ee$ diagonal entry of $\log H_A-\log H_0$. For any of the above positive compressions, put $K=I-H/20$. Then $\|K\|\le 1-1/150$. Truncating $\log H=(\log20)I-\sum_{j\ge1}K^j/j$ after $m$ terms costs at most $C(1-1/150)^m$ in operator norm. The truncated diagonal uses only matrix entries within a distance $C_1m$ of $e$. In particular replacing an operator by its principal restriction to a box of radius $R$ about $e$ changes that diagonal by $Ce^{-cR}$. If an outer Dirichlet boundary is present use its intersection with the comparison box. Padding by a fixed number of links covers the plaquettes entering the matrix entries.

Let $d$ be the distance from $e$ to the nearer charge, or the unique charge. At distances $d$ large compared with $R$ all plaquette phases on the padded box are $O((1+d)^{-2})$, uniformly for a pair. Use a tree gauge on that box with coordinate-ordered paths from one corner. Each remaining link closes a path fillable by at most $C R^2$ elementary faces. Its angle has a lift of magnitude $\rho\le C R^2/(1+d)^2$. The identities use products of plaquette holonomies and hold independently of any global choice of Dirac string. Restrict this same local gauge to boundary intersections. For the diagonal comparison the change of gauge has no effect.

On the small box multiply all these real link angles by $u$, $-1\le u\le1$. The charged Hessian coefficients are fixed finite trigonometric polynomials in the background phases on the incident plaquettes. Bounded matrix degree gives operator bounds $\|H(u)-H(0)\|\le C\rho$, $\|H'(u)\|\le C\rho$, $\|H''(u)\|\le C\rho^2$. For $\rho$ sufficiently small all these interpolating compressions are uniformly positive by comparison with the flat mass. The scalar entry $g(u)=(\log H(u))_{ee}$ is even: conjugation of the abelian background complex-conjugates the Hermitian form, and each diagonal of its logarithm is real. Hence $g'(0)=0$. Twice differentiating the positive-operator identity
$$
 \log H=\int_0^\infty[(1+s)^{-1}I-(H+s)^{-1}]\,ds
$$
gives $|g''(u)|\le C\rho^2$ using the uniform lower spectral bound. The constants are independent of the number of links. The local determinant cost is quadratic in small curvature; an estimate linear in the magnitude of a monopole field would fail to be summable here.

Choose $R$ proportional to $\log(2+d)$ with a sufficiently large fixed coefficient. Beyond a fixed distance this ensures both $R<d/4$ (adjusting for the box norm) and small $\rho$. At all shorter distances use the uniform log norm bound. Enlarging the constant then gives, also for every outer compression,
$$
 |\ell_e(A)|\le C\left[\frac{\log^4(2+d)}{(1+d)^4}+(1+d)^{-5}\right].
$$
The number of links at distance in $[j,j+1)$ from the nearer of two centers is at most $C(1+j)^2$. The tail is summable uniformly in their separation and the outer volume. For every fixed link, finite-box diagonal logs converge to the infinite-lattice value by the same polynomial locality. Summing gives existence of the stated Dirichlet limit without a global trace-class assumption on $H_A-H_0$.

Finally, on any fixed box around either charge the flux from the distant charge tends uniformly to zero. A local tree gauge for that distant field converges to the identity. Polynomial locality and the uniform spectral interval imply convergence of every fixed diagonal entry to the isolated-charge value there. Translate one of the boxes with its charge, use disjoint boxes of fixed radius, and then send their radius to infinity using the uniform summable tail. Charge conjugation equates the two self energies. This proves factorization in the stated order of limits. In particular the charged Gaussian determinant alone cannot generate an energy growing with pair separation on these profiles. Nonperturbative defect free energies integrate all configurations in a sector; that observable has a different definition. [Davis, Kibble, Rajantie and Shanahan on defect free energies](https://arxiv.org/abs/hep-lat/0009037)
