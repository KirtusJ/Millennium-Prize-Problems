# Opposite-slice information and two-circle purity

Use the finite physical Wilson kernel, ordinary $2h$-step thermal law $p(x,y)$, marginal $q$ and density matrix $\rho$ from the [force calculation](force.md). Let $\Gamma(h)=(\operatorname{Tr}T^h)^2/\operatorname{Tr}T^{2h}$. Below, full spatial slices include all physical gauge invariants. The smooth positive kernel and compact slice ensure finite classical information, trace and entropy.

### A classical upper test for the complete excited trace

The largest Hellinger affinity of the endpoint law to a product of any two probability laws equals the square root of the vacuum thermal probability $p_0$:
$$
 \sup_{\mu,\nu}\int\sqrt{dp\,d(\mu\otimes\nu)}=\lambda_0^h/\sqrt{\operatorname{Tr}T^{2h}}.
$$
Indeed this is the maximum of the bilinear form of $T^h/\sqrt Z$ on the two nonnegative normalized square-root densities; both vacuum eigenfunctions attain it. Singular parts cannot increase the integral since $p$ has a Haar density. Write $I_h=D(p\|q\otimes q)$. Jensen's inequality for the density ratio gives $I_h\ge-2\log\int\sqrt{p\,q\otimes q}$. For the upper bound, conditioned on $X=x$ the unit vector $v(x)$ has position measurement law $Y|X=x$ and the average state is $\rho$. Holevo's information bound gives $I_h\le S(\rho)$, by finite partitions and their limit. Its entropy is at most the order-$1/2$ Rényi entropy $2\log\operatorname{Tr}\sqrt\rho$. Thus
$$
 \log\left(1+\sum_{j>0}e^{-2haE_j}\right)\le I_h\le S(\rho)\le\log\Gamma(h).
$$
These are natural logarithms. If $I_h<\log2$, one obtains the finite-time full-sector gap bound $-\log(e^{I_h}-1)/(2ha)$, with the rank-one case handled by zero excitation weight. The marginal slice laws may be pushed to gauge orbit space without loss of information because the equivariant Haar disintegrations on the two orbits are independent conditional on the orbits. This uses separate endpoint gauge invariance of the projected kernel. [Holevo](https://www.mathnet.ru/eng/ppi903) · [Physical transfer](https://doi.org/10.1007/BF01614090)

At fixed regulator the leading term has a universal multiplicity. With $d\nu=\Omega^2dx$ write $F_h=\sum_{j>0}r_j^h f_j(x)f_j(y)$, $f_j=\psi_j/\Omega$. The joint density relative to $\nu^2$ is $(1+F_h)^2/(1+\sum_{j>0}r_j^{2h})$. The marginal differs uniformly from one by $O(r_1^{2h})$ and $F_h=O(r_1^h)$ by the compact-kernel smoothing argument. The difference of joint and product densities is $2F_h+O(r_1^{2h})$ uniformly. Taylor expansion of relative entropy around the product law, using normalization to eliminate its linear term and $\|F_h\|_{L^2(\nu^2)}^2=\sum_{j>0}r_j^{2h}$, gives
$$
 I_h\sim2\,\operatorname{mult}(\Delta)e^{-2ha\Delta}.
$$
A common large-time rate for all finite regulators would bound their gaps, even with regulator-dependent prefactors. An upper estimate solely for information per spatial volume after taking infinite volume can erase an isolated slow mode.

### A bounded exact endpoint observable

Take two independent $2h$ circles and the probability density $P=p(x_1,y_1)p(x_2,y_2)$. Let $Q$ exchange the two $y$ endpoints. Set $R=\sqrt{Q/P}$ and $H(P,Q)=2R/(1+R^2)$. The swap is a measure-preserving involution, so
$$
 \mathbb E_P H=\mathbb E_{(P+Q)/2} H=\int\sqrt{PQ}
 =\operatorname{Tr}T^{4h}/(\operatorname{Tr}T^{2h})^2 .
$$
The last equality is the four-kernel cycle with ordinary Haar gluing. $0<H\le1$ and equality of the two expectations uses invariance of $H$. The *other* observable $2R^2/(1+R^2)$ has mean $\int2PQ/(P+Q)$. For the symmetric transfer with rows $(2,1),(1,2)$ and $h=1$, the two means are $41/50$ and $25/34$. This example corrects the arithmetic objection in the first hosted review. Squaring a single unprojected kernel prior to gauge averaging would change the ensemble. [SWAP measurements](https://arxiv.org/abs/1001.2335) · [Replica sampling](https://arxiv.org/abs/1203.5752)

One can retain part of each half-path instead of evaluating the complete $K_h$. Let $P=AB$ denote its normalized joint density, with $A,B$ the products over replicas of the two reflected half weights at common endpoints. Include the spatial half-weight at both ends of each half. Integrate omitted interior variables separately within each half. Swap only the $y$ endpoints to give $Q=A'B'$. The crossed closures $U=A'B$, $V=AB'$ each have integral $\gamma=\operatorname{Tr}\rho^2$ by gluing one exchanged half and one direct half, and $PQ=UV$ pointwise. Hence
$$
 \mathbb E_P H(P,Q)\le\gamma,\qquad
 \gamma=\frac{\mathbb E_P H(P,Q)}
                  {\mathbb E_{U/\gamma} H(U,V)} .
$$
The endpoint swap exchanges $U,V$, proving the second identity by the same mixture calculation. Both observables are bounded, but their expectations can both be small. With $\alpha=A'/A,\ \delta=B'/B$, the unbiased observable $(\alpha+\delta)/(1+\alpha\delta)$ has mean $\gamma$ by averaging against $(P+Q)/2$. Its excess over $H(P,Q)$ is $(\sqrt\alpha-\sqrt\delta)^2/(1+\alpha\delta)$ pointwise. Forgetting data increases affinity by Cauchy–Schwarz. Complete integration of the two equal interiors attains the physical purity exactly; subsequent coarsening of endpoint observations gives an upper bound. Computational access to the full half-kernel remains a substantive restriction. [Wilson obstruction for retained interiors](overlap.md)

### Oscillator control at physical time

For a normalized harmonic coordinate of frequency $\omega>0$, the Euclidean heat kernel is proportional to $\exp[-\omega\coth(\omega t)(x^2+y^2)/2+\omega\,\mathrm{csch}(\omega t)xy]$. Under its squared, normalized joint density the correlation coefficient is $\operatorname{sech}(\omega t)$. Thus $I=\log\coth(\omega t)=\log\Gamma(2t)$ and the conditional log-kernel gradient variance is $J=\omega/\sinh(2\omega t)$. The marginal Gaussian Poincaré constant is $\coth(\omega t)/(2\omega)$, giving $C(q)J=1/(4\sinh^2(\omega t))$. Products add the information and $J$ over independent real coordinates. On a massive three-dimensional periodic spatial grid of fixed physical size with continuous time, the nearest-neighbour frequencies satisfy $\sqrt{m^2+(2|k|/\pi)^2}\le\omega_a(k)\le\sqrt{m^2+|k|^2}$ on the Brillouin zone. This gives a summable exponential majorant at every $t>0$, uniform in the mesh. At fixed spatial size the neutral scalar benchmark yields gap $m$ by the time-first rate, including the constant spatial mode. Uniformity of the *rate* also survives box growth. At fixed time both information and the sum of force variances grow extensively in large boxes.
