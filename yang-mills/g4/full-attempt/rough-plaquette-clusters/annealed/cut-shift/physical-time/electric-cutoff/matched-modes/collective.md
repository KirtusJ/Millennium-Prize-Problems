# A local Gaussian evolution with a collective slow mode

Consider an auxiliary real Gaussian field on the periodic unit three-torus with $N^3$ sites and independent standard normal coordinates in its vacuum law. Let the physical-time Ornstein–Uhlenbeck generator on linear observations be $h=N^{-1}I+N^2 L$, where $L$ is the positive nearest-neighbour combinatorial Laplacian. Drift $-h x$ and noise covariance $2h$ per unit time give a local, reversible process with precisely that vacuum. At a fixed positive physical time $t$ its transfer is the second quantization of $D=e^{-th}$ by the Gaussian Mehler formula. [Second quantization](https://arxiv.org/abs/math-ph/0509057)

Forget any set of $m$ coordinates and use exact vacuum conditional expectation onto the others. On the first chaos this is the coordinate projection $P$ with $Q=I-P$. By positivity, cyclicity for the trace, and translation invariance,
$$
 \|QD(I-D^2)^{-1/2}\|^2 \le \operatorname{Tr}\, Q D^2(I-D^2)^{-1}
 = \frac{m}{N^3}\sum_{n}\frac{1}{\exp[2t(N^{-1}+N^2\lambda_n)]-1}
 \le C_t\,m/N^2 .
$$
The zero Fourier index contributes at most $N/(2t)$. For every other centered Fourier index $n$, the elementary sine chord bound gives $N^2\lambda_n\ge16|n|^2$, so those terms have bounded total. The tensor estimate in [the Maxwell comparison](maxwell-transfer.md) now bounds the **squared full-space** transfer loss $\|(I-\Gamma(P))\Gamma(D)\|^2$ by the same $C_t m/N^2$. This concerns arbitrary nonlinear square-integrable functions and every choice of $m$ sites.

Nevertheless the unit constant Fourier mode has energy $1/N$ in physical units, and squared retained-vacuum overlap zero when the whole set of these coordinates is discarded. Its transfer norm tends to one. Independent coarse degrees of freedom may be adjoined without changing this example. Thus local reversible dynamics, exact vacuum matching, and even uniform estimates for every logarithmic family of discarded sites do not suffice to add the errors over the whole new lattice. This is a reference model for the inference in [the Wilson estimate](local.md). Its stationary action and drift differ from Yang–Mills. [Computational check](maxwell_check.py)
