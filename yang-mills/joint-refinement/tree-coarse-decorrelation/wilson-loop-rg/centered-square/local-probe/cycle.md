# Two nonabelian checks of the sign and amplitude observations

## A blind amplitude channel in the electric vacuum

Turn off the spatial action and keep a positive electric coupling. The physical transfer is a product of central convolutions restricted to gauge invariants. Its vacuum is the constant function in spatial product Haar measure. The simple defining trace of a loop of $p$ distinct links is a transfer eigenfunction with ratio $d=r_1^p$, $r_1=I_2(\beta_t)/I_1(\beta_t)>0$. Consequently $\mathbb E[Q_j\mid\text{entrance}]=d^j Q_0$ in this vacuum and $C_{2j}=d^{2j}/4$.

For an $m\times m$ square in the $xy$ plane take spatial periods in $x,y$ divisible by $2m$. Multiply each $x$-directed link with $x=0\bmod m$ by the central sign $(-1)^{\lfloor y/m\rfloor}$ and leave the other links as they are. On each horizontal side of a translated square precisely one link is selected. The signs on its two horizontal sides are opposite, including across the periodic boundary. Every translated holonomy changes sign. The additional sign on a connector cancels in its adjoint action. Spatial product Haar measure is invariant. Thus $B$ and every function of it, including the smooth tilt, are orthogonal after centering to $Q_0$ and hence to $Q_j$. The magnetic Wilson action changes under this transformation.

The trace sign supplies a response at every finite regulator. The Haar density of $q=Q_0$ is $2\sqrt{1-q^2}/\pi$, so $\mathbb E q^2=1/4$ and $\mathbb E|q|=4/(3\pi)$. Projection onto its sign captures the fraction $64/(9\pi^2)$ of $C_{2j}$ independently of $p,j$ and $\beta_t>0$. At fixed $\beta_t$ and growing $p,j$, the absolute norm $d^{2j}/4$ can still tend to zero. The [grid replay](probe_replay.py) checks the simultaneous center flip on every planar translate at six sizes, including even square sides.

## A spatial cycle with a magnetic Wilson plaquette

On a spatial graph consisting of one square with four distinct edges and one magnetic face, the physical space reduces to class functions of the single holonomy. With only this square in the observation, $B=1-q^2$ up to an irrelevant positive factor. The four cells at trace threshold zero are cut by $0$ and $\pm\sqrt{\mathbb E_{\rm vac}q^2}$. This graph tests the nonlinear observations in the presence of a spatial action. It has a different spatial graph and different plaquette incidence from the four-dimensional periodic Wilson lattice.

The table gives **vacuum** enclosures with outward rounding. The lag $j$ is the number of time steps from the entrance to the insertion, and the mirror separation is $2j$. The tilt shift is in bare single-cycle units. The last column is the fraction of $C_{2j}$ recovered by projection onto the four cells.

| Electric and magnetic coupling | $j$ | Tilted mean minus original mean | Four-cell fraction |
|---|---:|---:|---:|
| 3.196581051 | 1 | 0.00243981–0.00243982 | 0.77373585–0.77373586 |
| 3.196581051 | 2 | 0.00009433–0.00009434 | 0.77376960–0.77376970 |
| 3.493705679 | 1 | 0.00238565–0.00238566 | 0.74364660–0.74364661 |
| 3.493705679 | 2 | 0.00009392–0.00009393 | 0.74361327–0.74361340 |

Both temperatures in the table use the same four-link graph. In the electric control at $\beta_t=3.196581051,\ \beta_s=0$, the smooth tilt shift is exactly zero by symmetry and the four-cell fraction is between 0.92272448 and 0.92272449. At the two equal couplings the sign alone gives fractions between 0.3365 and 0.3956 in the four tests. [Full rational intervals](checks.json)

### How the vacuum enclosures were obtained

Use the orthonormal characters $U_n(\cos\theta)=\sin((n+1)\theta)/\sin\theta$ under class Haar. After normalization by the scalar $Z_s=\int e^{s q}\,dH(q)$, the physical transfer at electric coupling $b$ and magnetic coupling $s$ is
$$
 T=\sum_{n\ge0}d_n|\varphi_n\rangle\langle\varphi_n|,\qquad
 \varphi_n=e^{s q/2}U_n/\sqrt{Z_s},\qquad d_n=(I_{n+1}(b)/I_1(b))^4.
$$
The four-link power follows by successive independent central convolutions. The rank-one $n=0$ term is a unit projector. Thus $\lambda_0\ge1$. We keep $0\le n\le10$. Since $|U_n|\le n+1$, the discarded trace is at most $\epsilon=\sum_{n>10}(n+1)^2d_n$. The Bessel series bounds $I_{n+1}/I_1$ by $2(b/2)^n/(n+1)!$ in this tail at both couplings. The program bounds the remaining sum by twice its first envelope term. In all three cases it verifies $\operatorname{Tr}(T)-1<0.3$, so $\lambda_1/\lambda_0<0.3$ and $\|T\|_1<1.3$. [Positive Bessel series](https://dlmf.nist.gov/10.25.E2) · [Transfer normalization](../fixed-cutoff.md)

For $D=\operatorname{diag}(d_n)$ and $G_F(i,j)=\int \varphi_i F\varphi_j\,dH$ write $B_F=DG_F$, $B_1=DG_1$. With period $M=32$ the truncated pair numerator is $\operatorname{Tr}(B_1^{M-h-1}B_F B_1^{h-1}B_G)$ for $1\le h\le4$, and the denominator is $\operatorname{Tr}(B_1^M)$. For marks of norm at most one, replacing the full transfer by the truncation in the normalized trace costs at most $2M(1.3)^{M-1}\epsilon$. Telescope the $M$ factors in trace norm; both denominators are at least one and the normalized truncated pair has magnitude at most one by trace Hölder. For the full thermal-to-vacuum comparison, the excited part of the long power $T^{M-h}$, relative to $\lambda_0^{M-h}$, has trace at most $1.3(0.3)^{M-h-1}$. Including the denominator error gives a further $1.3[(0.3)^{M-h-1}+(0.3)^{M-1}]$. The same bound with $h=0$ applies to a one-point mean. Multiply by the appropriate mark norms for rescaled tilts. Form centered products and ratios only after these absolute errors have been included.

The [certificate](cycle_certificate.py) encloses the character entries using $\mathbb E_H|q|^{k+2}=(k+1)\mathbb E_H|q|^k/(k+4)$, the positive Bessel series and outward interval arithmetic. For the four cells it first encloses $\mathbb E_{\rm vac}q^2$. On the inner sign intervals it integrates the Taylor polynomials for the exponential and square-root weight. The omitted tails and the displacement of the two endpoints have explicit absolute bounds. The smooth tilt can be scaled to $e^{kq^2}$ with $k=1/[2(1-\mathbb E_{\rm vac}q^2)]$. A positive Taylor expansion in $q^2$ encloses its marks. The vacuum variance and the signed covariance are enclosed before division. A separate [angular quadrature](probe_replay.py) splits the intervals at the two amplitude thresholds and zero, diagonalizes the transfer in the configuration basis and agrees with all six four-cell enclosures and tilt shifts.
