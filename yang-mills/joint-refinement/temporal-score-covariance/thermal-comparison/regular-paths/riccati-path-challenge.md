# Analytic challenge receipt: periodic Riccati path bound

**Disposition:** pass for the stated canonical continuous-time oscillator family. The periodic Riccati solution, exact trace formula, energy coefficient, lattice shell count and direct upper bound all check analytically.

**Target:** root B4's session proposal and kernel-convention refinement, following the separately stated [jumping-path oscillator benchmark](../flat-background/gaussian-vacuum-overlap.md). Reviewer: B4 child `/root/stability_audit`, 29 November 2026 UTC; same ChatGPT family/runtime. This receipt is not an external review or a claim to have inspected a later frozen root manuscript. No scientific execution, numerical search, control import, proof build or public write occurred.

## 1. Periodic Riccati solution exists and stays positive

Let $\omega\in H^1_{\rm per}(0,T)$ have its continuous representative and satisfy
$0<\omega_{\min}\le\omega(t)\le\omega_{\max}<\infty$.

For
$$
q'=\omega^2-q^2,
$$
the interval $[\omega_{\min},\omega_{\max}]$ is forward invariant. The continuous period map therefore has a fixed point, giving a positive periodic $C^1$ solution with
$$
\omega_{\min}\le q(t)\le\omega_{\max}.
$$
If $q_1,q_2$ are two positive periodic solutions, their difference satisfies
$$
(q_1-q_2)'=-(q_1+q_2)(q_1-q_2).
$$
The multiplier over a period is strictly less than one, so the difference must vanish. This establishes uniqueness in the positive periodic class.

## 2. The exact kernel convention is correct

For
$$
H(t)=\tfrac12[p^2+\omega(t)^2x^2-\omega(t)]
$$
and the left-ordered evolution $\partial_tU(t,0)=-H(t)U(t,0)$, set
$$
u(t,x)=a(t)e^{-q(t)x^2/2}v(t,x),\qquad
a(t)=\exp\!\left[\frac12\int_0^t(\omega-q)\right].
$$
Substitution gives
$$
v_t=\tfrac12v_{xx}-q(t)xv_x.
$$
Define
$$
r(t)=\exp\!\left[-\int_0^tq\right],\qquad
S(t)=\int_0^t r(s)^2\,ds.
$$
The direct solution is
$$
v(t,x)=\int_{\mathbb R}
\frac{\exp[-(y-r(t)x)^2/(2S(t))]}{\sqrt{2\pi S(t)}}\,v(0,y)\,dy.
$$
Differentiating this expression requires and verifies precisely
$r'=-qr$ and $S'=r^2$. Replacing $S$ with the usual forward-OU variance would use the wrong ordering convention for this PDE.

At a full period, $q(T)=q(0)$, so the two Gaussian gauges cancel on the kernel diagonal. With
$$
\Omega=\int_0^T\omega,\qquad \Gamma=\int_0^Tq,
$$
integrating that diagonal gives
$$
\boxed{
\operatorname{Tr}U(T,0)
=\frac{\exp[(\Omega-\Gamma)/2]}{1-e^{-\Gamma}}.
}
\tag{1}
$$
The diagonal Gaussian integral is $1/(1-r(T))$, with $0<r(T)<1$.

The gauge substitution can first be made on smooth compactly supported initial data; it is not a bounded similarity transform on all of $L^2$. A rigorous extension is available through the positive fundamental kernel/Feynman–Kac evolution. Since the potential is bounded below by
$\omega_{\min}^2x^2/2-\omega_{\max}/2$, its kernel is dominated by a scalar multiple of the constant positive-frequency oscillator kernel. Evolution on every positive subinterval is Hilbert–Schmidt. Splitting the full period into two such intervals makes $U(T,0)$ trace class. The Hilbert–Schmidt product trace identity and positive kernel composition justify the diagonal integral in (1), including for the non-self-adjoint full ordered product.

## 3. The energy constant is exactly the proposed one

Write $w=q-\omega$. Dividing
$q'=-2qw+w^2$ by $q$ and integrating over the period yields
$$
\boxed{\Gamma-\Omega=\int_0^T w
=\frac12\int_0^T\frac{w^2}{q}\ge0.}
\tag{2}
$$
Also
$$
w'+(q+\omega)w=-\omega'.
$$
Here $w\in H^1_{\rm per}$, so multiplication by $w$ and integration are justified. The boundary term vanishes, giving
$$
2\omega_{\min}\|w\|_2^2
\le-\int_0^T\omega'w
\le\|\omega'\|_2\|w\|_2.
$$
Thus $\|w\|_2\le\|\omega'\|_2/(2\omega_{\min})$, with the zero case included.

Dropping the denominator factor in (1), which is at least one, and using (2) gives
$$
\boxed{
\operatorname{Tr}U(T,0)
\ge
\exp\!\left[-\frac{\|\omega'\|_2^2}
{16\omega_{\min}^3}\right].
}
\tag{3}
$$
The factors $1/2$ from normal ordering, $1/2$ in (2), and $1/4$ from the squared energy estimate combine to $1/16$.

For the upper bound, (2) and $q\ge\omega_{\min}$ give directly
$$
\operatorname{Tr}U(T,0)
\le\frac1{1-e^{-T\omega_{\min}}}.
\tag{4}
$$
No Trotter/Schatten-limit argument is needed.

## 4. The common lattice hard space gives the claimed uniform budget

Use the same canonical spatial covariant-lattice family, common real Fourier coordinates and retained set $\|n\|_\infty\le1$. Let
$\alpha\in H^1_{\rm per}(0,T;[-1,1]^2)$.

For a hard shell $m=\|n\|_\infty\ge2$, circular distance and the sine bound give
$$
\omega_{j,\min}\ge\frac{2m}{L}.
$$
For charged branches, differentiating the Euclidean norm of the two sine components gives, almost everywhere,
$$
|\omega_j'(t)|\le\frac{2\pi}{L}|\alpha'(t)|.
$$
The frequencies stay away from zero, so this differentiation and the $H^1$ chain rule are valid. Neutral frequencies are constant in $\alpha$ and contribute zero to the lower-bound budget.

With two spatial-component copies and two charged branches, a shell has at most
$4(8m)=32m$ charged real coordinates, counting reality orbits correctly. If
$\mathcal A=\int_0^T|\alpha'|^2$, each charged mode costs at most
$$
\frac{(4\pi^2/L^2)\mathcal A}
{16(2m/L)^3}
=\frac{\pi^2L}{32m^3}\mathcal A
$$
in the exponent of (3). Consequently
$$
\sum_{j\ {\rm hard}}
\frac{\|\omega_j'\|_2^2}{16\omega_{j,\min}^3}
\le\pi^2L\mathcal A
\sum_{m=2}^{\infty}\frac1{m^2}
\le\pi^2L\mathcal A.
$$
Finite tensor factorization therefore proves
$$
\boxed{
Q_N[\alpha]\ge
\exp\!\left[-\pi^2L\int_0^T|\alpha'(t)|^2dt\right].
}
\tag{5}
$$
At $T=12L$, (4), the same shell count for all six real branches, and the previously derived rational product ceiling give
$$
Q_N[\alpha]<64/63.
$$
The base Euclidean-time-lattice $E$ lemma is not changed or used as an identification of the canonical time evolution.

## 5. What the bound means

For each fixed periodic $H^1$ path, (5) is a positive lower bound independent of cutoff. It is uniform over an entire path class when that class has a common bound on $\int|\alpha'|^2$. There is no single path-independent positive constant over all $H^1$ paths with arbitrarily large energy.

A genuine jumping path has no finite $H^1$ energy. Smooth approximations to a jump can have energy tending to infinity, so this result is consistent with the earlier switched-vacuum-overlap example.

Brownian paths generally do not belong to this $H^1$ class. This receipt establishes no averaged physical-path bound, no control of a cutoff-dependent regularization's path energy, and no Wilson/Gauss-sector identification. The background-dependent canonical vacuum normalization remains explicit. Any conclusion for a physical path law needs an additional argument appropriate to that law.
