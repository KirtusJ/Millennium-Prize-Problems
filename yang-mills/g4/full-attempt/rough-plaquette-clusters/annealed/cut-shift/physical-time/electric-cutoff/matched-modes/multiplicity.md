# Low-energy multiplicities after removing a score space

Let $A=I-U^k$ on the physical vacuum complement. Write its ordered lower spectral values as $d_j$ and the corresponding Ritz values on the orthogonal remainder as $d_{j,R}$, counting multiplicities by min–max. At a finite regulator $U$ is compact, so below $1$ only isolated finite clusters occur. For **every** $j$ with $d_j\le1/2$ and $k\ge4K$, the form estimate $P\preceq K(I-U)$ of [the Wilson score comparison](gap-comparison.md) gives
$$
 d_j\le d_{j,R}\le(1+4K/k)d_j .
$$
The same constant applies if the number of low states grows with the volume.

Indeed let $E$ be the span of the first $j$ eigenvectors. On $E$, $1-x\le 2(1-x^k)/k$ for the one-step spectral parameter $x$, because $x^k\ge1/2$. Thus $\|P|_E\|^2\le q=2Kd_j/k\le1/2$. Mapping $E$ by $R=I-P$ preserves its dimension. For any unit $u\in E$, write $w=Ru/\|Ru\|$. Then $\|(I-\Pi_E)w\|^2\le q/(1-q)$ because $(I-\Pi_E)Ru=-(I-\Pi_E)Pu$. The subspace $E$ reduces $A$, even when $j$ splits a degenerate cluster. Hence $\langle w,Aw\rangle\le d_j+(1-d_j)q/(1-q)\le(1+4K/k)d_j$. Use this $j$-dimensional trial space for the upper min–max estimate. Restriction to $\operatorname{ran}R$ gives the lower one. This is a physical Wilson estimate for the specified score spaces through their Dirichlet form cost. Its spectral argument is also consistent with classical angle-dependent Rayleigh–Ritz bounds. [Zhu–Argentati–Knyazev](https://arxiv.org/abs/1207.3240) · [Argentati–Knyazev–Paige–Panayotov](https://arxiv.org/abs/math/0610498)

In particular at any $0<s<1/2$ the number of remaining Ritz deficits at most $s$ lies between the original counts at $s/(1+4K/k)$ and $s$. Such a count alone does not construct limiting eigenvectors or their observable insertions. For B4's comparison, the law for $\operatorname{ran}R$ here still involves the full interacting Wilson vacuum. An actual inter-mesh transfer comparison is a separate step.
