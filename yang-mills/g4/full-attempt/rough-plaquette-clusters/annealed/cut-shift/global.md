# Time-dependent global modes at two periods

In B4's canonical hard-oscillator example, a fixed jump between two flat backgrounds makes the switched trace tend to zero. For paths taking values in one fixed Cartan chart, there is a precise regularity threshold. In a one-parameter family, the hard trace stays bounded away from zero through refinement **if and only if the specified periodic path belongs to $H^{1/2}$**. In particular some continuous paths still give a vanishing trace. This applies at both periods separately and persists after the residual global Cartan charge projection below. [B4's oscillator family and switch](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/5e09c07b9bfc7ebdc3f7c7f0e479f869d7b8c849/yang-mills/joint-refinement/temporal-score-covariance/thermal-comparison/flat-background/gaussian-vacuum-overlap.md)

Use B4's continuous canonical time, two-component spatial field on a square of side $L$, centred momenta $n$ and hard shell $m=\|n\|_\infty\ge2$. Let $\alpha(t)$ be a bounded measurable periodic shift in $[0,1/2]$ along the first spatial axis. The charge branches $\sigma=0,\pm1$ have frequencies
$$
 \omega(t)=\frac{2N}{L}\sqrt{\sin^2(\pi(n_1+\sigma\alpha(t))/N)+\sin^2(\pi n_2/N)} .
$$
Use one common real coordinate system, identity temporal seam and instantaneous subtraction $-\omega(t)/2$ in each oscillator Hamiltonian. No chart relabeling or winding by a large gauge transformation is included. Write $T\ge12L$ for either period. All constants below are independent of $N$. The sector omitted from this example contains the low modes, including possible zeros.

## A positive formula for a whole path

The periodic Riccati width $w'=\omega^2-w^2$ lies in $[\inf\omega,\sup\omega]$. The interval is invariant and differences of two solutions contract by $\exp[-\int(w_1+w_2)]$, which gives existence and uniqueness of the periodic solution by the period map. Set $M=\exp(-\int_0^T w)$ and
$$
 D=\int_0^T\frac{(\omega-w)^2}{4w}\,dt.
$$
The time-ordered one-oscillator trace is $e^{-D}/(1-M)$. Indeed write a heat solution as $a(t)e^{-w(t)x^2/2}f_t(x)$. The forward equation yields $a'/a=(\omega-w)/2$ and $\partial_t f=\partial_x^2 f/2-w x\partial_x f$. From the initial test function its Gaussian solution has mean $M(t)x$ and variance $\int_0^t M(s)^2\,ds$. Substitution verifies the time ordering. At a full period the two endpoint Gaussian factors cancel on the diagonal, whose integral gives $1/(1-M)$. Integrating $(\omega-w)/2=w'/(4w)-(\omega-w)^2/(4w)$ gives the remaining factor. The same derivation with absolutely continuous $w,M,a$ holds for bounded measurable frequencies by the equation almost everywhere or piecewise approximation on the fixed finite system. [Kleinert and Chervyakov, periodic time-dependent oscillator determinants](https://arxiv.org/abs/quant-ph/9803016)

Write $D_N$ for the sum of the losses over the real hard coordinates. Each frequency lies between $2m/L$ and $C m/L$ by the elementary sine bounds and the periodic distance. The lower bound uses $m-1\ge m/2$, including Nyquist modes. Neutral modes have zero loss. At most $32m$ real charged coordinates occur on each shell and at most $48m$ coordinates in total. It follows from the convergent geometric shell sum in #61 that
$$
 e^{-D_N}\le Q_N(T;\alpha)\le(64/63)e^{-D_N},\qquad T\ge12L .
$$
This holds also for projection onto total charge zero under the **single residual global $U(1)$**. Each charged conjugacy orbit gives a pair of identical real widths. Inserting a rotation by $\theta$ changes the excitation factor for that pair to $\det(I-M R_\theta)^{-1}=[(1-Me^{i\theta})(1-Me^{-i\theta})]^{-1}$ by the same diagonal Gaussian integral. Its absolutely convergent Fourier series has nonnegative coefficients and its zero coefficient is at least one. Their product, including neutral modes, has zero coefficient at least one and at most its value at zero angle. The common loss is unchanged. This verifies one global projection explicitly. A local nonabelian Gauss law, dynamical matter and the complete physical partition require additional identifications.

## Upper and lower costs on momentum shells

For a scalar time function on the period, define
$$
 J_s(f)=\inf_{y\in H^1_{\rm per}}\left(\|f-y\|_2^2+s^{-2}\|y'\|_2^2\right)
       =T\sum_k|\hat f_k|^2\frac{\nu_k^2}{s^2+\nu_k^2},
 \qquad \nu_k=2\pi k/T,
$$
where time integrals are unnormalized and Fourier coefficients use $1/T$. Complete the square independently at each frequency for the equality. Put $s=m/L$ and $r(t)=w+\omega$, between two constant multiples of $s$. For any periodic $y$, $u=w-y$ satisfies $u'+ru=r(\omega-y)-y'$. Integrating against $u$ and using Cauchy–Schwarz gives $\|w-y\|_2\le C(\|\omega-y\|_2+s^{-1}\|y'\|_2)$. Thus $\|\omega-w\|_2^2\le C J_s(\omega)$. The map $\alpha\mapsto\omega$ is $2\pi/L$-Lipschitz uniformly for **every** hard index and charge, by the sine norm formula. In the infimum for $\alpha$ one may clip competitors to $[0,1/2]$. Composition with the frequency map gives $J_s(\omega)\le (2\pi/L)^2 J_s(\alpha)$.

For a lower bound select one real coordinate of each distinct plus-branch orbit $(m,k)$ with $\lceil m/2\rceil\le k\le m\le\lfloor N/8\rfloor$. There are at least $m/2$ such coordinates on the shell. Here the first sine is at least the second, its cosine is bounded below, and differentiation of the displayed dispersion gives $\partial_\alpha\omega\ge c/L$ throughout the chart. Its inverse on that interval is $CL$-Lipschitz. Since the entire width stays in the interval of frequencies attained between the two chart endpoints, $y=\omega_{\rm chart}^{-1}(w)$ is admissible, with $\|\alpha-y\|_2\le CL\|\omega-w\|_2$ and $\|y'\|_2\le CL\|w'\|_2\le CLs\|\omega-w\|_2$. Consequently
$$
 \frac cL\sum_{m=2}^{\lfloor N/8\rfloor} J_{m/L}(\alpha)
 \ \le D_N\le\
 \frac CL\sum_{m=2}^{\lfloor N/2\rfloor}J_{m/L}(\alpha).
$$
The upper sum counts neutral modes with loss zero and includes all charged multiplicities. For fixed $L,T$, summing the Fourier multiplier in $m$ gives a quantity comparable to $L|\nu|$ for $L|\nu|\ge2$. This follows by retaining shells $2\le m\le L|\nu|$ and bounding the remaining tail by $(L\nu)^2\sum_{m>L|\nu|}m^{-2}$; bounded intermediate frequencies can be handled separately. The constant time mode has zero loss. Hence the infinite sum is finite exactly for periodic $H^{1/2}$ paths. The divergent case drives $Q_N$ to zero through **all** cutoffs. In the finite case the trace has a strictly positive limit: fixed modes and periodic widths converge by the dispersion and the contracting equation, the loss tails are uniformly summable by the shellwise upper estimate, and the excitation tails are bounded by the same geometric series. For the projected trace this also gives uniform convergence of the twist products.

For an absolutely continuous path with square-integrable derivative an explicit sufficient estimate is
$$
 D_N\le \pi^2\big(\pi^2/6-1\big)L\int_0^T|\alpha'|^2dt.
$$
Indeed $\zeta=\omega-w$ satisfies $\zeta'+r\zeta=\omega'$; pairing with $\zeta$ bounds each loss by $\|\omega'\|_2^2/(16\inf(\omega)^3)$. Summing the charged shells gives the constant above.

## Averaging at both periods

For a specified cutoff-independent probability law on such paths, dominated convergence applies at $T$ and $2T$, since all hard traces are at most $64/63$. The limiting averaged hard trace at either period is positive exactly when that period's law gives positive mass to $H^{1/2}$. If both do, the ratio of the two averaged hard partition factors has a finite positive limit. For cutoff-dependent laws, a uniform expected shell cost suffices for a positive lower bound by Jensen. For example with the kinetic bound above, a sufficient condition for the ratio to be below two is $(64/63)^2\exp[\pi^2(\pi^2/6-1)L\,\mathbb E_{2T}\int|\alpha'|^2]<2$. These path laws must arise from one common action for a physical two-period application. A nonnormalized soft-sector weight contributes its own partition ratio, and changing the vacuum-energy subtraction changes the path weights.

Continuity alone is insufficient. On each circle of period $t=T,2T$ take the Gaussian Fourier loop with independent sine and cosine standard normals, coefficients $\sqrt t/k$ for $k\ge1$. Its increments have second moment $O(|h|)$ by splitting at $t/|h|$; fourth moments give a continuous version. Its $H^{1/2}$ seminorm diverges almost surely, since the centered deviations in $\sum_k(A_k^2+B_k^2)/k$ have summable variances and the mean diverges. Passing through $\alpha=(1+\tanh Y)/4$ keeps a bounded continuous path in the chart and preserves membership in $H^{1/2}$ in both directions by the difference-quotient characterization, since the transformation and its inverse are Lipschitz on each sample's compact range. Thus both averaged hard traces tend to zero in this example. The quotient of two vanishing traces requires their rates. This example isolates the effect of temporal roughness without a jump. The regularity and reweighting of actual Wilson or QED global modes remain open.
