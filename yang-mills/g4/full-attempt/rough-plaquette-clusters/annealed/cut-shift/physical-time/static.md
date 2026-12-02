# Suppression of bare transported colour at fixed physical time

The [source-colour fit](../exterior/line-transfer/local-squares/response.md) transports two cut vectors back to a common source direction. Its positive fitted contribution is $(\nu P)^2/(B\sigma)$, where $B=b_L^2+b_H^2$ and $\sigma$ is the original coherent-square standard deviation. This note treats the original local one-face insertion at time zero even when the cut is many times its spatial width away. It does not extend the earlier equivalence with a successful-frame insertion to new block sizes.

**Proposition for $SU(2)$.** Along a prescribed forward-in-time path from the source root to the cut tree root, choose one temporal link at each of $h$ distinct interior time layers untouched by the source and cut. The path crosses each such link once; all intervening spatial paths are fixed geometrically. Take no repeated time layers around the periodic circle. For the straight connector one can take $h=k-1$ when the source uses time step $[0,1]$ and the cut is at $k$. For any shared-exterior measurable adjoint vector $v$ and unit colour $u$, the conditional mean satisfies
$$
 |\mathbb E_\nu[u\cdot\operatorname{Ad}(W)v\mid{\rm exterior},u]|
   \le\kappa^h |v|,\qquad \kappa=\frac{6\beta}{4+6\beta}.
$$
Indeed, condition on all links except the chosen temporal links. The parallel temporal edges of an elementary plaquette have the **same** time coordinate, so distinct layers leave independent one-link kernels. The source density $G(u)$ is exterior measurable. The factors supplied by the rest of the path are fixed rotations. Insert the individual adjoint means in their original order. For normalized Wilson staples the mean is a rotation times $I_3(s)/I_1(s)$ with $0\le s\le6\beta$; the recurrence and $I_3/I_2\le1$ give the displayed bound. [One-link derivation](../exterior/line-transfer/wilson.md) · [Modified Bessel identities](https://dlmf.nist.gov/10.29) · [Local sublattice integration](https://arxiv.org/abs/hep-lat/0108014)

In particular the fitted contribution is at most $\kappa^{2h}\nu(|V_L|^2+|V_H|^2)/\sigma$ for $B>0$, irrespective of how small $B$ becomes. The untransported cut energies are at most $C\beta(\sum |q_p|)^2\le C\beta\ell^2(1+\log N)^6$. The earlier [four-link lower bound](../wilson.md) applies to the original cut square in the unmodified periodic ensemble, independently of the source time. It yields
$$
 0\le\frac{(\nu P)^2}{B\sigma}\le
 C\kappa^{2h}(1+\beta)^{16}\ell^6(1+\log N)^6 .
$$
On the logarithmic sequence with $\ell\le\beta^{1/64}$, this vanishes when $h/(\beta\log(2+\beta))\to\infty$, in particular at a fixed positive physical lag with $aN$ fixed. More generally the conclusion holds wherever that variance floor applies and the displayed polynomial is absorbed by the exponential. The short-time regime previously investigated, $k=O(\ell)$, has a different scaling. A colour-neutral change in cut energy can survive even when the fitted contribution vanishes.

## Bare static charges in the transfer matrix

Fix two full spatial slices $X,Y$. Let $K_0(X,Y)$ be the Wilson one-step weight, including spatial half-weights and Haar integration of all temporal links. In the presence of designated static colour indices, insert the tensor product of their representation matrices, using the orientation of transfer from the input slice, to obtain a matrix kernel $K_Q$. If the charges are adjoints of $SU(2)$, take any independent subset $I$ of the **designated spatial sites** in the nearest-neighbour graph. Condition on the remaining temporal links in this slab. Selected links are coupled to no other selected link. Integrating each tensor slot and bounding the remaining unitary factors gives
$$
 \|K_Q(X,Y)\|_{\rm op}\le\kappa^{|I|}K_0(X,Y),\qquad
 \|T_Q\|\le\kappa^{|I|}\lambda_0.
$$
For the operator inequality apply scalar domination to the pointwise norm of each covariant input; that norm is gauge invariant. Here $\lambda_0=\|T_0\|$ with the **same** spatial weight and scalar normalization. In temporal gauge the kinetic step is the product of scalar link convolutions with nonnegative character coefficients, multiplied on both sides by the spatial half-weight. Tensoring with the external index space and projecting by the joint site-gauge action gives the positive physical charged transfer. Expanding that Haar projection restores precisely the temporal integrations and the external matrices. Thus a nonempty charged sector has bare bottom energy at least $|I|a^{-1}\log(1+4/(6\beta))$ above the vacuum. This diverges along the logarithmic continuum scaling. The static-source energy includes the line self-energy and changes under a line-mass counterterm. The source-free Hamiltonian on the vacuum complement has a different spectrum. [Wilson transfer](https://doi.org/10.1007/BF01614090) · [Static lattice actions and their self-energy](https://arxiv.org/abs/hep-lat/0506008)

## A bound applicable to compact simple gauge groups

Let $G$ be compact connected simple with a fixed bi-invariant metric. Take an irreducible unitary action representation $R$ with nonzero quadratic Casimir $C_R$ and use the normalized real trace in the action. Write the one-link conditional density as $p=e^{\beta\psi}/Z$, where $\psi$ sums at most six normalized real staple traces. Each term has Laplacian eigenvalue $-C_R$, including a reversed traversal since the dual has the same Casimir. Hence its Fisher information satisfies
$$
 I=\int p|\nabla\log p|^2=-\int p\Delta\log p
   =\beta C_R\int p\psi\le 6\beta C_R.
$$
For a nontrivial irreducible representation $\pi$ with Casimir $C_\pi$ take unit vectors $w,v$ and a phase such that $m=\|\int p(g)\pi(g)\,dg\|=\int pf$ for $f(g)=\operatorname{Re}\langle w,\pi(g)v\rangle$. In a real orthonormal invariant frame the derivatives of $\pi(g)v$ are perpendicular in the real inner product to $\pi(g)v$, and their squared lengths sum to $C_\pi$. Projecting $w$ to that tangent hyperplane gives $|\nabla f|^2\le C_\pi(1-f^2)$. Integrating $-\Delta f=C_\pi f$, applying Cauchy–Schwarz, then $\int pf^2\ge m^2$, gives
$$
 C_\pi^2m^2\le I C_\pi(1-m^2),\qquad
 m\le\sqrt{\frac{6\beta C_R}{6\beta C_R+C_\pi}} .
$$
This bound covers nonscalar irreducibles without a central-staple representation of their conditional law. The same independent-site or independent-layer proofs apply with the corresponding factors. For other choices of action a bound on $-\Delta\log p$ must be checked separately.

All nontrivial irreducibles have Casimir at least the first positive group-Laplacian eigenvalue $C_*>0$. Put $q_\beta=(1+C_*/(6\beta C_R))^{-1/2}$ for $\beta>0$. Peter–Weyl and Plancherel give contraction by $q_\beta$ on centered group $L^2$ for each conditional convolution, with fixed intervening group translations preserving the norm. At a maximum of $\psi$ its gradient vanishes and its second derivatives are uniformly bounded by the six fixed smooth trace functions and bi-invariance. Integrating over a ball of radius $c(1+\beta)^{-1/2}$ there gives $\|p\|_\infty\le C(1+\beta)^{\dim G/2}$ and $\|p\|_2\le C(1+\beta)^{\dim G/4}$. Consequently the conditional distribution of the bare connector, given the remaining links, lies within $C(1+\beta)^{\dim G/4}q_\beta^{h-1}$ of Haar in total variation. Constants depend on $G$ and the action representation. This estimates relative colour even after conditioning on the exterior; an exterior observable may still remember the source. Selection of a path using its own random temporal links, flow of those links, and multiplicative line renormalization require separate estimates.
