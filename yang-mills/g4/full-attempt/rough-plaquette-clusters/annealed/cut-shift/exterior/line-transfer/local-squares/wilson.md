# The signed two-square response has a local representative in three spatial directions

Work in the unrestricted periodic four-dimensional $SU(2)$ Wilson measure $\mu$, with the original log-additive source $G$, $\nu=G\mu/\mu G$, and $\sigma^2=\operatorname{Var}_\mu F$ for the original coherent square. Let $S_2$ be the sum of the two original group squares defined in [the first-line calculation](../wilson.md). All colour vectors below include the original $\sqrt\beta$ when squared observations are formed. Fix $j>0$, $m=j\ell$ even, $k=m/2$, even spatial period $N$, even $\ell$, and $P\ge 2m+2$. Take $\beta=\Theta(\log N)$, $\ell\to\infty$, $\ell\le\beta^{1/64}$. The observation time is eventually separated from every link used by the source by at least one full time step.

**Proposition.** Set $R=\lceil(1+\beta)^{40}\rceil$. There is an explicit nonnegative observable $S_{\rm loc}$ using only links of the middle time slice within the signed coordinate cube $[-R-1,R+1]^3$ such that
$$
 \max_{\rho=\mu,\nu}\frac{|\rho(S_2-S_{\rm loc})|}{\sigma}\longrightarrow0.
$$
The same statement holds with $F$ in place of $S_2$. In particular the signed responses of all three observations differ by $o(1)$ on the **original scale**. The proposition estimates their means. It allows large differences on individual fields. If $aN$ is fixed, the cube has vanishing physical diameter. All exterior links, including their effects on this cube's marginal, retain their Wilson distribution. At fixed $j$ the physical time separation $ak$ also tends to zero.

## Wilson bound for a pair of transported plaquettes

The ordered positive-coordinate paths form a tree on the representatives $0,\ldots,N-1$ in each coordinate. For a plaquette $p$ at $v$ write $Y_p=\operatorname{Ad}(T_v)\operatorname{Im}U_p$, with the unscaled quaternion vector part. For $p,p'$ based at $v,w$, cancelling the common prefix reduces $Y_p\cdot Y_{p'}$ to endpoint vectors contracted along the tree path of length $d_T(v,w)$. That simple path has at most five straight segments. For distinct $x$ coordinates its directions, allowing zero lengths, are $-z,-y,\pm x,+y,+z$. If $x$ agrees the path has at most three segments, and if $x,y$ agree it has at most one. No geometric edge occurs twice.

Choose a longest segment. Leave random its links except those on either endpoint plaquette perimeter, and condition on **every other link**. The exclusions remove at most eight geometric links, counting both traversals of an edge as the same link. All factors except the selected adjoints are now fixed. No Wilson plaquette contains two selected links since opposite parallel edges differ in a transverse coordinate and periods exceed two. Conditional Haar measure factors over them, with staple parameter at most $6\beta$ for each. The positive source is measurable in the exterior at the separations above, so the same kernels hold under $\nu$. Inverse links have transposed adjoint means. By the [one-link character calculation](../wilson.md), each mean has operator norm at most $\kappa=6\beta/(4+6\beta)$. Inserting the means in their original order gives
$$
 |\rho(Y_p\cdot Y_{p'})|\le\kappa^{\max(0,d_T(v,w)/5-8)}
       \le C\exp[-c\,d_T(v,w)/(1+\beta)] .
$$
The estimate includes coincident sites, overlapping endpoints and both measured orientations. It does not require factorization on the bent path. Sublattice integration exploits the same locality of the Wilson action. The decay here comes from the adjoint factors on a specified open segment. [Lüscher–Weisz](https://arxiv.org/abs/hep-lat/0108014) · [NIST modified Bessel recurrences](https://dlmf.nist.gov/10.29)

Tree distance dominates periodic nearest-neighbour distance. The sum of the last exponential over a spatial slice is bounded by $C(1+\beta)^3$ using three geometric series in signed coordinates and the two possible face orientations. This bound holds for every row and column. Applying $2|a_pa_{p'}|\le a_p^2+a_{p'}^2$ gives for every real mask $a$
$$
 \rho\left|\sqrt\beta\sum_p a_pY_p\right|^2
       \le C\beta(1+\beta)^3\sum_p a_p^2 .
$$

## Removing the Fourier tails

Use a cube of base sites $W^3$, $W=\{0,\ldots,R\}\cup\{N-R,\ldots,N-1\}$. The single-axis projection kernel for $1/2\le\ell|p|\le1$, with $p$ in radians per lattice site, has modulus at most $C\min(1/\ell,1/(1+d))$ at circular distance $d$ from zero. This follows from the number of retained modes and the geometric-series bound for the two frequency intervals. The indicator and sine profiles have mass $O(\ell)$, and the forward difference of the unfiltered sine has absolute mass $O(1)$. All are supported within one site of $[0,\ell]$. Convolution puts each undifferentiated filtered profile below $C\min(1,\ell/(1+d))$ and its filtered difference below $C\min(1/\ell,1/(1+d))$, now with distance to the support. For $R\gg\ell$ their full squared norms are $O(\ell)$ and $O(1/\ell)$, and their squared tails outside $W$ are $O(\ell^2/R)$ and $O(1/R)$. Each coefficient of the spatial curl $q$ is $2/\ell$ times the product of two ordinary factors and one differentiated factor. Squaring, summing and taking the union over the three coordinates gives
$$
 \sum_p q_p^2\le C/\ell,\qquad
 \sum_{\operatorname{base}(p)\notin W^3}q_p^2\le C/R .
$$
Inside each of the two original squares discard the tail. Cauchy–Schwarz on its cross with the retained vector, followed by the row estimate and [original Wilson variance floor](../../../wilson.md), bounds the change of mean divided by $\sigma$ by
$$
 C(1+\beta)^{19}\big(\ell^{7/2}R^{-1/2}+\ell^4/R\big)=o(1).
$$
The same argument works for a single coherent square. There are only two original squares at this stage.

## Which transports survive?

Partition the retained base sites in the following order. The two plaquette orientations at a site always belong to the same group.

| First applicable condition | Sites sharing a square | Short path from the group's root |
| --- | --- | --- |
| $z\ge N-R$ | Fixed $(x,y)$ | From $(x,y,0)$ go backwards to $z$. |
| $z\le R,\ y\ge N-R$ | Fixed $x$ | From $(x,0,0)$ go backwards to $y$, then forwards to $z$. |
| $z,y\le R$ | Two groups, one for each side of $x$ | From $(0,0,0)$ go by the short first segment to $x$, then forwards to $y,z$. |

Within each group the original transport differs from the displayed one by a **single common left factor**. For a high last coordinate the forward transport equals the full cycle based at zero in that coordinate times the reverse segment. The preceding tree prefix is shared, and the following short segments are identical. The common adjoint cancels pointwise in the norm. In particular there is no need to align fields at different $(x,y)$ in the first row, which could introduce another winding. Define $S_{\rm loc}$ by summing these group norms squared with the original $\sqrt\beta q_p$. Each is gauge invariant. Each path and endpoint plaquette fits in the stated signed cube, which embeds without identifying opposite faces for large $N$.

Distinct groups have tree distance at least $N-2R$. For a high $z$ endpoint, a path to another $(x,y)$ has to return to $z=0$, or a path to low $z$ on the same branch traverses the intervening interval. With both $z$ low the same argument applies to high $y$ on a fixed $x$. With $y,z$ low only the two opposite $x$ groups remain. Each group lies in a single original $x$ square. The sum of the discarded pair means is at most $C\beta(\sum|q_p|)^2\exp[-c(N-2R)/(1+\beta)]$; even the crude $\sum|q_p|\le C N^{3/2}/\sqrt\ell$ suffices after division by $\sigma\ge c\beta(1+\beta)^{-16}\ell^{-4}$. This proves the proposition for both $F$ and $S_2$.

The number of local squares can grow with $R$. Their positivity on each configuration gives no sign to the difference of two expectations. The next estimate concerns the change of their local mean under the normalized source. [Positive Gaussian calibration](maxwell.md) · [Signed Wilson test](response.md) · [Noncommuting transport and incidence checks](groups.py)
