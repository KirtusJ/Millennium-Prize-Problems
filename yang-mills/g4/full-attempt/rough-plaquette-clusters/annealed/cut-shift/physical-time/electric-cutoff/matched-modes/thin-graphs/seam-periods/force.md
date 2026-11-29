# A finite-time Wilson test with two reflected plaquette forces

Work on a finite spatial torus, with positive isotropic Wilson coupling, temporal spacing $a$, normalized product $SU(2)$ Haar measure $dx$, and the round metric of the unit three-sphere on each link. Use the physical transfer $T$ with a spatial half-weight $m$ on each end and the Haar integral over all temporal site links in each step. Each site integral implements the Gauss projection; the two ends are separately gauge invariant. The transfer is positive on the physical subspace. Its smooth, strictly positive kernel has a simple positive normalized vacuum $\Omega$; write $r_j=\lambda_j/\lambda_0$ and $E_j=-a^{-1}\log r_j$ for the positive eigenvalues with multiplicity, $r_0=1$. The nullspace in the extended link Hilbert space has zero thermal weight. [Lüscher's transfer construction](https://doi.org/10.1007/BF01614090)

Cut one ordinary periodic configuration at opposite spatial slices $X,Y$, separated by $h$ steps. Put $K=T^h$, $Z=\operatorname{Tr}T^{2h}$. The joint density is $p(x,y)=K(x,y)^2/Z$, the marginal is $q(x)=T^{2h}(x,x)/Z$, and $v(x)=K(x,\cdot)/\sqrt{Zq(x)}$ is a real unit vector in the spatial Hilbert space. Its second moment is the physical thermal density matrix $\rho=T^{2h}/Z$. The following tests apply to this whole source-free trace, including winding sectors permitted by the periodic boundary conditions.

### What can be measured on the unmodified torus

At each oriented spatial link $e$ of $X$, use the three orthonormal left derivatives. Define $F_e^+$ from the first temporal plaquette on the forward half as the derivative of $\beta\operatorname{ReTr}(U_p)/2$ with respect to the link at $X$ (here the trace is unnormalized). Define $F_e^-$ by the same derivative at $X$ on the reflected half. Temporal reflection fixes both endpoints and maps the normalized real plaquette trace to the same function. This fixes the sign even when the link occurs inversely in one plaquette convention. Each three-component force has squared norm at most $\beta^2$. Differentiate the finite compact-group integral with endpoints held fixed. The only further terms involving this link in the half-kernel are the spatial half-weight at $X$. Thus
$$
 \nabla\log K(X,Y)=\nabla\log m(X)+\mathbb E[F^+\mid X,Y].
$$
The two path interiors, including their temporal links, are conditionally independent and reflect to the same law given $X,Y$. For any vector predictor $g(X)$ of finite second moment this gives
$$
 \mathcal R_h(g)=\mathbb E[(F^+-g(X))\cdot(F^--g(X))]
 =J_h+\mathbb E|\mathbb E[F^+\mid X]-g(X)|^2,\quad
 J_h=\mathbb E_q\|\nabla v\|^2 .
$$
Indeed, differentiating the row normalization of $K$ subtracts the row expectation of its log derivative. Its squared Hilbert norm is exactly the conditional variance over $Y$ of that derivative. Dot products sum all links and three tangent coordinates. A signed reading can be negative. The identity concerns the expectation with the predictor fixed, or independently trained. A fitted in-sample residual or an empirical mean without error control gives no certified upper bound.

### Two finite-time bounds on the full first excitation

For a density $w$, let $C(w)$ be a valid scalar Poincaré constant in the indicated gradient, for physical functions when the density and test are invariant. The vector inequality follows by integration of the scalar one against an orthonormal basis. The top eigenvalue $p_0=\lambda_0^{2h}/Z$ of $\rho$ dominates $\|\mathbb E_q v\|^2$ by covariance positivity. Hence
$$
 1-p_0\ \le\ C(q)J_h\ \le\ C(q)\mathcal R_h(g).
$$
Applying the vector inequality instead to the Hilbert–Schmidt projector $|v\rangle\langle v|$ gives $1-\operatorname{Tr}\rho^2\le2C(q)J_h$, since $\langle v,\partial v\rangle=0$. One elementary bound is $C(q)\le \exp[2\beta(P_s+2E)]/3$, with $P_s$ spatial plaquettes and $E$ spatial links per slice, for $2h\ge4$. The log density ratio between two slice values is at most $2\beta(P_s+2E)$ before integrating the other links. Compare the upper and lower slice densities against product Haar in the variance and Dirichlet form. The first nonzero unit-sphere eigenvalue is 3. This bound deteriorates with spatial size.

A second version uses a chosen smooth positive gauge-invariant normalized trial wavefunction $\phi$. Set $g_\phi=\nabla\log(\phi/m)$. In a real orthonormal physical eigenbasis $\psi_j$ the exact identity is
$$
 \mathcal R_h(g_\phi)=
 \sum_j p_j\int\phi^2|\nabla(\psi_j/\phi)|^2dx,\qquad p_j=\lambda_j^{2h}/Z .
$$
To see it, condition on the two endpoints, cancel the spatial half-weight and integrate $|\nabla_x K-K\nabla\log\phi|^2/Z$ in $x,y$. Orthogonality in $y$ gives the series with nonnegative terms. Poincaré for $\phi^2dx$ now gives
$$
 1-p_0\ \le\ 1-\langle\phi,\rho\phi\rangle
 \ \le\ C(\phi^2)\mathcal R_h(g_\phi).
$$
In particular $\phi=1$ gives an explicit product-Haar test with constant $1/3$ at every cutoff. A mismatched trial leaves a vacuum contribution at large $h$. Choosing $\phi=\Omega$ removes it exactly but requires either the vacuum or an independent approximation estimate. The physical Poincaré constant of a trial density alone makes no assertion about the physical transfer gap.

If either right-hand side has a certified upper bound $u<1/2$, then
$$
 \sum_{j>0}e^{-2haE_j}\le u/(1-u),\qquad
 \Delta\ge (2ha)^{-1}\log[(1-u)/u].
$$
At $u=0$ there is no excited thermal weight. The number of positive-energy levels at most $E$ is bounded by $e^{2haE}u/(1-u)$. These implications hold at one time without postulating overlaps for individual states.

### The long-time rate and its order of limits

At fixed regulator set $d\nu=\Omega^2dx$. The vacuum trial gives the exact positive spectral sum above with vacuum term zero. The optimum predictor is $g_*=\tfrac12\nabla\log q-\nabla\log m$. Its difference from $g_\Omega$ is $O(r_1^{2h})$ uniformly. Indeed $T^{2h}(x,x)/\lambda_0^{2h}$ has vacuum term $\Omega^2$ plus $O(r_1^{2h})$ in $C^1$. For the remainder, reserve one fixed smoothing step at each end: the rows of $T$ and their first derivatives have uniformly bounded Hilbert norms on the compact slice, and the operator norm on the omitted spectral subspace supplies the remaining exponential. The strictly positive $\Omega$ has a positive minimum in this fixed box. The same smoothing bound, or the summability of the differentiated kernels in the displayed spectral identity at $h=1$, controls the higher eigenspaces. It follows that
$$
 J_h=r_1^{2h}\left(\sum_{E_j=\Delta}\int|\nabla(\psi_j/\Omega)|^2d\nu+o(1)\right).
$$
The coefficient is strictly positive because the full compact link manifold is connected and each eigenfunction is orthogonal to the vacuum. Cubic translations and permutations of axes make the three-component contribution at every oriented positive spatial link equal to $J_h/E$. Thus the decay rate at one link detects the full first excitation in a cubic box, even for a degenerate eigenspace. A uniform upper rate $J_h\le A_{a,L}\exp(-2ham_*)$ for all sufficiently large times at each regulator would give $\Delta_{a,L}\ge m_*$. The prefactor and onset may depend on the regulator in this time-first inference. An upper bound at one fixed physical time with an uncontrolled prefactor has a different implication. A four-dimensional estimate with $m_*>0$, construction of the continuum theory and passage of its spectral bound to infinite volume remain open. [Clay problem statement](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf)

### A nonabelian refinement for which the force test works

On the $1+1$ Wilson ring of $L$ spatial links, $m=\Omega=1$. The physical characters $\chi_i$ of the total holonomy have squared gradient integral $L C_i$, $C_i=i(i+2)$, for doubled spin $i$. At each link the bi-invariant metric transports its three frame derivatives isometrically to the holonomy. Hence the Haar Poincaré constant restricted to class functions of the holonomy is $1/(3L)$. With $t=ha$, $r_i=(I_{i+1}(\beta)/I_1(\beta))^L$, the zero-force predictor gives the explicit test
$$
 u(t)=\frac{\sum_{i>0} C_i r_i^{2h}}{3\sum_{i\ge0}r_i^{2h}} .
$$
For $aL\to\ell>0$, $\beta=4/(g^2a^2)$, the ring tail estimate gives convergence for every $t>0$ to the same expression with $r_i^{2h}$ replaced by $\exp(-g^2\ell t C_i/4)$. Consequently $u(t)<1/2$ with a uniform margin at sufficiently large fixed physical time for all sufficiently fine rings. The lower bound tends to the true $3g^2\ell/8$ as physical time subsequently increases. This is a fixed-box electric-flux calibration. [Ring derivation](ring.md)
