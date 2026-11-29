# Physical transfer of a magnetic pseudoscalar at rest

This spatial observable has a nonzero ordinary rest variance and a precisely determined physical transfer measure in the weak-coupling lattice-unit limit. It also gives a family of normalized Wilson fluctuations whose predictability from any later physical slice tends to zero at each fixed positive physical separation, uniformly in all spatial arrays in a neighborhood of rest. Its relative photon momenta can remain large even when the total physical momentum is bounded.

Use a fixed compact connected simple group, its faithful unitary action representation, invariant metric $B$ and smooth odd colour coordinate $\xi$ from the [compact-group Wilson calculation](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/8a46ef96ad655247298ab70326f950236fda0aca/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/electric-cutoff/matched-modes/thin-graphs/seam-periods/slab/localization/rectangles/compact-groups.md). Let $d_K$ be the Lie algebra dimension, and use the same even isotropic lattices. At a site $x$ set $C_{uv}(x)=(\sqrt\beta/4)\sum_{s,t=\pm1}st\,\xi(U_x(su,tv))$ using the four-step plaquette based at $x$. Set $B_i(x)=C_{jk}(x)$ for cyclic spatial $i,j,k$. The letter $B_i$ denotes the magnetic colour, while $B(v,w)$ denotes its inner product. Let $\nabla_j^c B_k(x)$ be half the difference of $B_k(x+\hat j)$ and $B_k(x-\hat j)$ transported back to $x$ along the positive and negative link. For each $j$ define
$$
 H_j(x)=\sum_{i,k}\epsilon_{ijk}\,B(B_i(x),\nabla_j^c B_k(x)),\qquad H=\sum_j H_j .
$$
These real spatial observables are gauge invariant and center-even. Under reflection of any one spatial axis $B_i$ transforms as an axial vector, the central difference as the indicated polar derivative. Each $H_j$ is odd under that reflection about its site. In particular its mean is exactly zero. At fixed lattice support the clover colours become the linear clover averages in the Maxwell limit, and the transports align with the common rooted frame. Pressure moments and the same finite-refresh law apply to the products, including at two different times at fixed lattice lag. [Rest-character comparison](reflection.md)

### Contact and spectral probability at a single spatial character

Take infinite temporal extent at each finite spatial regulator. Use the sum of $H$ over the **entire** spatial slice divided by the square root of its number of sites. The limiting unnormalized energy measure for this vector is
$$
 d_K\, W(p)\frac{d^3p}{(2\pi)^3}\quad\hbox{pushed forward by}\quad
 p\longmapsto E=2\omega(p),\qquad
 W(p)=\frac{4\prod_i\cos^2(p_i/2)\,(\sum_i \sin^2p_i)^2}{\ell(p)+4}.
$$
Here $\ell=\sum_i4\sin^2(p_i/2)$, $\omega=2\operatorname{arsinh}(\sqrt\ell/2)$ and $E$ is in lattice units. The ordinary limiting variance is $d_K\int W\,dm>0$; divide by it for spectral probability. For $\sum_j u_jH_j$ use $|\sum_j u_j\sin^2p_j|^2$ in place of $(\sum_j\sin^2p_j)^2$. The resulting Gram matrix is positive definite: a nonzero trigonometric polynomial of this form cannot vanish throughout an open set.

In the face-midpoint convention set $d_i=2\sin(p_i/2)$, $c_i=\cos(p_i/2)$ and $P=I-dd^t/\ell$. The one-colour spatial magnetic covariance at time lag $l$ is $\sqrt{\ell/(\ell+4)}P\,e^{-|l|\omega}$. Clover averaging multiplies its $i$th component by $m_i=c_j c_k$. At total momentum zero the Hermitian quadratic kernel is, up to a common sign convention, $\operatorname{diag}(m)\,i[\sin p]_\times\operatorname{diag}(m)$, with the derivative-axis weights $u_j$ inserted componentwise. Here $[v]_\times w=v\times w$. In the real-weight case this is $i[v]_\times$ with $v_j=(\prod_i c_i)u_j d_j c_j^2$. Between transverse projectors the cross product is rotation in the transverse plane times $v\cdot d/\sqrt\ell$. The trace of its squared Hermitian compression therefore supplies a factor two. Wick pairing supplies a second factor two. The two propagation factors give $e^{-2l\omega}$. Polarization yields the complex-weight result. This derivation fixes the contact normalization by the same measure at $l=0$.

By the comparison theorem the Wilson rest variances of each weighted probe and of its sum at two fixed lattice times converge to their Maxwell values. Polarizing yields every physical transfer moment, since physical transfer is self-adjoint and positive. Polynomial density on $[0,1]$ gives convergence of the transfer probability. The matrix-measure convergence includes all three probes. Their integrated rest signal survives even though the operator contains a lattice difference; it is a difference on one field in a bilinear.

The density satisfies $W(p)=|p|^4+O(|p|^6)$ near zero for $H$. Hence the limiting **unnormalized** weight obeys
$$
 \nu_H([0,h])=\frac{d_K h^7}{1792\pi^2}+O(h^9),\qquad
 \int e^{-lE}d\nu_H(E)\sim\frac{45 d_K}{16\pi^2 l^7}.
$$
For a signed combination the leading factor is multiplied by the spherical mean of $|\sum_j u_j n_j^2|^2$, strictly positive for $u\ne0$. A continuous spectral weight supported in any open low-energy interval meeting the interior near zero gives a positive definite limiting Gram. Consequently the actual **zero spatial momentum** physical spectral subspace below every fixed positive lattice-unit threshold eventually contains at least three independent centered projected vectors from these sources. The finite-regulator eigenvalues may have multiplicities. This statement explicitly resolves the rest character; the cutoff $a\Lambda$ at fixed physical energy shrinks with the mesh.

### Which normalized observations lose physical-time memory?

For suitable $k_*>0$ the contact matrix of the three Gaussian $H_j$ has its smallest eigenvalue bounded below throughout $|k|\le k_*$, by continuity from rest. The Wilson contact matrix has the same lower bound up to $o(1)$. For each fixed lattice lag, the [reflection and variance proof](reflection.md) gives uniform convergence of diagonal time-lag forms for real linear combinations to the Gaussian forms. Complex combinations also enter the bound: all three fields have the same inversion parity, spatial inversion takes $k$ to $-k$, and physical time reflection and translation exchange the two insertions. Thus the equal-lag cross matrices are real symmetric. In the Gaussian model the two-propagator lag factors are $e^{-l(\omega(p)+\omega(k-p))}$ with uniformly bounded Fourier fillings and projected covariance. Dropping the second exponential already makes the uniform upper bound tend to zero as $l\to\infty$ by integration in $p$.

Let $\mathcal V_a$ consist of every translated linear combination of these three fields on a slice with Fourier support in $|k|\le k_*$. For fixed positive physical separation $s$ and physical energy cap $\Lambda$, with $U_a$ the normalized physical transfer and $H_a^{\rm phys}$ its generator, the actual Wilson vacuum satisfies
$$
 \sup_{F\in\mathcal V_a,\ \|F\Omega_a\|=1}
 \big\|U_a^{\lfloor s/a\rfloor} F\Omega_a\big\|\longrightarrow0,\qquad
 \sup_{F\in\mathcal V_a,\ \|F\Omega_a\|=1}
 \big\|\mathbf1_{[0,\Lambda]}(H_a^{\rm phys}) F\Omega_a\big\|\longrightarrow0 .
$$
Indeed translation sectors are orthogonal, and for each fixed $l$ the powers with $2\lfloor s/a\rfloor\ge l$ are dominated in form by $U_a^l$. First use refinement at fixed $l$, then let $l$ grow. For the projection use the lower transfer multiplier $e^{-2s\Lambda}$ on that energy interval. The first norm is the maximal normalized covariance with **any** gauge-invariant observation of the later slice. These claims remain uniform over growing spatial volumes in the stated limits. The number of admitted momenta grows proportionally to the number of spatial sites. The window includes momenta of fixed physical size. It is the variance-one source states that lose low-energy weight. Inferring a physical spectral gap requires control of the normalized physical eigenstates that these sources miss. [Complete-slice formulation](prediction.md) · [Physical problem](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf)
