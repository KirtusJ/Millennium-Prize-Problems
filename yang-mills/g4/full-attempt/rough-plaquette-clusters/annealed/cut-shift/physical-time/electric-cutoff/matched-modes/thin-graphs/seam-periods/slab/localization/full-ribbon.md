# Opening every rung of a Wilson ribbon

On a one-plaquette-wide open strip of $L$ cells, retain both longitudinal rails and all $L+1$ transverse rungs. Keep the unused periodic directions and the exterior of the strip as in the [rectangle estimate](loops.md). With arbitrary Wilson exterior the unit-rate single-link conditional heat bath on these $3L+1$ links has gap
$$
 \operatorname{gap}\ \ge\ c\,e^{-6\beta}
 \tag{1}
$$
for an absolute $c>0$ independent of $L$. Rates at least $w_{\min}$ multiply this lower bound by $w_{\min}$. It therefore gives the interior form estimate on arbitrary joint functions of the entire strip and of the pinned cube exterior. For a strip in the core it beats inverse-square scaling when $\limsup\beta/\log R<1/3$. The prescribed $SU(2)$ slope $11/(3\pi^2)>1/3$ falls outside the certified range. This gives an explicit shortfall at matched refinement despite eliminating the dependence on the physical loop length.

### Comparing an interval of cells to single-link updates

Relative to a product of one-link staple tilts, the strip density consists of the $L$ elementary Wilson factors, one per cell. Include any pinned endpoint rung in its adjacent factor as fixed data. Order the remaining variables by the sequence rung, upper rail, lower rail, next rung, continuing to the end. Any prefix cut intersects at most one cell that has active variables on both sides. For independent configurations $X,Y$ from this law, form $Z_i=(Y_{\le i},X_{>i})$. The complementary splice is $(X_{\le i},Y_{>i})$. In the ratio of the original two densities to the two spliced densities all one-link factors cancel. Every cell cancels except possibly the one crossing the cut, whose ratio is at most $e^{4\beta}$. Integration over the complementary splice gives $\mathcal L(Z_i)\le e^{4\beta}\mu$.

Consecutive splices have the same coordinates outside $i$. Subtract from both values of $f$ their common one-link conditional mean computed with $\mu$. The elementary squared triangle inequality bounds the expected squared difference by $4e^{4\beta}\|Q_i f\|^2$. Telescoping and Cauchy–Schwarz over $n$ active variables give $\operatorname{Var}_\mu(f)\le2n e^{4\beta}\sum_i\|Q_i f\|^2$. This holds with arbitrary pinned rungs at either end and arbitrary single-link fields. Directly taking $n=3L+1$ would retain a length penalty.

### A spacing where the rung chain is weakly coupled

Integrate both private rails of each cell against their one-link product tilts. The remaining rungs form a nearest-neighbor Markov chain with positive unary factors and cell kernels in $[e^{-\beta},e^\beta]$. The same representation holds after conditioning rungs outside an interval. Every forward transition, including the arbitrary positive weight from the conditioned future, has total-variation contraction at most $q=\tanh\beta$. For two input rows the ratio of their normalized densities has maximum-to-minimum ratio at most $e^{4\beta}$. A unit-mean variable in $[m,M]$ has half its mean absolute deviation from one bounded by $(M-1)(1-m)/(M-m)$. Maximizing at fixed $M/m$ gives $(\sqrt{M/m}-1)/(\sqrt{M/m}+1)$. The same bound holds for reverse transitions.

For two rung sites $h$ cells apart, in a chain segment with arbitrary pinned exterior endpoints their maximal correlation is at most $q^h$. In fact the forward and reverse conditional kernels each contract oscillations by $q^h$. The self-adjoint positive forward–reverse composition contracts oscillations by $q^{2h}$ and fixes constants. Its $L^2$ spectral radius off constants is at most $q^{2h}$: iterate on bounded centered tests, bound their sup norm by their oscillation, and apply the spectral theorem and density. Taking a square root yields the maximal correlation. This argument allows arbitrary endpoint unary factors and finite intervals.

Take $h=\lceil2e^{2\beta}\rceil$, so $q^h\le e^{-2}<1/4$ since $1-q\ge e^{-2\beta}$. Select rungs $h,2h,\ldots$ up to the end, alternating their two colours. In the marginal chain on selected rungs the conditional pair of adjacent selected sites given the others has maximal correlation at most $q^h$. On a pair, the complementary conditional projections $Q_i,Q_j$ satisfy $\{Q_i,Q_j\}\succeq-q^h(Q_i+Q_j)$ by the two-projection angle identity. Nonneighbors commute and every site has degree at most two. Thus the marginal's sum of single-site projections has gap at least $g=1-2q^h\ge1/2$.

Let $P_E,P_O$ be the conditional expectations onto just the even or just the odd selected rungs. On the marginal, each is one full layer refreshing the other colour, since those updates commute and are conditionally independent. The [two-layer detectability estimate](../boxes.md) with degree two gives $\|P_EP_O\|_{\perp1}\le(1+g/4)^{-1/2}$. On the full ribbon their ranges are still functions of the selected rungs and their angle is the same. Consequently
$$
 (I-P_E)+(I-P_O)\ \succeq\
 c_0(I-\mathbb E),\qquad c_0=1-(1+1/8)^{-1/2}>0 .
$$
If there is at most one selected rung, one of the two expectations is already projection onto constants.

After conditioning on one colour of selected rungs, the remaining cells form independent intervals of length at most $2h$, including the two end intervals. An interval then has at most $6h+1$ active links. The splice estimate and tensorization bound each block variance $\langle f,(I-P_E)f\rangle$ or $\langle f,(I-P_O)f\rangle$ by $2(6h+1)e^{4\beta}\sum_i\|Q_i f\|^2$, allowing the full single-link sum as an upper bound. Therefore the ribbon gap is at least $c_0 e^{-4\beta}/[4(6h+1)]\ge(c_0/76)e^{-6\beta}$. Disjoint strips sharing no face may again be combined by tensorization conditional on their complement. Each proof step uses the actual bounded Wilson factors. A useful next estimate would reduce the exponent below $6\pi^2/11\simeq5.38$ or exploit the distribution of the outer Wilson fields while controlling exterior-dependent slow states. The all-sector physical-box hypothesis is stronger still. [Two-projection and sweep comparison](https://arxiv.org/abs/1602.01210)
