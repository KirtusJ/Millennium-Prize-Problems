# Signed reweighting in the unrestricted periodic Wilson measure

Keep the gauge-invariant face and curvature statistic [defined in PR #59](../wilson.md). Write $X$ for the rooted, $\sqrt\beta$-scaled three-colour cut vector, $F=|X|^2$, $c=\mathbb EG>0$, $\sigma^2=\operatorname{Var}F>0$. Expectations in this section are for the unrestricted four-dimensional periodic law. The population target is $d_W=\operatorname{Cov}(G,F)/(c\sigma)$.

## Integrate the source and cut independently at a common exterior

At the source integrate the even transverse parity among the changing direction-1 links, using the [one-face formula](../sheets.md). At the cut integrate direction-1 links of a chosen $y+z$ parity, in coordinates relative to the root. Omit the line $y=z=0$ so every root path in the observable stays fixed. If the cut neighbours the source in periodic time, also omit its whole changed-link footprint $0\le x<\ell,\ 0<y,z<\ell$. Work on even transverse periods. Call the remaining shared exterior $\xi$. These conditional variables all have single-link Wilson laws given $\xi$: transverse neighbours have opposite parity, longitudinal neighbours never occur as two direction-1 links in a plaquette, and the only possible cross-time common plaquettes would require coinciding spatial positions at adjacent times. The footprint exclusion also keeps $G$ independent of the selected cut links. Both the angular source frames and the cut transport paths are functions of $\xi$. Consequently, with $g=\mathbb E[G\mid\xi]$ and $h=\mathbb E[F\mid\xi]$,
$$
 d_W=\frac{\operatorname{Cov}_\xi(g,h)}{c\sigma}.
$$
This is one signed covariance under the actual Wilson marginal, including its link partition factors. Replacing $\sigma$ by the smaller standard deviation of $h$ would change the target. [Lüscher and Weisz on sublattice integration](https://arxiv.org/abs/hep-lat/0108014)

On the chosen cut links $X=A+\sum_i M_i U_i$, linear in real unit quaternions because each contributing plaquette meets at most one chosen link and quaternion inversion is linear. Incorporate $\sqrt\beta$ into $A,M_i$. A conditional link has density proportional to $\exp(t\,p\cdot U)$ on $S^3$ with a unit pole $p$ when $t>0$. Put $z(t)=2I_1(t)/t$, $a=z'(t)/(tz(t))$, $m=ta$. Differentiating the radial normalizer gives $\mathbb EU=mp$ and
$$
 C_i=\operatorname{Cov}(U)=aI+(1-4a-m^2)pp^\top .
$$
For the second identity use $z''+3z'/t=z$, obtained from the power series of $z$. At $t=0$ the mean is zero and $C_i=I/4$. Independence gives the explicit scalar
$$
 h=\left|A+\sum_i M_i\mathbb EU_i\right|^2+\sum_i\operatorname{tr}(M_i C_i M_i^\top).
$$
The source integral and this positive cut second moment can be evaluated separately on every exterior. [Implementation](cut_average.py) · [Periodic seam, gauge and angular-moment tests](verify_cut.py)

## Which exterior pairs contribute?

For two independent exteriors define $L=(g-g')(h-h')/(2c\sigma)$. Its population mean is $d_W$. For any exterior event $B$ with probability $p$, the both-in contribution is $p^2\operatorname{Cov}(g,h\mid B)/(c\sigma)$ when $p>0$. The omitted contribution has absolute value bounded by
$$
 \sqrt{\frac{\mathbb E[(g-g')^2\mathbf1_{\rm omitted}]}{2c^2}}\,
 \sqrt{\frac{\mathbb E[(h-h')^2\mathbf1_{\rm omitted}]}{2\sigma^2}} .
$$
The second factor is at most one by total variance. Estimating a covariance conditional on typical exteriors alone discards the mixed pairs as well as the both-out pairs. A positive or negative shift of fixed size would suffice for the squared reflection test; either sign requires control of that omitted contribution.

The tables use the empirical product distribution of translated origins within each stream, hence all ordered pairs including the diagonal with the full squared sample count. This is an algebraic decomposition of a sample covariance. The rows of a Markov chain and origins drawn on the same configuration do not constitute independent equilibrium draws. “Central” denotes the middle ranks of the **measured face weight**, trimming $\lfloor n/10\rfloor$ at each end. It is separate from the good-plaquette event in the analytic estimates. Source directions were averaged over five antipodal pairs per origin with an order-22 link quadrature. The corresponding population identity uses the full direction integral.

| Data | Spatial size | Start | Face integrated | Face and cut integrated | Both central | Mixed | Both outside |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: |
| Earlier histories | 14 | cold | −0.0032 | −0.0022 | +0.0151 | −0.0149 | −0.0025 |
| Earlier histories | 14 | hot | +0.0482 | +0.0032 | +0.0176 | −0.0107 | −0.0038 |
| Earlier histories | 28 | cold | −0.2197 | −0.0418 | +0.0179 | −0.0565 | −0.0032 |
| Earlier histories | 28 | hot | −0.0855 | −0.2113 | −0.0353 | −0.1326 | −0.0434 |
| Fresh | 14 | cold | +0.0217 | +0.0188 | +0.0030 | +0.0130 | +0.0028 |
| Fresh | 14 | hot | +0.0400 | +0.0302 | +0.0068 | +0.0192 | +0.0041 |
| Fresh | 28 | cold | −0.2049 | −0.0838 | −0.0386 | −0.0452 | −0.0000 |
| Fresh | 28 | hot | +0.0617 | +0.1184 | −0.0015 | +0.0966 | +0.0233 |

The matched geometries are $14^3\times4,\ell=2,\beta=3.196581051$ and $28^3\times8,\ell=4,\beta=3.493705679$. The new streams used separate seeds, 32 burn-in sweeps, ten readings four sweeps apart and sixteen translated origins per reading. The four older histories reproduce the published face, cut and mixed moments before integrating cut links. Across all eight streams the signed covariance with the conditional-noise trace has magnitude below $0.0005$ in original standardized units. The change in the squared conditional mean accounts for most of these samples' signal. The fresh fine hot stream reverses sign relative to both earlier fine streams. Its mixed pairs outweigh its central pairs. These bounded runs give no equilibrium or refinement certificate. [All origin readings](measurements.json) · [Recompute the pair decomposition](paired.py) · [Matching method](https://arxiv.org/abs/2003.13734)

## How much of the specified observable lies outside the pinned tube?

Each orientation of $q$ has at most $M_1^3$ spatial modes on $N^3$ sites, where $M_1$ is the number of one-dimensional retained frequencies. Cauchy–Schwarz in Fourier inversion gives $|q(x)|^2\le (M_1/N)^3\sum_y |q(y)|^2$ separately for each orientation. The source box contains $\ell^2(\ell+1)$ plaquettes of each measured orientation. Its fraction of squared coefficient weight is therefore at most $\ell^2(\ell+1)(M_1/N)^3$, with limiting upper bound $(2\pi)^{-3}\simeq0.00403$ for $\ell,N/\ell\to\infty$. On the two measured geometries that fraction computed directly is only 0.001440 and 0.001507. Coefficient power by itself does not determine a Wilson variance. This calculation explains why discarding the exterior curvatures requires an additional correlation estimate even after the [time exterior](periodic-time.md) has been controlled.

There is a second effect from the specified ordered paths. The two orientations of $q$ have the same longitudinal factor $f(x)$, the band projection of the indicator of $0,\ldots,\ell-1$. The reflection $x\mapsto\ell-1-x\bmod N$ preserves its squared magnitude. For even $N,\ell$, this splits the complement of that interval into halves with equal weight. The fraction of coefficient power at $x\ge(N+\ell)/2$ is at least $(1-\ell M_1/N)/2$, by the one-dimensional projection bound. Its limiting lower bound is $(1-1/(2\pi))/2\simeq0.4204$. Thus a substantial part of the prescribed test uses first-direction paths longer than half the spatial period, even when the source is small. [Exact finite-weight calculations](spatial.py)

Let $W_1$ be the product around the positive direction-1 circle based at the cut root. For the high-$x$ group only, replace the first path segment by its negative-direction shortcut; keep both other segments. The positive segment equals $W_1$ times the shortcut since the common backtracking edges cancel in order. If $Y$ is the short-transported high-group sum and $A$ is the original remaining sum, then exactly
$$
 F=|A|^2+|Y|^2+2A\cdot\operatorname{Ad}(W_1)Y .
$$
All three scalars are gauge invariant. Each selected cut direction-1 link contributes at one $x$ only. The conditional noises of the two groups are independent given $\xi$, and $W_1$ is fixed in this integration. Thus the cross term is available from the two conditional vector means. Replacing $\operatorname{Ad}(W_1)$ by the identity defines a different diagnostic. In particular, gauge invariance does not justify averaging $W_1$ as an independent Haar variable. [Fresh-stream decomposition](winding.md)
