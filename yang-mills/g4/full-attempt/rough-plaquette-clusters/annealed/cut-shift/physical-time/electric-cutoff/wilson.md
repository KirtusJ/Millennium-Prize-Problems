# Joint electric-spin tails in the four-dimensional Wilson transfer

Fix an isotropic four-dimensional Wilson lattice with periodic spatial side $N\ge4$, spacing $a$, $E=3N^3$ spatial links and positive coupling $\beta$. Work on raw spatial links with product Haar measure. The symmetric one-step kernel integrates all temporal links and includes half the spatial action at each end. Integration gives the independent end gauge projections. On the physical subspace the transfer is positive with a positive simple top eigenvalue $\lambda_0$. Set $U=T/\lambda_0$ and $H=-a^{-1}\log U$ on its positive physical spectral space. The integer $n=2j$ labels an $SU(2)$ spin. Let $Q_{e,n}$ be the Haar Fourier projection on link $e$ to all spins with label at least $n$. These projections commute with one another and with the site-gauge action. They need not commute with $T$. [Wilson transfer construction](https://doi.org/10.1007/BF01614090) · [Compact group complexification](https://www.sciencedirect.com/science/article/pii/S0022123684710640)

**Joint bound in the actual Wilson law.** For any set $S$ of output spatial links, with no restriction on shared plaquettes, and any $u>0$, define
$$
 b(u)=\cosh u-1+\tfrac12(\cosh(4u)-1),\quad
 m_n(u)=\frac{\sinh((n+1)u)}{(n+1)\sinh u},\quad
 q=\frac{\exp[\beta b(u)]}{m_n(u)}.
$$
Then for all integers $k\ge1$,
$$
 \left\|\left(\prod_{e\in S}Q_{e,n}\right)U^k\right\|_{\rm op}
 \le \min(1,q^{|S|}).
 \tag{1}
$$
For one link, or a set sharing no spatial plaquettes, replace $b(u)$ by $3(\cosh u-1)$. The statement is an operator bound on arbitrary input states. It also bounds the coupling to any chosen coarse subspace by composition with its orthogonal projection.

**Continuation of one endpoint.** Regard a spatial $SU(2)$ link as a real unit quaternion $x$. Continue each selected link independently to $(\cosh u+iX\sinh u)x$ in the complexified group, where $X$ is a real unit imaginary quaternion and $i$ is the commuting complex scalar. In a reversed traversal use the group inverse, which inserts $\cosh u-iX\sinh u$ on the other side. The real Wilson trace on $SU(2)$ continues as half the ordinary trace. Expand a plaquette with $r$ selected occurrences. Each coefficient before the explicit power of $i$ is the scalar part of a product of real unit quaternions and hence real, bounded by one. Odd terms contribute no real part. The change of its real part has absolute value at most
$$
 (\cosh^r u-1)+\sum_{l\ge2,\ l\ {\rm even}}\binom rl\cosh^{r-l}u\,\sinh^l u
 =\cosh(ru)-1 .
$$
There is one full temporal plaquette at this end for each selected spatial link. Each such link occurs in four half-weight spatial plaquettes. By convexity $\cosh(ru)-1\le r(\cosh4u-1)/4$ for $0\le r\le4$. The modulus of the entire continued Boltzmann integrand is therefore at most $\exp(\beta b(u)|S|)$ times its value at the original real links, with all other links held fixed. This stays true after averaging axes and integrating the temporal links. If at most one selected occurrence appears in any plaquette, the exponent per link is $3\beta(\cosh u-1)$.

Let $M_{u,e}$ denote this axis-averaged left translation on the analytic output kernel. In label $l$ it multiplies by $m_l(u)$. To justify the multiplier without continuing a general $L^2$ state, start with **real** rotation angle $\theta$. Haar averaging the rotation axis and Schur's lemma give the multiplier $\sin((l+1)\theta)/[(l+1)\sin\theta]$. Integrate a finite output matrix coefficient against the slab kernel. Both the coefficient integral of the rotated kernel and the character multiplier continue holomorphically in $\theta$ on compact parameter sets by bounded finite-lattice integrands. Evaluate at imaginary angle; the endpoints at $\sin\theta=0$ are removable. Repeat one variable at a time. The continued averaged kernel acts as a bounded operator, since its absolute value is dominated by the positive real kernel times the stated factor. Specifically $|Bf(x)|\le\exp(\beta b(u)|S|)T|f|(x)$ for arbitrary $f$. By Parseval and monotonicity of $m_l(u)$ in $l$, projecting $Tf$ to all selected labels at least $n$ costs at most $m_n(u)^{-|S|}\|Bf\|_2$. This proves (1) for $k=1$; the remaining factors of $U$ are contractions.

**Physical low-energy states.** For a unit vector $\psi$ in the full spectral subspace $0\le H\le\Lambda$, write $\psi=Ue^{aH}\psi$. If the commuting electric labels are jointly observed on this state,
$$
 \Pr_\psi\{n_e\ge n\ \text{for every }e\in S\}
       \le e^{2a\Lambda}\min(1,q^{2|S|}).
 \tag{2}
$$
In particular this holds in the actual finite-box vacuum. There is only one factor $e^{2a\Lambda}$ for the entire set. With projections at both endpoints and $k\ge2$, applying (1) at each end gives $\|Q_S U^k Q_R\|\le q^{|S|+|R|}$ when $q<1$. Here $Q_S$ denotes the joint upper-spin projection.

For $\beta\ge1$, choose $u=(2\sqrt\beta)^{-1}$ and $n+1\ge16\sqrt\beta$. Since $\beta(\cosh(v/\sqrt\beta)-1)\le\cosh v-1$ and $\sinh x/x$ increases for positive $x$,
$$
 q\le e^{b(1/2)}\,\frac{\sinh(1/2)}{1/2}\,\frac{8}{\sinh8}<0.026 .
$$
Use the graph on spatial links joining pairs sharing a spatial plaquette. Its degree is at most 12. There are at most $E\,12^{2(m-1)}$ connected subsets of size $m$: traversing a rooted spanning tree generates a walk of length $2(m-1)$, whose visited vertices determine the set. A cluster with at least $m$ links contains such a connected subset. Hence
$$
 \Pr_\psi\{\text{a high-spin cluster has size at least }m\}
 \le E\,e^{2a\Lambda}12^{2(m-1)}(0.026)^{2m}.
$$
At fixed physical spatial volume and bounded physical energy, taking $m=\lceil c\log N\rceil$ with $c>3/[-\log(144(0.026)^2)]$ makes this probability tend to zero. With probability tending to one the maximum cluster diameter in physical units is $O(a\log N)$. This statement concerns electric representation measurements in a quantum slice state. The Euclidean event of large magnetic plaquette action is a different measurement.

**Global cutoff and the two leading transfer levels.** If $P$ keeps every link label below $n$, commuting projections and the sharper single-link estimate give
$$
 \|(I-P)U\|\le\sqrt E\,e^{3\beta(\cosh u-1)}/m_n(u)=:\epsilon .
$$
Using $(I-P)U+PU(I-P)$ gives $\|U-PUP\|\le2\epsilon$. At $u=1$ and $\beta=O(\log N)$, taking $n=C\log N$ with sufficiently large $C$ makes the bound $o(N^{-p})$ for any specified $p$. At fixed physical spatial size $a\asymp N^{-1}$ choose $p>1$ for one-step physical energies. The direct [local polynomial construction](polynomial.md) also approximates the entire spacetime law. The remaining gap question concerns a growing collection of coupled low-spin gauge-invariant states. Short high-spin clusters do not exclude collective low-energy modes supported in that collection.

## General compact connected simple groups

Use a fixed finite-dimensional faithful unitary action representation, normalized real trace, and a fixed invariant metric. Realify the representation by doubling its real dimension relative to its complex dimension; the normalized realified trace is exactly the normalized real part of the original trace. Choose nonzero Lie algebra element $X$ with realified operator norm $\|dR(X)\|\le1$, rotate it by Haar conjugation, and average the two signs. The real representation matrices are orthogonal. In the Taylor series of the continued plaquette trace every order-$l$ coefficient has absolute value at most the corresponding coefficient of $\exp(ru)$ and carries the scalar $i^l$ times a real trace. Subtract the zeroth order and keep even orders. This gives the same $\cosh(ru)-1$ bound and the same boundary exponent. Analytic continuation can again be justified by first treating real rotations. The use of the complexified real representation retains the dual part of the Wilson action.

In an irreducible unitary representation $\pi$, the axis and sign average is scalar with value the average of $\cosh(u\lambda)$ over eigenvalues $\lambda$ of $i\,d\pi(X)$ with multiplicities. The invariant trace form is proportional to the metric on a simple algebra. Summing over an orthonormal basis shows that the mean of $\lambda^2$ is $C_\pi\|X\|^2/\dim G$ for the positive Casimir $C_\pi$. Convexity of $z\mapsto\cosh(u\sqrt z)$ on $z\ge0$ gives a lower bound $\cosh(u\|X\|\sqrt{C_\pi/\dim G})$. Thus (1)–(2) hold for the projector to $C_\pi\ge c$ with $m_n$ replaced by this lower bound at $c$. For instance $\|X\|\sqrt{c/\dim G}\ge16\sqrt\beta$ makes the ratio at $u=(2\sqrt\beta)^{-1}$ at most $e^{b(1/2)}/\cosh8<0.004$. Constants refer to the chosen action representation and metric. This transfer estimate applies group by group. [Representation formulation of lattice gauge theory](https://arxiv.org/abs/hep-th/0008095) · [Clay problem and continuum requirements](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf)
