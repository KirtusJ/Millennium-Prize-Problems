# The weak-coupling Wilson heat bath on a growing spacetime window

Consider the actual stationary four-dimensional isotropic $SU(2)$ Wilson process: one independent rate-one resampling clock per unoriented link, with the exact single-link Wilson law given the others. Use even tori growing in all four directions, $\beta\to\infty$, $(\log\beta)/V$ bounded, and let $M=\lfloor\min(\min_\mu N_\mu/1000,\beta^{1/7})\rfloor$. For integer $w\to\infty$ assume $w^4=o(M^{1/6})$. Write $F_p=\sqrt\beta\,\operatorname{Im}H_p$ for the positive plaquette quaternion transported along fixed coordinate-ordered paths to a common root. Use the three imaginary quaternion coordinates. For a compact smooth real colour two-form $f$ in four Euclidean dimensions set
$$
 F_w(f)=\sum_p b_p\cdot F_p,\qquad b_{x,\mu\nu}=w^{-2}f_{\mu\nu}(x/w).
$$

At any finite collection of stochastic times $w^2 s_j$, the joint laws of these smeared fields converge to centered Gaussians with covariance
$$
 \mathbb E[F_s(f) F_t(k)]=\langle\Pi f,e^{-|s-t|\Delta/6}k\rangle .
 \tag{1}
$$
Here $\Delta$ is the positive continuum Hodge Laplacian and $\Pi$ projects to exact two-forms in $L^2(\mathbb R^4)$ in each colour. In particular every bounded continuous common-rotation-invariant function of the rooted measurements has this dynamical limit. This is a stationary, ultraviolet statement about a classical sampler. At logarithmic refinement the original physical observation diameter $aw$ tends to zero. No time in (1) is physical transfer time.

### Static estimates used at moving sites

The [pressure bound](../../../../pressure.md) gives every fixed $L^p$ moment bound for $\sqrt\beta\,|U_p-1|$ and the same after a stationary link replacement. In a nonwrapping region of diameter $O(w)$ a coordinate path or its one-edge detour has length $O(w)$. Any comparison between such transports to the same endpoint uses a loop fillable by $O(w^2)$ elementary faces: interchange successive steps of different axes to sort the word, then cancel opposite steps. The resulting adjoint rotations differ in every fixed $L^p$ by $O(w^2/\sqrt\beta)$. Raw open transports need not approach the identity.

We use the [static mesoscopic estimate](../../../local-limit/tangent.md), specifically its equations (2)–(3) and the linear-test second-moment estimate following (3). On the even thermal tori here the pressure input is already uniform. The mirror-root argument uses the two site-reflection planes of the time circle, conditioning on both tangent boundaries, just as for spatial reflections. All positive tests, their mirrors, the lazy-walk polynomials of range $M$ and the coordinate-path variations embed without wrapping in each direction. The deterministic projection and walk on $\mathbb Z^4$ approximate these finite-support tests. This avoids an inverse at zero momentum on the torus. These are all the inputs of that proof, so the same characteristic-function error $O((1+|t|)(B+B^2)M^{-1/6})$, $B=\|b\|_1$, and variance error $O(B^2M^{-1/6})$ apply. The fixed-window foundational theorem also explicitly covers these tori. [Local Wilson–Maxwell law](../../../local-limit/curvature.md)

In particular let $J_e=(d^*F)_e$ be the six-face signed sum in the common frame, with $d$ the forward cochain derivative. The variance of a fixed unit-colour component tends uniformly to six. For any two disjoint face stars in the window, the covariance of the squares of any unit components tends uniformly to zero. Indeed the probes are the compact curls $d\mathbf1_e,d\mathbf1_f$, with colour axes attached. Their $\ell^1$ norms are at most six, while their projector covariance is exactly their ordinary inner product. For disjoint stars this is zero. Apply (3) to arbitrary bounded linear combinations of the two tests. Their joint characteristic functions tend to those of independent centered normals, uniformly along sequences of moving pairs and axes. The pressure moments bound eighth moments, so passage to fourth moments by truncation is uniform. This controls the squared-score correlation itself, including a possible common random amplitude.

### Expansion of a single genuine update

Use an $e$-avoiding root transport to its tail, obtained if necessary by bypassing the edge on a neighbouring face. Write $B_e$ for $\sqrt\beta\log(U'_eU_e^{-1})$ in that root frame, with principal logarithm. Its fixed moments are bounded: comparison with one unchanged three-link staple bounds the old-to-new distance by the sum of the two incident plaquette distances. Both configurations have the Wilson law. With $c_e=(d^*b)_e=O(w^{-3})$, for each fixed $p<\infty$ the observable increment satisfies
$$
 F'_w(f)-F_w(f)=c_e\cdot B_e+O_{L^p}(w^2/\sqrt\beta).
 \tag{2}
$$
Only $O(w^4)$ links in the patch and its paths can contribute. First hold all rooting paths fixed at the old configuration. For each incident face, differentiating the oriented product with a left increment gives the signed imaginary increment in its transported frame. The error after scaling is $O_{L^p}(\beta^{-1/2})$ from the second-order exponential term and the face's distance from identity, plus $O_{L^p}(w^2/\sqrt\beta)$ for comparing the transported axis along an endpoint portion of the face with the chosen root path. The leading terms sum with the incidence signs to $c_e$. Restore all changed paths: a simple path containing $e$ changes its rotation by $O_{L^{2p}}(1/\sqrt\beta)$, multiplying a new face curvature bounded in $L^{2p}$. Summing these errors with $\sum|b_p|=O(w^2)$ yields (2). This last term includes faces outside the six incident ones.

Let $V_j$ be the six unit staple targets in the frame of $U_e$, $n=\sum_j V_j/|\sum_j V_j|$, $\kappa=\beta|\sum_j V_j|$. Write $g_j=U_eV_j^{-1}$. The imaginary parts of these face quaternions, with their orientation and frame transported to the root, give the incidence terms of $J_e$ up to $O_{L^p}(w^2/\sqrt\beta)$. In the tail frame $n U_e^{-1}$ is the normalization of $\sum_j g_j^{-1}$. The real part of that sum is $6+O_{L^p}(1/\beta)$ and its imaginary part is $-\sum_j\operatorname{Im}g_j$. Therefore $\kappa=6\beta+O_{L^p}(1)$ and $\sqrt\beta\log(n U_e^{-1})=-J_e/6+O_{L^p}(w^2/\sqrt\beta)$ after transport.

Condition now on the complete old configuration. The new link is a central spherical heat-bath draw at concentration $\kappa$ translated by $n$. The rescaled central logarithm at its mode has zero mean and covariance $(\beta/\kappa)[1+O(1/\kappa)]I$ when scaled by $\sqrt\beta$. In normal coordinates the density is proportional to $e^{\kappa(\cos r-1)}(\sin r/r)^2$. Taylor expansion after the $1/\sqrt\kappa$ rescaling, with Gaussian tail domination, gives the stated moment error. Composition with the small old-to-mode rotation costs $O_{L^p}(1/\sqrt\beta)$ in scaled logarithm by the second-order local product bound. The event of a star outside a fixed identity neighbourhood for the $g_j$ has probability smaller than any chosen inverse power by the pressure moments. Scaled logarithms are bounded there by $\pi\sqrt\beta$. Conditional Jensen and Hölder then give, in $L^p$ of the old configuration,
$$
 \mathbb E[B_e\mid U]=-J_e/6+O(w^2/\sqrt\beta),\qquad
 \operatorname{Cov}(B_e\mid U)=I/6+O(w^2/\sqrt\beta).
 \tag{3}
$$
These norm estimates are uniform across the observed patch. The old-to-mode drift must be retained in the raw second moment.

### Stochastic generator on Fourier tests

Write $\mathcal L=-G$ for the rate-one generator. In the quadratic term for the character $e^{iF_w(f)}$, (3) produces one term $|c_e|^2/6$ and a second $(c_e\cdot J_e)^2/36$. Their *summed* values agree asymptotically on diffusive time:
$$
 w^2\sum_e [(c_e\cdot J_e)^2-6|c_e|^2]\longrightarrow0\quad\hbox{in }L^2 .
$$
The weights $w^2|c_e|^2$ are $O(w^{-4})$ with bounded sum. The preceding squared-score estimate controls the bias and all disjoint-star covariances uniformly. Only boundedly many stars overlap any given star and their fourth moments are bounded. This supplies the other half of the quadratic variation.

The conditional drift in (2)–(3) summed on time $w^2$ is $-w^2 F(dd^*b)/6+o_{L^1}(1)$, with $F(h)=\sum h_p\cdot F_p$. Even the sum of all unsigned rooting remainders costs only $O(w^8/\sqrt\beta)=o(1)$. In the quadratic term, Cauchy–Schwarz using (2) controls replacement by $c_e\cdot B_e$. The squared error summed on that time scale is $O(w^{10}/\beta)$. The summed cubic Taylor error for the leading terms is $O(w^{-3})$, and the same moment estimates control the remainders. Discrete difference quotients give $w^2\sum_e |c_e|^2\to\|\delta f\|_2^2$, with $\delta$ continuum codifferential. The compact test $w^2 dd^*b$ differs from the sampling of $d\delta f$ in $\ell^2$ by $O(1/w)$, with $\ell^1=O(w^2)$ for both. Static second-moment comparison implies vanishing $L^2$ error for their fields. The sampled coexact test $\delta d f$ has vanishing field norm by the same estimate and convergence of the scaled projection symbol, since $\Pi\delta d f=0$. Hence
$$
 w^2\mathcal L e^{iF_w(f)}
 =e^{iF_w(f)}[-i F_w(\Delta f)/6-\|\delta f\|_2^2/6]+o_{L^1}(1).
 \tag{4}
$$
For smooth compact time-dependent tests on a fixed support these errors converge also after time integration, by their uniform derivative and moment bounds. This identifies the noise strength from the update law itself.

**From (4) to (1).** For elapsed time $\tau$ and final test $f$, use the backward test $f_s=e^{-(\tau-s)\Delta/6}f$, $0\le s\le\tau$. First replace this test by a smooth spatial cutoff equal to one on a ball of radius $A$ containing the support of $f$. Multiply its characteristic function by $\exp[-\int_s^\tau\|\delta f_r\|^2dr/6]$, using the cut test in the integral before removing the cutoff. Differentiate in $s$ and apply (4). The scalar terms cancel. The only limiting drift is from the cutoff commutator in $\partial_s f_s-\Delta f_s/6$, whose $L^2$ norm integrated in $s$ tends to zero as $A\to\infty$ by the heat kernel and smooth compact final data. The static variance bound controls its field expectation in this order of limits. Dynkin's formula can be multiplied by any bounded function of observations up to the starting time. Stationarity bounds the absolute integrated error. Take refinement first at fixed $A$, then remove the cutoff. Initial test tails are controlled the same way. Iterating this conditional characteristic-function identity over any finite list of times, using smooth cutoffs at each stage, gives (1) from the static Gaussian input. The scalar damping has the correct stationary normalization because $d\delta=\Delta\Pi$ on $L^2$ two-forms. No convergence claim for arbitrary initial states or in a path-space topology is used.

### A gauge-invariant obstruction to a constant auxiliary relaxation gap

Take a real, single-orientation smooth test with variance $\sigma^2=\langle f,\Pi f\rangle>0$. Read its vector of three colour components as $Z_w$ and set $\Phi(z)=e^{-|z|^2/2}$. This is invariant under the common rooted gauge rotation. Applying (2) by Taylor's formula gives
$$
 w^2\langle \Phi(Z_w),G\Phi(Z_w)\rangle
 \longrightarrow \frac{\|\delta f\|^2}{6}\,3\sigma^2(1+2\sigma^2)^{-5/2}.
$$
Indeed the Dirichlet form is one half of the sum of expected squared update differences. The covariance part of (3) supplies one half of the limiting variance. The weighted empirical matrices $J_e J_e^\top$ have the same limit $6I$ after normalizing the weights, by the squared-score calculation and polarization. Bounded first and second derivatives of $\Phi$ control the Taylor error. The variance tends to $(1+2\sigma^2)^{-3/2}-(1+\sigma^2)^{-3}>0$. Thus the true gauge-invariant spacetime sampler gap is at most $C_f/w^2$ along this regime. This gives a diffusive obstruction on ultraviolet windows, consistent with the $a^2$ spectral scale sought in the [fixed physical box test](boxes.md). It does not determine the rate for blocks of fixed original physical diameter. Mathematical stochastic quantization of other dimensions and dynamical gauge models uses different generators and scaling assumptions. [Chandra–Chevyrev–Hairer–Shen](https://arxiv.org/abs/2201.03487)
