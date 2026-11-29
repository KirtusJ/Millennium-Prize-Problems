# Fine excitations multiplied by arbitrary coarse observations

We give a separate construction in the four-dimensional $SU(2)$ Wilson vacuum for which the coefficients may be **arbitrary square-integrable gauge-invariant functions of the complete straight coarse skeleton $B$**. Fix an even fine spatial side $N\ge4$, and $M=N^3/8$. There exist $3M$ neutral fine scores $S_{i\alpha}$ whose span over such coarse functions is a closed physical subspace $\mathcal M$, exactly orthogonal to every coarse observation in $L^2(\nu)$. At all $\beta\ge2$ and integer lags $k\ge1$,
$$
 \|U^k P_{\mathcal M}\|^2\le \min\{1,C(1+\beta)^6/(2k+1)\}.
 \tag{1}
$$
This controls the block on $\mathcal M$ and its coupling to every other physical state. The right-hand side tends to zero at common positive physical time for logarithmic Wilson refinement, independently of the spatial volume. This is an infinite-dimensional space even at a single regulator. Its ranks and constants refer to the following specific local generators.

### Separate links for differentiation and spatial transport

On each odd $z$ plane choose the unit $xy$ squares based at $(2i,2j,2l+1)$. Let $Y_i$ denote their based holonomies, and take the bottom positive $x$ edge of each as its pivot. The squares are link-disjoint and no two pivots share a plaquette. None of the pivots enters $B$.

At odd $z$, connect all vertices in the plane by the open $y$ line in every column (delete its wrap edge) and one open $x$ spine at $y=1$. Join these plane trees using an open vertical chain between successive odd planes along $x=y=1$, through the intervening even sites. The resulting tree contains every basepoint and uses **no coarse skeleton link and no pivot**. Root it at $(1,1,1)$. Form an orthonormal colour triad at $(0,0,0)$ from the vector parts of two different coarse plaquettes in the $xy,xz$ planes by Gram–Schmidt and a cross product. The failure set is Haar null: each loop has a separate edge that the other does not use, so the two conditional holonomies are independent Haar given the other coarse links. The finite Wilson coarse marginal is absolutely continuous. Carry the triad to the fine tree root by three positive unit links, first $x$, then $y$, then $z$. This short path avoids all pivots. Transport to basepoints along the fine tree. The root triad is equivariant and no gauge fixing enters the resulting scalar observations. [Geometry and gauge checks](transport_check.py)

For real coarse coefficient functions $c_{i\alpha}(B)$ let $w_i$ be the resulting linear combination in the transported triad, $|w_i|=|c_i(B)|$. Set $W_i=w_i\cdot\operatorname{Im}Y_i$, $W_c=\sum_i W_i$. With the other links fixed, $W_i$ is a linear function on the unit-quaternion pivot sphere of ambient coefficient length $|c_i|$, and it is independent of all other pivots. Define $v_i$ as its sphere gradient in its own pivot. Use the full conditional spatial divergence score $L_c=\sum_i \operatorname{div}_{p_i}v_i$, with $p_i$ the Wilson one-link conditional from all six plaquettes. The physical score $S_c=\mathbb E[L_c\mid X_0]$ depends on the full spatial slice. Both the vector-field divergence and the dot product are covariant under changes of site gauge, so $S_c$ is gauge invariant. Integrating conditionally over the pivots gives $\mathbb E[S_c\mid B]=0$. Also $S_c=\sum c_{i\alpha}(B)S_{i\alpha}$ because pivot differentiation and conditional spatial averaging leave these coefficients fixed.

### A lower bound that survives coarse-dependent coefficients

Condition on the full spacetime exterior of all pivots. The $p_i$ are independent, each a rotated density proportional to $\exp(h\cdot q)$ on the unit three-sphere with $|h|\le6\beta$. Their densities relative to Haar are at most $C(1+\beta)^{3/2}$ by the maximum-ball estimate of [the fibre proof](../fibres.md). For any unit four-vector $v$ the region $1-(v\cdot q)^2\le s$ consists of two caps of Haar mass at most $C' s^{3/2}$ for $0<s<1/2$. Taking $s=c'/(1+\beta)$ shows that the conditional mean of $1-(v\cdot q)^2$ is at least $c/(1+\beta)$ uniformly over the entire exterior. Since $|\nabla W_i|^2=|c_i|^2-W_i^2$, integration by parts gives
$$
 |\langle S_c,W_c\rangle| = \sum_i\mathbb E|\nabla W_i|^2
 \ge c(1+\beta)^{-1}\|c\|^2,\qquad
 \|c\|^2=\mathbb E\sum_{i,\alpha}|c_{i\alpha}(B)|^2 .
$$

For the upper bound on $\|W_c\|$, perform a **different conditioning**. For $W_iW_j$ integrate edges in the symmetric difference of their fine tree paths, excluding the three initial transport edges and both elementary squares. As the entire tree avoids the coarse skeleton, these integrations leave even arbitrary $c_i(B),c_j(B)$ fixed. One may select at least $(d(x_i,x_j)-11)_+/13$ edges traversed only once, with mutually independent one-link conditionals; their averaged adjoint rotations have norm at most $\kappa_\beta=6\beta/(4+6\beta)$. The conditional absolute expectation is at most $|c_i(B)||c_j(B)|$ times this geometric factor. The overlaps of a path with the square of some *other* index are irrelevant in this pair estimate. Summing the kernel on the three-dimensional torus as in [the transport proof](transport.md), before taking the remaining expectation of the coefficients, gives $\|W_c\|^2\le C(1+\beta)^3\|c\|^2$. Hence
$$
 \|S_c\|^2\ge c(1+\beta)^{-5}\|c\|^2.
$$

For the upper score bound use again the independent pivot conditionals. Each divergence has zero conditional mean and the conditional cross terms vanish. The unit sphere has Ricci tensor $2g$, $-\nabla^2\log p_i\preceq 6\beta g$, and $\nabla^2 W_i=-W_i g$. The integrated one-form estimate in [the score proof](scores.md) yields $\|L_c\|^2\le C(1+\beta)\|c\|^2$. Subtracting a next-slice observation in the pairing gives $\|U^k S_c\|^2\le 2C(1+\beta)\|c\|^2/(2k+1)$. This proves (1). Bounded coefficient functions suffice in the proof; approximation in $L^2$ and the two-sided score bounds give the stated closed range and extension. For complex coefficients take real and imaginary parts, equivalently use the sesquilinear pairing.

The estimate concerns these colour-neutral, transported insertions and their products with coarse observations. It does not provide a transfer bound for arbitrary functions of the new cycles. The purely conjugation-invariant dependence on a fine plaquette's trace requires a different covariance estimate.
