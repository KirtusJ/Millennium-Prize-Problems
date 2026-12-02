# Gauge-neutral scores for simultaneous variations of all new cycles

Use the Wilson vacuum and dyadic subdivision of [the local transfer estimate](local.md). In this note every one of the $r=7N^3/4$ added cycles may participate in the same variation. Start with $SU(2)$ and quaternion Lie algebra norm, so a unit generator has representation operator norm one. Let $b$ contain the remaining spatial coordinates, including the frames. Choose Lie axes $v_j(b)$ independent of the selected $Y$ given $b$, and transform $Y_j\mapsto\exp(sv_j)Y_j$ simultaneously. The axes can be covariant functions of $b$ at the corresponding base vertices. Denote the derivative by $D$. Use the Hilbert norm $\|v\|^2=\mathbb E_\nu\sum_j|v_j(b)|^2$. Pointwise bounded measurable axes suffice first, followed by $L^2$ extension.

In the two adjacent Wilson slabs let $L_v=D\log p_\xi=-\beta D\sum_p X_p$, the score of the conditional Haar density of the selected links given the full spacetime exterior $\xi$. Define the spatial score $S_v=\mathbb E[L_v\mid X_0]$. Equivalently it is the derivative of the log of the vacuum density in this direction at fixed $b$. This equivalence also follows weakly by Haar integration by parts. For real smooth $f$,
$$
 \mathbb E_\nu[S_v f]=-\mathbb E_\nu Df,\qquad
 \mathbb E_\nu[S_v\mid b]=0.
$$
A covariant choice of axes gives a gauge-invariant real score. This construction retains correlations between cycles, including any induced by the temporal Wilson action.

**Transfer and coarse-state coupling.** For every $k\ge1$ the linear operator $v\mapsto S_v$ satisfies
$$
 \|S_v\|_2^2\le288\beta\|v\|^2,\qquad
 \|U^k S_v\|_2^2\le \frac{576\beta}{2k+1}\|v\|^2 .
 \tag{1}
$$
To see the dimension independence, expand each normalized real plaquette trace along the one-parameter variation. Its second derivative in absolute value is bounded by the square of the sum of the speeds of the varying word occurrences: the fundamental $SU(2)$ matrices are unitary and their first and second derivatives have norms bounded by the corresponding speed and its square. Each plaquette word has at most twelve varying occurrences and each selected $Y_j$ is used in at most 24 plaquette occurrences. Thus $|D^2\sum X_p|\le288\sum_j|v_j|^2$ for arbitrary configurations. The constant is independent of the number and the relative positions of the selected cycles. The conditional Haar flow preserves volume. Integrating $D^2p_\xi$ on this product of groups gives $\mathbb E[L_v^2\mid\xi]=-\mathbb E[D^2\log p_\xi\mid\xi]$. This and conditional Jensen give the first inequality. The zero conditional mean makes $\mathbb E[L_v f(X_+)]=0$ for any function of the next spatial slice. Pair $S_v$ with $f=U^k g$ on the current slice and subtract the same $f$ on the next slice. Cauchy–Schwarz and the physical-time difference bound in the preceding note give the second inequality by duality. In particular it bounds the matrix element against every unit coarse state embedded in any physical subspace. For a fixed group and action representation the same argument works with the appropriate bound on $\|dR(v)\|$.

**A nonzero normalized neutral excitation.** Select one new cycle $Y$ and a covariant unit axis $h(b)$ at its base. For instance take the direction of the vector part of a retained coarse loop, parallel-transported to the basepoint. Such a loop is noncentral almost surely in the finite strictly positive measure. The paths from a newly inserted vertex can be made from the retained subdivision frames and old links by undoing the three insertions; use those frame transports to the original coarse skeleton. Equivalently one may choose a new cycle based at an original coarse vertex and use the coarse loop there. Set the axis to zero on the null exceptional set. With $W=h\cdot\operatorname{Im}Y$, quaternion multiplication gives $DW=\operatorname{Re}Y$. The rectangle has area at most two, so the [Wilson pressure bound](../pressure.md) gives $\mathbb E W^2\le2\mathbb E X(Y)\le C/\beta$ and $\mathbb E DW\ge1-C/\beta$. Integration by parts proves $\|S_h\|_2\ge c\sqrt\beta$ at sufficiently large $\beta$. Its upper bound is of the same order. For the unit neutral residual $\widehat S=S_h/\|S_h\|_2$,
$$
 \|U^k\widehat S\|^2\le C/(2k+1),\qquad
 \|\mathbf1_{H\le\Lambda}\widehat S\|^2\le C e^{2ak\Lambda}/(2k+1).
$$
Thus its overlap in squared norm with every fixed physical-energy band is $O(a\Lambda)$ through refinement at fixed $\Lambda>0$ by choosing $k$ of order $1/(a\Lambda)$. The score has no vacuum component. Formula (1) controls any simultaneous family in coefficient norm; it gives no lower bound on the norm of every possible linear combination of scores. Such a lower bound cannot be silently assumed when normalizing a collective direction.

### Conditional divergence fields

There is also a useful extension to smooth fibre vector fields $v$ depending on the removed coordinates. On their product group with the bi-invariant product metric, let $L_v=\operatorname{div}v+\langle v,\nabla\log p_\xi\rangle$. Its conditional mean is zero by the divergence theorem. The second-derivative bound along every geodesic, now freezing $v$ to its tangent at the point, gives $-\nabla^2\log p_\xi\preceq C_R\beta I$; the product Ricci tensor is bounded above by a constant $C_G$ independent of the number of factors. Integration by parts for one-forms gives
$$
 \mathbb E|L_v|^2\le\mathbb E_\nu\big[\|\nabla v\|_{\rm HS}^2+
            (C_G+C_R\beta)|v|^2\big].
$$
One derivation expands the weighted Hodge identity on the dual one-form: the squared norms of its exterior derivative and weighted codifferential sum to the covariant-derivative energy plus the Ricci term minus the Hessian of the log density. Dropping the exterior derivative gives the inequality. Apply it on each conditional fibre and average. Subtracting the future-slice value as before gives a bound $2/(2k+1)$ times this energy for $\|U^k\mathbb E[L_v\mid X_0]\|^2$. A bound on the cost of solving the conditional divergence equation for **arbitrary** normalized residuals would go beyond this result. In the earlier retained-shape Poisson approach the same distinction arose between control of a specified field and a bounded inverse on a whole physical complement. [A weighted Bochner source](https://doi.org/10.1007/978-3-319-00227-9) · [Compact Wilson transfer](https://doi.org/10.1007/BF01614090)
