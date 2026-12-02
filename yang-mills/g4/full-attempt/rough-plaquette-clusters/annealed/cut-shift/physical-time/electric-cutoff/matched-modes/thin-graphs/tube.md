# A transverse Dirichlet bound for the physical-length Wilson perimeter

In four dimensions with isotropic $SU(2)$ Wilson weight and unit quaternions, let $l$ be the integer twice-spin and $C_l=l(l+2)=4j(j+1)$, $j=l/2$. A clean test uses a fixed embedded axis-aligned rectangle with both sides of fixed positive physical length. Write $P$ for its perimeter in fine links and $W_l$ for its trace divided by $l+1$. Along logarithmic refinement in the [vacuum or periodic ensembles](perimeter.md),
$$
 \liminf -\frac{\beta}{P}\log|\mathbb E W_l|\ \ge\
 \frac{C_l}{2}\,G_3(0),\qquad
 G_3(0)=\int_{[-\pi,\pi]^3}\frac{d^3p}{(2\pi)^3}
           \frac{1}{2\sum_{j=1}^3(1-\cos p_j)} .
 \tag{1}
$$
Use $-\log0=+\infty$. Numerically $G_3(0)\simeq0.252731$; the fundamental lower coefficient is about $0.37910$ versus $1/4$ from integrating the line alone. The integral fixes the convention for the lattice Green function. The proof requires $P/\beta\to\infty$, enough separation in lattice units for each fixed tube radius and the pressure bound specified below. It extends to simple polygons with finitely many well-separated straight sides and to separated products with the exponents added. This sharpens a perimeter upper bound in the Wilson law. A matching estimate from below on the absolute expectation is open. [Simon–Yaffe perimeter theorem](https://doi.org/10.1016/0370-2693(82)90815-2) · [Cubic lattice Green function](https://doi.org/10.1088/0305-4470/35/46/307) · [Static self-energy conventions](https://arxiv.org/abs/hep-lat/0506008)

### Conditional integral in a layer

Choose a fixed integer $r\ge0$. Around each straight side take the oriented axial links $q_x$ crossing one longitudinal step, with $x\in D_r=[-r,r]^3$ in the three transverse coordinates, centered on the side. Do this at consecutive steps, omitting a fixed $O(r+1)$ neighborhood at corners, large enough that different side tubes and the unselected part of the loop have no unintended active links. For instance trim $4(r+2)$ steps at each end on rectangles. Remaining non-neighboring sides must be separated by more than $4(r+2)$ in the periodic geometry. Distinct layers on a single side share no active plaquette because both axial edges of a plaquette have the same axial coordinate. Along different sides the trimming and separation ensure the same property. Each layer contains exactly one used loop link, its center. Conditional on all unselected links the layers are independent. Exteriors can share links.

Within a layer the potential depending on the active links is exactly
$$
 V(q)=\sum_{\langle x,y\rangle:\,\{x,y\}\cap D_r\ne\emptyset}
 [1-\operatorname{Re}(q_x A_{xy} q_y^{-1} B_{xy})].
$$
Here the sum is over unoriented transverse nearest-neighbor bonds, taken once with a chosen orientation, $A,B$ are the oriented transverse links on the two endpoint slices, and outside $D_r$ the adjacent $q_y$ are fixed. Gauge changes on the endpoint slices change the mean matrix of the center link by left and right unitaries. At identity exterior the unique global minimum is all $q_x=1$ since zero action forces equality over every bond and the boundary is pinned. For $q_x=\exp(iu_x\cdot\sigma)$ the Hessian is $L_{D_r}\otimes I_3$, where the positive graph Laplacian has diagonal six, off-diagonal $-1$, outside value zero. Set $G_r=(L_{D_r}^{-1})_{00}$.

Call a layer exterior good at tolerance $\delta$ if there exist vertex frames on the two endpoint slices making *all* its fixed coefficients (including the adjacent fixed axial links) within chordal distance $\delta$ of identity. This event depends only on unselected links. At fixed $r$, sufficiently small $\delta$ gives a unique minimizing branch near identity by the implicit function theorem: strict positivity of the Hessian gives strict convexity in a small chart, and compactness separates the potential away from that chart. The Hessian at the minimum tends to $L_{D_r}\otimes I_3$ as $\delta\downarrow0$.

For $M=\mathbb E[\pi_l(q_0)\mid\xi]$, every singular value obeys, uniformly on good exteriors,
$$
 \left|\beta(1-s_i(M))-\frac{C_l G_r}{2}\right|
 \le \omega_{r,l}(\delta)+o_{r,l,\delta}(1),\qquad
 \omega_{r,l}(\delta)\longrightarrow0 .
 \tag{2}
$$
To verify the Laplace step, translate to coordinates based at the minimizing links, then rescale all coordinates by $\sqrt\beta$. The chart Haar density has positive smooth Jacobian. Compactness gives uniform bounds on third derivatives and a positive lower quadratic bound near the minimum. Outside the neighborhood strict separation suppresses every fixed polynomial moment exponentially. On the rescaled neighborhood Gaussian domination and Taylor expansion therefore give convergence through fourth moments to the inverse-Hessian Gaussian, uniformly over the compact coefficient set (or pass to a convergent coefficient subsequence). For independent duplicates from that conditional integral,
$$
 1-\|Mv\|^2=\tfrac12\mathbb E\|(\pi_l(q_0)-\pi_l(q'_0))v\|^2
$$
for every unit $v$. In right-factor exponential coordinates the leading variance is the covariance at the root contracted with the three generator vectors $d\pi_l(i\sigma_b)v$ in the real inner product. At identity coefficients this equals $G_r C_l/\beta$ uniformly in $v$. Continuity gives the stated modulus at perturbed coefficients. Since all singular values tend to one, passing from their squares divides the leading deficit by two. Using generators $i\sigma_b/2$ instead would multiply the coordinate covariance by four and divide the Casimir by four. These changes cancel. This estimate is local at each *fixed* radius.

### Averaging over the Wilson exterior

For each layer use a contractible rectangular patch enclosing its two slices, boundary shell and bonds, of bounded lattice size depending on $r$. If every elementary plaquette of this patch satisfies $X_p=1-\operatorname{Re}U_p<\eta_r(\delta)$, its entire link array can be put in a gauge close to identity. In a fixed spanning-tree gauge each chord is a product of finitely many conjugates of elementary plaquettes or their inverses: the rectangular cell complex is simply connected and the finitely many fundamental tree cycles admit finite plaquette fillings. Triangle inequality for the bi-invariant chordal distance gives the desired tolerance. The frames witnessing goodness may be obtained using active links, but existence of frames for the exterior coefficients is itself exterior-measurable. Thus every bad layer requires a rough plaquette in the *actual* Wilson configuration.

For $n=P-O_r(1)$ layers these patches cover at most $c_r n$ distinct faces with multiplicity bounded by $b_r$. If at least $\rho n$ layers are bad the sum of $X_p$ over their whole union is at least $\rho n\eta_r(\delta)/b_r$. Use the [joint Wilson exponential moment, equation (3)](../../pressure.md) on the deterministic union: for fixed small $\alpha>0$ it is bounded by $K^{c_r n}$ for the insertion $\exp(\alpha\beta\sum X_p)$. The vacuum constant is uniform; on even periodic tori take $(\log\beta)/V$ bounded. Consequently
$$
 \Pr(B\ge\rho n)\le\exp[c_r n\log K-\alpha\beta\rho n\eta_r(\delta)/b_r] .
 \tag{3}
$$
This costs exponentially less than $\exp(-c n/\beta)$ at any fixed $r,\delta,\rho>0$. It does not require independent bad-layer indicators.

The conditional mean matrix for the loop is an ordered product of center-link means and fixed unitaries. Use operator norms and $|\operatorname{Tr}M|/(l+1)\le\|M\|$. On the event $B<\rho n$, (2) gives decay with exponent at least $(1-\rho)n(C_lG_r/2-\omega-o(1))/\beta$. On the complementary event use one and (3). Take the refinement limit, decrease $\delta,\rho$ to zero and only then let $r\to\infty$. The killed simple-random-walk representation of $L_{D_r}^{-1}$ gives monotone convergence to the full integral in (1), finite by transience in three dimensions. This proves (1). For a fixed family of separated loops, perform the construction on their union, bounding each trace by its product of norms. For unequal fixed spins the loss on bad layers is at most the number of bad layers times the largest coefficient. Repeated edges of coincident loops can have a trivial fusion channel and are excluded.

At the crossover $n/\beta\to\lambda\in(0,\infty)$, for every fixed tolerance a union bound on the individual patches gives $\Pr(B>0)\le n C_r e^{-c_{r,\delta}\beta}\to0$. The smallest and largest singular values of the conditional mean *word matrix* are squeezed using products of the corresponding one-layer bounds. They all converge in probability to $\exp(-\lambda C_lG_r/2)$ for each fixed $r$. The trace after averaging can be smaller.

### Consequences for the separated square and static sources

In [PR #52](https://github.com/KirtusJ/Millennium-Prize-Problems/pull/52) both insertions have perimeter $P$. At fixed positive temporal separation $R$ or $2R$ the two loops have disjoint tubes for every fixed $r$ on sufficiently fine lattices, including around the time circle. Equation (1) gives an upper bound $\exp[-(C_lG_3(0)-o(1))P/\beta]$ on each bare two-loop absolute moment. The disconnected terms cancel in the difference, or obey the same upper bound by applying (1) separately to each mean. Thus a normalized difference bounded away from zero necessitates
$$
 \liminf -(\beta/P)\log|\kappa|\ \ge C_lG_3(0)/2 .
$$
This is a necessary size of the counterterm in the denominator $|\kappa|^2$. The estimate survives a subsequent infinite-box limit for fixed shapes and separated supports. It leaves equality of counterterm prescriptions, the sign of the normalized difference and its limiting size open. The external RG project constructs renormalized loop estimates with additional comparison obligations. [External RG manuscript and scope](https://github.com/MathePhysics/4D_Wilson_Loop_RG)

A related statement concerns the bottom of the *static charged sector*. Insert normalized characters of straight temporal winding lines for a fixed set of distinct spatial sites carrying fixed external representations, with the appropriate orientation for dual charges. Assume the corresponding static Hilbert space is nonempty and distinct sites have distances tending to infinity in lattice units. At even time circumference $K$, the expectation of this product is $\operatorname{Tr}T_Q^K/[(\prod_i d_i)\operatorname{Tr}T_0^K]$. This is the site-gauge Haar projection of the Wilson transfer with external index spaces, equivalently the [charged transfer construction](../../../static.md) closed into a trace. Its positive trace-class powers give the exact large-$K$ growth rate at each fixed regulator. There are $K$ layers per source without corners. At each sufficiently large fixed $\beta$, for all sufficiently large $K$ equation (3) has uniform pressure constant (take $(\log\beta)/V\le1$). Apply (2) and (3) with $n=K$ times the fixed number of sources, then let $K\to\infty$ *before* refining. The factor $\prod_i d_i$ drops out. The logarithm of a sum of two bounds costs at most $\log2$, which also vanishes after division by $K$. Taking the same ordered $\delta,\rho,r$ limits gives
$$
 \liminf \beta a\,[E_{Q,\min}-E_{0,\min}]
 \ge \tfrac12 G_3(0)\sum_i C_{l_i}.
$$
This is a lower bound on the divergent self-energy of separated bare static sources. The neutral vacuum gap has no such external index insertion. The site separation only ensures disjoint fixed-radius tubes. No confinement slope at large physical separation follows from this inequality.
