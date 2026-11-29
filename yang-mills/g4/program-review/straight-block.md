# A uniform coercivity bound for Z4's constrained Gaussian

Z4 measured a minimum near 0.224528 for the squared lattice curl on a three-dimensional straight-path block, with seven tree links fixed and three straight averages fixed. The following lower bound holds between the sampled momenta, on any compatible periodic box and on the infinite block lattice. In dimension three it gives $2/105$. For the same construction in dimension four it gives $16/5187$. The constants suffice for exponential locality of this one Gaussian elimination step. The sharp constant and the interacting Wilson estimates remain open. [Z4's precise matrix and B0–B2 tests](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/2062050935d6efbe2bb45ce88124c803ba519fc4/yang-mills/z4/femto/constrbloch.py) · [Exact verification](bloch_certificate.py)

## Integer plaquette identity

Work in block units with fine sites $2u+s$, $s\in\{0,1\}^d$. Write $a_\mu(x)$ for a complex link field, $d_1 a$ for its forward oriented plaquette curl, and set all tree links to zero. The tree from each root $2u$ visits coordinates in descending order. Use precisely Z4's average
$$
 Q_\mu(u)=2^{-d}\sum_s [a_\mu(2u+s)+a_\mu(2u+s+e_\mu)].
$$
Let $b_\mu(u)$ be the integral on the two-edge path from $2u$ to $2u+2e_\mu$. For an edge $e=(2u+s,\mu)$, join its endpoints to their roots by their tree paths. If $s_\mu=1$, close the path with the reverse of the coarse two-edge path. If $s_\mu=0$ both roots coincide. Sorting the signed steps by coordinate fills each loop by finitely many oriented unit plaquettes. Call its signed plaquette sum $F_e$. The tree condition gives
$$
 a_e=F_e(d_1a)+s_\mu b_\mu(u).
$$
Each pair in $Q_\mu(u)$ crosses the block boundary exactly once from block $u$. Thus, at $Q=0$, $b_\mu(u)$ equals minus the average of the two $F$'s in those pairs. Substitution yields $a=R d_1 a$ for a finite, translation-covariant rational matrix of shifts $R$. No small-angle or finite sampling argument enters this identity.

The code expands each resulting row back into individual links, subtracts the average term, and checks that all surviving coefficients are on fixed tree links. This also checks the orientation and phase factors across blocks before taking absolute values. At unit Bloch phases, row and column sums of absolute coefficients before summing translated copies majorize the actual matrix norms. The Schur bound gives $\|R\|_2^2\le\|R\|_\infty\|R\|_1$.

| Dimension | Link coordinates per block | Largest row sum | Largest column sum | Lower bound for $\|d_1 a\|^2/\|a\|^2$ |
| --- | ---: | ---: | ---: | ---: |
| 3 | 24 | 5 | $21/2$ | $2/105$ |
| 4 | 64 | $91/8$ | $57/2$ | $16/5187$ |

The norms sum each positively oriented link or plaquette once, as in Z4's matrix $D^*D$. Fourier decomposition gives the stated box and infinite-lattice bounds. The argument applies separately to each Lie-algebra component at the identity background.

## A genuine two-period estimate for this Gaussian

Eliminate the tree links and then one crossing link in each direction, for instance $(2u+e_\mu,\mu)$. Its coefficient in $Q_\mu(u)$ is $2^{1-d}$ and it occurs in no other block's average. This follows by listing the starts $s=0,e_\mu$ along that line. Other terms can include internal links in a neighboring block. Thus the embedding $J$ of free coordinates uses only finitely many shifts with fixed coefficients, uniformly on all tori. It retains an identity on the free rows. The number of free coordinates per block is $h=d2^d-(2^d-1)-d$.

For $K=J^*d_1^*d_1J$ and $G=J^*J$, we have $K\ge cI$ with the tabulated $c$ and $G\ge I$. Each has a common finite cutoff-independent upper bound on its norm for that dimension, by finite range. The determinant of the restricted quadratic form in the induced Euclidean metric is $\det K/\det G$. If the integral instead uses delta functions for tree and average constraints, direct elimination gives a constant Jacobian per block and the fluctuation determinant is proportional to $(\det K)^{-1/2}$. This distinction matters for separate normalizations. The local Jacobian cancels exactly upon doubling the time period.

Fix the spatial block torus. For either positive finite-range operator $A=K,G$, choose $0<c_A I\le A\le U I$ with $U>c_A$, put $q=1-c_A/U<1$, and take an integer $\rho\ge1$ at least the largest temporal shift in $A$ in block units. Write $\ell_M(A)$ for the log determinant **per spacetime block**, at temporal period $M$ blocks. The constant term $h\log U$ cancels. In the power series for $\log(I-(I-A/U))$, the normalized traces of $(I-A/U)^j$ at periods $M$ and $2M$ coincide for $j\rho<M$, since every returning path then has zero temporal winding. Spatial winding is identical in both geometries. The tail gives, with $m=\lceil M/\rho\rceil$,
$$
 |\ell_M(A)-\ell_{2M}(A)|\le 2h\sum_{j\ge m}q^j/j
 \le \frac{2h q^m}{m(1-q)} .
$$
For unnormalized logs multiply the right side by $2M$ times the spatial block count to bound $|2\log\det A_M-\log\det A_{2M}|$. The same path series for $A^{-1}$ yields exponential decay in block distance. Finite-range multiplication by $J,J^*$ preserves this decay for the constrained covariance $JK^{-1}J^*$. These bounds are uniform in the spatial periods. They rely on matching the same local operator before periodization.

This proves the Gaussian winding estimate for the specified straight average on the identity background. Bałaban's gauge-covariant average, correlated backgrounds, and scale-dependent Wilson fluctuation factors still require their own comparison. In physical units the range of one block and the number of blocks change at every scale. Summing the individual estimates needs the actual normalization and scale weights. [Bałaban's variational theorem](https://doi.org/10.1007/BF01229381) · [Z4's continuum reduction, G.24–G.26](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/2062050935d6efbe2bb45ce88124c803ba519fc4/yang-mills/z4/femto/NOTE.md)
