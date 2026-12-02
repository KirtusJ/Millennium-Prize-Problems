# Sharp response of an entire Maxwell curvature slice at physical separation

Use the [periodic three-colour Maxwell comparison](../../maxwell.md) and [the original one-face source](../../witness.md) with unit strength and averaged unit colour, the finite torus $P\times N^3$, spatial width $\ell$, source time zero and later observation time $k$. The observed variables are **all spatial curvatures on this one slice**. They carry no spatially constant curl on this zero-harmonic-flux ensemble. Flat spatial potentials, global flux insertions and temporal curvatures would define other observations. The oriented outward sheet is at time $-1$. Assume $0<k<(P-1)/2$ in the limits below.

**Finite-regulator optimum.** Set $p_i=2\pi n_i/N$ in principal radians, $\lambda_i=4\sin^2(p_i/2)$, $\lambda=\sum_i\lambda_i$, $\lambda_\perp=\lambda_2+\lambda_3$, and $\omega=2\operatorname{arsinh}(\sqrt\lambda/2)$. With $\widehat S$ the unnormalized transform of the original spatial wave, define
$$
 h=\frac1{N^3}\sum_{p\ne0}|\widehat S(p)|^2\frac{\lambda_\perp}{\lambda}
        \frac{[g_p(k)-g_p(k+1)]^2}{g_p(0)},\qquad
 g_p(s)=\frac{e^{-\omega s}+e^{-\omega(P-s)}}{2\sinh\omega(1-e^{-\omega P})}.
$$
Over all square-integrable functions of that slice with positive baseline variance, the exact maximum absolute standardized mean shift is
$$
 d_{\rm opt}=\sqrt{\sinh(h)/h-1}.
$$
For $h=0$ the value is zero by continuity. A colour-singlet quadratic readout already attains $h/\sqrt6$, asymptotically optimal for $h\to0$.

In one colour the covariance at a nonzero mode is $C_p=g_p(0)D_pD_p^*$, where $D_p$ is the spatial curl. The one-face mean is $w_p=D_p e_1\,\widehat S(p)[g_p(k)-g_p(k+1)]$. Indeed the full exact sheet at time zero has no spatial insertion at $k$. The omitted outward temporal sheet correlates with the spatial curl through $A_1(0)-A_1(-1)$; the $A_0$ component drops. The covariance has the two-dimensional range of $D_p$ and the mean belongs to it. On that range the pseudoinverse gives $\langle w,C^+w\rangle=h$, since $D_p^*(D_pD_p^*)^+D_p$ projects onto the spatial transverse subspace and its $11$ entry is $\lambda_\perp/\lambda$. Parseval uses all modes with $N^{-3}$ and the reality pairing. At $p=0$ spatial curl vanishes identically. The sign and offset can also be checked by inverting the full real four-dimensional lattice Laplacian. [Independent real-space check](maxwell_check.py)

The matched projections $Y_i=\langle C^+w,X_i\rangle$ for the three observed curl vectors have independent baseline laws $N(0,h)$. For fixed source direction $u$ the likelihood is $\exp(u\cdot Y-h/2)$. The one-face normalization is rotationally invariant, so the averaged likelihood $L$ integrates this expression over the uniform sphere. Under baseline measure $\mathbb E L^2=\mathbb E_{u,v}e^{hu\cdot v}=\sinh(h)/h$. Cauchy–Schwarz gives the optimum, attained by $L-1$ for $h>0$. The statistic $|Y|^2$ has mean shift $h^2$ and original standard deviation $\sqrt6\,h$. Both readouts are invariant under global colour rotations. This is a calculation for the full normalized exponential tilt.

## Shrinking the physical source while keeping a positive time lag

Put $A_\ell=\widehat S(0)=2\cot^2(\pi/(2\ell))$. For $\ell/N\to0$, $k/N\to s>0$ and $P/N\to p_0>2s$ finite, one has
$$
 \frac{N^4 h}{A_\ell^2}\longrightarrow
 \sum_{n\in\mathbb Z^3\setminus\{0\}}
 \left(1-\frac{n_1^2}{|n|^2}\right)
 \frac{Q}{2}\frac{(e^{-sQ}-e^{-(p_0-s)Q})^2}{1-e^{-2p_0Q}},
 \qquad Q=2\pi|n|.
$$
The sum is finite and positive. In particular **every** standardized single-curvature-slice test goes to zero, even when chosen separately and optimally on each mesh. This also bounds the local squares in this free model, with their own standard deviations. It explains why extrapolating a fixed-aspect positive result to fixed physical time can fail even after changing the readout.

For a proof, positivity of the real source profile gives $|\widehat S|\le A_\ell$ and $\widehat S/A_\ell\to1$ at each fixed Fourier label when $\ell/N\to0$. The factor following the transverse projector is exactly
$$
 \frac{(1-e^{-\omega})^2}{2\sinh\omega}
 \frac{(e^{-k\omega}-e^{-(P-k-1)\omega})^2}{1-e^{-2P\omega}} .
$$
On principal modes $c|n|/N\le\omega\le C|n|/N$. Thus after multiplication by $N$ this factor is bounded by $C|n|e^{-c'|n|}$, uniformly for large $N$ and nonzero $n$. Its pointwise limit is the expression in the sum. This supplies domination for the changing grids. [Heat kernels on discrete tori](https://arxiv.org/abs/0806.2014)

## Keep the physical source width and take the large-box limit

Take $a\ell\to\rho>0$, $ak\to t>0$, $aN\to L>\rho$, $aP\to T>2t$. Define $s_\rho=(2/\rho)\mathbf1_{[0,\rho]}(x_1)\prod_{i=2,3}\sin(\pi x_i/\rho)\mathbf1_{[0,\rho]}(x_i)$ and its unnormalized continuum transform $\widehat s_\rho$. At each fixed physical momentum $\xi=2\pi n/L$, $a^2\widehat S\to\widehat s_\rho(\xi)$ by Riemann sums. The same dominated-mode argument gives a finite-box limit with measure $L^{-3}\sum_{n\ne0}$, factor $|\widehat s_\rho(\xi)|^2(1-\xi_1^2/|\xi|^2)|\xi|/2$, and time factor $(e^{-t|\xi|}-e^{-(T-t)|\xi|})^2/(1-e^{-2T|\xi|})$. Now send $T\to\infty$ at fixed $L$, then $L\to\infty$. The first passage is dominated by exponential decay at fixed $t$; the second is an integrable Riemann sum (the integrand extends continuously by zero at the origin and the exponential controls its tails). The result is
$$
 h_\infty=\int_{\mathbb R^3}\frac{d^3\xi}{(2\pi)^3}
 |\widehat s_\rho(\xi)|^2(1-\widehat\xi_1^2)\,\frac{|\xi|}{2}e^{-2t|\xi|}>0.
$$
Positivity follows on a small open cone with transverse momenta because $\widehat s_\rho(0)=8\rho^2/\pi^2$. There is no colour gauge string in this Gaussian observation.

There is a quantitative long-time calibration in infinite volume. The probability density $s_\rho/\widehat s_\rho(0)$ is a product with coordinate variances $\rho^2/12,\rho^2(1/4-2/\pi^2),\rho^2(1/4-2/\pi^2)$. Using $1-\cos v\le v^2/2$ with two independent samples gives $1-|\widehat s_\rho(\xi)/\widehat s_\rho(0)|^2\le\rho^2|\xi|^2/12$. Angular integration of the transverse multiplier gives mean $2/3$. The ratio of the radial fifth and third moments against $e^{-2tr}$ is $5/t^2$. Consequently
$$
 \max(0,1-5\rho^2/(12t^2))\frac4{\pi^6}(\rho/t)^4
 \ \le h_\infty\le\ \frac4{\pi^6}(\rho/t)^4 .
$$
The optimum therefore behaves as $4(\rho/t)^4/(\sqrt6\,\pi^6)$ at long time. A positive response at each fixed physical lag coexists with this power law in the massless comparison. This ordering puts infinite spatial volume before the long-time limit; at fixed $L$ there is a lowest nonzero spatial momentum.
