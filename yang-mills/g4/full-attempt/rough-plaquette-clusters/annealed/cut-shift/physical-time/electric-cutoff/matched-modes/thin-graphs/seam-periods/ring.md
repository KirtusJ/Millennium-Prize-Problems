# The full interpolated seam on a nonabelian Wilson ring

Take the actual $1+1$ dimensional $SU(2)$ Wilson ring with $L$ even spatial links, two replicas of temporal period $n\ge2$, and Z4's common-temporal-link interpolation. Put $z=2\alpha-1$, so $z=1$ closes both circles directly. Write $b_n=\partial_z\log Z|_{z=0}$. The [previous construction](../seam.md) removed the seam temporal links by independent gauge rotations of the two open-strip exits, after implementing the Gauss projector throughout both strips. One ring has one orthonormal character $\chi_i(\prod x_e)$ per doubled spin $i=0,1,\ldots$ and relative transfer eigenvalue $a_i(\beta)^L$, where $a_i=I_{i+1}/I_1$. There are no spatial plaquettes. The following calculation derives the entire interpolated response from this physical strip, including the closing edge. [Witten on two-dimensional gauge theory](https://projecteuclid.org/journals/communications-in-mathematical-physics/volume-141/issue-1/On-quantum-gauge-theories-in-two-dimensions/cmp/1104248198.pdf) · [Nonabelian character tensor construction](https://arxiv.org/abs/2110.05800)

### Reduction to one angle

For a single closing edge use unit quaternions $x_1,x_2,y_1,y_2$ and Haar probability measure. The density is
$$
 k=\exp\{\beta[\alpha(x_1\cdot y_1+x_2\cdot y_2)
 +(1-\alpha)(x_1\cdot y_2+x_2\cdot y_1)]\}.
$$
On $\operatorname{End}(V_i\otimes V_j)$ integrate the map $A\mapsto X A Y^\dagger$ against $k$, where $X=\pi_i(x_1)\otimes\pi_j(x_2)$ and $Y$ is defined likewise. The trace of the $L$th power supplies the four spatial holonomy characters in the two open-strip kernels: right multiplications compose in inverse order, producing exactly the adjoint ordered holonomy. Independent common left and right rotations of the four edge variables project the superoperator at each end to the invariant **operators**. Its orthonormal basis is $P_k/\sqrt{k+1}$, with $P_k$ the projector on total doubled spin $k=|i-j|,|i-j|+2,\ldots,i+j$. This leaves $1+\min(i,j)$ channels even when $i=j$. The global physical replica swap acts on the two strip wavefunctions.

Divide the matrix by the scalar single-edge mass $D=\int k$. Denote the resulting matrix by $B$, and the derivative of the original matrix divided by $D$ by $B_1$. All integrals here are finite. Exchanging exits and entrances makes $B$ self-adjoint. Its norm is at most one by averaging unitary superoperators. In this basis it is real by magnetic-weight reversal. Apart from constants independent of $z$, the physical answer is
$$
 Z=D^L\sum_{ij}(a_i a_j)^{L(n-1)}\operatorname{tr}B_{ij}^L,\qquad
 \partial_z\log Z=
 L\frac{\sum_{ij}(a_i a_j)^{L(n-1)}\operatorname{tr}(B_{ij}^{L-1}B_{1,ij})}
 {\sum_{ij}(a_i a_j)^{L(n-1)}\operatorname{tr}B_{ij}^L}.
$$
The contribution $i=j=0$ makes the denominator at least one for even $L$. The derivative already includes the vacuum seam mass.

Use the common rotations to set $x_1=1$, $x_2=\exp(i\theta\sigma_3)$. Its class density is $2\sin^2\theta/\pi$. Given these variables, $y_1,y_2$ are independent Haar-exponential tilts at concentration
$$
 s=\beta\sqrt{\cos^2(\theta/2)+z^2\sin^2(\theta/2)},\qquad
 \phi=\theta/2-\arctan(z\tan(\theta/2)),
$$
with mean directions at angles $\phi,\theta-\phi$. The unnormalized spin transform about the mean direction is $d_i(s)=2I_{i+1}(s)/s$. Thus $D=\int d_0(s)^2\,dH(\theta)$. With $m,n'$ the two doubled magnetic weights, $M=m+n'$, integrate
$$
 \frac{d_i(s)d_j(s)}{D\sqrt{(k+1)(l+1)}}
 \sum_M \langle kM|e^{in'\theta}|lM\rangle
 \langle lM|e^{-i[m\phi+n'(\theta-\phi)]}|kM\rangle
$$
against $dH$ for $B_{kl}$. Differentiate the numerator before dividing to obtain $B_1$. The [implementation](ring.py) diagonalizes the total Casimir in each $M$-space, so phase choices for Clebsch–Gordan vectors cancel. Apparent endpoint singularities from the angles are removable in the underlying group integral.

### Midpoint through refinement

At $z=0$, the second matrix element is diagonal in $k,l$ and $B$ is diagonal. Write $q_k=B_{kk}$ and $d_k=(B_1)_{kk}$. At fixed $i,j,k$, $1-q_k=O_{ij}(\beta^{-1})$ and, with $C_i=i(i+2)$,
$$
 \lim_{\beta\to\infty}\beta d_k=(C_i-C_j)^2/(2 C_k)
$$
for $k>0$. The singlet contributes zero derivative. Here $s'=0$ and $\phi'=-\tan(\theta/2)$. To verify the coefficient, let $D_M=\langle kM|m-n'|kM\rangle$. The outgoing phase after removing $M\theta/2$ is $1-i\theta D_M/2+O_{ij}(\theta^2)$; the incoming derivative supplies $i\tan(\theta/2)D_M$. The averaged real leading term is $\theta^2D_M^2/4$. The vector projection identity in a coupled spin-$k/2$ space gives $D_M=M(C_i-C_j)/C_k$: the projected vector difference is proportional to total spin and its scalar product with total spin is the difference of the two Casimirs. In a singlet that vector is zero. Finally $\sum_M M^2/(k+1)=C_k/3$. The normalized radial weight is proportional to $\sin^2\theta\,d_0(\beta\cos(\theta/2))^2$. Laplace scaling $\theta=u/\sqrt\beta$ gives the limiting radial density proportional to $u^2 e^{-u^2/4}$ and $\beta\mathbb E\theta^2\to6$. Fixed-spin Bessel ratios differ from one by $O_{ij}(1/\beta)$ near the peak.

For domination at arbitrary spins, subtract the constant from the outgoing phase when taking the real part. The absolute derivative is bounded by $(i+j)^2\mathbb E[\theta\tan(\theta/2)]\le C(i+j)^2/\beta$. On $\theta\le\pi/2$, the radial law admits the Gaussian bound after scaling, from $d_0(s)\asymp e^s/(1+s)^{3/2}$. On the remaining interval the exponential loss against the near-zero normalization dominates a polynomial in $\beta$; $\sin^2\theta\tan(\theta/2)$ is integrable. Also $a_i(\beta)\le(1+c C_i/\beta)^{-1/2}$ by the [single-link Fisher bound](../../../../static.md) applied to a single staple. If $aL\to\ell>0$, $a n\to t>0$, $\beta=4/(g^2a^2)$, then $L(n-1)/\beta$ stays bounded below on compact positive time intervals. Monotonicity of $(1+x/\beta)^\beta$ allows any fixed sufficiently large lower cutoff $\beta_0$ in the polynomial majorant; choose its exponent to absorb the derivative and multiplicities. Dominated convergence and $\log a_i=-C_i/(2\beta)+O_i(\beta^{-2})$ now give, for $\tau=g^2\ell t/8$,
$$
 \lim\frac{\beta}{L} b_n=
 \frac{\sum_{ij}e^{-\tau(C_i+C_j)}\sum_{k>0}(C_i-C_j)^2/(2C_k)}
 {\sum_{ij}e^{-\tau(C_i+C_j)}(1+\min(i,j))}.
$$
The inner sum runs over the allowed channels. This is positive for all $t>0$. At long physical times it is asymptotic to $3e^{-3\tau}$ from the two ordered first pairs.

The bound is uniform even for unbounded physical times if the exponential uses the finite-mesh gap $\Delta_a=-(L/a)\log a_1$. Fix $t_0>0$. For every $na\ge t_0$ and all sufficiently fine meshes there are constants independent of $n,a$ such that
$$
 c e^{-\Delta_a na}\le(\beta/L)b_n\le C e^{-\Delta_a na}.
$$
For the upper bound, extract $a_1^{L(n-n_0)}$ from all nonvacuum terms for $n_0=\lceil t_0/a\rceil$. The vacuum pair derivative vanishes and the previous summable majorant bounds the remainder at $n_0$. For the lower bound the denominator is uniformly bounded above by the same majorant. The numerator of each ordered pair is nonnegative: it is the expectation of the positive first Taylor kernel of the **whole seam** in the strip vector $\chi_i\otimes\chi_j$, by the [Gram proof](../seam.md). Keep $(0,1)$ and $(1,0)$, for which $\beta q^{L-1}d\to3/2$. Because $a\Delta_a\to0$ and $\Delta_a\to3g^2\ell/8$, the one-step time offset costs a bounded factor. The transfer eigenvalue here is the first electric-flux excitation at fixed circumference.

### Comparison with Z4's 24 observations

At $\beta=8,n=2$ the [replay](ring_check.py) uses all 12 actual Gauss–Legendre nodes for each ring. The largest absolute difference from a deposited mean is 2.025 reported binned standard errors for $L=4$ and 1.781 for $L=2$. The deterministic 12-node log-ratio biases are about $-2.39\,10^{-6}$ and $+8.20\,10^{-7}$ respectively. The corresponding midpoint slopes are $0.1967931063$ and $0.2619326393$. The absolute normalization and signs agree with the endpoint character sums. [Pinned streams](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/91b9165d207c15dcd7dc0a03fdd5e1a12ef5a6bb/yang-mills/z4/femto/seamratio_v2_control_d2v2_result.txt)

For representation truncation at doubled spin 12 put $A=L(n-1)$. The omitted absolute normalized trace is at most $2(\sum_{i>12}a_i^A)(\sum_j(1+j)a_j^A)$, bounded by geometric tails using $a_{i+1}/a_i\le4/(i+2)$ termwise in the positive Bessel series at $\beta=8$. The formula gives $1.05\,10^{-18}$ and $4.32\,10^{-9}$ as upper bounds for the two rings before floating-point rounding of the tail evaluation. The error in the slope is at most $4\beta L$ times this tail: the per-edge kernel derivative has norm at most $2\beta$ after division by $D$, and the full normalized logarithmic derivative has absolute value at most $2\beta L$ from its path score. Repeating the angular quadrature and spin sum at orders 42/10 and 60/12 changed node slopes by less than $5\,10^{-14}$. Those floating-point resolution comparisons are distinct from certified quadrature enclosures. The four-dimensional counterpart still lacks a uniform rescaling and a lower bound on the first physical overlap.
