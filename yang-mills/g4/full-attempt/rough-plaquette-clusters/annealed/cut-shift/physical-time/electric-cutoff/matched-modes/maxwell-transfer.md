# Straight coarse links at physical time in the transverse Gaussian theory

Work with periodic noncompact free Maxwell theory in three spatial dimensions and Euclidean lattice time, with longitudinal gauge directions and spatial harmonic modes removed on each lattice. We compare true physical transfer, including all Gaussian chaoses, at a common time $t=ka$ with even $k\ge2$. On a real field Fourier coordinates have the usual conjugate pairing. For $d_p=(e^{ip_j}-1)_j$, $\lambda(p)=|d_p|^2$, the standard quadratic Wilson action at each transverse polarization has time interaction $\tfrac12\sum_n(|A_{n+1}-A_n|^2+\lambda|A_n|^2)$. Inverting its time Fourier multiplier gives the slice covariance $C(p)=[\lambda(\lambda+4)]^{-1/2}$ and the time covariance at lag $k$ is $C(p)e^{-k\omega(p)}$, where $\omega=2\operatorname{asinh}(\sqrt{\lambda}/2)$. Gaussian regression and the Mehler formula give normalized transfer $\Gamma(D)$ on symmetric Fock space, $D(p)=e^{-k\omega(p)}$. [Gaussian transfer and second quantization](https://arxiv.org/abs/math-ph/0509057)

**Matched embedding.** Sum successive links in each spatial direction, retain even sites, then project transverse to $d_{2p}$. Denote that map by $B$. In whitened first-chaos coordinates the isometry from coarse observations is
$$
 J=C_f^{1/2}B^*(B C_f B^*)^{-1/2},\quad P=JJ^*,\quad Q=I-P .
$$
All inverses are on the coarse transverse nonharmonic range. Standalone coarse observations are also represented in whitened coordinates, which identifies their Gaussian marginal with the induced one by a deterministic linear change of variables. With $D_c(p)=e^{-(k/2)\omega(2p)}$, we have, uniformly in spatial size,
$$
 \|\Gamma(D)-\Gamma(J)\Gamma(D_c)\Gamma(J)^*\|
 \le 2C/\sqrt k+C'/k .                                            \tag{1}
$$
The first term has the optimal order uniformly over volumes. This comparison permits a massless spectrum in infinite volume.

**Geometry of the aliases.** In the reduced Brillouin zone $|p_i|\le\pi/2$, coarse momentum $2p$ receives the eight fine momenta $q=p+\pi s$, $s\in\{0,1\}^3$. The observation at $q$ multiplies components by $B_q=\operatorname{diag}(1+e^{iq_i})$, up to the common downsampling normalization, before transverse projection. It sends $d_q$ to $d_{2p}$. For the principal alias, $B_p$ has minimum singular value at least $\sqrt2$, so its induced map of the transverse quotients has minimum singular value at least $\sqrt2$: for $v\perp d_p$ minimize $|B_p(v-c d_p)|$ over $c$. For nonzero $p$, put $r=|p|$. The covariance at the principal alias is comparable to $1/r$, and the seven higher covariances are bounded above and below since $\lambda(q)\ge2$. The two-dimensional range of $C_f^{1/2}B^*$ is therefore a graph over the principal transverse plane with slope at most $C\sqrt r$. Consequently $\|Q|_{\rm principal}\|\le C\sqrt r$, and the squared high-alias component of any unit vector in $\operatorname{ran}J$ is at most $Cr$. At $p=0$ the removed coarse harmonic range is empty, and the only remaining aliases have energy bounded below. The choice of representative on tied zone edges does not affect any estimate.

**Arbitrary occupation.** In each block,
$$
 \|Q D(1-D^2)^{-1/2}\|\le C/\sqrt k .
$$
For its principal component use $\sqrt r/\sqrt{\exp(2ckr)-1}$, and for the high ones use $Ce^{-ck}$. On chaos degree $d$, the commuting projections obey $I-P^{\otimes d}\preceq\sum_i Q_i$. Sandwich by $D^{\otimes d}$ and use $D Q D\preceq(C^2/k)(1-D^2)$. In the joint spectral calculus the remaining sum is $\sum_i(1-u_i)\prod_{j\ne i}u_j\le1$ with $u_i$ the spectral values of $D_i^2$. It is the probability of precisely one failure. The vacuum component has zero loss. Thus $\|(I-\Gamma(P))\Gamma(D)\|\le C/\sqrt{k}$ simultaneously on every chaos. [Lean arithmetic](MatchedModes.lean)

**Coarse time evolution.** The compression on one-particle coarse space is $A=J^*DJ$. Its distance from $D(p)I$ is bounded by $Cr e^{-ckr}$ from the high-alias probability and the fact that all alias energies exceed $cr$. Also $|\omega(p)-\omega(2p)/2|\le Cr^3$ uniformly on the principal zone, by expansion at zero and compactness away from it. Hence
$$
 \|A-D_cI\|\le C(r+kr^3)e^{-ckr},\qquad
 1-\max(\|A\|,D_c)\ge 1-e^{-ckr}.
$$
The first bound divided by the second is $O(1/k)$, uniformly including $kr\to0$. Each alias block permits diagonalization of $A$ together with the scalar $D_c$. Telescope a product of eigenvalues against its standalone coarse product. With $w_i$ the larger of each pair, the normalized block comparison bounds the error by $(C/k)\sum_i(1-w_i)\prod_{j\ne i}w_j\le C/k$, uniformly in occupation and across different momenta. Using $\Gamma(J)^*\Gamma(D)\Gamma(J)=\Gamma(A)$ and the two leakage terms proves (1).

**Lower test.** Take an axial momentum $p=(r,0,0)$ with $r\asymp1/k$ when $N\ge Ck$, and use $y$ polarization. In every vector in the coarse image the $y$ coefficients at $p$ and at $p+(\pi,0,0)$ are in the fixed ratio $\sqrt{C(p+\pi e_1)/C(p)}\asymp\sqrt r$, since both polarization multipliers are two. Even ignoring the remaining coordinates this forces the distance of the unit principal $y$ vector to the coarse image to be at least $c\sqrt r$. Fine propagation of this input multiplies it by a number bounded away from zero. The embedded coarse output has zero component in the orthogonal space. This supplies the lower order $c/\sqrt k$ in (1). At fixed volume, increasing lattice lag without refinement gives a different asymptotic because the nonharmonic frequencies are separated from zero. These arguments describe the transverse free theory and its explicitly matched vacuum. [Alias and many-particle checks](maxwell_check.py)
