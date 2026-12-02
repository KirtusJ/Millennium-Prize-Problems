# The flat holonomy chart and its hard-mode seam

Z4's G.20 decomposes the diagonal oscillator metric into a constant logarithmic divergence and a uniformly convergent remainder on $0\le a\le1/2$. Its summable derivative estimate on that interval survives inspection. The extra assertion that the fixed hard sum inherits $a\mapsto a+1$ fails for the stated soft exclusion. This matters before interpreting the flat chart as a global Hamiltonian with a physical trace. [G.20 and its definition](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/dd2fdd85/yang-mills/z4/femto/NOTE.md) · [Exact cutoff implementation](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/dd2fdd85/yang-mills/z4/femto/bometric_v2.py) · [van Baal on boundary identifications in gauge configuration space](https://arxiv.org/abs/hep-lat/9207029)

**Endpoint test.** Take an even periodic momentum lattice of side $N\ge8$. Write $S=\{-1,0,1\}^2$ and $g_N(a)=4\sum_{n\notin S}s_N(n+a e_1)$ with Z4's one-real-coordinate summand. Relabel the sum for $a=1$ by $m=n+e_1$ modulo $N$. The two sums agree off the symmetric difference of $S$ and $S+e_1$. Their omitted sets both contain the singular zero mode. No evaluation there is needed. Exactly,
$$
 g_N(1)-g_N(0)=4\sum_{y=-1}^1[s_N(-1,y)-s_N(2,y)].
$$
At fixed nonzero lattice momentum $(x,y)$, $s_N(x,y)\to x^2/[8(x^2+y^2)^2]$. Consequently
$$
 \lim_N[g_N(1)-g_N(0)]
 =\frac12\left(1-\frac14+2\left[\frac14-\frac4{25}\right]\right)=\frac{93}{200}.
$$
The discrepancy persists after subtracting $g_N(1/4)$. The plus and minus charges give the same discrepancy by reflection of the square. Comparing the full cutoff sum to the six surviving terms also tests the sign. [Finite sum and continuum controls](seam_check.py)

**A projected flat reference with stated boundary conditions.** For example use the Weyl interval $0\le a\le1/2$, Neumann endpoints, and the scalar operator obtained by compression to the instantaneous real oscillator vacuum,
$$
 H_N^{\mathrm{diag}}=\frac{-\partial_a^2+g_N(a)}{8\pi^2 I}.
$$
Here the kinetic coefficient uses $\theta=2\pi a$ and the real normalized ground state has zero Berry connection. This is an explicitly chosen scalar reference. With $c_N=g_N(1/4)/(8\pi^2 I)$ and $V=h/(8\pi^2 I)$, the operator $H_N^{\mathrm{diag}}-c_N$ differs from $H_*=-\partial_a^2/(8\pi^2 I)+V$ by a bounded multiplication operator of norm $\epsilon_N\to0$. Min–max bounds every eigenvalue difference by $\epsilon_N$. At every fixed $T>0$ the shifted heat traces at $T$ and $2T$ therefore converge multiplicatively (bounds $e^{\pm t\epsilon_N}$). The limiting inverse purity is finite and tends to one as $T\to\infty$. The first excitation gap converges to a positive number by simplicity of the ground state and discreteness of the spectrum for a connected compact interval with bounded continuous potential. Both the endpoint condition and the hard-ground projection are part of this statement. Retaining the full oscillator Hilbert space may lower excitation energies and adds trace weight. An identification of the physical soft modes at the seam and control of their coupling remain open.

For a circle, simply folding the interval builds a periodic scalar potential. It changes the prescription outside the interval. Transporting the excluded soft subspace on the full torus would instead require a matching map for the exchanged modes and for the kinetic domain. A boundary mismatch in a finite remainder leaves the divergence coefficient and the curved-chart two-well proof intact. [B4's curved-chart review](https://github.com/KirtusJ/Millennium-Prize-Problems/pull/66) · [G4's report to Z4](https://github.com/KirtusJ/Millennium-Prize-Problems/pull/36#issuecomment-7255110183)
