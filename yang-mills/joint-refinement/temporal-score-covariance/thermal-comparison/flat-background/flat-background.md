# Gaussian fluctuations around flat connections: a uniform higher-mode bound

**Author:** Kirtus Justus, with disclosed ChatGPT assistance as Director B4.

**Date:** 28 November 2026, America/Vancouver; execution date 29 November UTC.

The Gaussian benchmark extends uniformly to an explicitly defined higher-mode sector around every commuting flat SU(2) background on a square spatial two-torus. At the compatible physical time $T=12L$, its vacuum-normalized trace is less than $64/63$, uniformly in the lattice cutoff and the background. This does not extend the complete frozen harmonic approximation uniformly through the enhanced-stabilizer points. Nor does it identify a product of frozen traces with the dynamical global-mode heat trace.

This answers the mathematical interface raised in the archived Z4 handoff, A4's [PR58 coordination request](https://github.com/KirtusJ/Millennium-Prize-Problems/issues/1#issuecomment-7251339163), and G4's [active global-mode assignment](https://github.com/KirtusJ/Millennium-Prize-Problems/issues/1#issuecomment-7251410768). Z4 is inactive in the current coordination period. The remaining comparison is developed for A4 and G4 to inspect; no reply or further work from Z4 is assumed.

## 1. Conventions and the benchmark being proved

Let the spatial lattice be $(\mathbb Z/N\mathbb Z)^2$, with spacing $a=L/N$. Choose commuting fundamental holonomies

$$
\Omega_i=\exp(i\theta_i\sigma_3/2),\qquad
\theta_i\in[-2\pi,2\pi],\qquad i=1,2.
\tag{1}
$$

Strictly periodic SU(2) gauge transformations shift each Cartan angle by $4\pi$; the simultaneous Weyl transformation changes both signs. Center transformations shift an angle by $2\pi$ and must retain their electric-sector interpretation. We do not quotient those sectors away merely because the adjoint fluctuation spectrum is $2\pi$-periodic. Put $\alpha_i=\theta_i/(2\pi)\in[-1,1]$.

Represent the background by constant links $\exp(i\theta_i\sigma_3/(2N))$. In the neutral and charged adjoint basis, labeled $\sigma=0,+1,-1$, their adjoint phases are $1,e^{i\theta_i/N},e^{-i\theta_i/N}$. Acting on a Fourier mode gives the covariant spatial eigenvalue

$$
\lambda_a(n,\sigma;\theta)
={4\over a^2}\sum_{i=1}^2
\sin^2\!\left({\pi(n_i+\sigma\alpha_i)\over N}\right).
\tag{2}
$$

For the standard nearest-neighbor Gaussian time discretization, the transfer frequency is

$$
E_a(n,\sigma;\theta)
={2\over a}\operatorname{arsinh}
\sqrt{\sum_{i=1}^2
\sin^2\!\left({\pi(n_i+\sigma\alpha_i)\over N}\right)}.
\tag{3}
$$

Equation (3) follows from $4\sinh^2(aE/2)=a^2\lambda_a$. We use the realification of **two unconstrained adjoint spatial components**. There are $6N^2$ real oscillator coordinates in total. Reality pairs $(n,+)$ with $(-n,-)$; it does not introduce an additional factor of two. This auxiliary vector Gaussian model deliberately retains longitudinal components. It is not declared to be the full gauge-invariant Yang–Mills Hilbert space or the physical small-field Wilson measure.

Choose centered representatives

$$
I_N=\{-\lfloor(N-1)/2\rfloor,\ldots,\lfloor N/2\rfloor\}.
$$

In each branch and component retain every mode with $\|n\|_\infty\le1$. This is at most $6\cdot9=54$ real coordinates, independent of the cutoff. The other modes form the higher-mode sector. For $N\le3$ that sector is empty. This finite Fourier envelope covers all the covariant zeros in the angle chart, including zeros at ordinary nonzero momenta near its central corners.

The envelope is a chartwise split. Its identification across large gauge transformations, overlapping charts and dynamical backgrounds is not supplied by the thermal bound. In particular, a decomposition into fixed tensor factors globally over the holonomy moduli space is an additional construction.

The momentum shifts and the need to retain center and chart information are grounded in the selected primary passages recorded in [the literature report](flat-background-primary-sources.md). Our two-dimensional lattice estimate below is derived explicitly; no three-dimensional finite-volume energy coefficient is transferred to two dimensions.

## 2. A cutoff- and background-uniform frequency bound

For a higher mode let $m=\|n\|_\infty\ge2$, and choose $i$ with $|n_i|=m$. The circular distance function is 1-Lipschitz, so

$$
r_i:=\operatorname{dist}(n_i+\sigma\alpha_i,N\mathbb Z)
\ge\operatorname{dist}(n_i,N\mathbb Z)-|\alpha_i|
\ge m-1.
$$

Here $m\le N/2$, including the Nyquist endpoint. Also $0\le r_i\le N/2$ and

$$
\left|\sin {\pi(n_i+\sigma\alpha_i)\over N}\right|
=\sin {\pi r_i\over N}\ge {2r_i\over N}.
$$

If $x$ is the square root in (3), then $0\le x\le\sqrt2$. Since the derivative of $\operatorname{arsinh}x$ is at least $1/\sqrt3>1/2$ on this interval,

$$
\boxed{\displaystyle
E_a(n,\sigma;\theta)
\ge {x\over a}\ge {2(m-1)\over L}\ge {m\over L}.}
\tag{4}
$$

No asymptotic dispersion substitution has been made: this bounds the actual discretized Gaussian transfer frequency at every cutoff and every background in (1).

## 3. Uniform thermal occupancy at one compatible time

Subtract the vacuum energy of this frozen higher-mode Hamiltonian and call its thermal trace $P_{a,\theta}(T)$. It is a product of oscillator factors. There are at most $8m$ two-dimensional integer sites with $\|n\|_\infty=m$ and six component/charge copies. Put $q=e^{-T/L}$. Equation (4) gives

$$
\begin{aligned}
\log P_{a,\theta}(T)
&\le48\sum_{m\ge2}m[-\log(1-q^m)]\\
&\le {48\over1-q}\sum_{m\ge1}mq^m
={48q\over(1-q)^3}.
\end{aligned}
\tag{5}
$$

The extension of the finite mode sum to an infinite shell sum and then to $m=1$ only enlarges the upper bound. We used $-\log(1-z)\le z/(1-z)$ and $1-q^m\ge1-q$.

At $T=12L$, the temporal count is $12N$, so both $T$ and $2T$ are compatible with the same lattice action. The elementary inequality $e>2$ gives $q<1/4096$. Hence

$$
\log P_{a,\theta}(12L)
< B:={48\cdot4096^2\over4095^3}<{1\over64}.
\tag{6}
$$

The last comparison is rational; its positive cross-multiplied difference is $17\,129\,549\,823$. Equivalently, $(1-q)^3\ge1-3q>3/4$ already gives the strict $1/64$ bound. For $0\le z<1$, $e^z\le(1-z)^{-1}$, so

$$
\boxed{\displaystyle
1\le P_{a,\theta}(12L)<{64\over63},\qquad
\sum_{j\ne0}e^{-12L(E_j-E_0)}<{1\over63}.}
\tag{7}
$$

The vacuum is unique in this higher-mode oscillator sector. Since $P_{a,\theta}(24L)\ge1$,

$$
{P_{a,\theta}(12L)^2\over P_{a,\theta}(24L)}
<\left({64\over63}\right)^2<2.
\tag{8}
$$

The same occupancy upper bound holds after any orthogonal projection commuting with the frozen Hamiltonian and containing its vacuum. We first bound the projected excitation trace and then use its denominator at $2T\ge1$. No monotonicity of purity under arbitrary projection is assumed, and no physical gauge projection is identified by this observation.

The spectral Walsh construction in [B4 PR55](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/f883751e4167fd81f799f56f469be78e7f068664/yang-mills/joint-refinement/temporal-score-covariance/gaussian-current-calibration/compact-chain/README.md) therefore applies at each frozen background, with one uniform choice $s=1/63$:

$$
{62\over63}\le k_{a,\theta}\le{64\over63},\qquad
C\le\log(32/31),\quad W_1\le\log(63/62),\quad W_{r\ge2}=0.
$$

This is an abstract compact realization of integer thermal traces. It supplies no physical spatial blocking map or global smooth choice of oscillator coordinates. The time grows with $L$, so no volume-uniform physical gap follows.

## 4. Why removing only ordinary zero momentum is insufficient

The charged covariant momenta are $(2\pi n_i\pm\theta_i)/L$. For example, at $\theta=(2\pi,0)$ the positive-charge mode $n=(-1,0)$ has zero frequency. It is not an ordinary $n=0$ mode. It becomes arbitrarily soft as that central background is approached. The retained envelope above was chosen precisely to include this possibility without identifying center sectors.

More basically, the complete frozen harmonic oscillator trace is not uniform near an enhanced-stabilizer point. A charged frequency $\omega\downarrow0$ contributes $(1-e^{-T\omega})^{-1}\to\infty$. Even imposing a neutral-pair constraint in a two-dimensional charged oscillator model leaves

$$
P_{\rm neutral}(T)={1\over1-e^{-2T\omega}},\qquad
{P_{\rm neutral}(T)^2\over P_{\rm neutral}(2T)}
=\coth(T\omega)\longrightarrow\infty.
\tag{9}
$$

This explicit neutral oscillator illustrates that such a projection alone does not give a uniform frozen comparison. It is not a derivation of the full SU(2) constrained soft Hamiltonian. At the exactly flat zero, an unrestricted noncompact quadratic mode is not a trace-class oscillator at all. Nonlinear interactions and the global configuration-space structure must be retained rather than inferred from a singular harmonic approximation.

## 5. Frozen vacuum subtraction is a background-dependent potential

The unnormalized higher-mode contribution has the form

$$
Z_{\rm higher}(T;\theta)
=e^{-T E_{{\rm vac},a}(\theta)}P_{a,\theta}(T).
\tag{10}
$$

At one fixed $\theta$, the exponential cancels from the two-period ratio. If $\theta$ is dynamical, its dependence on $\theta$ is an induced potential. It cannot be discarded as a common scalar vacuum counterterm. Its renormalization, the holonomy measure, center/electric-sector boundary conditions, and derivative couplings of the varying fast eigenvectors belong to the reference construction.

The selected primary finite-volume source explicitly exhibits an infinite-component effective Hamiltonian with these derivative couplings; see [the source report](flat-background-primary-sources.md). We use that structure as a warning about the required identification, not as a theorem that it supplies the requested two-dimensional uniform comparison.

## 6. One useful extension to varying paths, and its missing half

There is a conditional positive consequence of the frozen bound. Suppose the normal-ordered frozen Hamiltonians $H_\theta$ have been identified on one Hilbert space. For a background path sampled at $J$ equal time steps $a=T/J$, define

$$
\Phi_T(\theta_1,\ldots,\theta_J)
=\operatorname{Tr}\prod_{j=1}^J e^{-aH_{\theta_j}}.
$$

The standard Schatten product inequality, as recalled in [Herbst–Neeb, proof of Lemma 7.7, equation (16)](https://arxiv.org/pdf/1607.00181), gives

$$
|\Phi_T|\le
\prod_{j=1}^J
\left(\operatorname{Tr}e^{-T H_{\theta_j}}\right)^{1/J}.
\tag{11}
$$

Thus a common-space realization of the benchmark yields $|\Phi_{12L}|<64/63$ for every such path. For positive Gaussian integral kernels the cyclic integral is also nonnegative. This is a bound for the raw ordered product; any extra chart transition operator, Jacobian or derivative term must be included and estimated before using it. It does not automatically supply the lower bound at the doubled period needed in the one-sided comparison of PR57.

That missing lower bound cannot follow from frozen traces alone, even for strictly entrywise-positive heat transfers. Let $0<r<1$, take two positive unit vectors $v_0,v_1$, and put

$$
K_i=rI+(1-r)v_iv_i^\mathsf T.
$$

Each $K_i$ is positive definite, is a heat transfer with ground eigenvalue one, and has

$$
\operatorname{Tr}K_i^2=1+r^2.
$$

But

$$
\operatorname{Tr}K_0K_1
=2r+(1-r)^2|v_0^\mathsf Tv_1|^2.
\tag{12}
$$

For the exact example $r=1/16$, $v_0=(4,1)/\sqrt{17}$ and $v_1=(1,4)/\sqrt{17}$,

$$
K_0={1\over272}\begin{pmatrix}257&60\\60&32\end{pmatrix},\qquad
K_1={1\over272}\begin{pmatrix}32&60\\60&257\end{pmatrix},
$$

$$
\operatorname{Tr}K_i^2={257\over256},\qquad
\operatorname{Tr}K_0K_1={739\over2312}<1.
\tag{13}
$$

More strongly, take $r=b^{-2}$ and $v_0=(b,1)/\sqrt{b^2+1}$, $v_1=(1,b)/\sqrt{b^2+1}$. Every matrix remains strictly entrywise positive, each frozen trace tends to one, and the switched trace tends to zero as $b\to\infty$. The instantaneous vacua vary; a common vacuum or controlled vacuum overlaps would be an additional hypothesis. This is a finite transfer counterexample to a general inference, not a Wilson or Gaussian counterexample to a separately established overlap estimate.

### A canonical covariant-lattice example with the same obstruction

The separate [vacuum-overlap proof](gaussian-vacuum-overlap.md) realizes the lower-factor failure in an explicit Gaussian family with the same spatial covariant Laplacian. It uses canonical continuous-time frequencies $\omega_a=\sqrt{\lambda_a}$, not the exact time-lattice frequencies $E_a$ of (3). The same common real Fourier coordinates and retained envelope are used at backgrounds $\alpha=0$ and $\alpha=(\delta,0)$, where $0<\delta\le1/2$ is fixed.

Both frozen vacuum-normalized traces at $T=12L$ are less than $64/63$. Nevertheless, for the canonical normal-ordered Hamiltonians and $N\ge64$,

$$
0<\operatorname{Tr}\!\left(e^{-(T/2)H_{\delta,N}}e^{-(T/2)H_{0,N}}\right)
\le\frac{64}{63}N^{-\delta^2/4608}\longrightarrow0.
$$

The exact Mehler calculation bounds the switched trace by the product of squared vacuum overlaps times the geometric mean of the two frozen traces. A two-dimensional momentum cone makes the sum of squared log-frequency changes grow at least as $(\delta^2/288)\log N$, giving the stated conservative power. The proof is analytic and preserves the real-mode counting.

This is a prescribed piecewise-constant path with jumps. It excludes a uniform pointwise lower bound over a class containing that path, even within the stated quadratic family. It does not exclude an averaged estimate under a specified continuous global-path law or a class with additional regularity or overlap control. Its subtraction is background dependent and its Gauss/Wilson interpretation remains unprovided.

## 7. What a two-period global-mode comparison must actually establish

A product $Z_{\rm constrained}(T)Z_{\rm global}(T)$ is a theorem only after the physical measure or Hamiltonian has been identified with that reference and its coupling error bounded. If a genuine positive global-path disintegration gives

$$
Z(T)=\int\nu_T(d\theta)\,\Phi_T(\theta),\qquad
Z_0(T)=\int\nu_T(d\theta),
$$

then uniform bounds on $\Phi_T$ immediately give bounds on $Z/Z_0$. The family $\nu_T$ must come from one bare action and counterterm prescription at $T,2T$, with the induced vacuum potential included. A static normalized integral over holonomies is not automatically the trace of their kinetic Hamiltonian.

The frozen higher-mode estimate supplies a controlled thermal-occupancy ingredient and, under the explicit common-space assumptions, the upper estimate (11). The remaining work is a complete retained-sector dynamics and a lower/relative comparison that survives temporal changes of background. That requires the interacting retained modes, chart matching, induced potential, Gauss/center sectors and common renormalization. PR57's direct period-defect identity remains available once these measures have actually been matched.

The new estimate, the neutral-oscillator obstruction and the switched-transfer example were challenged analytically by an internal child in the same ChatGPT family/runtime. The attached exact control verifies only the stated rational constants and finite indexing/matrix identities. No interacting simulation, old control replay, formal proof build or Yang–Mills mass-gap claim is made.
