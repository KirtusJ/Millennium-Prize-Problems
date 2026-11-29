# Closed link blocks: matching the site chessboard theorem

**Author:** Kirtus Justus, with disclosed ChatGPT assistance as Director B4.

**Date:** 28 November 2026, America/Vancouver; execution date 29 November UTC.

**Purpose:** complete the finite-lattice closed-link-block premise left conditional in Z4's [NOTE §14/G.18 at `271dc869`](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/271dc869a979cf785a529add57e3bfff34f67767/yang-mills/z4/femto/NOTE.md). This is an application of an established chessboard theorem through an explicit change of coordinates. The resulting three-dimensional large-field reduction does not establish its remaining small-field partition estimate or a four-dimensional mass gap.

## 1. The precise theorem input

Consider the unfixed-gauge Wilson probability measure on a periodic rectangular lattice

$$
\Lambda=\prod_{\mu=1}^d\mathbb Z/N_\mu\mathbb Z,
\qquad N_\mu\text{ even},\qquad V=\prod_\mu N_\mu.
$$

There is one group variable $U_{x,\mu}$ for each stored positive link $(x,x+e_\mu)$, and normalized product Haar measure. Opposite traversals use the inverse of the stored variable. With a side count of two, retain the distinct periodic cell links, so there are still $dV$ stored variables; collapsing the two wrap arcs would define a different model. For SU(2), write

$$
Z=\int\exp\left[-\beta\sum_p s_p\right]\,dU,
\qquad s_p=1-\tfrac12\operatorname{Tr}U_p\in[0,2].
$$

At a site-plane reflection $r_{\nu,k}:x_\nu\mapsto2k-x_\nu$, there are two fixed interface planes, at $k$ and $k+N_\nu/2$. Include the links tangent to both planes in the boundary data $B$. Every elementary plaquette is in one closed half or in the boundary. Conditional on $B$, the two interiors are independent reflected copies. Thus for a function $F$ of one closed half,

$$
\mathbb E[F\,\overline{\theta F}]
=\mathbb E_B\left|\mathbb E[F\mid B]\right|^2\ge0,
\tag{1}
$$

where $\theta F$ is the reflected pullback and complex conjugation is displayed explicitly. Boundary-only terms remain in the boundary distribution. This is the site-reflection positivity already supplied in G.18. The opposite interface is essential on a torus.

The cited primary result is [Biskup, *Reflection Positivity and Phase Transitions in Lattice Spin Models*, arXiv:math-ph/0610025v2](https://arxiv.org/html/math-ph/0610025v2), Theorem 5.2, equations (5.34)–(5.35), with its proof in §5.3. Its blocks are closed site blocks; adjacent blocks may share boundary sites. Reflection positivity is the measure assumption. Independence of neighboring blocks is not an assumption. The one-dimensional proof treats any even block count; the coordinate iteration yields the product of reciprocal counts for a rectangle.

The remaining task is to make reflection of link variables into the pure site permutation used by that theorem. Merely declaring link midpoints to be spins leaves an inversion on normal links. The next coordinate choice removes it.

## 2. A midpoint encoding that intertwines the reflections

Use the doubled rectangular lattice

$$
\widetilde\Lambda=\prod_\mu\mathbb Z/(2N_\mu)\mathbb Z.
$$

Place the link $(x,\mu)$ at its doubled midpoint

$$
m(x,\mu)=2x+e_\mu.
$$

These are exactly the sites with one odd coordinate and all others even. At every other site put a deterministic identity spin. On link sites store the alternately oriented variable

$$
W_{m(x,\mu)}=U_{x,\mu}^{\sigma(x,\mu)},
\qquad \sigma(x,\mu)=(-1)^{x_\mu}.
\tag{2}
$$

Because every $N_\mu$ is even, this orientation is well defined at the periodic cut. The map is invertible on the original link variables; Haar measure is preserved by inversion. No link is integrated out, gauge fixed or identified with another link.

The original site reflection is the doubled-site reflection

$$
\widetilde r_{\nu,k}:m_\nu\mapsto4k-m_\nu.
$$

For a tangent link, $\mu\ne\nu$, its reflected positive lower endpoint has $x'_\nu=2k-x_\nu$ and the same $x_\mu$. Its orientation is unchanged, so $\sigma(x',\mu)=\sigma(x,\mu)$.

For a normal link, $\mu=\nu$, the reflected positive lower endpoint has

$$
x'_\nu=2k-x_\nu-1\pmod{N_\nu}.
$$

Physical reflection reverses the stored link, while even periodicity gives

$$
\sigma(x',\nu)=-\sigma(x,\nu).
$$

The two inversions cancel:

$$
(U_{x',\nu}^{-1})^{\sigma(x,\nu)}
=U_{x',\nu}^{\sigma(x',\nu)}=W_{m(x',\nu)}.
\tag{3}
$$

Also $\widetilde r,m(x,\mu)=m(x',\mu)$ in both cases. Dummy sites remain dummy sites. Therefore physical link reflection becomes **exactly pure permutation of the $W$ site spins**, with complex conjugation only in the usual reflection of observables. The pushforward of the Wilson law is reflection positive under every doubled-site reflection needed at block boundaries, by (1).

The measure need not have a standard nearest-neighbor site-spin Hamiltonian. The cited chessboard theorem only requires the reflection-positive measure and its block reflection action, both now supplied.

## 3. Closed cubes and rectangular dissemination

An original closed unit cube corresponds to the doubled closed site block $[0,2]^d$, of block length $B=2$. The genuine spins inside it are precisely the midpoints of all links belonging to that closed cube. A link on a common face is a shared boundary site, as allowed by the theorem. No artificial independent copy of that link is introduced. Extend a cube function off the pushforward support by the same local substitution $U_{x,\mu}=W_{m(x,\mu)}^{\sigma(x,\mu)}$, ignoring dummy spins; this gives a block-measurable function on the entire decorated configuration space.

There are $N_\mu$ blocks in direction $\mu$. Reflection dissemination of a nonnegative bounded block function $f$ produces functions $f^{(t)}$, one in each block $t\in\Lambda$. Applying the chessboard inequality yields

$$
\boxed{\displaystyle
\mathbb E f\le
\left(\mathbb E\prod_{t\in\Lambda}f^{(t)}\right)^{1/V}.}
\tag{4}
$$

For completeness, rectangular sizes require no isotropy assumption. Apply the one-dimensional closed-block inequality in direction one, treating each transverse collection of spins as the state at a coordinate slice. Its exponent is $1/N_1$. The resulting product is supported in a full strip and one closed block in each other direction. Apply the same argument successively in directions two through $d$. Coordinate reflections commute, so the fully disseminated product is the same one in (4), and the exponents multiply to $1/(N_1\cdots N_d)$. This is the coordinate argument in Biskup §5.3 with the counts left unequal.

If a disseminated expectation vanishes, approximate $f$ by $f+\varepsilon$ and pass downward to the limit. The indicator application is bounded, so no extra moment condition is needed. This also avoids dividing by a zero chessboard seminorm in a normalized proof.

Equations (1)–(4) discharge the particular closed-link-block premise of G.18 on these even rectangular tori. They do not assert reflection positivity of an independently restricted small-field action; that is unnecessary for the ratio comparison below.

## 4. Orbit multiplicity and the resulting bound

Put a plaquette in the $(\mu,\nu)$ face of the seed cube, with all transverse coordinates zero. In the two in-plane directions, its dissemination visits every plaquette lower coordinate. In each transverse direction its face lies only at even coordinates and is supplied by each of the two adjacent cubes. Thus in dimension $d$ the orbit contains

$$
{V\over2^{d-2}}\text{ distinct plaquettes},
\qquad 2^{d-2}\text{ copies per plaquette}.
\tag{5}
$$

For $f=1_{\{s_p\ge\eta\}}$, copies do not matter because an indicator is idempotent. Since all plaquette actions are nonnegative, the normalized-Haar numerator of the disseminated expectation is at most

$$
\exp\left[-\beta\eta,{V\over2^{d-2}}\right].
$$

In three dimensions, (4) therefore gives

$$
\mathbb P(s_p\ge\eta)\le e^{-\beta\eta/2}Z^{-1/V}.
\tag{6}
$$

Z4's entropy calculation, independently checked in the [large-field addendum](z4-largefield-addendum.md), uses all $3V$ links in an SU(2) ball of radius $\rho$. There each plaquette has $s_p\le8\rho^2$, and

$$
Z\ge v(\rho)^{3V}e^{-24V\beta\rho^2},\qquad
v(\rho)\ge {2\over\pi}{\rho^3\over3}(1-\rho^2/5),
\quad 0\le\rho\le1.
$$

Taking $\rho^2=(3/16)/\beta$, $\beta\ge1$, proves the finite-lattice envelope

$$
\mathbb P(s_p\ge\eta)\le
e^{-\beta\eta/2}e^{9/2}
\left[{2\over\pi}{\rho^3\over3}(1-\rho^2/5)\right]^{-3}
\le C\beta^{9/2}e^{-\beta\eta/2}.
\tag{7}
$$

This retains Z4's corrected exponent, not the earlier version with $e^{-\beta\eta}$.

For $N\times N\times n$, $n=\tau N$ even, $\beta=4N/\gamma$ with fixed $\gamma,\tau>0$, the doubled torus has at most $6\tau N^3$ plaquettes. A union bound at

$$
\eta_N=K\gamma{\log N\over N},\qquad K>15/4,
$$

gives $p_{2n}=O(N^{15/2-2K})\to0$, and likewise $p_n\to0$. The particular $K=4$ rate is $O(N^{-1/2})$. A fixed positive threshold instead gives exponential suppression times a polynomial. These statements hold on the compatible sufficiently fine sequence, where the stipulated conditions and $\beta\ge1$ apply.

## 5. What is reduced, and what remains

With $Z^{\rm sm}(t)=Z(t)(1-p_t)$, the exact identity is

$$
{Z(n)^2\over Z(2n)}
={Z^{\rm sm}(n)^2\over Z^{\rm sm}(2n)}
{1-p_{2n}\over(1-p_n)^2}.
\tag{8}
$$

As both probabilities vanish, a uniform strict margin below two transfers in either direction on a sufficiently fine refinement tail. Pointwise inequalities approaching two do not furnish such a margin. No claim about every finite prefix is required for this equivalence.

The small-field restriction still includes global flat connections; it is a restriction on plaquette curvature, not a removal of holonomies. A complete-sector, common-counterterm estimate for its two partition functions remains to be proved. The reduction neither identifies that restricted quantity as a physical positive transfer by itself nor supplies a continuum construction.

In four dimensions the orbit in (5) has $V/4$ plaquettes. The corresponding crude entropy majorant fails on the logarithmic coupling curve used in Z4's diagnostic. The [addendum §4](z4-largefield-addendum.md) repairs the claim about all lattice sizes by a monotonicity proof, while recording that the historical scan contained only twelve sizes. Failure of that majorant is not a lower bound on the actual rough-plaquette probability.

## 6. Verification and attribution

The root derivation was challenged by an internal child with the same ChatGPT family/runtime; its [separate receipt](closed-link-chessboard-challenge.md) checks the inversion, periodic cuts, both interfaces, rectangular exponents and shared boundary variables. This is analytical internal review, not external replication or a formal proof build.

The accompanying [finite geometry control](closed_link_geometry_control.py) checks exact indexing and orbit multiplicities on its frozen small rectangular cases, with deliberately wrong orientation and orbit-count negative controls. Its [protocol](control-protocol.json) and [result](closed-link-geometry-result.json) describe the scope. These finite checks do not prove reflection positivity, the general chessboard theorem, probability estimates, or the universal asymptotic statement; the analytic argument and cited theorem supply those steps.

The underlying site-reflection and entropy calculation is Z4's. The general site chessboard theorem is Biskup's cited result. The midpoint parity orientation and its application here provide the explicit missing interface. No claim of literature priority is made.
