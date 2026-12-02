# A finite full-sector test with a constant error allowance

The [one-slice test](slice.md) can be used on a finite set of gauge-invariant spin networks at each regulator. The required lower bound is on **all linear combinations** of the retained networks. Its tolerance stays constant in physical units. Dividing the network functions by the square root of the actual slice density is essential to the error estimate.

Use a finite even temporal period $T$ in lattice steps and write $\pi_T(x)$ for its spatial marginal density against probability product Haar on spatial links. At fixed spatial regulator it is continuous and positive. Choose a Haar-orthonormal gauge-invariant network basis $(h_i)$ with **every** link label $2j<n$. Let $Y,Y'$ be the same complete spatial slice in equilibrium Wilson configurations separated by $t=\tau/a^2$ continuous heat-bath time. Both have marginal $\pi_T$. Define
$$
 v_i(x)=h_i(x)/\sqrt{\pi_T(x)},\qquad
 c_i=E[v_i(Y)],\qquad
 L_{ij}=E[\overline{(v_i(Y)-c_i)}(v_j(Y')-c_j)] .
$$
The centered equal-slice matrix is $A_{ij}=\delta_{ij}-\overline{c_i}c_j$. All integrals here use the finite four-dimensional Wilson law and its actual heat bath. $L$ is positive Hermitian by reversibility and positivity of $e^{-tG}$. A sufficient condition is $L\preceq(1-\delta)A$ for fixed $\delta>0$ on all sufficiently long time periods at each spatial regulator. One may also take the limiting finite matrix at each regulator first. At fixed $a,t$ the joint slice law has a long-period limit on bounded tests by the local Poisson construction: the probability of a backward chain of $j$ successive cofacial update events from any observed link before time $t$ is bounded by $3N^3(19t)^j/j!$, allowing the same link or any of its at most eighteen cofacial neighbors at each step. The base vacuum limit is then used on a finite enlarged cylinder.

Fix an energy cap $\Lambda>0$. The [electric-spin tail](../../../../../../wilson.md) gives
$$
 \|(I-P_n)\psi\|\le e^{a\Lambda}\sqrt{3N^3}\,
       e^{3\beta(\cosh u-1)}\,\frac{(n+1)\sinh u}{\sinh((n+1)u)}
       =:\eta_n
$$
for every unit physical wavefunction of energy at most $\Lambda$, where $u>0$ and $P_n$ is the above cutoff in raw Haar space. This follows from the one-step transfer estimate before any stochastic assumption. With $u=1$, $\beta=O(\log N)$ and $n=C\log N$ rounded up, $\eta_n$ can be made smaller than any fixed positive tolerance, uniformly for large $N$. No assertion on the computational cost of the resulting matrix is implicit.

If the first positive physical energy lies below $\Lambda$, take a corresponding unit eigenfunction $\psi\perp\Omega$ in Haar space, $\Omega$ the positive vacuum. The normalized slice observable is $f=\psi/\Omega$ in vacuum $L^2$. Approximate it by the centered $g=(P_n\psi)/\Omega-E[(P_n\psi)/\Omega]$. Orthogonal centering gives $\|f-g\|\le\eta_n$. In the thermal formulation $\pi_T\to\Omega^2$ uniformly at each fixed spatial regulator. Indeed the spectral expansion of the diagonal of the normalized transfer power has remainder bounded by $r_1^{T-2}$ times the continuous bounded diagonal of the squared transfer; its trace tends to one. The minimum of $\Omega$ is positive at fixed regulator. Thus the centered thermal network combination tends uniformly to $g$. Centered $f$ and its norms can be passed through the long-period limit as well. The transfer eigenfunction at positive eigenvalue is continuous by the integral kernel.

Write $K$ for the sampler compression onto the slice in this limit, so $0\preceq I-K\preceq I$. The finite matrix assumption implies
$$
 \|(I-K)^{1/2}f\|\ge\sqrt\delta(1-\eta_n)-\eta_n .
$$
Choosing $\eta_n\le \sqrt\delta/[2(1+\sqrt\delta)]$ gives a deficit at least $\delta/4$ for this putative low eigenfunction. The telescope and filter proof of the slice criterion only uses that test and its translate when extracting the first eigenvalue. Equivalently one can apply it on the finite time circles with slightly smaller slack, then take the circumference to infinity. For example its stated physical lower bound with deficit $\delta/8$, capped at $\Lambda$, is sufficient. The constants can be uniform for all larger spatial regulators without any per-site normalization of $L$.

For comparison there is a set-based version before spin cutoff. Define the slice Markov operator by conditioning $Y'$ on $Y$. If every gauge-invariant set of positive marginal mass at most $1/2$ has probability at least $h$ of exiting in this transition, conditional on starting inside, the reversible Cheeger inequality gives the full-slice deficit $\delta\ge h^2/2$. Conversely (1) of the slice note applied to centered indicators gives exit probability at least $\delta/2$. The finite network matrix and conductance both charge rare states relative to their norm. A list of autocorrelations for chosen loops need not bound either supremum. [Lawler–Sokal, general-state-space Cheeger inequality](https://doi.org/10.1090/S0002-9947-1988-0930082-9)
