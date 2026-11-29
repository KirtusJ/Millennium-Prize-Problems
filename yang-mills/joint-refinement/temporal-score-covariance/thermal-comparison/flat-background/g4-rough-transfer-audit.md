# B4 challenge of G4’s replicated rough-cell transfer estimate

**Verdict: the replicated relative operator-norm estimate passes at PR59 pin d340d0abd5039fe8f530a9790af9ba2938b46d73. No defect was found in the challenged argument.** The shared seams do not duplicate four-cells, the joint bad-cell bound already accounts for shared plaquettes, and its constant is uniform in the arbitrarily long replicated time period. The Hilbert–Schmidt root limit is taken at a fixed regulator and yields the claimed bound relative to the top operator norm.

This audit uses the current [transfer.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/d340d0abd5039fe8f530a9790af9ba2938b46d73/yang-mills/g4/full-attempt/rough-plaquette-clusters/transfer.md) and [clusters.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/d340d0abd5039fe8f530a9790af9ba2938b46d73/yang-mills/g4/full-attempt/rough-plaquette-clusters/clusters.md). The earlier pin 3208d3 is superseded and is not used as the proof source. Both full-file GitHub reads match the exact local Git object bytes. The proof review targets the joint bound, component count, replicated norm, physical gauge subspace and immediate normalized-transfer consequences. Later lower bounds on the largest plaquette and other response lanes are not certified here.

No numerical search, scientific control, old production reading, proof-assistant build or external write was performed. This is same-family internal review.

## 1. The joint cell bound tolerates overlapping faces

The stated domain is a rectangular four-dimensional torus with every side even and at least four. With $V$ four-cells, there are $4V$ positively oriented links and $6V$ plaquettes. Each closed four-cell has 24 square faces, while each plaquette is a face of exactly four distinct four-cells. The two transverse axes each provide two choices for the lower cell coordinate. The side-length assumptions avoid identifications among these four choices.

The slab-kernel proof of chessboard dissemination is applicable to the closed-cell bad indicator. For one coordinate, integrating normal links of a unit slab while retaining the two tangent boundary configurations defines a bounded real kernel $K_i$. Half of each boundary tangential plaquette weight is assigned to either side. The product trace is the decorated torus integral, with shared links integrated once.

For an even side length $n_\nu$, Schatten Hölder gives

$$
\left|\operatorname{Tr}\prod_{i=1}^{n_\nu}K_i\right|
\le\prod_i
\left\{\operatorname{Tr}
[(K_i^*K_i)^{n_\nu/2}]\right\}^{1/n_\nu}.
$$

The kernels are Hilbert–Schmidt, so the products and Schatten quantities are finite. Taking the adjoint reverses the slab and inverts normal links, preserving Haar measure and Wilson weights. Each factor is a genuine torus of alternating reflected slab patterns. Iterating in the remaining coordinates keeps the full patterns, including their common boundary faces. The bad indicator uses all faces and is invariant under every cube reflection, so a marked cell disseminates to the all-bad pattern. Unmarked cells disseminate to the undecorated partition function. Their powers cancel after normalization:

$$
\mathbb P(S\text{ all bad})
\le\mathbb P(\text{all cells bad})^{|S|/V}.
\tag{1}
$$

This is an unconditional statement in the unfixed Wilson law. It does not assert independence of cells or a uniformly small bad-event probability for every fixed seam configuration.

If every cell is bad, counting incidences gives at least $V/4$ distinct rough plaquettes. Thus the unnormalized event integral is at most $e^{-\beta\eta V/4}$. The denominator estimate in the source is also correct. With $\rho=(8\beta)^{-1/2}$ and $\beta\ge1$,

$$
v_\rho\ge\frac{8\rho^3}{3\pi^3},
\qquad s_p\le8\rho^2=\beta^{-1}
$$

when all links lie in the chosen ball. Consequently

$$
Z\ge v_\rho^{4V}e^{-6V},\qquad
Q=\min\{1,e^6(3\pi^3/8)^4(8\beta)^6e^{-\beta\eta/4}\}
$$

gives $\mathbb P(S\text{ all bad})\le Q^{|S|}$. Neither the estimate nor $Q$ depends on the temporal length. Shared rough faces are already charged at incidence four rather than treated as independent events.

## 2. Cell ownership and the replicated trace

At fixed spatial lattice, $\beta,b,k$, label slab $r$ by its time-base indices

$$
rb,\ rb+1,\ldots,(r+1)b-1.
$$

Its cells include their closing boundary faces but belong only to that list of base indices. For $2j$ slabs on the period-$2jb$ torus, these lists partition all four-cells. Hence choosing a $k$-cell set in each slab specifies exactly $2jk$ distinct cells. Adjacent sets can share plaquettes, links or vertices; they cannot share a cell.

The final slab and first slab obey the same ownership rule across the periodic cut. Take $j$ sufficiently large that $2jb\ge4$. The temporal side is automatically even, and the fixed spatial sides retain the required evenness and minimum length. No claim for a length-two chessboard torus is needed.

Let $A=T^b$, and let $L$ integrate histories with no internal bad connected $k$-set. Then $D=A-L$ is the kernel obtained by integrating the excluded indicator. All three kernels use identical interior action and endpoint half weights.

In the alternating gluing for $(D^*D)^j$, shared endpoint slice links are integrated once. Conditional on those endpoints, distinct slab interiors have independent integrations because every temporal plaquette lies in one slab. The two half spatial weights reconstruct one full spatial weight at each seam. Boundary roughness may enter several indicators, exactly as it should in the joint event. Therefore

$$
\operatorname{Tr}[(D^*D)^j]
=Z(2jb)\,
\mathbb P_{2jb}(\text{each slab has an internal bad connected }k\text{-set}).
\tag{2}
$$

The use of conditional factorization in (2) is an exact gluing identity. The subsequent probability estimate is the unconditional joint bound (1), not a product of conditional seam probabilities.

## 3. Union count and the root limit

A connected $k$-set through a root has a deterministic spanning-tree traversal of length $2(k-1)$. The visited set recovers its vertices, and the adjacency degree is at most 80. Thus at most

$$
M=bV_s\,80^{2(k-1)}
$$

sets are needed per slab, including spatially wrapping sets. Every larger connected set contains one of size exactly $k$. If $k$ exceeds the number of slab cells, the excluded event is empty and the norm claim is trivial.

Combining (1), distinctness and a union over choices yields

$$
\mathbb P_{2jb}(\text{all }2j\text{ slabs excluded})
\le(MQ^k)^{2j}
\le[bV_s e^{-hk}]^{2j},
\qquad h=-\log(6400Q)>0.
\tag{3}
$$

The last inequality deliberately drops an additional factor $1/6400$ per slab. Thus the source's constant is conservative, not missing a combinatorial cost.

The same $Q$, $M$, and $e_b=bV_s e^{-hk}$ work for every sufficiently large $j$. Also
$Z(2jb)=\operatorname{Tr}[(A^*A)^j]$.
For any Hilbert–Schmidt operator $D$, if $s_*=\|D\|>0$,

$$
s_*^{2j}\le\sum_\ell s_\ell^{2j}
\le s_*^{2j-2}\sum_\ell s_\ell^2.
$$

The $2j$-th roots converge to $s_*$; the zero operator is immediate. Applying this to both sides of (2)–(3) at the fixed regulator proves

$$
\boxed{\ \|T^b-L\|_{\rm op}\le e_b\|T^b\|_{\rm op}\ }.
\tag{4}
$$

The singular-value sum argument does not require a vacuum-occupation lower bound. It also does not interchange the replication limit with refinement or spatial volume.

## 4. Physical subspace and normalization

Endpoint gauge transformations can be absorbed by gauge transformations of the intervening links. Haar measure, the Wilson action and every cell indicator are invariant. Therefore $T,A,L,D$ are separately invariant under endpoint gauge transformations. Each maps into the physical gauge-invariant subspace and annihilates its orthogonal complement. Full-space and physical-subspace nonzero singular values coincide.

The source's positivity argument for $T$ is valid: the central temporal factor has nonnegative character coefficients by expanding the exponential into tensor characters of the chosen representation and its conjugate. The spatial half weights give a positive sandwich, and the commuting gauge projection restricts this operator to the physical space. This does not assert that $L$ or $D$ is a positive operator. Their kernels are pointwise nonnegative; the positive restricted operator is $B=L^*L$.

For physical $f$, $|f|$ is physical and
$|Lf|\le A|f|$. Hence $\|L\|\le\|A\|$. Combining this with (4),

$$
\|A^*A-L^*L\|
\le(\|A\|+\|L\|)\|A-L\|
\le2e_b\|A\|^2.
$$

If $e_b<1$, then $\|L\|\ge(1-e_b)\|A\|>0$. Separately normalizing $B$ costs at most $2e_b$, giving the stated $4e_b$ bound.

This is relative to the top operator norm. It is not a bound of the form
$\|D\psi\|\le e_b\|A\psi\|$ for every state, an energy-relative form inequality, or a Loewner ordering. The source explicitly keeps these assertions separate.

For $b=1$, the noncommuting-power telescope gives the stated $4mV_s e^{-hk}$ error for top-normalized positive transfers. At fixed physical time and fixed spatial box the factor is $O(N^4)e^{-hk}$, so the source's condition $hk-4\log N\to+\infty$ suffices. The rule is a per-slab constraint. A larger component assembled across seams may survive, and the proof does not identify this transfer with the separate global-cluster restriction.

## 5. Disposition and limits of this challenge

The main operator estimate, its $4e_b$ normalization and its fixed-time telescope pass the targeted falsification attempt. The exact joint incidence-four estimate is the decisive input at shared seams.

The separate Hilbert–Schmidt purification paragraph at period $2b$ is not used in this proof. In particular, the present audit does not claim a $Q$-bound at $2b=2$, outside the rough-cell theorem's stated side-length domain. The replicated proof is unaffected because it uses $2jb\ge4$.

The audit does not establish the restricted theory's contraction deficit, an energy-form comparison for individual states, an arbitrary joint volume/mesh limit, or a signed renormalized Wilson response. It does not verify the cited Lean builds, controls, fidelity theorem application, largest-plaquette lower-bound program or other manuscript lanes. No mathematical negative result was found within the challenged scope.
