# Allowing exceptional boundary data in the physical-box comparison

In the [weighted cube test](boxes.md), a rare exceptional boundary can attract a slow eigenfunction even when its equilibrium probability is small. The following sufficient condition charges the energy of that eigenfunction explicitly. Use the same $G,B_z,W_1,W_2,D_R$ and suppose the weighted conditional gap is at least $\gamma$ on the complement of an exterior-measurable event $H_z$. On $H_z$ use only positivity. Choose a set $A_z$ of exterior links in a shell of fixed thickness $b$ about the cube, such that no two belong to a common plaquette. Let $P_z=\prod_{j\in A_z} E_j$. Assume that for every configuration of the unresampled links,
$$
 P_z\mathbf1_{H_z}\le\epsilon .
 \tag{1}
$$
This is a one-layer conditional probability bound. A small unconditional frequency of $H_z$ is a weaker statement.

Use $U_R$ as an upper bound, for any fixed $e$, on the sum over translates of its interior weight when $e$ shares a plaquette with $A_z$. Use $S_R$ as an upper bound on the number of translates whose exterior shell contains any fixed $j$. For the cube and tail weight in the preceding note, $U_R=O(R^2)$, since an inside neighbour of any outside link has tail within one layer of a face and weight $O(1/R)$. With fixed shell thickness $S_R=O(bR^3)$ by counting the translated shell at that link. The factor is a site count for a fixed direction. Then
$$
 g\ge \frac{\gamma[(1-2\epsilon)W_1-U_R-34S_R]-18D_R}
                   {W_2+2\gamma S_R}.
 \tag{2}
$$
A positive physical-scale inverse-square margin in (2) suffices for the same transfer result. One can split the exceptional set into a finite union of masks satisfying (1) on different independent classes, adding each mask's losses. This result is useful only alongside a lower bound on the weighted gap for the remaining exteriors.

**Proof.** The projections in $P_z$ commute and their product is conditional integration over that class. For $v=Q_e f$, orthogonal projection, Jensen and (1) give
$$
 \|\mathbf1_{H_z}v\|^2\le2\epsilon\|v\|^2+2\|(I-P_z)v\|^2
 \le2\epsilon\|v\|^2+2\sum_{j\in A_z}\|Q_jv\|^2 .
$$
Use this when no $j$ shares a face with $e$ so that $\|Q_jQ_e f\|^2=\langle f,Q_jQ_e f\rangle$. For a neighbouring $e$ simply use $\|Q_e f\|^2$. Summing with its weight over $e,z$, an ordered far pair gets coefficient at most $2S_R$ because each individual weight is at most one. The sum of all ordered far-pair products is bounded above by $G^2+17G$: expand $G^2$, subtract $G$, and bound the negative of the near-pair anticommutators by $18G$. Therefore the total energy on exceptional exteriors is at most
$$
 (2\epsilon W_1+U_R+34S_R)\langle f,G f\rangle+2S_R\|G f\|^2 .
$$
Since $H_z$ is exterior-measurable it commutes with every interior update in that cube. Integrate its complement's local inequality, sum over cubes, and use the upper comparison $\sum_z B_z^2\preceq W_2G^2+18D_RG$. This proves (2) for all test functions, including those concentrating their update energy on atypical fields.

**Wilson boundary tests for which (1) is explicit.** Fix a list of exterior plaquettes along the boundary, each with one separately chosen pivot link absent from the other faces, with pivots in one independent class. Conditional on all other links the pivot heat baths factor. Their densities relative to Haar are bounded by $C(1+\beta)^{3/2}$ by the exact spherical integral at concentration at most $6\beta$. The Haar density of the normalized trace on $[-1,1]$ is bounded by $2/\pi$. Thus the probability that a given trace lies in an assigned interval of length $\delta$ is at most $p=C'(1+\beta)^{3/2}\delta$, even for intervals determined by the nonpivot links. If the proposed defect needs at least $\theta n$ of $n$ such hits with $p<\theta$, the conditional binomial Chernoff upper bound supplies $\epsilon=\exp[-nD(\theta\|p)]$ uniformly in the rest. These masks test thin boundary features. They place no restriction on generic rough faces.

A second possible marker uses the exterior-only staple sum $S_{\rm out}$ of an exterior pivot. If $m$ of its six staples involve unknown interior links, the observable
$$
 D_{\rm out}=\beta[\,|S_{\rm out}|-U\cdot S_{\rm out}-2m\,]_+
$$
is bounded above by the full heat-bath innovation $\kappa(1-U\cdot V)$, where $\kappa V$ is the full staple sum times $\beta$. This follows from the triangle inequality and $|S_{\rm miss}|\le m$. For a central heat bath the exponential moment of half that innovation equals $e^{\kappa/2}d_0(\kappa/2)/d_0(\kappa)$ and is uniformly bounded, using $d_0(k)\asymp e^k/(1+k)^{3/2}$. For the independent class of pivots the single tails and product Chernoff bounds therefore remain valid on arbitrary backgrounds. All selected observables must be exterior-measurable, and other selected pivots must be absent from each staple set. Whether such markers characterize the boundaries on which physical-size Wilson boxes mix slowly remains open.

**A necessary scale check.** If a normalized physical connected correlation at a fixed positive separation stays above $q>0$ along refinement, the filtering inequality in the preceding note forces the time-uniform stochastic gap to be $O(a^2)$ on that family. For lattice lag $d$ and $k=\lfloor(d-1)/16\rfloor>0$, it gives $g\le18^2\sinh^2(\log(2/q)/(2k))$. Thus proving a stochastic rate much larger than $a^2$ would eliminate that positive-time physical signal. The program needs both a nontrivial continuum theory and an infrared lower energy bound.
