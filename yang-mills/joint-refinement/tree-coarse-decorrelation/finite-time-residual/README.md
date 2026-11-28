# Forward–backward Poisson residual on a finite Wilson time circle

**Disposition, 28 November 2026.** At a fixed spatial regulator, the product of the two residuals on a periodic time circle measures a thermal average of squared residuals. Two periods and a lower bound on the thermal ground-state occupation give a two-sided bound on the vacuum answer. A second, unconditional bound decays with the period at every fixed Wilson coupling, but its constants are unusable at the two matched lattice sizes tested. In eight short Wilson runs the microscopic trial improved the periodic diagnostic at side 5 and made it over 1,600 times worse than the zero trial at side 10. We retain this failed transfer of the trial as a control. The uniform bulk decorrelation bound in Proposition 5.9(ii) remains open. [Common observation and division of work](https://github.com/KirtusJ/Millennium-Prize-Problems/issues/1#issuecomment-7247206621)

## Which expectation the time circle measures

Use normalized Haar measure on the $d=3N^3$ spatial links of one slice, each $SU(2)$ a unit three-sphere. Write $w_p=\frac12\operatorname{ReTr}U_p$, $W=\exp[(\beta/2)\sum_{p\ {\rm spatial}}w_p]$ and $c(x,y)=\exp(\beta\sum_e x_e\cdot y_e)$. The physical one-step kernel is
$$K(x,y)=W(x)W(y)\int c(x,h\cdot y)\,dh.$$
Here $h$ is a site gauge rotation, integrated independently on each temporal bond of the path. Equivalently, the unprojected transfer commutes with the Gauss projector and one can insert that projector at a seam. Setting every temporal link on the circle to the identity would discard the seam holonomy. The projected transfer $T$ is compact, self-adjoint and positive, with a smooth strictly positive kernel. Its largest eigenvalue is simple by positivity improvement. Take its normalized Haar ground state $\Omega>0$, $\nu=\Omega^2 dx$, and $\mathcal L_\nu=-\mathrm{div}_\nu\nabla$. The spatial gradient and Laplacian below use the product sphere metric. [Lüscher, physical Wilson transfer matrix](https://doi.org/10.1007/BF01614090)

For real smooth invariant $g,v$, define $A=M_g+[\Delta,M_v]$. Then $A\Omega=\Omega(g-\mathcal L_\nu v)$. Put $B=AT$. On one bond with temporal transport sampled conditional on its two spatial endpoints, the insertion evaluated at the central slice is
$$R(x,y;h)=g+\Delta v+2\langle\nabla v,\nabla\log W\rangle
     +2\beta\sum_e \nabla_e v(x)\cdot(h\cdot y)_e.$$
Indeed the kernel $B(x,y)$ equals $K(x,y)$ times the conditional mean of $R$, since $[\Delta,M_v]f=(\Delta v)f+2\nabla v\cdot\nabla f$. The conditional law of $h$ has density proportional to $c(x,h\cdot y)$. Given the slices, the temporal links on different bonds are independent in the original periodic Wilson measure. On the preceding bond use the inverse temporal transport to bring the previous link to the central frame. This gives the same marked-edge kernel with derivative at the center. In the stationary vacuum the two branches are also independent given the central slice and their common conditional mean is $g-\mathcal L_\nu v$. [Vacuum derivation](../continuum-control/README.md)

For $M\ge3$, let $q_M=\mathbb E_M[R_+R_-]$ on a periodic lattice of temporal length $M$. Writing $T\psi_j=\lambda_j\psi_j$ for a Haar-orthonormal physical eigenbasis, define
$$
 Z_M=\operatorname{Tr}T^M,\quad w_j=\lambda_j^M/Z_M,\quad b_j=\|A\psi_j\|_2^2 .
$$
Only positive eigenvalues enter. Opening the path at the central slice and integrating the two decorated bonds gives
$$
 q_M=\frac{\operatorname{Tr}(BT^{M-2}B^*)}{Z_M}=\sum_j w_j b_j,
 \qquad b_0=\|g-\mathcal L_\nu v\|_\nu^2 .
$$
For the second equality use $B\psi_j=\lambda_j A\psi_j$ in the Hilbert–Schmidt norm of $BT^{(M-2)/2}$. The differentiated kernel is smooth on a compact space, so the trace exists without assuming that $A$ is bounded. An individual measured product can be negative. The population mean is nonnegative. The normalization by $Z_M$ prevents ordering it relative to $b_0$.

For an even circle $M=2m$, conditioning on the central slice $x$ and the opposite slice $z$ makes the two half-paths independent with identical laws. Their conditional mean is $\rho(x,z)=g+\Delta v+2\nabla v\cdot\nabla_x\log K^m(x,z)$, where $K^m$ denotes the kernel of $T^m$. The joint density of $(x,z)$ is $K^m(x,z)^2/Z_{2m}$. Differentiating its $x$ marginal $\nu_{2m}(x)=K^{2m}(x,x)/Z_{2m}$ gives
$$
 q_{2m}=\|g-\mathcal L_{\nu_{2m}}v\|_{\nu_{2m}}^2+
 4\,\mathbb E\!\left[\operatorname{Var}\!\left(\nabla v(x)\cdot\nabla_x\log K^m(x,z)\mid x\right)\right].
$$
This identifies the positive conditional-variance correction to the *thermal* Poisson residual. The slice law still changes when taking the vacuum limit.

## Two bounds on the time-boundary error

**Occupation at two periods.** At identical spatial geometry, coupling and trial field, let $p=Z_{2M}/Z_M^2=\sum_j w_j^2$. This is the purity of the normalized physical transfer at period $M$. A lower bound for $w_0$ is $l=p$; for $p>1/2$ one may take $l=(1+\sqrt{2p-1})/2$. Indeed $p\le w_0$, $w_0^2\le p$ and $p\le w_0^2+(1-w_0)^2$. Then
$$
 \boxed{\ \max\{0,q_{2M}-(1-l)q_M/p\}\ \le b_0\le\
         \min\{q_M/l,\;p q_{2M}/l^2\}.\ }
$$
The doubled weights satisfy $p q_{2M}=\sum_j w_j^2 b_j$. The excited contribution lies between zero and $(1-l)q_M$, since each excited weight is at most $1-w_0$. Keeping the ground contribution alone gives the two upper bounds. Subtract the interval endpoints from $q_{2M}$ to bound its signed boundary error. If only $w_0\ge l>0$ is available, $q_M/l$ still bounds the vacuum residual. For estimates with simultaneous enclosures $p\in[p_-,p_+]$, $q_i\in[L_i,U_i]$ and $p_->0$, use $l=l(p_-)$, lower endpoint $\max(0,L_{2M}-(1-l)U_M/p_-)$ and upper endpoint $\min(U_M/l,p_+U_{2M}/l^2)$. The two scalar implications in [Lean](Boundary.lean) have passed a compiler check and a false strengthened upper bound was rejected. The operator identities here are manuscript derivations.

An exact representation of $p$ uses two independent physical $M$-rings. If their closing edges are $(a_1,b_1),(a_2,b_2)$, average
$$K(a_1,b_2)K(a_2,b_1)/[K(a_1,b_1)K(a_2,b_2)].$$
Cancelling the two original bonds and crossing their endpoints produces one $2M$-ring. Strict positivity of $K$ supplies full support for the ratio; each $K$ includes the temporal gauge integral. The ratio can have large variance. The eight runs below estimated the residual moments only. Numerical use of this interval still needs an occupation or purity certificate and control of sampling error. A related replica-exchange method was developed for a subsystem Rényi entropy. The whole-system thermal ratio here follows directly by joining the two Wilson paths. [Hastings et al.](https://arxiv.org/abs/1001.2335)

Equal means at $M$ and $2M$ cannot certify the vacuum result. For weights $(8,7,5)/20$, take squared norms $(1,1,1)$ or $(0,19/7,1/5)$. Both have $q_M=q_{2M}=1$ while their $b_0$ are respectively one and zero. These are spectral examples, not Wilson counterexamples.

**Uniform over endpoints at one fixed regulator.** Suppose $|R|\le H$. Write $\theta=\tanh(\beta d)$, $m=\lfloor M/2\rfloor$, $n=M-m$. With total variation defined as the supremum over events,
$$
 \boxed{\quad |q_M-b_0|\le H^2\min\{1,\;2(\theta^{m-1}+\theta^{n-1})\}.\quad}
$$
Cut the circle opposite the central slice and condition on that slice. This gives a length-$M$ bridge with identical endpoints. The vacuum law on the same segment is a mixture of bridges for $K$ with possibly different endpoints: the vacuum Doob factors telescope. For fixed right endpoint, every transition towards it, strictly before the final pinned point, has density proportional to $K(x,y)$ times a common positive message in $y$. Because the temporal gauge integral lies between $e^{-\beta d}$ and $e^{\beta d}$, the oscillation of the log likelihood ratio for two starting points is at most $4\beta d$; the one-slice weights and the message drop out. The sharp Hilbert-distance/TV inequality bounds the transition's Dobrushin coefficient by $\theta$. Changing the left endpoint gives at most $\theta^{m-1}$ in TV at the first measured slice; the conditional law of the rest of the three-slice window is common. Reversal bounds the change of the right endpoint by $\theta^{n-1}$. Mixing the endpoints and sampling the two internal temporal transports conditional on the window preserve the estimate. For $M=3$ a measured slice can itself be an endpoint, giving the trivial exponent zero. Multiply TV by the oscillation $2H^2$. Both population values lie in $[0,H^2]$, giving the cap. This construction uses periodic time throughout. Open temporal boundaries have different boundary states. [Cohen and Fausti, sharp TV comparison](https://arxiv.org/abs/2309.02413) · [Lüscher and Schaefer, open time boundaries](https://arxiv.org/abs/1105.4749)

This gives convergence as $M\to\infty$ at each fixed cutoff. For even $M$, accuracy $\eta H^2$, $0<\eta<1$, is ensured by $M=2+2\lceil e^{2\beta d}\log(4/\eta)/2\rceil$, using $-\log\tanh(\beta d)\ge2e^{-2\beta d}$. The base-ten logarithm of the exponential factor alone is 1041.19 at side 5 and 9103.78 at side 10. These are costs of the sufficient estimate. At the simulated periods the unconditional bound gives only $H^2$.

## Matched four-dimensional Wilson test

We kept one prespecified source and trial, on periodic $N^3\times M$ lattices with $r=N/5$, physical block side fixed. The source $g$ is the difference of the squared lengths of the twice-averaged $xy$ plaquette vectors at anchors $0$ and $r\hat z$. Those lengths are entries of the retained joint orbit $P_1$. Norms are unchanged by transport to the root. The averaging is exactly the ordered spatial transport in the [observation definition](../README.md). Translation centers the difference for both ring and vacuum measures. Translating the whole anchor pair gives copies with the same expectation; averaging lattice origins improves the estimator without making samples independent.

For a microscopic $xy$ plaquette set $F=1-w_p^2$, and $f=F(0)-F(r\hat z)$. We deliberately chose the same simple trial $v_\alpha=\alpha f/32$ at both cutoffs. On each of the four differentiated links, $\Delta_e w=-3w$ and $|\nabla_e w|^2=1-w^2$, giving $\Delta_e F=6-8F$ and $|\nabla_e F|\le1$. The plaquettes have disjoint links, the constants cancel, and $\Delta v_\alpha=-\alpha f$. There are at most four spatial staples and a temporal term with coefficient two on each differentiated link, giving $H=1+|\alpha|+1.5\beta|\alpha|$. Each tree-averaged vector is a convex average of rotations of vectors of norm at most one, so $|g|\le1$. At $r=1$, $g=f$ pointwise and $H=|1-\alpha|+1.5\beta|\alpha|$. This is an analytic uniform-in-configuration bound.

**Observed means.** Each entry is cold start / hot start. Each independent chain used 32 warm-up sweeps, then four batches of six sweeps. Every sweep comprised one full heat bath and one overrelaxation pass. The matched $\beta$ values are 3.196581051 and 3.493705679 respectively. Each period pair keeps $N$, $\beta$, $r$, $g$ and $v$ fixed. The $\alpha=0$ and $\alpha=1$ measurements on a given chain share configurations. With eight short chains these descriptive means do not certify equilibration, error bars or a vacuum interval.

| Spatial side | Time period | Zero trial, $\langle g^2\rangle$ | Unit trial, $\langle R_+R_-\rangle$ | Unit trial, mean single-branch square |
|---:|---:|---:|---:|---:|
| 5 | 5 | .12179 / .12514 | .06425 / .06414 | .07748 / .07719 |
| 5 | 10 | .12254 / .12499 | .06388 / .06510 | .07690 / .07826 |
| 10 | 10 | .00018825 / .00019333 | .32057 / .31928 | .33413 / .33304 |
| 10 | 20 | .00019111 / .00019561 | .31896 / .31896 | .33265 / .33274 |

At side 10 the measured unit-trial product is 1,631–1,703 times the zero-trial value. The retained source has been averaged over a growing block while the microscopic trial still differentiates two elementary plaquettes. Even the linear coefficient in the empirical residual polynomial changes sign. The four side-10 means therefore discourage using a positive multiple of this microscopic field at that cutoff. This compares two candidate fields for one observable. It does not determine the Wilson vacuum gap, the uniform error for all retained sources, or even the sign of the true ring-to-vacuum bias for this source. A candidate field adapted to the twice-averaged shape should be tested against the zero trial and then against the occupation-weighted interval.

## Independent calculations and reproduction

The class-function sector of a single $SU(2)$ rotor gives a solvable physical-seam control. The character $\chi_j(\theta)=\sin((j+1)\theta)/\sin\theta$ has Casimir $j(j+2)$ and normalized transfer eigenvalue $I_{j+1}(\beta)/I_1(\beta)$. The angular gauge integral projects the kernel to $e^{\beta\cos\theta\cos\phi}\sinh(z)/z$ for $z=\beta\sin\theta\sin\phi$. With $g=\chi_1$, $v=\alpha\chi_1/3$, character multiplication gives coefficients $1-\alpha(2j+3)/3$ on $\chi_{j+1}$ and $1+\alpha(2j+1)/3$ on $\chi_{j-1}$, omitting the latter at $j=0$. Hence $b_0=(1-\alpha)^2$. At $\beta=3.196581051$, $\alpha=1$, the period-5 and period-10 means are .303590 and .022093 despite the exact vacuum residual zero. Purity .874635 gives the interval $[0,.022209]$ rounded outwards. Quadrature of the projected marked-edge trace and swapped seams agreed with the separately truncated character series within $1.4\times10^{-15}$ over 60 settings, including period 3. This is a numerical cross-check of the formulas in a rotor.

The four-dimensional implementation passed independent checks of local gauge transformations, time reversal exchanging the two branches, explicit enumeration of the ordered paths, the $\beta=0,r=1$ exact cancellation, and a directional finite difference. To reproduce, run **python -B boundary_checks.py** and **python -B matched_ring.py N M START fresh.json** in this directory with NumPy. Use $N=5,10$, $M=N,2N$ and START equal to hot or cold. The archive contains every seed, all four batch means and the coefficients of the full quadratic in $\alpha$. Four hosted recursive PCP challenges examined the trace, the purity inequalities, the bridge estimate and the microscopic trial. The register and Lean receipts record their scope. The directors' independent sign-offs are separate. [Sampler](matched_ring.py) · [Eight chains](pilot.json) · [Controls](boundary_checks.py) · [PCP and Lean receipts](receipts.json)
