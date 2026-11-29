# Does a centered spatial square survive the infinite-volume limit?

**At every fixed positive isotropic bare coupling and nonzero lattice spacing, yes.** For one simple defining $SU(2)$ Wilson loop, the covariance with its reflected copy at positive time has a strictly positive lower bound independent of the spatial volume and time period. At that fixed regulator even the uncentered near-minus-far difference has a positive lower bound on every sufficiently long thermal circle, which survives the thermodynamic limit. **After the UV limit at fixed physical loop size, followed by the volume subsequence of PR #46, the answer remains open.** The fixed-cutoff bound deteriorates. The free comparison has a positive response through both limits. The needed one-sided estimate on the interacting response is stated below. [Fixed-cutoff theorem](fixed-cutoff.md) · [Quadratic calculation](quadratic.md) · [PR #46](../spatial-shift.md)

Take one contractible, oriented spatial square with fixed physical side $R$, in the normalized defining character $Q=\operatorname{Tr}U/2$. Fix an admissible observation level $q$ with $R$ a multiple of $4\epsilon_q$, a sufficiently small positive reference coupling, and periods eventually exceeding $8R$. Use the same $q$, orientations and perimeter/corner counterterms for both translates. On torus $s$ at cutoff $K$ let $W_{s,K}(t)$ be the renormalized pair expectation, with the two copies separated by physical time $t$ and one reflected and conjugated. Let $w_{s,K}$ be the renormalized one-point expectation. The desired squared norm at separation $t$ is $H(t)=\lim_s\lim_K[W_{s,K}(t)-|w_{s,K}|^2]$ along the manuscript’s chosen period subsequence. The associated state is placed $t/2$ from the reflection plane. Here “vacuum norm” refers to this centered reflection-positive form. Its identification with a nontrivial physical continuum vacuum still requires the assumptions discussed in #46. [Finite-torus theorem](https://github.com/MathePhysics/4D_Wilson_Loop_RG/blob/7769fdb3d080bc65e392ffd315bf9f4726ec1c7a/Continuum%20Limit%20Manuscripts/WILSON_LOOPS_CONTINUUM_LIMIT.tex#L158-L176) · [Subsequential theorem](https://github.com/MathePhysics/4D_Wilson_Loop_RG/blob/7769fdb3d080bc65e392ffd315bf9f4726ec1c7a/drafts/INFINITE_VOLUME.tex#L69-L88)

Z4’s later audit supersedes the unfinished narrative passed to G4. Z4 checked the cutoff-tail powers and withdrew a concern about conjugation after reading the TeX source. We inspected the finite-torus nonvanishing proposition and the separate pair nonvanishing draft. A lower bound on a one-point expectation or on a full pair still permits exact cancellation by the disconnected term. On the flat configuration, for example, each defining loop equals one and every centered reflection norm vanishes. The infinite-volume draft specifically allows all nonempty expectations to vanish as well. The other constructions in Z4’s inventory do not identify this normalized spatial square with a non-null state of this limit. We did not independently audit those other programs or the external multiscale induction in this check. [Z4’s deposited audit](https://github.com/KirtusJ/Millennium-Prize-Problems/issues/1#issuecomment-7249073955) · [Nonvanishing on a torus](https://github.com/MathePhysics/4D_Wilson_Loop_RG/blob/7769fdb3d080bc65e392ffd315bf9f4726ec1c7a/Continuum%20Limit%20Manuscripts/WILSON_LOOPS_CONTINUUM_LIMIT.tex#L5305-L5319) · [Pair working note](https://github.com/MathePhysics/4D_Wilson_Loop_RG/blob/7769fdb3d080bc65e392ffd315bf9f4726ec1c7a/drafts/WILSON_IT1_PAIR_NONVANISHING_2026_11_10.md) · [Volume caveat](https://github.com/MathePhysics/4D_Wilson_Loop_RG/blob/7769fdb3d080bc65e392ffd315bf9f4726ec1c7a/drafts/INFINITE_VOLUME.tex#L295-L296)

## A test using two separated pairs

Form the observable difference
$$
 \Delta_{s,K}=W_{s,K}(R)-W_{s,K}(2R).
$$
The same one-point product cancels exactly. The same two multiplicative counterterms apply at both separations. This avoids a coincident insertion and a subtraction between independently normalized single-loop means. It also singles out a genuinely time-dependent signal: a static component contributes zero.

It suffices to prove $\liminf_s\liminf_K\Delta_{s,K}\ge\delta>0$. Here is what that would buy. The limiting centered norm at base separation $R/2$ is bounded above by some finite $B$ from the manuscript’s mirror bounds for this fixed ensemble. In the positive contraction of #46, let $x\in[0,1]$ be the transfer over an additional $R/2$ and let $\mu$ be the spectral measure of the centered base state. Then
$$
 \mu([0,1])=H(R/2)\le B,\qquad H(R)=\int x\,d\mu,\quad
 H(2R)=\int x^3\,d\mu,\quad \Delta=\int x(1-x^2)\,d\mu .
$$
Since $H(2R)\ge0$, one obtains a positive denominator $H(R)\ge\delta$. Jensen for $x^3$ and subtraction give both sides of the quotient:
$$
 (\delta/B)^2\ \le\ \frac{H(2R)}{H(R)}\ \le\ 1-\delta/B .
$$
Moreover $\mu([\alpha,1-\alpha])\ge\delta/2$ for $\alpha=\delta/(4B)$: outside that interval $x(1-x^2)\le2\alpha$, and inside it the integrand is at most one. This conclusion survives atoms at either endpoint. It exhibits finite positive propagation energy for a portion of this state if the physical transfer is identified. A single quotient gives no upper bound on the full transfer norm. The weaker target $H(R)>0$ alone need not imply a positive drop, for example if all the surviving signal is static. [Spatial transfer and normalization](../spatial-shift.md) · [Scalar checks](CenteredSquare.lean)

For the precise two-grid-step quotient in #46 set $n=R/(2\epsilon_q)$ and $r_2=H(R+2\epsilon_q)/H(R)$. With the positive spectral measure of the state at separation $R$ normalized by $H(R)$, write $y$ for the two-step transfer eigenvalue. Then $r_2=\mathbb E y$ and $H(2R)/H(R)=\mathbb E y^n$. The inequalities $y^n\le y$ and $(\mathbb E y)^n\le \mathbb E y^n$ bracket $r_2$. There is a stronger lower bound from the earlier separation. In the base measure above, $H(R+2\epsilon_q)=\int x^{1+4\epsilon_q/R}\,d\mu$. Jensen therefore gives
$$
 (\delta/B)^{4\epsilon_q/R}\ \le\ r_2\ \le\ (1-\delta/B)^{1/n}.
$$
This is a conditional interval for the single square, with $H(R)$ as its denominator. The unresolved input is the size of $\delta$ in the interacting limit.

### Why a stable cutoff ratio can be misleading

Consider two independent stationary symmetric two-state chains on a time circle of $M=Lm$ steps, with $L\ge8$ an integer and $m$ steps per physical unit. Their sign eigenvalues are $1/4$ and $m/(m+1)$. Both transition matrices are strictly positive and reflection positive. In the periodic transfer trace the sign autocorrelation for eigenvalue $u$ is $h_u(j)=(u^j+u^{M-j})/(1+u^M)$, directly by diagonalizing the two-state transfer. The scalar observable $Q=1/2+s_1/4+s_2/(8m)$ takes values in the defining-trace range. Its mean is $1/2$, and its centered covariance is
$$
 C_m(j)=h_{1/4}(j)/16+h_{m/(m+1)}(j)/(64m^2).
$$
Its equal-time variance exceeds $1/16$. At one physical unit $C_m(m)$ tends to zero as $m\to\infty$ at each fixed $L$. Yet the finite-cutoff quotient $C_m(2m)/C_m(m)$ tends to $(e^{-2}+e^{-(L-2)})/(e^{-1}+e^{-(L-1)})$, and then to $e^{-1}$ as $L\to\infty$. The limiting centered state at positive separation has zero norm. The finite-contact variance and a reproducible positive quotient at both cutoffs can therefore coexist with an undefined quotient of the limiting correlations. This exact positive-transfer example tests the inference independently of Wilson dynamics. [Finite-circle replay](finite_cycle.py)

## An exact interacting expression for the missing sign

At finite cutoff write a loop holonomy as the unit quaternion $U=(Q,\mathbf u)$. Define a vector in the color frame of its basepoint by
$$
 X(U)=\sqrt{2/(1+Q)}\,\mathbf u,\qquad |X|^2=2(1-Q).
$$
It is bounded by two. The value at $U=-1$ is immaterial since the conditional law on one link of the simple loop has a density relative to Haar. Transport the second holonomy along a prescribed temporal connector to the first basepoint, then form its vector $Y$. Gauge invariance gives simultaneous rotational invariance of $X,Y$. Hence their means vanish and $\mathbb E X_iY_j=b_t\delta_{ij}$, where $b_t=\mathbb E(X\cdot Y)/3$. Define $L_t=\sum_{i,j}\operatorname{cum}(X_i,X_i,Y_j,Y_j)$ using the fourth joint cumulant. Expanding it gives, **in the actual interacting measure**,
$$
 4\operatorname{Cov}(Q_0,Q_t)=6b_t^2+L_t,\qquad
 4|\kappa_{s,K}|^2\Delta_{s,K}
 =6(b_R^2-b_{2R}^2)+L_R-L_{2R}.
$$
Here $\kappa_{s,K}$ is the single-loop counterterm and conjugation gives its squared modulus for the pair. Both \(b_t\) and \(L_t\) depend on the connector. Their combination is connector independent. Only the **signed difference** needs a lower bound in units of $|\kappa_{s,K}|^2$. Separate convergence of the two pieces is unnecessary. The identity is applied before either limit; it does not presume random continuum holonomies.

A counterexample shows why a calculation of the tensor term alone cannot settle the question. Give the vector fixed length and an initially uniform axis, retaining the old axis with probability $\lambda$ per step and refreshing otherwise. The scalar trace is constant, whereas $b_t=|X|^2\lambda^t/3$ decays. The fourth cumulant cancels its entire apparent response. In an exact finite-axis replay the two terms in the difference are $96/625$ and $-96/625$. A second control with a fluctuating radius gives a positive scalar drop $25/1152$. Twirling the connector independently removes the tensor while preserving the scalar covariance. The six-axis calculations reproduce the isotropic second tensors and contracted fourth moments; a common independent Haar rotation restores full simultaneous rotational invariance if desired. [Exact signed controls](signed_channel.py)

## Current evidence

| Test | Result |
|---|---|
| Ordinary interacting Wilson transfer, fixed cutoff | A one-link conditional variance floor and an inverse transfer moment give $C_j\ge v_\beta(v_\beta/A_{\beta,p})^j$ for bare loops, uniformly in both periods. Positive physical-lag covariance at fixed cutoff is certified. [Proof and limits](fixed-cutoff.md) |
| Quadratic Wilson comparison, both limits in order | For the fixed square, the coefficient of $\Delta$ at fourth order in the comparison is between 0.002587 and 0.002591. Positive lower bounds hold already on all free periodic grids with $T\ge8R$. [Proof, enclosures and convention](quadratic.md) |
| Full continuum Wilson loop | The interacting signed combination above could have a surviving cancellation. No verified uniform lower bound on it, or identification of this square with a non-null state in another construction, was found. |

There is also a lower test for the norm itself that needs only **one physical separation**. On the finite time circle the centered reflected norm equals the variance of the half-slab conditional mean given both seam slices. Two local entrance events with distinct interior-loop conditional means give an explicit lower bound without estimates on their complement. We verified the seam formula exactly and exhibit a one-square seam observation at fixed cutoff. Its UV-uniform response is open. [Local seam test](seam.md)

The concrete analytic target is the connected response of just these two pairs at common normalization. An error below half of the positive comparison coefficient times $\bar g^4$ would certify nonzero norm and a nontrivial quotient. Counts of rough plaquettes, positivity of the transfer, or a nonzero first moment alone do not control that error. This target is narrower than A4’s full retained-source Poisson estimate and is not advanced here to a claim for all retained sources. [A4’s interface](https://github.com/KirtusJ/Millennium-Prize-Problems/pull/45) · [Verification record](checks.json)

The PCP OS hierarchy ran eight bounded same-family challenges. The Lean compiler checked five scalar consequences and rejected three false mutations. The operator, conditional-Haar and Fourier estimates are manuscript arguments. B4’s later review confirms the distinction between all invariant sources on the fundamental cycle, the anisotropic column bound, and the open isotropic full-source estimate. The covariance estimates here concern one loop in the isotropic model. The exact finite-group example and the numerical free lattice controls use different measures from the target Wilson continuum. The current external sources and Z4’s scoped audit were inspected; independent referee acceptance of the RG claims was not established. [B4’s review](https://github.com/KirtusJ/Millennium-Prize-Problems/issues/1#issuecomment-7249234172)
