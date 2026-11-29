# How much of the centered norm is inside the retained bulk?

Use the tree endpoint law $\nu$, the positive stationary operator $M=P_1 S^kP_1$ on the observed space, and the [Wilson exceptional set](outer-return.md). Put $K=D^c$. Let $\ell_K$ be the supremum of $\langle f,Mf\rangle$ over unit tests supported in $K$ with $\int_K f\,d\nu=0$, using zero for the empty subspace. These are exactly the tests of the doubly centered compression on $K$. Killing at either endpoint is allowed. The centering is with respect to the restricted one-time marginal; do not renormalize the joint law by conditioning on *both* endpoints landing in $K$.

For $\eta=\|1_D M1_D\|\le1$ and $\lambda=\|M\|_{L^2_0(\nu)}$,
$$\ell_K\le\lambda\le\min\{1,\ell_K+\eta\}.$$
For the upper bound decompose the centered space orthogonally into the centered bulk tests $U$ and their orthogonal complement $V$. A vector in $V$ is constant on $K$. It has the form $g-\nu(g)$ for some $g$ supported on $D$: subtract its constant value on $K$ to construct $g$. Thus
$$\langle g-\nu(g),M(g-\nu(g))\rangle\le\eta\|g\|^2-|\nu(g)|^2
\le\eta\|g-\nu(g)\|^2.$$
The centered transfer is positive. Write it as $M^{1/2}P_U M^{1/2}+M^{1/2}P_V M^{1/2}$ on the centered space. The two positive summands have norms $\ell_K$ and at most $\eta$, by equality of the norms of $B^*B$ and $BB^*$. The lower bound is the variational principle.

At matched coupling the additive error is at most $\exp(-uN^3)$, with the explicit, nonempty exceptional sets in the return theorem. Thus for fixed physical block size, box size and lag, a limiting uniform Wilson deficit is equivalent to $\limsup_{N\to\infty}\ell_K<1$ along the chosen refinement. Finite initial regulators have a gap by compactness and positivity improvement of the finite-box transfer. No uniform minorisation over all pairs of bulk points is needed for this equivalence. Rare cells **inside** the compact bulk and oscillations at finer resolution can still carry nearly persistent states. The [posterior test](posterior.md) describes one sufficient way to address resolution. A finite table or a short simulation alone supplies no upper bound on $\ell_K$.
