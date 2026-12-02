# Relative decay at two physical periods in the compact rotor model

Use the [same finite-cutoff Hamiltonian](../rotor.md) at every period, with fixed inertia $I$, spatial side $L$, $\alpha=(1+\sin\theta)/4$, continuous canonical time and instantaneous oscillator subtraction. Write $Z_N(t)=\operatorname{Tr}\exp(-tH_N)$ and $E_N=\min\operatorname{spec}H_N$. The results also apply in the shared residual Cartan charge-zero sector with its own ground energy. All constants can depend on fixed $I,L$, and a time interval is kept fixed when passing to large $N$.

**Result.** For every fixed $t>0$,
$$
 \log Z_N(t)=-tE_N+O(E_N^{2/3}),\qquad
 E_N\longrightarrow\infty,\qquad E_N=O(\sqrt{1+\log N}).
$$
In particular $\log Z_N(2T)/\log Z_N(T)\to2$. Writing $\Gamma_N(T)=Z_N(T)^2/Z_N(2T)$, for all sufficiently large cutoffs
$$
 \coth(2\pi T/L)\ \le\ \Gamma_N(T)\
 \le \exp[C_T(1+\log N)^{1/3}].
$$
Thus the common leading free energy cancels in the inverse purity. Its boundedness, limit, and comparison to two remain open for this rotor. The upper bound concerns its possible growth. It does not identify a finite limiting factor.

## A heat bound uniform down to short times

The diagonal Feynman–Kac representation conditions on a free rotor bridge and integrates each hard oscillator exactly. At every $s>0$ its periodic width is at least its minimum frequency $2m/L$ on spatial shell $m\ge2$. The nonnegative vacuum loss and the thermal denominator from [the periodic kernel](../global.md) give
$$
 Z_N(s)\le \left(\sum_{r\in\mathbb Z}e^{-sr^2/(2I)}\right)
       \prod_{m\ge2}(1-e^{-2ms/L})^{-48m}.
$$
The projected trace is at most the full trace by spectral positivity. The rotor factor is at most $1+\sqrt{2\pi I/s}$ by the integral comparison. For $a=2s/L$, expanding the logarithm and summing positive terms gives
$$
 \sum_{m\ge1}m[-\log(1-e^{-am})]
 =\sum_{k\ge1}\frac1{4k\sinh^2(ak/2)}
 \le \frac{\zeta(3)}{a^2}.
$$
Consequently $\log Z_N(s)\le C/s^2$ for $0<s\le1$. This short-time bound follows at each cutoff before choosing $s=s_N$. Positive-frequency periodic determinant formulas and B4’s proof fix the time ordering. [Kleinert and Chervyakov](https://arxiv.org/abs/quant-ph/9803016) · [B4’s one-mode kernel](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/bfbbc4f526acd61dc1bf9bee425de3a788b9e464/yang-mills/joint-refinement/temporal-score-covariance/thermal-comparison/regular-paths/regular-path-gaussian.md)

Previously $Z_N(12L)\to0$ from the almost-sure $H^{1/2}$ obstruction for the Brownian rotor, so $E_N\to\infty$ in both stated spaces. Define the excitation trace $A_N(t)=e^{tE_N}Z_N(t)$. It is at least one and is decreasing in time term by term. For $0<s\le\min(1,t)$,
$$
 0\le\log A_N(t)\le sE_N+C/s^2 .
$$
Choosing $s=(2C/E_N)^{1/3}$ for large $N$ proves the log asymptotic, uniformly on compact positive time intervals. It gives $0\le\log\Gamma_N(T)=2\log A_N(T)-\log A_N(2T)\le C E_N^{2/3}$. The lower bound zero here is the positive spectral expansion of $Z_N(T)^2-Z_N(2T)$. A finer lower bound is available because the neutral oscillators factor exactly from the rotor and the charged coordinates. Each neutral mode of frequency $\omega$ contributes $\coth(T\omega/2)$ to $\Gamma_N$, and the remaining subsystem has inverse purity at least one. For $N>4$ take one real neutral coordinate at $n=(2,0)$. Its frequency is $(2N/L)\sin(2\pi/N)\le 4\pi/L$. The same neutral tensor factor is present after the common Cartan projection. Indeed a neutral frequency has no dependence on the rotor angle; its coordinate has no coupling to any other coordinate in the displayed Hamiltonian, and Cartan acts trivially on it. [Finite projected tensor-factor check](rotor_check.py) In fact the whole neutral factor has a finite limiting product by the thermal shell bound.

## A variational bound on the divergent energy

For each $\theta$ use the product $\Omega_\theta$ of normalized real ground Gaussians of the actual hard oscillators. The potential and all hard kinetic terms together have zero expectation at each fixed angle by the stipulated subtraction. The function $\Omega_\theta$ is invariant under the residual Cartan rotation, since it acts on equal-frequency pairs. Both the full and projected spaces admit the normalized trial $\psi(\theta)\Omega_\theta$. For one frequency, differentiating $(\omega/\pi)^{1/4}e^{-\omega x^2/2}$ gives the squared derivative norm $(\partial_\theta\log\omega)^2/8$; its inner product with the original normalized real state is zero. Norms add for the product. The Rayleigh quotient is exactly
$$
 \frac1{2I}\int\left[|\psi'|^2+
   \frac{|\psi|^2}8\sum_r(\partial_\theta\log\omega_r)^2\right]d\theta .
$$
The neutral terms vanish. On shell $m$, $|\partial_\alpha\omega|\le2\pi/L$, $\omega\ge2m/L$, and there are at most $32m$ charged coordinates. Thus the summed metric is at most $C(1+\log N)|f'(\theta)|^2$. Use a fixed normalized smooth bump scaled to width $w=(1+\log N)^{-1/4}$ near $\theta=\pi/2$. There $|f'|\le w/4$, so the kinetic and metric terms are at most $C[w^{-2}+(1+\log N)w^2]$. This proves the stated energy upper bound by the variational principle. It is not a matching rate for the energy divergence.

## Why the logarithmic ratio does not decide inverse purity

Consider finite-dimensional comparison Hamiltonians with a unique level $E$ and $M_E$ levels at $E+1/E$. For fixed $t>0$ their inverse purity is asymptotic to $1+M_E$ as $E\to\infty$. Both fixed $M_E$ and $M_E=\lfloor\exp(E^{2/3})\rfloor$ obey a uniform short-time heat bound of the form above: $\log Z(s)\le \log 2+E^{2/3}-sE\le C/s^2$ for $0<s\le1$, by optimizing over $E\ge1$. Both have log decay ratio two. This is a spectral control for the information content of the comparison. For the specific rotor, a uniform bound on the number and heat weight of excitations within a fixed energy above $E_N$ would give new information. A physical Wilson or QED application still requires its own transfer, global modes and subtraction.
