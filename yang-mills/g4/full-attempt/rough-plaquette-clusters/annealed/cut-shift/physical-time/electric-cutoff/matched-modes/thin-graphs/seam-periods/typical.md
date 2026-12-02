# One genuine Wilson heat-bath perturbation at weak bare coupling

Averaging a single-link total-variation influence over *two equilibrium exteriors* still gives a row sum above one in four dimensions. This calculation tests a natural relaxation of the failed [worst-case comparison](strong-coupling.md). It applies directly on the isotropic periodic $SU(2)$ Wilson refinement with all sides even and growing, $\beta\to\infty$, and $(\log\beta)/V$ bounded. It uses the Wilson single-plaquette pressure estimate. It needs no independence assumption about adjacent plaquettes.

Draw a stationary configuration. For a link $e$ and any one of its 18 distinct plaquette neighbours $f$, replace $U_f$ by an independent draw given every other link. Let $L_e,L'_e$ be the exact heat-bath laws of $U_e$ before and after that replacement. Both exteriors are distributed according to the Wilson law. With $Z$ a standard three-component Gaussian, in distribution
$$
 \|L_e-L'_e\|_{\rm TV}\ \longrightarrow\ \operatorname{erf}(|Z|/12).
$$
In particular, with $c=1/(6\sqrt2)$ the mean tends to
$$
 m=\frac{2}{\pi}\left(\arctan c+\frac{c}{1+c^2}\right).
$$
Thus $18m>2.67$. Even an average over an actual one-link equilibrium perturbation fails the raw row-sum test. The squared-influence sum has a different behavior: $\lim 18\,\mathbb E\|L_e-L'_e\|_{\rm TV}^2\le 3/(2\pi)<1/2$. Neither sum gives a theorem about propagation of simultaneous perturbations.

**Derivation.** Use the exact heat-bath density from the [spin test](staples.md). The [pressure estimate](../../../pressure.md) bounds $\mathbb E e^{c_0\beta(1-\operatorname{ReTr}U_p/2)}$ for any single face. Therefore for every fixed star, every staple quaternion written in the same orientation as its central link is within $O_P(\beta^{-1/2})$ of that link. For both $e$ and $f$ the heat-bath concentration $\kappa$ satisfies $\kappa/(6\beta)\to1$ in probability. In a spatial or temporal direction the count is the same.

Given the exterior of $f$, the two $f$ values are independent draws about the same direction. For a heat bath of concentration $\kappa$, the rescaled logarithm in the tangent space about its mean direction tends in total variation to the three-dimensional unit normal. In exponential coordinates $z=\sqrt\kappa\log(V^{-1}u)$ on the injectivity ball this follows from the density proportional to
$$
 e^{\kappa(\cos(|z|/\sqrt\kappa)-1)}
 \left(\frac{\sin(|z|/\sqrt\kappa)}{|z|/\sqrt\kappa}\right)^2 .
$$
The fixed compact sphere gives a Gaussian majorant since $1-\cos t\ge2t^2/\pi^2$ on $[0,\pi]$; normalize and use dominated convergence. The product of two such laws and the local group product expansion give $\sqrt{6\beta}\,d(U_f,U'_f)\Rightarrow\sqrt2\,|Z|$. Random center rotations do not affect the norm.

Only one of the six staples at $e$ changes. Denote its old and new unit quaternions by $v,v'$, and the old sum at $e$ by $S$. Quaternion translations and inversion give $d(v,v')=d(U_f,U'_f)$. Put $n=S/|S|$. Since $|S|\to6$, $|n-v|=O_P(\beta^{-1/2})$, and $v\cdot(v'-v)=-|v'-v|^2/2$, the component of $v'-v$ along $n$ is $O_P(1/\beta)$. Differentiation of $S\mapsto S/|S|$ consequently gives
$$
 d(n,n')=d(v,v')/6+o_P(\beta^{-1/2}),\qquad \kappa'_e/\kappa_e\to1.
$$
The standardized displacement of the two $e$ laws converges in distribution to $\sqrt2|Z|/6$.

For sequences of two spherical heat baths with concentrations tending to infinity in ratio one and standardized center separation tending to $b<\infty$, their TV distance tends to $2\Phi(b/2)-1$. To check this in the *same* normal chart, rotate the first center to identity, align the other on a fixed axis by conjugation, and expand the two quaternion scalar products on compact sets. The limiting Lebesgue densities are equal-covariance Gaussians with centers $0$ and $b$ times that axis, and their tails are uniformly tight by the preceding Gaussian estimate and bounded center shift. Their separating set is a half-space. This convergence is uniform on compact displacement sets by the subsequence criterion, so it applies to the tight random displacement. Substitution gives the claimed error function and boundedness allows passage to both expectations. For the exact mean, introduce an independent standard scalar normal $Z_4$. The probability $|Z_4|\le c|Z|$ is the angular fraction in a band of half-angle $\arctan c$ about the equator of $S^3$ and yields the displayed value. For the square use $\operatorname{erf}x\le2x/\sqrt\pi$ and $\mathbb E|Z|^2=3$.

**Collective check.** In the quadratic plaquette action the parallel update of conditional link means acts as $I-d^*d/6$ on one-forms, since six faces contain a link. Its single-neighbour tangential coefficients have magnitude $1/6$ and their squared sum is $18/36=1/2$. On gradients $d^*d$ vanishes and on transverse Fourier modes its eigenvalue is $\sum_\mu4\sin^2(k_\mu/2)$, arbitrarily small at long wavelength even after removing the gradients. Thus the small sum of squared *individual* responses can coexist with collective transverse modes of arbitrarily long wavelength. This linear example explains the cross terms that a physical-scale, gauge-invariant block estimate must control. It supplies no four-dimensional mass-gap conclusion.
