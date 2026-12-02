# Consequence for comparing the source-free transfer across meshes

On an entire subdivided spatial grid let $P$ denote the projection onto **centered** gauge-invariant functions of its straight products of fine links in the stationary Wilson vacuum. Use the centered source-free Hilbert space; $Q=I-P$. Let $N$ be the fine spatial side, $b$ the grid spacing measured in fine links, and $m=3(N/b)^3$ on the periodic cube. Take exact subdivisions with coarse side at least three. The [graph estimate](graph.md) gives
$$
 \|U P\|\le\epsilon=\min(1,C_G\sqrt m\,e^{-c_G (b-2)/\beta})
$$
for $b-2\ge C'_G\beta$. Thus even a grid that becomes dense in physical space loses its whole centered finite-energy overlap if $b/(\beta\log N)\to\infty$. This includes spacings $b=(\log N)^3$ up to subdivision rounding along the logarithmic trajectory. For fixed physical grid mesh this convergence is exponential in $1/(a\beta)$. These are statements about coarse *straight-link products*. The nonlinear coordinate system of the entire fine slice still contains the original states.

At any common physical lag with $k\ge1$ time steps take $T=U^k$. For the spectral subspace $F_\Lambda=\mathbf1_{[0,\Lambda]}(H)$ on the centered space,
$$
 \|P F_\Lambda\|=\|F_\Lambda P\|\le e^{a\Lambda}\epsilon=:\eta .
$$
If $\eta<1$, $Q$ is injective on this entire band. At finite regulator, for every low eigenvalue $r_j(T)$ with energy at most $\Lambda$, the $j$th eigenvalue of the compression onto $Q$ satisfies
$$
 r_j(T)-2\epsilon\eta \ \le\ r_j(QTQ|_Q)\ \le\ r_j(T).
$$
For the lower bound take a unit vector in the span of the first $j$ centered eigenvectors. The numerator on $Qv$ is at least $\langle v,Tv\rangle-2\|TPv\|$ by positivity. Here $\|TPv\|\le\epsilon\|Pv\|\le\epsilon\eta$, and $\|Qv\|\le1$. If the lower bound is negative use positivity directly. The min–max principle on the $j$-dimensional image gives the result, including multiplicities. This is an absolute error in the common-time eigenvalue. It does not divide by an unknown lowest deficit.

Conversely at **fixed physical grid** the compression onto $P$ has norm tending to zero. The standalone coarse Wilson transfer at that fixed spacing and finite box has a nonzero norm $r_b(t)$ on its centered physical space at any finite positive integer number of coarse time steps. For example the temporal link convolution is injective: in $SU(2)$ each fixed finite-coupling character coefficient is positive, and the spatial half-weights are bounded above and below by positive constants at that regulator. Gauge-invariant centered test functions exist on a coarse plaquette. The vacuum ground-state transform preserves the spectrum up to its scalar normalization. Consequently under any vacuum-preserving unitary identification of the coarse observable spaces, the operator-norm discrepancy at such a common lag is at least $r_b(t)-o(1)$. Merely fitting the coarse marginal or rescaling a centered graph vector to unit variance cannot give the required transfer comparison. [Wilson transfer](https://doi.org/10.1007/BF01614090) · [Earlier common-time comparison](../maxwell-transfer.md)

A candidate physically flowed loop in [PR #52](https://github.com/KirtusJ/Millennium-Prize-Problems/pull/52) uses input links throughout a growing region, and its flow time in lattice units is of order $a^{-2}$. The graph and [shorter flow-time](smearing.md) estimates leave its transfer overlap open. A positive correlation difference in one such channel would identify a nonconstant neutral observation at physical time. A gap proof also needs a uniform upper bound on transfer over the entire neutral vacuum complement and a nontrivial continuum theory. [Z4's complementary trace test](https://github.com/KirtusJ/Millennium-Prize-Problems/pull/36) · [Jaffe–Witten](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf)
