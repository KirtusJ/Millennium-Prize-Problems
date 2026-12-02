# The exact full-spectrum susceptibility at a fixed physical lag

On a finite Wilson lattice let $A=T^k$ be the positive slab transfer at $t=ak$, with normalized vacuum $\Omega$ and ground eigenvalue $\lambda$. Perturb its two ends symmetrically by a static real bounded gauge-invariant observation $F$:
$$
 A(s)=e^{-sF/2}A e^{-sF/2},\qquad p_F(s)=\log\lambda_{\max}(A(s)).
$$
Iteration inserts the source once per slab boundary, keeping the bare Wilson coupling fixed. At finite volume, $A(s)$ depends analytically on $s$ in operator norm near zero. The top eigenvalue is simple and isolated, so its derivatives follow by differentiating the normalized eigenvector equation. Put $r_i=\lambda_i(T)/\lambda_0(T)$ and $F_{i0}=\langle i,F\Omega\rangle$. Then
$$
 p_F'(0)=-\langle\Omega,F\Omega\rangle,\qquad
 p_F''(0)=\sum_{i>0}\frac{1+r_i^k}{1-r_i^k}|F_{i0}|^2 .
$$
Indeed $A'(0)=-(FA+AF)/2$, so the $i$ component of $\Omega'(0)$ is $-(1+r_i^k)F_{i0}/[2(1-r_i^k)]$ for $i>0$. For every small real $s$, $p_F'(s)=-\langle\Omega(s),F\Omega(s)\rangle$. A second differentiation gives the formula, including the factor two from differentiating the bra and ket. This also yields the zero-temperature response formula for one spatial orientation at $k=1$ in the [averaged variance estimate](susceptibility.md).

In particular define $C_{a,L}(t)$ as the supremum of $p_F''(0)/\operatorname{Var}_{\Omega^2}(F)$ over such $F$ with nonzero vacuum variance. On the full physical complement
$$
 C_{a,L}(t)=\frac{1+r_1^k}{1-r_1^k},\qquad
 \Delta_{a,L}=\frac1t\log\frac{C_{a,L}(t)+1}{C_{a,L}(t)-1}
$$
when the top excited transfer ratio is positive. The quotient is a weighted average of the spectral multipliers, proving the upper bound. Centered $F\Omega$ are dense because $\Omega$ is positive and bounded functions are dense in its probability $L^2$. At finite compact cutoff a positive-eigenvalue excited eigenfunction is continuous by the continuous kernel, while $\Omega$ is continuous and strictly positive; taking their ratio even provides a bounded optimizer in a real eigenbasis. The allowed $F$ include extended and winding observables. A uniform ceiling on this normalized susceptibility over every observation, at common physical time, would bound the full regulator gap from below. The single-orientation average established here does not control that supremum.

A direct check uses a compact Wilson field on one open spatial square with periodic time. Tree gauge leaves one $SU(2)$ loop up to conjugation. The kinetic transfer of its four links acts diagonally on spin characters with ratios $(I_{n+1}(\beta)/I_1(\beta))^4$. Multiply this by the square's spatial half-weights at both ends. Class quadrature then checks the exact spectral derivative against finite differences in the spatial coupling and verifies the full normalized ratio using the first excited wavefunction. This is a finite numerical control of the identity. [Compact-square control](susceptibility_check.py) · [Wilson transfer](https://doi.org/10.1007/BF01614090)
