# A sufficient physical mass test on one whole time slice

A sufficient fixed-physical-scale test can be stated entirely as a two-configuration observation of one spatial slice under the genuine four-dimensional Wilson sampler. Let $G=\sum_e(I-E_e)$ be its rate-one continuous-time heat-bath generator on an even torus with isotropic spacing $a$. Suppose that for some $\tau,\delta>0$, $0<\delta\le1$, every centered gauge-invariant function $f$ of any one full spatial slice obeys
$$
 \langle f,(I-e^{-(\tau/a^2)G})f\rangle\ge\delta\|f\|^2 .
 \tag{1}
$$
Require the same constants for all sufficiently long even time circles at each spatial regulator, then uniformly on the refining and growing spatial tori under study. Then the finite-regulator physical transfer gap has a strictly positive lower limit in physical units. The test permits arbitrarily slow bulk sampler modes if they have sufficiently small overlap with every single-slice observable. Verified instances of the [regularized variance comparison](susceptibility.md) concern selected observables and fixed sampler times; establishing (1) for the complete slice remains open. [Wilson transfer positivity](https://doi.org/10.1007/BF01614090)

Condition (1) says the maximal correlation of two copies of the same entire slice observed $\tau/a^2$ sampler time apart is at most $1-\delta$ in the physical sector. Indeed compression of the reversible positive semigroup to that centered slice is positive self-adjoint. The supremum over one normalized test equals the supremum over pairs by positivity and Cauchy–Schwarz. All its normalized observables, including rare ones, enter this statement.

### Moving between the continuous generator and a local sweep

Use the eight-colour sweep $D$ and $S=D^*D$ of the [box proof](../../boxes.md). Both preserve constants, and $0\preceq S\preceq I$. For all $v$, the finite-overlap projection telescope gives
$$
 \|G^{1/2}Dv\|^2\le18^2\langle v,(I-S)v\rangle,\quad
 \|Dv-v\|\le \sqrt{8\langle v,(I-S)v\rangle}.
$$
The second estimate telescopes the eight layers and uses the exact sum of their lost squared norms. The first uses that a link update fails to commute with at most 18 others. Neither estimate invokes a bulk spectral gap. [Anshu–Arad–Vidick](https://arxiv.org/abs/1602.01210)

Set $t=\tau/a^2$, $\lambda=\delta/(2t)$ and $m=(1-\sqrt{1-\delta/2})/2>0$. For any unit centered slice test (1) implies $\|\mathbf1_{[0,\lambda]}(G)f\|\le\sqrt{1-\delta/2}$, since the defect multiplier is at most $t\lambda$ below that energy and at most one everywhere. For a unit vector in the sweep spectral interval $[1-\epsilon,1]$, the telescope and the spectral theorem give
$$
 \|\mathbf1_{(\lambda,\infty)}(G)v\|
 \le(\sqrt8+18/\sqrt\lambda)\sqrt\epsilon .
$$
Taking $\epsilon=m^2\lambda/(18+\sqrt{8\lambda})^2$, it follows by duality that
$\|\mathbf1_{[1-\epsilon,1]}(S)f\|\le1-m$. This is a compression bound on a full slice. A bulk eigenvector supported near the endpoint one is allowed.

### Extracting one physical contraction at finite separation

Let $p_k(s)=T_k(2s/(1-\epsilon)-1)/T_k(2/(1-\epsilon)-1)$. Then $p_k(1)=1$, $|p_k|\le2e^{-2k\sqrt\epsilon}$ on $[0,1-\epsilon]$, and $|p_k|\le1$ on the rest of the unit interval. Each layer propagates dependence by at most one plaquette step. At temporal separation $d>16k$ in either direction on the ring, the [local filter identity](../../boxes.md) gives $\langle f_0,f_d\rangle=\langle f_0,p_k(S)f_d\rangle$. Apply Cauchy–Schwarz to the two spectral intervals to bound the normalized absolute correlation by $(1-m)^2+2e^{-2k\sqrt\epsilon}$. Choose
$$
 k=\left\lceil\log(4/m)/(2\sqrt\epsilon)\right\rceil,\qquad d=16k+2 .
$$
The result is at most $1-m/2$. Take the temporal circumference to infinity first. At fixed spatial lattice the vacuum transfer is positive, and bounded slice multipliers times its strictly positive vacuum wave function are dense in the gauge-invariant space. The estimate therefore gives $e^{-ad\Delta_{\rm phys}}\le1-m/2$ by the spectral theorem. Center in the thermal measure first and pass to vacuum centering at fixed $a,d$.

In particular $ad\to 144\sqrt{2\tau/\delta}\log(4/m)/m$ on refinement, giving the uniform lower bound
$$
 \liminf\Delta_{\rm phys}\ \ge\
 \frac{-m\log(1-m/2)}{144\sqrt{2\tau/\delta}\log(4/m)}>0 .
$$
Passing the physical gap to an interacting continuum theory still needs the target Hilbert-space construction and spectral survival. [Jaffe–Witten](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf)
