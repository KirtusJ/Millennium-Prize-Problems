# A sharper fixed physical box criterion

Consider the periodic, isotropic, four-dimensional Wilson law on nondegenerate even tori with every period greater than $2R+2$. All sums below are finite. On a pinned fibre impose only the gauge transformations preserving the pins, or just the interior rotations supported away from the pinned edges. Restrictions of globally gauge-invariant tests belong to either space. Equivariance keeps the space invariant under every active update. Positivity of the conditional Wilson density relative to product Haar makes the common fixed functions constant on the fibre. Use the conditional link projections $Q_e=I-E_e$ and $G=\sum_e Q_e$ of the [transfer comparison](../boxes.md). The local gap $\gamma_R$ is for its **weighted** pinned cube on the same physical spacetime gauge-invariant sector, with the same height-one weight. Assume a uniform lower bound over pinned exteriors. Then
$$
 (W_2-\alpha)G^2\succeq(\gamma_R W_1-D_1)G,\qquad
 \alpha=(D_1+3C)/4,\quad C=(2D_1+D_2)/4.
 \tag{1}
$$
Here $W_i=\sum_x w(x)^i$ and $D_j=W_2-\sum_x w(x)w(x+d)$ for a displacement with $j$ distinct unit components. They use one copy of the site lattice. In particular, if $aR\to\ell>0$ and $\liminf R^2\gamma_R\ge5/2+\delta$ for some $\delta>0$, then the physical finite-regulator energy gaps satisfy
$$
 \liminf\Delta_{\rm phys}\ \ge\ \sqrt{3\delta}/(144\ell)
$$
uniformly on larger spatial tori, taking the long-time circumference limit first. The proof uses $W_1/R^4\to1/5$, $W_2/R^4\to1/15$, $D_1/R^2\to1/2$, and the transfer implication in the parent note. These statements specify a sufficient local estimate. Its premise on physical-size Wilson boxes remains open. [Exact overlap sums](../coefficients.md) · [Transfer positivity, Lüscher](https://doi.org/10.1007/BF01614090)

### Reindexing the same pinned cube

For each of the 16 reflections of the coordinate axes, attach the weight at the chosen endpoint of each positive edge. In direction $\mu$ this is the tail or head according to the reflection of axis $\mu$. Translate the weighted supports over the torus. Denote the resulting operators by $B_{z,s}$ and average uniformly over $s$. A reflected support, including all external pins, is isometric to the original cube by Wilson reflection invariance and link inversion. Consequently $B_{z,s}^2\succeq\gamma_R B_{z,s}$ on the claimed space. The sum of the averaged first powers is $W_1 G$. A gap for the constant-rate pinned updates alone would require an additional comparison.

Put $D(d)=W_2-\sum_x w(x)w(x+d)$. This loss increases with the absolute cyclic coordinate distances separately. Indeed a nonnegative monotone function of the minimum wall distance decomposes into positive multiples of concentric cube indicators. The intersection between any two translated cubes factors into interval overlaps, each nonincreasing in the shortest cyclic distance for these periods. For different layers, displacements of up to one per axis keep the smaller cube contained in the larger one. For equal layers of side $n$, the losses for one and two shifted axes are $n^3$ and $2n^3-n^2$. Thus $0\le D_2\le2D_1$ and $0\le C\le D_1<W_2$ for $R\ge4$ and the positive tent.

For distinct parallel links the missing overlap is at least $D_1$. Equality holds for opposite edges of a face. For perpendicular links sharing a vertex the two independently selected endpoints have relative distances $(0,0),(1,0),(0,1),(1,1)$ on their two axes. The average loss is $C$. For any perpendicular pair the two absolute cyclic distances available on either axis are those of consecutive integers, and their ordered values are at least $(0,1)$. All remaining coordinate distances are nonnegative. Monotonicity gives an average at least $C$. Distinct links that share no plaquette commute by conditional independence. These statements account for every ordered pair, including incident links with equal tails.

### Completing the square before estimating the loss

Write $G_\mu=\sum_{e\parallel\mu}Q_e$. In $W_2G^2-\sum_z\operatorname{avg}_s B_{z,s}^2$, subtract the form
$$
 C G^2+(D_1-C)\sum_\mu G_\mu^2
 =\alpha G^2+(D_1-C)\sum_\mu (G_\mu-G/4)^2 .
$$
The identity uses ordered products. The $G_\mu$ can fail to commute. Every potentially noncommuting off-diagonal term now has coefficient zero. Each remaining off-diagonal coefficient is nonnegative and multiplies commuting projections. On the diagonal the subtraction introduces exactly $-D_1G$. This proves (1) by the preceding local lower estimate. The earlier count paid for each incident pair separately and required $R^2\gamma_R>45$ asymptotically. Both tests use precisely the same local rates. [Lemm–Xiang, weighted finite-size criteria](https://arxiv.org/abs/2112.07756) · [Lemm–Lucia, inverse-square scale](https://arxiv.org/abs/2409.09685)

For the [exceptional-wall estimate](../walls.md), apply its refresh hypothesis, per-edge count $U_R$ and shell multiplicity $S_R$ to the reflected masks as well. Uniform counts transport by symmetry. After averaging, its numerator becomes $\gamma[(1-2\epsilon)W_1-U_R-34S_R]-D_1$ and its denominator becomes $W_2-\alpha+2\gamma S_R$. Small unconditional probabilities alone do not bound the exceptional energy.

The same calculation works for any nonnegative increasing profile of the minimum wall distance. In particular the squared tent $w^2$ has its own $W_i,D_i$ and threshold $R^2D_1/W_1\to2$. To see this, its continuum profile is $u=(2d)^2$. Here $W_1/R^4\to\int u=1/15$, while $D_1/R^2\to\frac12\int(\partial_1 u)^2=2/15$. The last limit follows by difference quotients of the zero-extended Lipschitz function and bounded convergence off the tie planes. The [boundary trial](boundary.md) tests whether this lower threshold helps on physical boxes.
