# A positive transfer with a shrinking spatial constraint

Let $T$ be the physical one-step Wilson transfer on the finite periodic spatial lattice. We use the same bare action and probability Haar measure at every temporal length. As an integral kernel on slice links, integrating the intervening normal links makes it invariant under independent gauge transformations of its endpoint configurations. Consequently it maps into the gauge-invariant subspace and vanishes on its orthogonal complement. It is bounded, real, symmetric and pointwise nonnegative. Its one-step operator is positive semidefinite. In temporal gauge the temporal Boltzmann factor is a product of group convolutions by the central function proportional to $\exp[\beta\,\operatorname{Re}\chi_\rho/\dim\rho]$. Its series has nonnegative character coefficients by tensor products of $\rho$ and its conjugate. Spatial half-weights multiply on each side, and the gauge projection commutes with these factors. The same construction works for the compact groups in the [rough-cell bound](clusters.md). [Lüscher, positive lattice transfer](https://doi.org/10.1007/BF01614090) · [Osterwalder and Seiler, physical positivity](https://doi.org/10.1016/0003-4916(78)90039-8)

## A replicated bound on the full operator norm

In a slab of $b\ge1$ time steps, let $A=T^b$ with the usual half spatial weights on its two ends. Define $L$ by integrating the same slab, keeping configurations with no connected set of $k$ bad four-cells **inside that slab**. Include all faces of its cells, including the boundary faces. Spatial coordinates are periodic and time is open within a slab. Define $D=A-L$. The three Hilbert–Schmidt kernels satisfy $0\le L(x,y),D(x,y)\le A(x,y)$ pointwise. Endpoint gauge invariance holds separately for each kernel. The positive operator for a pair of restricted slabs is $B=L^*L$.

Fix the spatial lattice, $\beta,b,k$. For every sufficiently large integer $j$, glue $2j$ excluded slabs in alternating reflected orientation. Integration over the shared slice links gives exactly
$$
 \operatorname{Tr}[(D^*D)^j]
 = Z(2jb)\,
   \mathbb P_{2jb}(\text{each of the }2j\text{ slabs contains a bad connected }k\text{-set}).
$$
There is one independent integration of the interior links **given the shared endpoints** for each slab, and the two half spatial weights reconstruct the original action. An excluded cluster larger than $k$ contains an admissible connected $k$-set. At most $bV_s\,80^{2(k-1)}$ candidate sets are needed per slab. Any choice of one set per slab specifies $2jk$ **distinct four-cells** on the torus. A shared rough plaquette can make cells on opposite sides bad, which is why the joint incidence-four chessboard bound matters. Independence of the events at a seam would be an incorrect replacement for it.

With $h=-\log(6400Q)>0$, summing over choices bounds the preceding trace by $Z(2jb)[bV_s e^{-hk}]^{2j}$. The same $Q$ works at all these periods. Since $Z(2jb)=\operatorname{Tr}[(A^*A)^j]$, taking $2j$th roots and then $j\to\infty$ at this **fixed** regulator gives
$$
 \boxed{\quad \|T^b-L\|_{\rm op}\le e_b\|T^b\|_{\rm op},\qquad
                 e_b=bV_s e^{-hk}.\quad}
$$
For a Hilbert–Schmidt kernel $D$ the roots converge to its largest singular value, by comparing the sum of singular values to power $2j$ to its maximum and the finite sum of their squares. The thermal trace is used to prove an operator estimate. It introduces no lower bound on the occupation of the vacuum.

Kernel domination also gives $\|L\|\le\|A\|$ since $|Lf|\le A|f|$ and $|f|$ is still gauge invariant. Thus $\|A^*A-B\|\le2e_b\|A\|^2$. If $e_b<1$, then $\|L\|\ge(1-e_b)\|A\|$ and
$$
 \left\|\frac{A^*A}{\|A\|^2}-\frac{B}{\|B\|}\right\|\le4 e_b .
$$
Indeed normalizing $B$ separately costs $1-\|L\|^2/\|A\|^2\le2e_b$. These are operator norms relative to the top eigenvalue. A form inequality relative to the energy or eigenvalue of *each* individual state is a different assertion. No Loewner ordering between the two kernels is used. [Algebraic steps checked in Lean](RoughTransfer.lean)

## Consequence at fixed physical time

Take $b=1$. The constraint in a one-step slab can be imposed by forbidding each connected set of $k$ bad cells in its three-dimensional array of four-cubes. Each forbidden pattern has spatial range at most $O(ka)$ and uses two adjacent time slices. The paired, self-adjoint positive transfer $B$ uses the **same** local rule on both temporal lengths. A cluster assembled across a seam may survive this rule. A separate restriction on *global* clusters gives the path-law estimate below.

Put $P=T^2/\|T\|^2$ and $\widetilde P=B/\|B\|$. For any integer $m\ge1$ both are contractions, and telescoping noncommuting powers gives
$$
 \|P^m-\widetilde P^m\|\le 4m V_s e^{-hk}.
$$
In a fixed physical box at fixed physical time $t=2ma$, $V_s=O_{\rm box}(N^3)$ and $m=O_t(N)$ for $a=\ell_0/N$. It suffices that $hk-4\log N\to+\infty$ and $k/N\to0$. One common selection for all such boxes and times is $k=\max(1,\lceil5\log N/h\rceil)$ when $h\to\infty$. For fixed $\eta$ and logarithmic coupling, a sufficiently large **constant** number of cells is enough. If $t$ is not aligned, use paired lattice times tending to $t>0$ in both theories. Identifying continuum translations at arbitrary real times is part of the ultimate reconstruction.

Let $r,\widetilde r$ be the second eigenvalues, counted with multiplicity, of these top-normalized positive operators at time $2ma$. Finite-cutoff min–max gives $|r-\widetilde r|\le4mV_s e^{-hk}$. Hence any strict positive fixed-time contraction deficit in the ordered refinement and volume limits is equivalent for the Wilson and restricted transfers. The constants may depend on each fixed spatial box when taking its inner limit. This argument supplies no rate for a simultaneous arbitrary volume/mesh limit. Proving the deficit for the restricted theory is still open.

If the restricted transfer has a simple top with physical-time deficit $d>0$ and the operator error is $\epsilon<d$, the Wilson top is also simple by min–max. For a unit Wilson vacuum $\Omega$ and the restricted top projection $\widetilde P_0$, $\|(I-\widetilde P_0)\Omega\|\le\epsilon/d$ by applying $I-\widetilde P^m$ to $\Omega$. The corresponding rank-one projections therefore approach each other when $\epsilon/d\to0$. This conditional statement identifies the additional spectral information needed to pass vacuum matrix elements.

## Partition functions and renormalized observations

Let $p$ denote the probability that a global component of size at least $k$ occurs on a fixed torus. Deleting only those histories multiplies $Z$ by $1-p$. The event that every slab satisfies its own cutoff includes every globally retained history, so it too has probability at least $1-p$. If $\|O_N\|_\infty\le A_N$, conditioning on either retained event changes its Wilson expectation by at most $2A_Np$ by the exact mixture of the retained and excluded laws. At periods $t,2t$ a retained partition ratio is the original ratio times $(1-p_t')^2/(1-p_{2t}')$ with $0\le p_i'\le p_i$. A fixed strict margin from two survives vanishing errors. The positive slab version has the explicit transfer above. Reflection positivity of the globally conditioned measure at finite mesh need not be assumed.

For fixed physical tori with $h_N\to\infty$, choose, for example, $k=\max(1,\lceil N/\sqrt{h_N}\rceil)$. Then $ak\to0$ and $p\le V\exp(-N\sqrt{h_N})$. The same cutoff transfers expectations of every fixed family satisfying $\log\max(1,A_N)=O(N)$, including any product whose **actual counterterms** obey this bound. For a finite Osterwalder–Schrader Gram matrix the bound is needed for each reflected product. Every subsequential limit that exists is identical on that test class for full Wilson and the restricted paths, hence retains the original positivity there. This does not establish existence of those limits, a sufficiently rich local algebra, or a nonzero renormalized norm for the loop in PR #52. [Original normalization and open signed response](https://github.com/KirtusJ/Millennium-Prize-Problems/pull/52#issuecomment-7250998639)

For completeness there is also a thermal density-operator estimate. With $b$-step slabs let $p'=1-\|L\|_{HS}^2/\|A\|_{HS}^2\le p$ in period $2b$. The normalized Hilbert–Schmidt vectors of $A$ and $L$ have overlap at least $\sqrt{1-p'}$ since $\int AL\ge\int L^2$. Purify the two thermal densities by these vectors and take a partial trace. Their trace-norm distance is at most $2\sqrt{p'}$. This is distinct from the norm estimate obtained via arbitrarily many replicated slabs. [Trace distance and fidelity, Fuchs and van de Graaf](https://arxiv.org/abs/quant-ph/9712042)
