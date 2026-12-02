# All compact slices retained in the four-dimensional reduction

Let the compact spatial circle have any integer length $n\ge1$ in lattice units. Pin the trace of each full winding holonomy to zero by the same finite-volume limit as in the [one-cell calculation](README.md). Keep coupling $\kappa\ge1$ on the mixed plaquettes and $\beta_s\ge0$ on the plaquettes in the three extended directions. There are absolute constants $c,C>0$ such that when $\epsilon_n=\beta_s n^3/\kappa<c$, the marginal on a residual circle phase per extended link has the [local analytic form](charged-integration.md) with remainder $O(\epsilon_n^2)$ and matched coupling
$$
 \widehat\beta=\beta_s\sum_{r=0}^{n-1}u_r^4 .
 \tag{1}
$$
All constants are uniform in $n$ and extended volume. The charged and relative compact-slice degrees of freedom satisfy the [physical spectral comparison](physical-spectrum.md) with a lower threshold $(8a)^{-1}\log[1/(C\epsilon_n)]$ outside the residual state space, where $a$ is the extended time spacing and $0< C\epsilon_n<1$. The separated magnetic pair in the exact marginal action has leading interaction $-\pi(\widehat\beta+O(\epsilon_n^2))/D$ on the prescribed profiles. This is a result for the four-dimensional anisotropic Wilson measure with a pinned spatial winding; the hypothesis fails for isotropic $\beta_s=\kappa$ at large $n$.

## A twisted compact chain for each extended link

Gauge fix the compact links along the open part of each compact column to the identity, retain its winding link, and diagonalize that traceless holonomy as $J=\mathrm{diag}(i,-i)$ by a site frame. Gauge fixing uses Haar changes of variables; before pinning each winding matrix has ordinary Haar as its integration measure. Each column of extended links between neighboring three-dimensional sites is then $U_0,\ldots,U_{n-1}\in SU(2)$, with the boundary identification $U_n=J U_0J^{-1}$. In the absence of extended plaquettes the columns are independent with density proportional to $e^{-\kappa E}$. In quaternion coordinates $U_r=(a_r,b_r)$,
$$
 E=\tfrac12\sum_{r=0}^{n-1}(|a_{r+1}-a_r|^2+|b_{r+1}-b_r|^2),
 \qquad a_n=a_0,\quad b_n=-b_0 .
$$
The minus sign is the action of the center-symmetric holonomy in the charged adjoint plane. The residual phase chosen for integration is $\theta=\arg\sum_r a_r$. The zero sum has measure zero under the finite-chain law, by absolute continuity and the nontrivial real-analytic sum. Left multiplication of every $U_r$ by $D_\alpha=\mathrm{diag}(e^{i\alpha},e^{-i\alpha})$ sends $\theta$ to $\theta+\alpha$ and preserves $E$. Thus $\theta$ is uniform and the variables $V_r=D_{-\theta}U_r$ are independent of it in the reference chain law. This removes one phase per column and preserves all relative compact fluctuations. A residual diagonal site transformation sends $\theta_{xy}$ to $\theta_{xy}+\alpha_x-\alpha_y$.

Write $\bar a=n^{-1}\sum_r a_r$. Periodic Poincaré on $a_r-\bar a$ and antiperiodic Poincaré on $b_r$ have Laplacian lower bound $4\sin^2(\pi/(2n))\ge4/n^2$ on their respective subspaces (for $n=1$ the first subspace is zero). Fourier diagonalization proves both. Since $|\bar a|\le1$, the exact column obeys
$$
 \sum_r\|V_r-I\|_{\rm quat}^2=2n(1-|\bar a|)
 \le 2\sum_r(|a_r-\bar a|^2+|b_r|^2)\le n^2 E .
 \tag{2}
$$
The imaginary parts of the diagonal entries of all $V_r$ sum to zero. Keeping the phase of only one compact slice would lose this linear cancellation.

## Uniform column moment estimate

Let $Z_n(\kappa)$ denote the one-column reference integral in probability Haar. For $\kappa\ge1$ it lies between $c_1^n\kappa^{-(3n-1)/2}$ and $nC_1^n\kappa^{-(3n-1)/2}$ with absolute positive constants. For the lower bound restrict $|b_0|\le c_2/\sqrt\kappa$ and all $U_r$, $r>0$, to balls of that radius about $U_0$. Their Haar costs are respectively of orders $\kappa^{-1}$ and $\kappa^{-3/2}$ per ball, and even the twisted seam costs only a constant in the exponent per bond. For the upper bound the full sum of squared increments bounds $4|b_0|^2/n$ by Cauchy–Schwarz along the chain. Split $E$ in halves, using the open bonds in the first half and this last bound in the second. Integrating them gives $z(\kappa/2)^{n-1}\int_0^1 e^{-\kappa y/n}dy$, with $z(\kappa/2)\le C_2\kappa^{-3/2}$ the $SU(2)$ one-step integral. The resulting upper bound holds also for $\kappa\ge1/2$ on increasing $C_1$. Hence $\mathbb E e^{\kappa E/2}=Z_n(\kappa/2)/Z_n(\kappa)\le e^{C_3 n}$. In particular
$$
 \Pr(\kappa E/n>x)\le \min(1,e^{n(C_3-x/2)}).
$$
For $x\ge4C_3$ this is at most $e^{-x/4}$ uniformly in $n$. Every fixed polynomial moment with a sufficiently small positive exponential tilt of $\kappa E/n$ is bounded. This conclusion also holds after conditioning on $\theta$ by the exact independence above.

## Cancel the diagonal linear term before the expansion

For an extended face $p$, group all its $n$ copies into one interaction. Write $\Delta_p=\sum_r [\tfrac12\operatorname{tr}U_{p,r}-\cos(d\theta)_p]$. On the unit complex strip in $\theta$,
$$
  |\Delta_p|\le C_4 n^2\sum_{e\in p} E_e .
$$
For each plaquette factor expand the oriented link about its diagonal $D_{\pm\theta_e}$, using $D_{\theta_e}V_{e,r}$ forward and $V_{e,r}^{-1}D_{-\theta_e}$ backward. The one-increment trace selects only its diagonal. Its imaginary parts cancel in the sum over $r$ because the retained phase was chosen from the column average. The sum of real diagonal deficits is half the left side of (2). Terms with two or more increments are bounded by a constant times the sum of squared quaternion increments: each increment is at most two and $2xy\le x^2+y^2$. The four diagonal strip factors cost at most $e^4$. Apply (2). In particular the small parameter is linear in $1/\kappa$.

The moment estimate implies $\|e^{\beta_s\Delta_p}-1\|_4\le C_5\epsilon_n$ and $\|\mathbb E(e^{\beta_s\Delta_p}-1-\beta_s\Delta_p)\|_{\rm strip}\le C_6\epsilon_n^2$ for $\epsilon_n<c$. Use $|e^v-1|\le |v|e^{|v|}$ on the sum of four independent column energies divided by $n/\kappa$, with the preceding exponential tail. Define $u_r=\mathbb E\operatorname{Re}(V_r)_{11}$ in this reference law. Conjugation by constant diagonal matrices kills the mean off-diagonal element, and complex conjugation makes the diagonal mean real. Four independent columns therefore give $\mathbb E\operatorname{tr}U_{p,r}/2=u_r^4\cos(d\theta)_p$, also on the strip. This gives (1) after subtracting the linear term. In fact $\sum_r(1-u_r)\le C n^3/\kappa$ by (2) and the moment bound. Since $-1\le u_r\le1$, $0\le1-u_r^4\le4(1-u_r)$, so $0\le n\beta_s-\widehat\beta\le C\epsilon_n$.

The independent objects in the face expansion are now whole columns. Each appears on at most four grouped faces, and distinct grouped faces have the same incidence graph as before. The Hölder, polymer and marked-cluster proofs thus apply with $q=C_5\epsilon_n$. A bounded full local cylinder can be written, on a dense polynomial family in the unitary gauge, as a finite sum of products of bounded column functions. Reflection and time translation in an extended direction carry the residual phase to that of the reflected oriented column (inversion conjugates every $a_r$). Positive-time approximants and reflection positivity therefore give the stated spectral threshold. This assertion does not require the orthogonal complement to be nonempty. The gauge, conjugation and cubic symmetries and the uniform strip bounds also give the [pair action](pair-action.md) with the new coefficients. At weak spatial anisotropy the expansion no longer controls the fluctuating columns. A physical limit on $\mathbb R^4$ additionally requires removing the pinning and taking the compact physical radius to infinity. [Original compactified deformation](https://arxiv.org/abs/0803.0344) · [Wilson transfer positivity](https://bib-pubdb1.desy.de/record/396349?ln=en)
