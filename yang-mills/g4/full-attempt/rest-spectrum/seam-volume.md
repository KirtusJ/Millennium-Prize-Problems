# How accurately can shifted partition functions recover the norm?

The [shifted-seam upper bound](shifted-seam.md) can be made two-sided with a regulator-uniform explicit error. This matters because Z4's inverse purity at a *fixed* physical time can grow rapidly with spatial volume even in a gapped system. The bound here is analytic; its conservative order is too costly for a proposed numerical run.

Write $B_r=[A_r Z(2kr,0)/Z(4kr,0)]^{1/(2r)}$, so the normalized trace upper bound is $R_a\le B_r$. Write $U=T/\|T\|$, and let $V=N^3$ be the number of spatial sites. Since $U$ and $D$ commute, the positive trace of $|U^kD|^{2r}$ is at most $R_a^{2(r-1)}\operatorname{Tr}U^{2k}$. Also $\operatorname{Tr}U^{2kr}\le\operatorname{Tr}U^{2k}$ and $\operatorname{Tr}U^{4kr}\ge1$. With positive action $1-\operatorname{ReTr}\rho/m$ each plaquette costs between zero and two. The raw symmetric one-step kernel is bounded above by one and below by $\exp[-12\beta V]$ pointwise: there are $3V$ temporal plaquettes and $3V$ net spatial plaquettes after half-weighting both ends. The temporal links use probability Haar measure. Therefore $\|T\|\ge\langle1,T1\rangle\ge e^{-12\beta V}$ and $\operatorname{Tr}T^2\le1$ by its squared kernel integral. The nonphysical gauge complement contributes only zeros. Combining the estimates gives, for $r>1$,
$$
     (B_r e^{-24\beta V/r})^{r/(r-1)}
         \ \le R_a\le B_r\le e^{24\beta V/r} R_a^{1-1/r}.
$$
If $R_a=0$ both sides vanish. In particular $B_r-R_a\to0$ uniformly when $r/(\beta V+1)\to\infty$ and $r\to\infty$, since $x^{1-1/r}\to x$ uniformly for $0\le x\le1$. This conclusion uses the absolute bounded Wilson action and positivity; it assumes no spectral gap or thermodynamic estimate. The time periods in the trace grow with the regulator even though the target norm still refers to the fixed physical time $ka$. The limiting boost and continuum-survival requirements of the mass implication remain essential.

The numerator has a positive square representation before expansion into signed partition functions:
$$
 A_r=\|T^{kr}D^r\|_{\rm HS}^2
 =\int\left|2^{-r}\sum_{j=0}^r(-1)^j{r\choose j}
     K_{kr}(x,S_{jd}y)\right|^2\,dx\,dy .
$$
Either sign convention for the spatial shift yields the same integral. $K_{kr}$ is the genuine open-slab kernel. The square gives a useful normalization for analytic upper estimates. It does not remove the numerical challenge of resolving similar kernels.

For example, on an even ring of $V$ independent two-level sites with one-step eigenvalues $1,q$ per site, $0<q<1$, translation by one site commutes with $T$. The momentum-$\pi$ state in the one-excitation subspace attains $R=q^k$; the vacuum is killed, and all other excitations have smaller or equal transfer. For fixed $r$, the one-excitation contribution to $\operatorname{Tr}|U^k D|^{2r}$ is $q^{2kr}\sum_{j=0}^{V-1}|\sin(\pi j/V)|^{2r}$, growing linearly in $V$. Thus no fixed-order trace bound of this form can work uniformly in volume even for this gapped calibration. Conversely at $r\gg\log V$ the bound is sharp in this model. Indeed $\operatorname{Tr} |U^kD|^{2r}\le(1+q^{2kr})^V-1\le 2Vq^{2kr}$ once $Vq^{2kr}\le1$, while $\operatorname{Tr}U^{2kr}/\operatorname{Tr}U^{4kr}\le(1+q^{2kr})^V$. Taking the $2r$th root proves convergence to $q^k$. The required order for interacting four-dimensional physics remains unknown.
