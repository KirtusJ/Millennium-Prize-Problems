# The same measurement in periodic Maxwell theory

A shared Gaussian background can cancel a prescribed-wall response exactly. The four-dimensional **periodic Maxwell exterior of this particular rectangle** gives a different answer. The following computation integrates all its modes before normalizing. It uses three independent real colours as the quadratic reference for $SU(2)$.

On the $P\times N^3$ torus take one oriented copy of each face and the unweighted Euclidean cell inner products. Absorb $\sqrt\beta$ into the real potential. Remove the kernel of its curl (gauge gradients and flat one-forms), and use density proportional to $\exp(-\|dA\|^2/2)$. The curvature covariance is the orthogonal projector $\Pi_{\rm ex}$ onto exact periodic two-forms. The harmonic curvature is fixed at zero in this model. Let $h_-$ and $h_+$ be the one-colour curls of the two minimum-action fillings of the closed rectangle with unit waves at the corresponding face. Extend each **curl** by zero to the other torus plaquettes. This differs from extending the underlying link potential by zero before differentiation.

For one prescribed boundary displacement, shift the interior variables of the deformed Dirichlet integral by the harmonic filling. The translation has unit Jacobian. Its local action difference is $\langle dA,h\rangle+\|h\|^2/2$, constant along the free interior directions by stationarity. For two displacements take their sum. Applying the full Gaussian moment formula gives a mixed log ratio $c_{\rm ann}\,u\cdot v$ for the two fixed unit colour directions, where
$$
 c_{\rm ann}=-\langle(I-\Pi_{\rm ex})h_-,h_+\rangle .
$$
The separate single means are isotropic. Integrating relative colour makes the ratio $\sinh(c_{\rm ann})/c_{\rm ann}$. For strengths $A,B$, replace the argument by $ABc_{\rm ann}$. Every fixed nonzero pair gives strict excess. The conditional fixed-boundary coefficient in the preceding note uses the open-block curl projector instead.

## Surfaces carrying the exterior derivative

The discrete Hodge identity on two-forms is $I-\Pi_{\rm ex}=d^*\Delta^{-1}d+\Pi_{\rm harm}$, where the inverse is zero on constants. At nonzero momentum this is the exterior-product/contraction identity for the forward differences $e^{ip_i}-1$; the scalar Laplacian symbol is their summed squared modulus. On an internal three-cell $dh_\pm=d^2A_\pm=0$. A three-cell outside the rectangle contributes only if it has one square face on the boundary. A tangential face on a lateral wall has zero curl because all its boundary potential edges vanish. A three-cell beyond two boundary coordinates can meet the block only below face dimension. On the lower exterior temporal layer (base time $-1$), $dh_-$ is the spatial curl of the bottom boundary wave; on the upper layer (base time $m$), $dh_+$ is its negative translate. The compactly supported spatial array has only component
$$
 S_1(x)=2\ell^{-1}\sin(\pi x_2/\ell)\sin(\pi x_3/\ell)
$$
on $0\le x_1<\ell$ and $0\le x_2,x_3\le\ell$. It vanishes on the transverse rim, so its periodic differences give exactly the same two sheets, without extra rim terms. All spatial-spatial components of each extended harmonic curl sum to zero by telescoping. The only nonzero temporal-spatial sum is the $01$ component, with totals $-\sum_x S_1$ and $+\sum_x S_1$ for the two fillings, respectively. The constant projection therefore has a negative cross term before the overall minus sign.

Write $\hat S$ for the unnormalized spatial transform of $S_1$, $d_0=m+1$, $\lambda_i=4\sin^2(p_i/2)$ for the three spatial directions, and $2(\cosh\omega-1)=\sum_i\lambda_i$. Inverting the scalar periodic time difference operator gives
$$
 c_{\rm ann}=\frac{|\hat S(0)|^2}{N^3P}+
 \frac1{N^3}\sum_{p\ne0}|\hat S(p)|^2(\lambda_2+\lambda_3)
 \frac{e^{-\omega d_0}+e^{-\omega(P-d_0)}}{2\sinh\omega(1-e^{-\omega P})}.
$$
The Green factor follows by periodizing $e^{-\omega|t|}/(2\sinh\omega)$, whose nearest-neighbour recurrence has unit source at the origin. The separation is $m+1$ even when the torus wraps. The spatially constant momentum has zero sheet source. The first term is the complement's harmonic projector, present even though random harmonic curvature is absent from the ensemble.

Both contributions are nonnegative. More strongly, for fixed $j=m/\ell$ and $\ell\to\infty$, $N/\ell,P/\ell\to\infty$, there is $c_j>0$ such that $c_{\rm ann}\ge c_j$ eventually. Restrict each spatial component to $1/8\le\ell p_i\le1/4$. Across the support of $S_1$ the phase varies by at most $3/4$ radians. Positivity and the elementary sine sums then give $|\hat S(p)|\ge c\ell^2$. There are at least $c(N/\ell)^3$ such grid points. The transverse symbol is at least $c/\ell^2$, and $\omega\asymp1/\ell$ gives a Green factor at least $c_j\ell$. Their product with $N^{-3}$ is bounded below independently of the regulator. This proof permits the harmonic term to vanish. A positive lower bound uniform in $j$ or at fixed physical separation in the interacting theory would require an additional argument.

The [control program](controls.py) independently forms the two open harmonic fillings, embeds their curls, computes the periodic exact-form projection, checks the two three-form sheets and their signs, and evaluates the closed spatial formula. The free benchmark uses real, zero-flux potentials; global compact-flux weights require a separate action and sector sum.
