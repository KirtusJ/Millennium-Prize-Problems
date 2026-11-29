# A four-dimensional Gaussian limit on an explicit growing Wilson window

For the isotropic $SU(2)$ vacuum above put $M=\lfloor\min(N/1000,\beta^{1/7})\rfloor$. Take any observation scale $L\to\infty$ with $L^4=o(M^{1/6})$. In lattice units this window grows. In original physical units it shrinks on the logarithmic refinement trajectory $a\asymp N^{-1}$, $\beta=O(\log N)$. In the common root frame define the random distribution on the zoomed coordinates $x/L$ by
$$
 {\cal F}_L(f)=L^{-2}\sum_{x,\mu<\nu}
             f_{\mu\nu}(x/L)\cdot\sqrt{\beta}\operatorname{Im} H_{x,\mu\nu}.
 \tag{1}
$$
For each compact smooth real colour two-form $f$, these random variables jointly converge to the continuum free Maxwell curvatures of three independent colours on $\mathbb R^4$. Their covariance is orthogonal projection onto the exact two-forms, with symbol given by projection onto $\xi\wedge\mathbb C^4$ for $\xi\ne0$. The laws are tight locally in negative Sobolev spaces of order strictly below $-2$. Common rotations at the root preserve their laws; invariant combinations are actual Wilson observables. This establishes short-distance statistics on this specified zoom. At an observation scale of fixed original physical diameter the estimates below cease to be small.

### A quantitative replacement for the missing constant mode

Use the lazy lattice averaging operator $P=I-\Delta/16$ on test forms from [the trial estimate](trial.md). Write $n=\lfloor M^{1/6}\rfloor$. For a face at $x$ choose a site reflection in one of its two normal-reversing coordinate directions, on a plane $n+2$ lattice spacings away. Let $\delta_x$ denote the positive unit face of that orientation. The nonnegative test $P^n\delta_x$ is entirely on the positive side. Its reflection is the negative of the corresponding test at the positive face anchored at $x'$ on the other side, with the one-site rebasing offset, so $|x-x'|_1\le 2n+6$. Root on the plane. Choose paths of length $O(n)$ to the positive marks in that half; take their mirror paths extended by the requisite face edge on the other side. For the resulting common-frame vectors $A,A'$ in *positive* orientation, site reflection yields $\mathbb E[A\cdot A']\le0$. Therefore $\mathbb E|A|^2\le\mathbb E|A-A'|^2$. This inequality uses a single reflected half-observation whose components are open-colour observables with a fixed mirror root. It does not require that individual coloured fields be physical states.

Put $h=P^n(\delta_x-\delta_{x'})$ in one colour. Then $\|h\|_1\le2$, $\|P^M h\|_1\le Cn/\sqrt M$ by telescoping the unit translation estimate of the trial, and $\|h\|_2\le C/n$. For the latter use Plancherel and $0\le1-\lambda_4(p)/16\le e^{-c|p|^2}$ in the principal Fourier zone, where $\lambda_4$ is the four-dimensional Laplacian symbol. Constants may absorb small $M$. Apply the test-form decomposition from the trial at walk length $M$:
$$
 h=d b+d^*dg+P^M h,\qquad g=\tfrac1{16}\sum_{j<M}P^j h,\quad b=d^*g .
$$
The $\ell^1$ costs of $b,dg$ are $O(M)$. In the integration by parts for $F(db)$ use the linear test $\Phi=F(h)$, whose moments and derivative coefficient norm are bounded since $\|h\|_1\le2$. The common-frame cube and Haar-variation errors are $O(M^3/\sqrt\beta)$, as in the trial. Replacing the mirror paths by other fixed paths in this calculation costs at most $O(M^2/\sqrt\beta)$ in $L^2$ for the whole weighted sum. All intermediate paths fit in an embedded box of diameter $O(M)$; using coordinate-ordered paths with local edge detours suffices. Since $db=\Pi(I-P^M)h$, $\langle db,h\rangle\le\|h\|_2^2$. Cauchy–Schwarz controls the remaining term $F(P^M h)F(h)$ by $Cn/\sqrt M$. Hence
$$
 \mathbb E|A|^2\le C[n^{-2}+n/\sqrt M+M^3/\sqrt\beta]\le C M^{-1/3}.
 \tag{2}
$$
Sum over the three colour components here. To express the estimate at the observation root, move all paths by **one common transport** first. Its random adjoint action preserves the vector norm. Comparing the resulting paths individually with the chosen ones for (1) costs $O(M^2/\sqrt\beta)$ in $L^2$, since the weights sum to one. This gives $\|F(P^n\delta_x)\|_2\le C M^{-1/6}$ in that frame uniformly for original marks in a box of diameter $O(M)$ around the root (for instance radius $M$). All constants in (2) are independent of the path count. The previous single-edge proof bounds errors with their coefficient $\ell^1$ norms.

### Characteristic functions on the growing support

Let $f_0$ be any real, finite coloured lattice test in that box, $B=\|f_0\|_1$. Apply the decomposition at walk length $n$ to a single face $\delta_x$, and test its Wilson identity against $\Phi=\exp(it F(f_0))$. The term $F(P^n\delta_x)$ costs $C M^{-1/6}$ by (2). The Bianchi remainder costs $C n M^2/\sqrt\beta$ since $|\Phi|\le1$. The Haar-variation error for the score costs the same, and the derivative of the test costs an additional factor $|t|B$. Finally $\|db-\Pi\delta_x\|_2=\|\Pi P^n\delta_x\|_2\le C/n$. Thus
$$
 \left|\mathbb E[F(f_0)e^{itF(f_0)}]
       -it\langle\Pi f_0,f_0\rangle\mathbb E e^{itF(f_0)}\right|
 \le C (1+|t|)(B+B^2) M^{-1/6}.                                   \tag{3}
$$
Here $nM^2/\sqrt\beta\le M^{-1/6}$ by the choice of $M$. The error was first bounded per input face and summed with its coefficient. For a linear test $F(f_0)$ in place of $\Phi$, the same proof gives
$|\mathbb E F(f_0)^2-\langle\Pi f_0,f_0\rangle|\le C B^2 M^{-1/6}$; its $L^2$ norm in the residual pairing is at most $C B$ by the original one-face pressure moment. Means are zero by colour symmetry.

For (1), $f_0(x)=L^{-2}f(x/L)$, so $B\le C_f L^2$ and $\|f_0\|_2\le C_f$. Integrate (3) as a first-order differential equation for the characteristic function. On any bounded $t$ interval its distance from $\exp(-t^2\langle\Pi f_0,f_0\rangle/2)$ tends to zero. The integrating factor can equivalently be written as a decaying Gaussian propagator from the error time to $|t|$, so the estimate holds also for other tests with bounded variance. Finite linear combinations give joint characteristic functions. By Fourier rescaling, $\langle\Pi f_0,f_0\rangle$ tends to the continuum Maxwell covariance: the discrete symbol at $\xi/L$ tends to the continuum one at $\xi\ne0$, its norm is at most one, and Fourier aliases of each compact smooth test have rapidly decaying tails by Poisson summation. This uses the spacetime sum, including its $L^{-2}$ normalization for a curvature of scaling dimension two.

For local tightness multiply the atomic field in (1) by a smooth compact cutoff on a larger cube and use the Fourier basis of the enclosing continuous torus. Cutoff Fourier tests of arbitrary frequency have bounded supremum and fixed support, so their sampled coefficient norms obey the same $O(L^2)$ and $O(1)$ bounds in $\ell^1$ and $\ell^2$ respectively. The variance estimate above is uniform in the Fourier index. It bounds the expected squared $H^{-s}$ norm for every $s>2$ by summing $(1+|j|^2)^{-s}$. Compact embedding into $H^{-s'}$ for $s'>s$ and a countable exhaustion of cubes give distributional tightness. Together with the characteristic functions this identifies the limit. The coordinates are root-framed curvatures; this does not construct a continuum measure on interacting gauge orbits at the target length. [Related 3D state-space work](https://arxiv.org/abs/2111.12813) · [A different weak-coupling limit with a Higgs field](https://arxiv.org/abs/2401.10507) · [Pure abelian continuum comparison](https://mathweb.ucsd.edu/~bdriver/DRIVER/Papers/Drivers_Papers/A1-U%281%29_4-Lattice.pdf)
