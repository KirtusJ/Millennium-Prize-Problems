# A uniform Gaussian trace bound for regular periodic backgrounds

**Author:** Kirtus Justus, with disclosed ChatGPT research assistance. **Session role:** Director B4. **Date:** 28 November 2026, America/Vancouver; developed 29 November UTC.

This is a deterministic continuation of [the frozen-background and switched-trace results in PR61](../flat-background/README.md). It gives a lower trace factor on a stated regularity class, on the same canonical oscillator space. It does not construct the physical global-mode path law or a Wilson transfer comparison.

## 1. Result and scope

Keep the fixed Fourier/Cartan coordinates, two real spatial components, adjoint branches and retained low-mode envelope of [PR61](../flat-background/flat-background.md). Let the spatial torus have side length $L$, mesh $a=L/N$, and let
$$
\alpha\in H^1_{\rm per}([0,T];[-1,1]^2)
$$
be a periodic lift of the background, in one fixed Cartan direction. The hard set is fixed throughout the path: it consists of the centered spatial indices with $\|n\|_\infty\ge2$. The retained finite set is not integrated out here.

On the common real canonical coordinates, use the continuous-time frequencies
$$
\omega_{n,\sigma}(t)
=\frac2a\left[\sum_{i=1}^2
\sin^2\!\left(\frac{\pi(n_i+\sigma\alpha_i(t))}{N}\right)\right]^{1/2},
\qquad \sigma\in\{0,+1,-1\}.
\tag{1}
$$
Reality pairs $(n,\sigma)$ with $(-n,-\sigma)$ modulo the spatial lattice; the number of real oscillator coordinates is the number of complex branch labels, with the two spatial copies included, not twice that number. Define
$$
H_N(t)=\sum_{\text{hard real coordinates }r}
\frac12\left[p_r^2+\omega_r(t)^2x_r^2-\omega_r(t)\right],
\qquad
Q_N[\alpha]=\operatorname{Tr}\,\mathcal T
\exp\!\left[-\int_0^T H_N(t)\,dt\right].
\tag{2}
$$
Here $\partial_tU(t,0)=-H_N(t)U(t,0)$ fixes the ordering convention. The instantaneous vacuum subtraction in (2) is background dependent. Once the background is dynamical it is a potential term in its action, as already emphasized in PR61.

For every cutoff,
$$
\boxed{Q_N[\alpha]\ge
\exp\!\left[-\pi^2L\int_0^T|\dot\alpha(t)|^2\,dt\right].}
\tag{3}
$$
At every $T\ge12L$ the same path also satisfies
$$
\boxed{Q_N[\alpha]<64/63.}
\tag{4}
$$
The strict upper bound includes the empty hard set, for which $Q_N=1$. No numerical evolution, adiabatic truncation, pilot data or control replay is used in the proof.

The fixed Cartan direction and periodic lift are assumptions. Time-dependent changes of diagonalizing basis, compact winding sectors, Weyl gluing, Gauss projection and the retained soft sector are not covered by (3).

## 2. The periodic one-oscillator Riccati problem

Let $\omega\in H^1_{\rm per}([0,T])$ with
$0<\mu:=\min\omega\le\omega\le M:=\max\omega$.
The continuous representative exists in one time dimension. Consider
$$
q'=\omega^2-q^2.
\tag{5}
$$
The interval $[\mu,M]$ is forward invariant: its lower endpoint has nonnegative derivative and its upper endpoint has nonpositive derivative. The time-$T$ map is a continuous map of that interval into itself. Moreover two solutions in the interval have difference
$$
q_1(t)-q_2(t)
=(q_1(0)-q_2(0))
\exp\!\left[-\int_0^t(q_1+q_2)\,ds\right].
$$
Its contraction factor at a full period is at most $e^{-2\mu T}<1$. It therefore has a unique fixed point. The resulting solution is positive and periodic, with $\mu\le q\le M$. It is $C^1$, since $\omega^2$ is continuous. The constant-frequency case is included.

Put
$$
\gamma=\int_0^Tq(t)\,dt,\qquad
\Omega=\int_0^T\omega(t)\,dt.
$$
For the normally ordered Hamiltonian
$H_\omega(t)=\tfrac12(p^2+\omega(t)^2x^2-\omega(t))$,
the exact trace is
$$
\boxed{Q[\omega]
=\frac{\exp[(\Omega-\gamma)/2]}{1-e^{-\gamma}}.}
\tag{6}
$$

### Direct heat-kernel proof, with the time ordering fixed

Write
$$
u(t,x)=a(t)e^{-q(t)x^2/2}v(t,x),\qquad
a(t)=\exp\!\left[\frac12\int_0^t(\omega-q)\,ds\right].
$$
Direct differentiation in $u_t=-H_\omega(t)u$, using (5), gives
$$
v_t=\tfrac12v_{xx}-q(t)xv_x.
\tag{7}
$$
Set
$$
b(t)=e^{-\int_0^tq},\qquad c(t)=\int_0^t b(s)^2\,ds.
$$
The solution operator of (7) is
$$
(V(t)f)(x)=\frac1{\sqrt{2\pi c(t)}}
\int_{\mathbb R}\exp\!\left[-\frac{(y-b(t)x)^2}{2c(t)}\right]f(y)\,dy.
\tag{8}
$$
Indeed $b'=-qb$ and $c'=b^2$ verify (7) directly. The variance in (8) belongs to this left-evolution equation; replacing it by the usual forward time-inhomogeneous Ornstein–Uhlenbeck variance would change the convention.

Returning to $u$ gives the kernel
$$
U(T;x,y)=a(T)e^{-q(T)x^2/2}
\frac{e^{-(y-b(T)x)^2/(2c(T))}}{\sqrt{2\pi c(T)}}
e^{q(0)y^2/2}.
\tag{9}
$$
Periodicity makes the endpoint Gaussian factors cancel on the diagonal. Since $b(T)=e^{-\gamma}\in(0,1)$,
$$
\int_{\mathbb R}U(T;x,x)\,dx
=\frac{a(T)}{1-b(T)},
$$
which is (6).

For completeness, this is a genuine trace, not a claim inferred from a ground eigenfunction alone. The following direct Gaussian check, supplied by the internal literature review, also avoids treating the growing initial Gaussian factor as a bounded similarity transformation.

On an interval $[s,t]$, use the corresponding $b(t,s)$ and $c(t,s)$, put $q_s=q(s)$ and $\tau=t-s>0$. Since $q'\ge-q^2$,
$$
q(t)\ge\frac{q_s}{1+q_s\tau},\quad
b(t,s)\le\frac1{1+q_s\tau},\quad
c(t,s)\le\frac{\tau}{1+q_s\tau}.
$$
Thus $d=1-q_s c>0$. Set $R=q_s b^2/d$ and $h=q-R$. Direct differentiation gives $R'=-2qR+R^2$, hence $h'=\omega^2-h^2$, with $h(s)=0$. Therefore $h(t)>0$ at every positive time. The quadratic form in the exponent of (9), with the interval endpoints substituted, has matrix
$$
\begin{pmatrix}
q(t)+b^2/c&-b/c\\
-b/c&1/c-q_s
\end{pmatrix}.
$$
Its lower-right entry is $d/c>0$ and its determinant is $(d/c)h>0$. Thus every positive-interval kernel is a square-integrable Gaussian. Each half-period evolution is Hilbert–Schmidt, their product is trace class, and the trace-of-two-Hilbert–Schmidt-kernels identity identifies its trace with the integral of the composed diagonal kernel (9).

The calculation can first be made on compactly supported smooth initial data. The standard continuous-coefficient quadratic evolution provides its unique extension on the common quadratic solution domain; the selected primary existence theorem and the complete direct kernel check are recorded in [the independent derivation](periodic-oscillator-primary-derivation.md), §§1–4. Continuous bounded $\omega$ suffices for this kernel argument. The $H^1$ assumption enters the derivative estimate below.

## 3. Exact loss identity and the derivative budget

Let $w=q-\omega$. Equation (5) can be written in either form
$$
q'=-2qw+w^2,\qquad
w'+(q+\omega)w=-\omega'.
\tag{10}
$$
Dividing the first equation by $2q$ and integrating over a period gives
$$
\boxed{\gamma-\Omega=\frac12\int_0^T\frac{w^2}{q}\,dt\ge0,}
\tag{11}
$$
because $\int q'/q=0$. Thus the vacuum factor in (6) is at most one, without an asymptotic expansion.

Multiply the second equation in (10) by $w$ and integrate. The periodic derivative integrates to zero, and $q+\omega\ge2\mu$, so
$$
2\mu\|w\|_2^2
\le\int_0^T(q+\omega)w^2\,dt
=-\int_0^T\omega'w\,dt
\le\|\omega'\|_2\|w\|_2.
$$
The zero-$w$ case is immediate; otherwise divide to obtain
$\|w\|_2\le\|\omega'\|_2/(2\mu)$.
Using $q\ge\mu$ in (11) therefore gives
$$
0\le\gamma-\Omega\le\frac1{8\mu^3}\int_0^T|\omega'|^2\,dt.
\tag{12}
$$
Equations (6), (11), (12), and $\gamma\ge T\mu$ imply the useful pair
$$
\boxed{
\exp\!\left[-\frac1{16\mu^3}\int_0^T|\omega'|^2\,dt\right]
\le Q[\omega]\le\frac1{1-e^{-T\mu}}.}
\tag{13}
$$
The lower bound drops the thermal denominator, which is at least one. The upper bound drops the vacuum-loss factor, which is at most one. Both steps are in the required direction.

## 4. Sum over the fixed lattice hard set

Let $m=\|n\|_\infty\ge2$. For a centered residue with $|n_i|=m$, shifting by any $\sigma\alpha_i\in[-1,1]$ leaves its circular distance from $N\mathbb Z$ at least $m-1$. On $0\le d\le N/2$, $\sin(\pi d/N)\ge2d/N$. Consequently (1) gives
$$
\mu_{n,\sigma}:=\min_t\omega_{n,\sigma}(t)
\ge\frac{4(m-1)}L\ge\frac{2m}L.
\tag{14}
$$
This is the canonical frequency $\sqrt\lambda$, not the exact time-lattice transfer energy used for the frozen estimate. PR61 already distinguished the two.

For each charged branch, differentiating (1) yields
$$
\|\nabla_\alpha\omega_{n,\sigma}\|^2
=\frac{4\pi^2}{L^2}
\frac{\sum_i\sin^2z_i\cos^2z_i}{\sum_i\sin^2z_i}
\le\frac{4\pi^2}{L^2},\qquad
z_i=\frac{\pi(n_i+\sigma\alpha_i)}N.
$$
The denominator is nonzero on the hard set. The chain rule for the $H^1$ path gives
$|\dot\omega|^2\le(4\pi^2/L^2)|\dot\alpha|^2$ almost everywhere. Neutral frequencies have zero derivative.

There are at most $8m$ spatial labels in shell $m$. The two charged branches and two real spatial components give at most $32m$ charged real oscillator coordinates. Applying the lower half of (13) to each coordinate and using (14) bounds that shell's total exponent by
$$
32m\,\frac{4\pi^2/L^2}{16(2m/L)^3}
\int_0^T|\dot\alpha|^2\,dt
=\frac{\pi^2L}{m^2}\int_0^T|\dot\alpha|^2\,dt.
$$
The neutral coordinates contribute a factor at least one. Finally
$$
\sum_{m=2}^{\infty}\frac1{m^2}
\le\sum_{m=2}^{\infty}\frac1{m(m-1)}=1
$$
proves (3). The estimates are unaffected by missing labels at an even-cutoff boundary or by the empty hard set.

For the upper bound include all three branches and both spatial components, at most $48m$ real coordinates per shell. The weaker consequence $\mu_{n,\sigma}\ge m/L$ of (14) is enough. With $q_T=e^{-T/L}$,
$$
\log Q_N[\alpha]
\le\sum_{m\ge2}48m[-\log(1-q_T^m)]
\le\frac{48q_T}{(1-q_T)^3}.
\tag{15}
$$
At $T\ge12L$, $q_T<1/4096$, and the last expression is less than
$$
B=\frac{48\cdot4096^2}{4095^3}<\frac1{64}.
$$
The exact cross-multiplied difference is
$4095^3-64\cdot48\cdot4096^2=17129549823>0$.
Since $e^B\le(1-B)^{-1}<64/63$, (4) follows. This reuses the already proved shell majorant algebra, not an execution of the old control program.

## 5. What an averaged statement would require

Suppose a separately constructed reference measure $\nu_{N,T}$ on the stipulated periodic paths gives the exact positive factorization
$$
Z_N(T)=Z^{\rm ref}_N(T)\,\mathbb E_{\nu_{N,T}}Q_N[\alpha].
\tag{16}
$$
Define $\mathcal A_T(\alpha)=L\int_0^T|\dot\alpha|^2dt$ on $H^1$ paths, and set it to infinity elsewhere. If the factor $Q_N$ is defined and nonnegative on the larger path space, (3) gives
$$
\mathbb E Q_N\ge
\mathbb E\exp[-\pi^2\mathcal A_T].
\tag{17}
$$
A positive cutoff-uniform lower bound on the right is a sufficient additional hypothesis. A stronger sufficient condition is a cutoff-uniform first-moment bound on $\mathcal A_T$ for a measure supported on $H^1$, by Jensen. No such condition for the actual physical measure is proved here.

For a reference supported on this class, (4) also gives $\mathbb E Q_N<64/63$ at $T\ge12L$. If the exact factorizations (16) at $T$ and $2T$ use one physical action and $\mathbb E Q_N$ at $2T$ is bounded below by $d_{2T}>0$, then only the following conditional conclusion is available:
$$
\frac{Z_N(T)^2}{Z_N(2T)}
\le\frac{Z_N^{\rm ref}(T)^2}{Z_N^{\rm ref}(2T)}
\frac{(64/63)^2}{d_{2T}}.
\tag{18}
$$
The common-action, common-sector and physical-trace identifications in (16) are not generated by the Gaussian estimate.

The earlier discontinuous two-segment path has infinite $H^1$ energy, so its vanishing switched trace does not contradict (3). Conversely, regularity cannot be assumed merely because a background is integrated over. An $H^1$ path has zero quadratic variation along refining partitions: Cauchy–Schwarz bounds the sum of squared increments by the maximal interval length times $\int|\dot\alpha|^2$. Thus a path law with nonzero quadratic variation cannot be covered by an assertion of almost-sure $H^1$ regularity. The physical path law and any needed treatment of rough paths remain separate obligations.

## 6. Provenance and current boundary

The fixed-mode setup and jumping-path obstruction come from [PR61 at 5e09c07b](https://github.com/KirtusJ/Millennium-Prize-Problems/tree/5e09c07b9bfc7ebdc3f7c7f0e479f869d7b8c849/yang-mills/joint-refinement/temporal-score-covariance/thermal-comparison/flat-background). Equations (5)–(18) are derived here. The heat-kernel argument is explicit so its ordering and trace normalization are checkable without importing a real-time propagator formula.

Independent internal challenges of the Riccati equation, kernel convention and shell constants are recorded in the companion audit files. These are same-model-family reviews. The proof does not establish a cutoff-uniform estimate for the physical Yang–Mills dynamics, a QED fermionic temporal trace, a gap, or a Millennium solution.
