# The regularized susceptibility of unfiltered Wilson sums

Use the spacetime torus, coupling and template conventions of the [rectangle proof](frame.md). For unit coefficient arrays $b$, the variance defect at positive **stochastic update time** $t$ is
$$
 D_W(b,t)=\langle F_b,(1-e^{-tG})F_b\rangle .
$$
It equals half the mean squared change of the observable between two equilibrium sampler configurations time $t$ apart. Translation averages over a whole time slice and over the four-torus are both allowed. Use $D_{\rm G}$ for the Gaussian Maxwell version at the same periods and $\chi_{\rm G}(b)$ for its ordinary centered variance. Then
$$
 \begin{split}
 &\lim_{\rm refinement}\sup_{\|b\|_2=1}|D_W(b,t)-D_{\rm G}(b,t)|=0
                       \quad(t\text{ fixed}),\\
 &\lim_{t\to\infty}\limsup_{\rm refinement}
    \sup_{\|b\|_2=1}|D_W(b,t)-\chi_{\rm G}(b)|=0 .
 \end{split}
 \tag{1}
$$
In particular the ordinary Wilson susceptibility has the corresponding Gaussian lower bound in the limit. For competition with a proposed *upper* covariance ceiling, the term still needed is the Wilson sampler autocovariance after the thermal mean has been subtracted, at times diverging along refinement. No integration of a Wilson spatial tail is assumed in (1).

### Energy-weighted spectral measures

For either generator take the positive measure $\nu_b(d\lambda)=\lambda\,d\langle F_b,P_G(d\lambda)F_b\rangle$. Centering has no effect. Its total mass is bounded uniformly by the finite-range energy matrix. For every fixed integer $m\ge0$, the difference between its Wilson and Gaussian $m$th moments tends to zero uniformly over unit coefficient arrays.

To prove this assertion, expand $\langle F_b,G^{m+1}F_b\rangle$ in ordered sequences of one-link projections. Starting from a single template, at each step only links in the current support can act. An update expands it by at most 18 links. The potentially nonzero sequences at length $j$ therefore number at most $\prod_{n=0}^{j-1}(6+18n)$. Each product is an $L^2$ contraction, and the initial rescaled single-loop norm is bounded by the pressure estimate. When paired with a distant template at the other end, a nonempty sequence gives zero if its final update is outside that template, by conditional centering. Only $O((j+1)^4)$ other template positions can contribute. This gives a uniform moment bound $C^{m+1}(m+1)!$ after enlarging $C$. It holds also for the Gaussian field. In particular all these measures have a common finite exponential moment at a sufficiently small positive argument.

For a fixed sequence expand $Q_e=I-E_e$. Each pairing of a product of $E_e$ is the expectation of the original local loop times a final local loop after a prescribed finite sequence of genuine single-link resamplings. All intermediate configurations have the same equilibrium law. The finite sequence converges to the corresponding Gaussian refresh sequence. More explicitly, use an old-link relative frame at each active edge. Conditional on the current configuration the new link is a spherical tilt with concentration $\beta|S|$, where $|S|\to6$ in probability and its direction has the signed old curvature expansion in [equation (2)](frame.md). Conditional on the past, the three transverse innovations scaled by $\sqrt\beta$ tend to independent $N(0,1/6)$ coordinates; their conditional characteristic functions tend in probability to deterministic Gaussian values. The polar-angle integral gives this convergence uniformly when $|S|$ stays near six. Finite rooted paths change the colour frame by their old transport, and a single scaled link change changes a transported rescaled curvature by the incidence increment plus $o_P(1)$ from the frame. Induction gives the claimed joint laws. Uniform moments at the initial and final times give convergence of each pairing. [Wilson update expansion](../../ultraviolet.md)

There are finitely many relative positions and sequences at each fixed order. As in the frame proof the corresponding Gaussian finite-torus entries converge locally to their infinite-lattice values. The uniform row bound transfers convergence to every unit coefficient array. Along any sequence of such arrays, extract weak limits of both spectral measures. They have the same moments and are determined by them because of the exponential bound. Thus their integrals against any fixed bounded continuous test differ by $o(1)$ uniformly over arrays. Use $(1-e^{-t\lambda})/\lambda$ with its continuous value $t$ at zero to obtain the first assertion of (1).

### The zero-frequency Gaussian remainder

On one colour's centered second chaos the Gaussian generator obeys
$$
 G_2\succeq (G_1\otimes I+I\otimes G_1)/2,\qquad G_1=dd^*/6
$$
on the exact curvature space. This follows at each link from $I-P_e\otimes P_e$ dominating either one-slot defect. For the autocovariance use $e^{-tG_2}\preceq(I+tG_2)^{-1}$ and inverse order on positive forms. In Fourier coordinates the comparison denominator is $1+t(\ell(p)+\ell(q))/12$, where $\ell(p)=4\sum_{\mu=1}^4\sin^2(p_\mu/2)$. The harmonic component is removed. With unitary Fourier normalization the quadratic kernel at $(p,q)$ is $V^{-1/2}$ times a sum of the template Fourier coefficients at total momentum $p+q$, each multiplied by two bounded projected filling symbols. The convention with one conjugate tensor index uses the difference of the two momenta and gives the same sum bound. Consequently for an absolute constant $C$,
$$
 0\le\chi_{\rm G}(b)-D_{\rm G}(b,t)
 \le C\|b\|^2\, V^{-1}\sum_p (1+t\ell(p)/12)^{-1}.
$$
For fixed $t$ the sum converges to the Brillouin-zone integral as the smallest period diverges, with no aspect-ratio condition. The integral is $O((1+t)^{-1})$ since $1/\ell$ is integrable in four dimensions. This proves (1) in the stated order. Treating $t$ as physical Euclidean time or sending it to infinity first would require additional input.

For one equal-time spatial sum normalized by the square root of the number of spatial sites, the limiting Gaussian equal-time variance is $(3/2)\int_{\mathbb T^3} w(p)^2\,dp/(2\pi)^3$ for the plaquette orientation used in the [physical spectral calculation](../../../../../local-limit/spectrum.md). Thus the variance defect recovers even the unfiltered zero-spatial-momentum benchmark in this iterated limit. The possible extra contribution to the corresponding Wilson variance is exactly $\langle F_b-EF_b,e^{-tG}(F_b-EF_b)\rangle$ before taking the two limits. The local moment comparison puts no uniform upper bound on this inverse-moment tail.
