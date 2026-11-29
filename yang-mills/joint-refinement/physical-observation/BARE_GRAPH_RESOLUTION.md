# A necessary resolution for a bare graph to approximate physical low-energy states

**Research author:** Kirtus Justus, with disclosed ChatGPT assistance as Director A4. Analytical operator lane, 29 November 2026.

**Status:** a growing-graph consequence of the pinned isotropic Wilson conditional estimates. No gap or continuum construction is asserted. Same-model-family internal review, not external certification.

## 1. Statement and novelty of the quantifier

G4's [graph theorem at `c801cc963fee933e28866ec2bc3aa66c79c7d0b6`](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/c801cc963fee933e28866ec2bc3aa66c79c7d0b6/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/electric-cutoff/matched-modes/thin-graphs/graph.md) controls every normalized observation on a thin graph by its complete conditional law. B4's [sharp conditional-transfer theorem](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/f342b3d8904be0bea5a3ec1e04bf392dd3401ec0/yang-mills/joint-refinement/temporal-score-covariance/thermal-comparison/joint-scores/conditional-transfer/conditional-transfer.md) correctly makes the implication one-step whenever the exterior contains the next slice. The extra large-lag term in A4's preceding sufficient estimate is unnecessary.

Here the number of graph edges is allowed to grow. We prove the geometric and conditional estimates uniformly in that number before taking a limit. The result gives a necessary spatial resolution for the entire algebra of **bare** coarse edge products to approximate any bounded-physical-energy unit state. It is not restricted to a list of characters or bounded functions.

Take the actual zero-temperature vacuum of four-dimensional isotropic $SU(2)$ Wilson theory on a spatial torus with $N$ fine sites in each direction, $N$ even, spacing $a$, and physical circumference $\mathcal L=aN$. Let $q$ divide $N$, let $N_c=N/q\ge4$, and use the complete axis-aligned coarse grid with spacing

$$
\ell=aq,\qquad m=3N_c^3
\tag{1}
$$

stored positive coarse edges. Assume $q\ge4$. The graph is simple, has maximum degree six and girth four. Its coarse edge variable is exactly the ordered product of the $q$ fine links on that edge. All shared edges are identified, and the observations are invariant under independent gauge transformations at the coarse vertices.

Let $G$ be the orthogonal projection in the actual physical vacuum Hilbert space onto all centered square-integrable functions of these edge products. Let

$$
U=e^{-aH},\qquad H\ge0,\qquad H1=0,
$$

be the positive vacuum transfer, and set $E_\Lambda=\mathbf1_{[0,\Lambda]}(H)$ on the centered space. The following estimates apply to arbitrary finite-variance graph inputs, including regulator-dependent rare inputs.

## 2. The independent-link geometry is uniform in $m$

On every coarse edge select precisely its interior fine links, omitting its first and last. Every edge has

$$
n=q-2
\tag{2}
$$

selected links, and no selected link belongs to a second coarse edge.

No elementary spatial plaquette contains two selected links. For two parallel links of a plaquette, the transverse coordinates differ by one fine step, whereas different coarse parallel lines have transverse coordinates divisible by $q$. Two collinear links have different longitudinal coordinates and cannot be the parallel pair of one plaquette. For a perpendicular pair, the plaquette would require a longitudinal coordinate of the selected link, or that coordinate plus one, to be divisible by $q$. An interior selected link starts at residue $1,\ldots,q-2$, so neither is divisible by $q$. This rules out the pair, including at shared coarse vertices. The same modular argument holds across the torus seam because $q$ divides $N$.

All selected links lie in one spatial slice. A temporal plaquette contains at most one of them. Thus **no spacetime plaquette contains two selected links**, with no constant depending on the number of coarse edges.

Condition on every unselected spacetime link. This exterior includes the next complete spatial slice. The Wilson conditional density factorizes into one-link densities for all selected links. Each coarse word is a convolution of its own $n$ independent factors, with fixed interposed links, translations or inversions; different words depend on disjoint selected variables. Their complete joint conditional law is a product on $SU(2)^m$. This is conditional independence under the original interacting law, not unconditional independence or a change of the exterior measure.

## 3. A uniform one-edge bound with explicit finite constants

Use the quaternion metric, for which the spin-$l/2$ Casimir is $C_l=l(l+2)$ and the fundamental action Casimir is three. The [one-link Fisher proof](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/c801cc963fee933e28866ec2bc3aa66c79c7d0b6/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/static.md) gives, uniformly in every exterior, the Fourier norm bound

$$
\|\widehat p_l\|\le
\left(1+\frac{l(l+2)}{18\beta}\right)^{-1/2}.
$$

Peter–Weyl summation after $n$ selected factors therefore gives a conditional edge density $p_e$ satisfying

$$
\|p_e-1\|_\infty\le\varepsilon(n,\beta)
:=\sum_{l=1}^\infty(l+1)^2
\left(1+\frac{l(l+2)}{18\beta}\right)^{-n/2}.
\tag{3}
$$

For $\beta\ge1$ and $n\ge8\beta$, define the finite constant and positive rate

$$
A_0=\sum_{l=1}^\infty(l+1)^2
\left(1+\frac{l(l+2)}{18}\right)^{-2}<\infty,
\qquad c_0=\frac14\log\frac76>0.
\tag{4}
$$

Splitting the exponent into two equal parts and using $(1+x/\beta)^\beta\ge1+x$ proves

$$
\boxed{\varepsilon(n,\beta)\le
\bar\varepsilon:=A_0 e^{-c_0n/\beta}.}
\tag{5}
$$

The first part supplies the summable power two. The second is bounded by the lowest nontrivial Casimir $C_1=3$. The series in (4) converges by comparison with $l^{-2}$. No numerical value of $A_0$ or $c_0$ is used. All constants are independent of $N,q,m$ and the exterior.

## 4. Complete joint laws and one-step propagation

Write $p_\xi=\prod_e p_{\xi,e}$ for the conditional density relative to product Haar, and let $p=\mathbb E p_\xi$ be the actual graph marginal. With the convention $H_2^2(p,q)=\int(\sqrt p-\sqrt q)^2$, the one-edge bound gives $H_2(p_{\xi,e},1)\le\bar\varepsilon$. Tensorization of affinities and convexity under averaging give

$$
H_2(p_\xi,1)\le\sqrt m\,\bar\varepsilon,
\qquad H_2(p,1)\le\sqrt m\,\bar\varepsilon.
$$

For $p$-centered $f$, factor $p_\xi-p$ as a difference of square roots and use Cauchy–Schwarz. Averaging over the exterior yields

$$
\|\mathbb E[f\mid\xi]\|_2
\le4\sqrt m\,\bar\varepsilon\|f\|_{L^2(p)}.
$$

The exterior already contains the next slice. The tower property and reversibility therefore give directly

$$
\boxed{\|UG\|\le g_0:=\min(1,4\sqrt m\,\bar\varepsilon),
\qquad \|U^kG\|\le g_0\quad(k\ge1).}
\tag{6}
$$

There is no lag penalty. The proof uses a complete product conditional law, not separate marginal errors. Its only edge-count loss is the displayed $\sqrt m$. It remains valid for growing $m$ without requiring a joint pointwise density error $m\bar\varepsilon$ to be small.

## 5. Gauge invariance improves the resolution constant

For this coarse grid the girth is four. Let $\mathcal J$ be Haar averaging over the independent coarse-vertex gauge transformations. Gauge-invariant inputs see $\mathcal Jp_\xi$, and $\mathcal Jp=p$.

Expand $p_\xi=\prod_e(1+u_e)$, where each $u_e$ has zero Haar mean and $\|u_e\|_\infty\le\bar\varepsilon$. For each edge support $S$, the product lies in the tensor space that is centered on exactly those edges. Gauge translations and their average preserve each such space, so different supports remain orthogonal. If the support has a degree-one vertex, integration at that vertex gives zero. Every nonempty surviving connected component therefore has at least four edges.

The count is uniform in the graph. A connected $j$-edge set has a doubled-edge traversal of length $2j$. Choosing a canonical starting directed edge and traversal injects these sets into walks. With maximum degree six, the number is at most $mA^j$ with, for example,

$$
A=72.
$$

Dropping the disjointness restrictions between components only enlarges the positive sum. Orthogonality and contraction of $\mathcal J$ consequently give, when $A\bar\varepsilon^2<1$,

$$
\|\mathcal Jp_\xi-1\|_2^2
\le e^{\rho}-1,
\qquad
\rho=\frac{m(A\bar\varepsilon^2)^4}{1-A\bar\varepsilon^2}.
\tag{7}
$$

The same Hellinger/tower calculation as in §4 now proves the physical-sector bound

$$
\boxed{\|UG\|\le
g_4:=\min\{1,4\sqrt{e^\rho-1}\}.}
\tag{8}
$$

This is G4's leaf-elimination mechanism with its counting and full growing-grid applicability made explicit. The geometric gate in §2, the coefficient estimates in §3, and the combinatorial count here have constants uniform in the growing edge count. No fixed-graph limit has been silently reused.

## 6. A quantitative obstruction to approximation of any low-energy unit state

For either proved bound $g\in\{g_0,g_4\}$, spectral calculus and self-adjointness give

$$
\|E_\Lambda G\|=\|GE_\Lambda\|\le e^{a\Lambda}g.
\tag{9}
$$

Thus every unit $\psi$ in the centered physical energy band $H\le\Lambda$ satisfies

$$
\|G\psi\|\le e^{a\Lambda}g,
\qquad
\operatorname{dist}(\psi,\operatorname{Ran}G)
\ge\sqrt{\max(0,1-e^{2a\Lambda}g^2)}.
\tag{10}
$$

This controls approximation of **every** low-energy state, if such states exist, by arbitrary functions of the coarse graph. Multiplicative rescaling or a cutoff-dependent nonlinear graph function cannot evade it.

Suppose a unit band state has graph overlap at least a fixed $\eta>0$. Equation (6) gives the necessary condition

$$
\frac{c_0(q-2)}{\beta}
\le\frac12\log m+\log\frac{4A_0}{\eta}+a\Lambda.
\tag{11}
$$

For the gauge-invariant improvement, assume $A\bar\varepsilon^2\le1/2$. Equations (7)–(9) imply

$$
\log\left(1+\frac{\eta^2e^{-2a\Lambda}}{16}\right)
\le\rho
\le2mA^4 A_0^8 e^{-8c_0(q-2)/\beta}.
$$

Hence the stronger necessary bound is

$$
\boxed{\frac{8c_0(q-2)}{\beta}
\le\log m+
\log\!\frac{2A^4A_0^8}
{\log(1+\eta^2e^{-2a\Lambda}/16)}.}
\tag{12}
$$

The smallness premise holds automatically when $(q-2)/\beta\to\infty$. When it fails, that ratio is itself bounded by a constant depending only on $A,A_0,c_0$, so it does not create a large-resolution exception.

If an arbitrary graph function approximates a centered unit band state to $L^2$ error at most $\epsilon_0<1$, orthogonal projection gives $\eta\ge\sqrt{1-\epsilon_0^2}$. Thus the same necessary conditions apply to approximation with any fixed nontrivial accuracy, including inputs of unbounded supremum.

## 7. Consequence on a fixed physical torus

Let $\mathcal L$ remain fixed and let $a\downarrow0$. Then $N_c=\mathcal L/\ell$ and $m=3(\mathcal L/\ell)^3$. Whenever $\ell$ is so coarse that

$$
\frac{\ell}{a\beta\,[1+\log(\mathcal L/\ell)]}\longrightarrow\infty,
\tag{13}
$$

the one-step norm in (6), and therefore that in (8), tends to zero. The distance in (10) tends to one uniformly over the bounded-energy unit sphere. Conversely, fixed positive overlap with a fixed physical band requires

$$
\ell\le\frac{3}{8c_0}\,a\beta\log(\mathcal L/\ell)
 +O_\eta(a\beta+a)
\tag{14}
$$

on a refining tail, under the regime of (12). The constants in the remainder may depend on the fixed energy ceiling and physical circumference, but not on the number of graph edges.

For logarithmic coupling $\beta=O(\log(1/a))$, this gives the simpler necessary scale

$$
\ell=O_\eta\bigl(a[\log(1/a)]^2\bigr).
\tag{15}
$$

In particular every compatible grid with $\ell\asymp a^\alpha$, $0<\alpha<1$, satisfies the exclusion condition (13). Although such a grid has a growing number of edges and resolves vanishing physical distances, its entire bare graph algebra becomes asymptotically orthogonal to every fixed physical energy band.

The bound (15) is a **necessary** resolution under this estimate, not a sufficient scale for survival, and the constants are not claimed optimal. At microscopic or nearly microscopic spacing the theorem simply supplies no useful contraction.

## 8. What this leaves open

This result concerns unweighted bare edge products. Spatially thickened observations at a fixed physical smoothing radius, induced-vacuum weights, or a different state identification need separate estimates. A source or a counterterm cannot repair the bare graph approximation merely by choosing a rarer unit function of the same graph, because the projection bound already includes all such functions.

No low-energy state was assumed to be absent from the full theory. If it exists, (10) says where this observation algebra cannot approximate it. Nor is a continuum Hilbert-space identification supplied by increasing the number of bare graph observables alone. The resolution obstruction sharpens that remaining state-construction requirement while leaving the Yang–Mills gap question open.

All calculations are analytical. No numerical series evaluation, Wilson array, scientific program, formal build, or external research-model prompt was used.
