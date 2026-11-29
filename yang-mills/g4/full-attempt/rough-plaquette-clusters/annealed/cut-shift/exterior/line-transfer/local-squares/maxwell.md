# The local squares keep a positive response in periodic Maxwell theory

Use the real three-colour, zero-harmonic-flux periodic model and original one-face shift in [the Gaussian reference](../../../../witness.md). Let $b>0$ be the original signed cut-vector amplitude for a unit colour source in that direction and $v$ the original one-colour variance. The unperturbed mean is zero, the fixed-direction source changes only the mean, and the original coherent square has standard deviation $\sqrt6\,v$. For a partition of the cut into groups $C$, with identity transports in this linear theory, the gain of the sum of group squares is $\sum_C b_C^2$. Here $b_C$ sums the *signed* response density over that group. This formula also holds after integrating over the common source direction.

For the two original $x$ groups the gain is at least $b^2/2$ since $b_L+b_H=b$. In fact it equals $(b^2+b_{\rm in}^2)/2$, with $b_{\rm in}$ the amplitude from $0\le x<\ell$. Reflection $x\mapsto\ell-1-x$ preserves the longitudinal step, the projected step and the spatial response kernel. It pairs the whole high group with $x=\ell,\ldots,s-1$ in the low group, for $s=(N+\ell)/2$. Thus $b_L-b_H=b_{\rm in}$. The original denominator is used throughout.

**Proposition.** Keep the localized groups of [the Wilson reduction](wilson.md), with even $N,P,\ell$, $\ell^3=o(R)$ and $R=o(N)$. For even $m=j\ell$, fixed $j>0$, $k=m/2$, and $N/\ell,P/\ell\to\infty$, their Gaussian gain satisfies
$$
 \liminf\frac{\sum_C b_C^2}{b^2}\ \ge\ \frac1{32}.
$$
Because $b\asymp_j\ell^{-1}$ and $v\asymp_j\ell^{-2}$, this gives a positive standardized shift with the **original** standard deviation. It suffices to retain the two groups with low transverse coordinates in the estimate. This lower bound is a fresh Gaussian calculation. Replacing the full compact measure by a Gaussian at its fluctuating exterior would be an additional hypothesis.

## Response density before taking group squares

Write $S=(2/\ell)u\otimes f\otimes f$, where $u$ is the indicator of $[0,\ell-1]$ and $f(y)=\sin(\pi y/\ell)$ on $[0,\ell]$ and zero elsewhere. Let $D$ retain $1/2\le\ell|p|\le1$ on one spatial cycle, with $p=2\pi n/N$ in principal radians. Write $\delta_j h(v)=h(v)-h(v+e_j)$ and $q_j=\delta_jD^{\otimes3}S$ for $j=2,3$. The measured plaquette weight is restricted to a group *after* the difference is taken.

The exact sheet $d(S\,\mathbf1_{t=0})$ pairs to zero with the spatial test at $k>0$. The omitted outward temporal plaquette leaves the time difference $A_1(0)-A_1(-1)$. Its spatial curl mean on the cut has components $\delta_j M$, with
$$
 M=\int_0^\infty [K_\tau(k)-K_\tau(k+1)]\,H_\tau^{\otimes3}S\,d\tau .
$$
Here $H_\tau=e^{-\tau L_N}$ and $K_\tau(t)=(e^{-\tau L_P})_{t,0}$ for the positive cycle graph Laplacian $L$. This follows by the heat integral for the inverse four-dimensional Laplacian on the orthogonal complement of constants. The time difference kills the constant mode. Equivalently the multiplier is $g_p(k)-g_p(k+1)$ from the original one-face calculation. Consequently the site contribution is $\sum_{j=2,3} q_j\,\delta_j M$. For the smallest test grid the independent four-dimensional Poisson inversion checks both this sign and the time offset. [Periodic heat kernels and their product on discrete tori](https://arxiv.org/abs/0806.2014) · [Direct checks](maxwell_check.py)

For $0\le k<P/2$ the time kernel difference is nonnegative. More generally the heat semigroup preserves functions even and nonincreasing with distance from a central site on an even cycle. On the half-cycle the first differences $h(i)-h(i+1)$ satisfy the ordinary heat equations on the interior; at an endpoint the missing neighbouring difference is the negative of the endpoint difference. The resulting matrix has nonnegative off-diagonal entries, so its exponential preserves nonnegativity. Apply this first to a point mass in time, then to the initially unimodal $f$ on the spatial cycle. In particular $H_\tau f$ is nonnegative and unimodal about $c=\ell/2$.

## At least a quarter of the signed amplitude survives in the forward transverse quadrant

Let $J=\{0,\ldots,s-1\}$. At any heat time, every full one-dimensional inner product of the form $\langle Da,H_\tau a\rangle$ is nonnegative by Fourier diagonalization. This holds also for $a=\delta f$ since all three operators commute. For a transverse undifferentiated factor put $h=(Df)(H_\tau f)$. Reflection about $c$ gives exactly
$$
 2\sum_J h-\sum_{\rm cycle}h=\sum_{y=0}^{\ell}h(y)-h(s).
$$
The antipodal node occurs once on the right with a minus sign. The centered Fourier coefficients of $f$ on the retained band are positive: each is a sum of $f(y)\cos(p(y-c))$ and $|p(y-c)|\le 1/2$ on the support. The reconstructed $Df$ is nonnegative on that support and $|Df(s)|\le Df(c)$ by its cosine expansion. Also $0\le H_\tau f(s)\le H_\tau f(c)$. The central term therefore covers the entire possible antipodal loss.

For the differentiated factor put $h=(\delta Df)(\delta H_\tau f)$. Both differences change sign on reflection $y\mapsto\ell-1-y$, so their product is invariant. Now
$$
 2\sum_J h-\sum_{\rm cycle}h=\sum_{y=0}^{\ell-1}h(y)\ge0.
$$
Indeed $\delta Df$ has the sign of $y+1/2-c$ on these cells by the positive-coefficient expansion and the identity $\cos u-\cos(u+p)=2\sin(p/2)\sin(u+p/2)$ for $p>0$. Unimodality gives the same weak sign for $\delta H_\tau f$. This accounts for the staggered reflection centers of sites and cells.

In each curl orientation the product heat kernel separates the full $x$ inner product from one ordinary transverse inner product and one differentiated inner product. Each transverse sum restricted to $J$ is at least half its full nonnegative value, and the time heat weight is nonnegative. After integrating, the amplitude on all $x$ and on $y,z\in J$ is at least $b/4$. This step permits both spectral oscillation outside the source and a spatially spread induced mean.

Put $W=[0,R]\cup[N-R,N-1]$ on the integer representatives. For large $N$ one has $R<s<N-R$, hence $J\cap W=[0,R]$. Intersecting the full forward quadrant with $W^3$ leaves exactly the two bulk groups. The removed sites all lie outside $W^3$. Their signed overlap in absolute value is $O(\sqrt{\ell/R})$ by Cauchy–Schwarz. Indeed $\|q_{\rm tail}\|_2=O(R^{-1/2})$ by the three-axis Fourier tail estimate in [the Wilson reduction](wilson.md), and the full induced cut curl has norm at most $\|S\|_2=\sqrt\ell$, since it is a slice of the orthogonal exact-curl projection of the outward sheet, up to the exact sheet which vanishes on the cut. The removed overlap is $o(b)$ by the radius assumption. The two bulk-group amplitudes now sum to at least $b/4-o(b)$. Their sum of squares is at least half their squared sum. Every other group's squared amplitude is nonnegative. This proves the claim with the indicated order of limits.
