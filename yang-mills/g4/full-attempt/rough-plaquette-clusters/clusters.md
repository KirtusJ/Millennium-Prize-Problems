# Rough cells in the periodic Wilson law

Take a four-dimensional rectangular lattice torus, all side lengths even and at least four. $V$ counts sites and elementary four-cubes, and $V_s$ counts spatial sites in one time slice. All links are integrated against probability Haar measure. For $SU(2)$ put $s_p=1-\operatorname{Tr}U_p/2$ and $Z=\int\exp(-\beta\sum_p s_p)$. A cube is **bad** when at least one of its 24 square faces has $s_p\ge\eta$. Two distinct cubes are adjacent if their closures meet, including at a vertex, with periodic identifications. Their degree is at most 80. Roughness here concerns unflowed gauge-invariant plaquettes in the bare measure. [Wilson’s action](https://doi.org/10.1103/PhysRevD.10.2445)

## Joint bound, including shared faces

For any set $S$ of distinct cubes,
$$
 \mathbb P(S\text{ all bad})\le \mathbb P(\text{every cube bad})^{|S|/V}.
$$
Here is the link-variable argument. Assign each closed cube either its bad indicator or the constant one. Slice in the first coordinate. At each integer plane the boundary variables are all links tangent to that plane. For a unit slab integrate the normal links, put half of each tangential boundary plaquette weight on each side, and multiply by all assigned cube functions in that slab. This defines a bounded real integral kernel $K_i(x,y)$ on a product Haar probability space. Closing the slabs gives the unnormalized decorated integral $\operatorname{Tr}\prod_{i=1}^{n}K_i$. A shared boundary link is integrated once. A face shared by two marked cells appears in both observables, as it does in the original joint event.

With even side $n$, Schatten Hölder bounds this trace by the product of $\{\operatorname{Tr}[(K_i^*K_i)^{n/2}]\}^{1/n}$. Each trace is the same torus filled with alternating reflected copies of one entire slab pattern. Reversing a normal link takes its inverse, preserves Haar and takes the slab kernel to its transpose. Repeat in the remaining three directions, keeping the entire reflected patterns at each step. After the first $j$ directions, the bound is a geometric mean over choices of a single original coordinate index in each of those directions. In each factor the selected subpattern has been copied by reflections across precisely those $j$ directions. The next Hölder step retains one more index. After four directions each original cube supplies one factor to the power $1/V$. Its full dissemination is either the empty mark pattern or the all-bad pattern, since the definition uses all faces and is invariant under every cube reflection. The powers of the undecorated $Z$ cancel upon normalization. This proof permits all the stated even lengths, including arbitrarily long replicated time circles. [Fröhlich, Israel, Lieb and Simon, chessboard estimates](https://www.math.caltech.edu/SimonPapers/93.pdf) · [Z4’s three-dimensional comparison and the face multiplicity](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/3d444864bcf42a6cd345d378c4bba0ff3826f1cd/yang-mills/z4/femto/NOTE.md)

The same slab induction gives the single-face form used in Z4's Proposition F.12. For an asymmetric indicator in one marked closed three-cube, retain its actual reflected orientation in every copy. After the three steps the marked term is the integral for the entire reflected face orbit, to the power $1/V_3$, and all unmarked terms supply the ordinary partition function. For a bottom 12-face the pattern on neighboring cubes alternates in direction 3. Each selected face is hit twice, on every other third-coordinate plane, leaving exactly $V_3/2$ faces because indicators are idempotent. This supplies the link-variable dissemination step at every even side length in that proposition. [Z4's paper and disposition](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/3d444864bcf42a6cd345d378c4bba0ff3826f1cd/yang-mills/z4/femto/DISPOSITION.md)

Each square belongs to four four-cubes. If every cube is bad, at least $V/4$ different plaquettes have $s_p\ge\eta$. The unnormalized integral over that event is at most $\exp(-\beta\eta V/4)$. For a lower bound on $Z$, put every one of the $4V$ links in a geodesic ball of radius $\rho=(8\beta)^{-1/2}$ about the identity, $\beta\ge1$. On $SU(2)$ the distance is the eigenangle in $[0,\pi]$. The Haar ball volume satisfies $v_\rho=(2/\pi)\int_0^\rho\sin^2 u\,du\ge8\rho^3/(3\pi^3)$. On this event each of the $6V$ plaquettes has $s_p\le(4\rho)^2/2$, so $Z\ge v_\rho^{4V}e^{-6V}$. Set
$$
 Q=\min\{1,\,e^6(3\pi^3/8)^4(8\beta)^6e^{-\beta\eta/4}\}.
$$
The joint probability is at most $Q^{|S|}$. This is an estimate for every specified set under the actual unfixed Wilson law. It implies, for example, $\mathbb E e^{\sum_x u_x 1_{\rm bad}(x)}\le\prod_x[1+Q(e^{u_x}-1)]$ for $u_x\ge0$ by expanding the product. No independence of nearby cells is used.

For a compact connected Lie group of dimension $d_G$, fix a faithful finite-dimensional unitary representation $\rho_G$. Use the Wilson plaquette action $1-\operatorname{ReTr}\rho_G(g)/\dim\rho_G$. In a fixed bi-invariant metric $v_r\ge c r^{d_G}$ near the identity by smooth Haar density. The trace action is $O(r^2)$ there by Taylor expansion of the unitary exponential. Keeping links in a ball of radius proportional to $\beta^{-1/2}$ gives the same argument with $Q\le\min\{1,C_G\beta^{2d_G}e^{-\beta\eta/4}\}$ for sufficiently large $\beta$. All constants may depend on the group and representation. The lower bound near the nontrivial center element in the next section uses $SU(2)$.

## Component size

Every connected set of at least $k$ vertices contains a connected subset of size exactly $k$. A connected set of $k$ containing a specified root admits a deterministic depth-first traversal of a spanning tree of length $2(k-1)$. Its visited set recovers the vertices. There are at most $80^{2(k-1)}$ such sets per root. Thus, writing $h=-\log(6400 Q)>0$,
$$
 \mathbb P(\text{some component has at least }k\text{ cells})\le V e^{-hk}.
$$
For one fixed root the factor $V$ is omitted. A set internal to a slab obeys the same per-root count, including spatially wrapping sets. This is a geometric estimate. Integrating over the other, smoother links can couple distinct small components.

Write $a=\ell_0/N$ and hold the physical periods fixed with compatible even mesh lengths. If $\beta_N\ge c_-\log N$ eventually and $\eta>0$ is fixed, $h\ge(c_-\eta/4-o(1))\log N$ for a logarithmic trajectory. Any fixed integer $k>16/(c_-\eta)$ makes the probability above tend to zero in four dimensions. For a shrinking threshold it suffices that $\beta_N\eta_N/4-2d_G\log\beta_N\to+\infty$. For example $\eta_N=\beta_N^{-1/2}$ eventually works. Choosing $k=\max(1,\lceil5\log N/h\rceil)$ gives probability $O_{\rm box}(1/N)$ and physical diameter $O(ak)\to0$. For exponentially normalized tests a larger, still physically shrinking cutoff gives much smaller errors. [Transfer and observable errors](transfer.md)

## The largest plaquette on each spatial slice

Consider a single spatial square in $SU(2)$. Hold all links except its four perimeter links fixed. Orient the perimeter variables $g_1,\ldots,g_4$ consecutively, using Haar invariance under inversion. Apart from a constant the exponent divided by $\beta$ is
$$
 \tfrac12\operatorname{Tr}(g_1g_2g_3g_4)+\sum_{i=1}^4 t_i\langle h_i,g_i\rangle_{\mathbb R^4},
 \qquad 0\le t_i\le5,\quad h_i\in S^3 .
$$
Indeed each link has six incident plaquettes, and each of the 20 exterior plaquettes contains exactly one perimeter link. Its half-trace is linear in the corresponding unit quaternion with coefficient vector of norm one. At $t_i=0$ choose any $h_i$. The conditional normalization is bounded above by $\exp(\beta(1+\sum_i t_i))$.

Set $P_0=1,\ P_i=h_1\cdots h_i$ and take $v\in SU(2)$ with $v^4=-P_4^{-1}$ and $d(v,1)\le\pi/4$, using a shortest geodesic. Set $h'_i=P_{i-1}^{-1}vP_{i-1}h_i$. Their product is $v^4 P_4=-I$ and each is within $\pi/4$ of its preferred link. If $d(g_i,h'_i)\le\delta$, the product is within $4\delta$ of $-I$ by bi-invariance. The conditional probability of this **gauge-invariant** product event is therefore at least
$$
 p_N=v_\delta^4\exp\{-\beta[2+20(1-\cos(\pi/4+\delta))]\},\qquad 0<\delta<\pi/8 .
$$
This argument is uniform in the fixed exterior, including a vanishing staple. It accounts for the worst central half-trace by its full oscillation two.

In any one time slice pick fixed-orientation squares with bases at multiples of four in all three spatial coordinates, taking $\lfloor N_i/4\rfloor$ positions per direction. The periodic seam gap is at least four. No action plaquette meets two patches. Given their common exterior their four-link laws factor, and each has the preceding lower bound. If there are $M$ patches, the conditional lower-tail probability of fewer than $Mp_N/2$ successes is at most $\exp(-Mp_N/8)$ by the Bernoulli Chernoff bound. This holds unconditionally too. A union over temporal slices needs no independence between slices.

Let $E_*=22-10\sqrt2$ and $c=\limsup\beta_N/\log N$. With $\delta=1/\log N$ eventually and $V_s\asymp N^3$, for every $\epsilon>0$ one has $Mp_N/2\ge N^{3-cE_*-\epsilon}$ eventually if $c<3/E_*$. The Haar balls cost only $O(\log\log N)$ in the logarithm. A fixed-aspect torus has $O(N)$ time slices. Thus with probability tending to one **every** slice simultaneously has at least this many spatial plaquettes, in the chosen orientation, within $4/\log N$ of $-I$. In particular the minimum over slices of their maximum $s_p$ tends to 2 in probability. Packing in all four directions instead gives the spacetime threshold $c<4/E_*$. The perturbative pure-$SU(2)$ slope $8b_0=11/(3\pi^2)$ in the convention $\beta=4/g_0^2$ is strictly below the spatial threshold. This is an exact consequence for trajectories satisfying that bound. The slope or convergence of a nonperturbatively matched continuum trajectory is a separate input. Finite-size coupling measurements also carry their own systematic errors. [Lüscher, Sommer, Weisz and Wolff, running coupling](https://arxiv.org/abs/hep-lat/9207010) · [Exact arithmetic and four-link controls](controls.py)

For these slopes the probability of a completely small box tends to zero for any fixed threshold below 2. At the same time, the probability that any fixed cube is bad tends to zero for each fixed positive threshold. The two facts concern different quantifiers. Neither decides how the small components change the effective coupling or the infrared spectrum.
