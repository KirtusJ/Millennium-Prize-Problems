# The full physical spectral test on one open Wilson slab

A four-dimensional Wilson integral on **one open time slab of fixed physical duration**, with ordinary Haar integration at both ends, suffices for a two-sided enclosure of every ordered normalized physical transfer eigenvalue. The endpoint basis is finite at each regulator. No vacuum wave function, long thermal circle or lower bound on thermal vacuum occupation is used. The size of the complete basis is a serious computational limitation. This is a reduction of the full-sector gap question to a uniform inequality on explicit integrals.

Let $T$ be the standard symmetric gauge-projected one-step transfer on a spatial torus with product Haar measure, including the magnetic half-weights at both ends. Let $U=T/\|T\|$. Fix an integer $k\ge2$ with $ka$ approaching the desired positive physical separation. For fundamental $SU(2)$ let $P$ be the complete gauge-invariant Haar network subspace with labels $2j<n$ at **every** link. It contains the constant basis vector. The [actual Wilson electric-tail estimate](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/8a46ef96ad655247298ab70326f950236fda0aca/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/electric-cutoff/wilson.md) gives
$$
 \|(I-P)U\|\le\epsilon=\min\left(1,\sqrt{3N^3}\,e^{3\beta(\cosh u-1)}
            \frac{(n+1)\sinh u}{\sinh((n+1)u)}\right),\qquad u>0 .
$$
For each other fixed compact connected simple group the same proof uses a link Casimir threshold $c$ with multiplier at least $\cosh(u\|X\|\sqrt{c/\dim G})$ for the selected nonzero action axis $X$. Along $\beta=O(\log N)$ one may take $n=C\log N$, or $\sqrt c=C_G\log N$, with $C$ large enough to make $\epsilon$ tend to zero at any prescribed polynomial rate. The norm bound holds on arbitrary input states.

Choose a complete Haar-orthonormal basis $h_i$ of $P$. Under the true open-slab probability law with no trial insertion, measure the *uncentered* matrix
$$
 M_{ij}=E_{\rm open}[\overline{h_i(X_{\rm left})}\,h_j(X_{\rm right})].
$$
Its positive eigenvalues in decreasing order are $m_j$. Pad by zeros as needed and index the top level by $j=0$. The matrix is exactly $P T^kP/\langle 1,T^k1\rangle$ on this basis. The constant-constant entry is one, so $m_0\ge1$. Centering in an endpoint marginal or dividing by that density would change the statistic. Site gauge symmetry at both ends is already enforced by the Wilson integration. The interior time slices carry unrestricted spins.

Let $r_j$ be the decreasing eigenvalues of $U^k$, including multiplicities, with $r_0=1$. Whenever $\epsilon<1$ one has the simultaneous enclosure
$$
 (1-\epsilon^2)\frac{m_j}{m_0}\ \le\ r_j\
 \le\ \min\left(1,\frac{m_j}{m_0}+\epsilon^2\right).
$$
Indeed the nonzero eigenvalues of $P U^k P$ coincide with those of $U^{k/2} P U^{k/2}$ by the singular-value identity. The latter operator lies below $U^k$ and their norm difference is $\|(I-P)U^{k/2}\|^2\le\epsilon^2$ because $k/2\ge1$. This includes odd integer $k$ by positive spectral calculus. Min–max gives $0\le r_j-\lambda_j(PU^kP)\le\epsilon^2$ for every $j$. Divide through by its top level, which lies in $[1-\epsilon^2,1]$, then remove the common open partition normalization. This improves the endpoint truncation to quadratic error and avoids accumulation of a cutoff error at every interior time step. Canonical equilibrium Monte Carlo may still be inadequate for estimating a high-dimensional matrix in operator norm.

For a verified approximation $\widehat M$ with $\|\widehat M-M\|\le d<1$ the true ratios are enclosed by
$$
 \frac{(\widehat m_j-d)_+}{\widehat m_0+d}\le\frac{m_j}{m_0}\le
 \min\left(1,\frac{\widehat m_j+d}{\max(1,\widehat m_0-d)}\right)
$$
for a Hermitian estimate with $\widehat m_0+d\ge1$. Combining the two intervals bounds $-\log r_1/(ka)$ in physical units. In particular a common upper margin below one on the *second-to-first eigenvalue ratio of this full open-slab matrix* is both necessary and sufficient for a uniform positive **regulated** spectral gap in the refining and growing-volume limit where $\epsilon\to0$ and $ka\to s>0$. Passing that estimate to a constructed continuum theory requires convergence of physical transfer matrix elements on a dense set. Conversely, a gapped continuum may lose regulator states whose overlap vanishes. For counts above a threshold one applies the same enclosure level by level. Neither the matrix trace nor its dimension must stay bounded. A proper subbasis generally supplies no upper bound on the first missed excited level.

This open-slab statistic can also be evaluated without constructing the actual vacuum or the endpoint marginal when the boundary measure factorizes into matched, weakly interacting subsystems. In an exact product the normalized matrix eigenvalues are products of those of the subsystem open matrices (for product cutoffs). The first excited ratio is their maximum when each factor has a unique top. A fixed-time ratio can therefore stay away from one through spatial volume growth even when inverse purity diverges exponentially. Interaction control sufficient for this behavior in the four-dimensional weak-coupling Wilson law is open. The [finite physical cube replay](open_check.py) tests the endpoint integrals and the loss under a noncommuting cutoff. [Fixed-box trace comparison with Z4](https://github.com/KirtusJ/Millennium-Prize-Problems/pull/36) · [Jaffe–Witten's continuum requirements](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf)
