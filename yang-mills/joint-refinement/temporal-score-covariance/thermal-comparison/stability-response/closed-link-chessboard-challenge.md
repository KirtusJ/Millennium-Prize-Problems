# B4 challenge receipt: the closed-link chessboard input in G.18

**Verdict: discharged in the stated finite periodic Wilson model.** Director B4's midpoint encoding gives an exact conjugacy from oriented link reflections to ordinary site permutations. It places the closed unit link cube within the closed-block setting of the cited chessboard theorem. Shared boundary links, deterministic dummy spins, unequal even side counts, and the second reflection plane do not obstruct the application.

This is a bounded analytic follow-up to the source audit, using Z4 commit `271dc869a979cf785a529add57e3bfff34f67767`, `yang-mills/z4/femto/NOTE.md`, §14, especially G.18 steps 1–3. It preserves the existing graph/residual report. No scientific program, numerical control, simulation, or Lean file was run. The challenge is same-family internal review, not independent or model-diverse validation.

## 1. Exact encoding and reflection conjugacy

Let the original periodic lattice have lengths $N_1,\ldots,N_d$, each even and at least two, with its usual $dV$ positively oriented link variables $U_{x,\mu}$, where $V=\prod_\mu N_\mu$. Retain the distinct periodic cell links also when a side has length two. The decorated site torus has lengths $2N_\mu$.

Assign the link $e=(x,\mu)$ to the site

$$
z(e)=2x+\hat\mu,
\qquad s_e=(-1)^{x_\mu},
\qquad V_{z(e)}=U_e^{s_e}.
$$

At all remaining sites put $V_z=I$. A link midpoint has exactly one odd coordinate, so midpoint sites from different link directions cannot coincide. Within a direction, the map is injective modulo the torus lengths. Evenness of $N_\mu$ makes the exponent independent of the representative of $x_\mu$. Thus the encoding $\mathcal E$ is a measurable bijection onto its support, with inverse $U_e=V_{z(e)}^{s_e}$.

For an original site reflection $r_{\nu,k}:x_\nu\mapsto 2k-x_\nu$, let $\Theta_{\nu,k}$ denote its physical action on oriented links. Its decorated counterpart is

$$
\vartheta_{\nu,k}:z_\nu\mapsto4k-z_\nu
\quad\pmod {2N_\nu}.
$$

If $\mu\ne\nu$, the reflected positive link has lower endpoint $x'=r_{\nu,k}x$, its orientation is preserved, and $s_{e'}=s_e$. If $\mu=\nu$, its positive representative has lower endpoint

$$
x'=r_{\nu,k}x-\hat\nu,
\qquad (\Theta U)_e=U_{e'}^{-1},
\qquad s_{e'}=-s_e.
$$

Consequently, in the normal case,

$$
(\mathcal E(\Theta U))_{z(e)}
=(U_{e'}^{-1})^{s_e}
=U_{e'}^{-s_e}
=U_{e'}^{s_{e'}}
=(\mathcal E U)_{\vartheta z(e)}.
$$

The tangent case gives the same identity without an inversion. The dummy-site set is invariant because these reflections preserve coordinate parities. Therefore

$$
\mathcal E\circ\Theta_{\nu,k}
=\vartheta_{\nu,k}\circ\mathcal E
\tag{1}
$$

on every coordinate. No commutativity of group multiplication is used: only inversion of one link at a time. Periodic wraps preserve the signs precisely because the original side counts are even.

## 2. Reflection positivity includes the shared boundary

The two original fixed planes are $x_\nu=k$ and $x_\nu=k+N_\nu/2$. Under the encoding they become $z_\nu=2k$ and $z_\nu=2k+N_\nu$, the two components of the decorated site-reflection plane. Their nondummy spins are exactly tangent links contained in the original planes; the reflection fixes those links pointwise. Normal-link midpoints lie strictly in one of the two halves.

Every elementary original plaquette is contained in a closed half. Let $U_0$ comprise all links on both fixed planes and $U_+$, $U_-$ the links strictly in the respective halves. The Wilson action splits as

$$
S=S_+(U_+,U_0)+\Theta S_+(U_-,U_0)+S_0(U_0).
$$

Haar measure is invariant under the permutation and inversion of links, and the Wilson plaquette action is reflection invariant. Thus, for a bounded function $F$ on the closed positive half,

$$
\mathbb E_\mu[F\,\Theta\overline F]
=\frac1Z\int dU_0\,e^{-S_0(U_0)}
\left|\int dU_+\,e^{-S_+(U_+,U_0)}F(U_+,U_0)\right|^2
\ge0.
\tag{2}
$$

Reflection symmetry also gives the symmetric bilinear form required for real functions. Equation (1) transfers both properties to the pushforward law $\widetilde\mu=\mathcal E_*\mu$ under pure decorated-site reflection.

The argument conditions on shared links; it does not assert that neighboring blocks are independent. It remains valid at a side count of two with the stated $dV$-link periodic-cell convention. Collapsing two distinct wrap arcs into one edge would define a different model and invalidate that link count.

## 3. Closed blocks and the rectangular exponent

A closed original unit cube has all of its link midpoints in

$$
\Lambda_2=\{0,1,2\}^d.
$$

Conversely, its nondummy sites are exactly those link midpoints. Any bounded original closed-cube function $f$ therefore becomes a bounded closed $B=2$ block function $\widetilde f=f\circ\mathcal E^{-1}$ on the support of the pushforward law. Define it on all decorated configurations by the same local substitution $U_e=V_{z(e)}^{s_e}$ for links of that cube, ignoring dummy sites. This preserves block measurability off the support as well. Neighboring decorated blocks share their faces and the actual link variables represented there.

The relevant primary source is [Marek Biskup, *Reflection Positivity and Phase Transitions in Lattice Spin Models*, arXiv:math-ph/0610025v2](https://arxiv.org/html/math-ph/0610025v2), Definition 4 and §5.3, Definition 5/Theorem 5.2. Its blocks are closed, adjacent blocks share sites, and the theorem assumes RP at block boundaries. The one-dimensional proof allows any even block count; Eq. (5.46) iterates directions. Its semidefinite case is included by taking a null-space quotient.

Here $2N_\nu/B=N_\nu$ is even in every direction, and each boundary reflection is one of those covered by (1)–(2). Deterministic dummy coordinates are permissible for a probability measure satisfying these RP properties. For the nonnegative functions needed in G.18, one can also replace $f$ by $f+\epsilon$ and let $\epsilon\downarrow0$ to avoid vanishing denominators in a normalized proof.

For clarity, a rectangular reduction can be made directly. Treat each transverse slice as one spin space when applying the one-dimensional theorem along coordinate $\nu$. Let $A_\nu$ multiply all $N_\nu$ reflected copies along that direction. The first application gives

$$
\mathbb E\widetilde f
\le (\mathbb E A_1\widetilde f)^{1/N_1}.
$$

The function $A_1\widetilde f$ spans direction 1 but remains supported in a closed block of width 2 in direction 2. The next one-dimensional application gives

$$
\mathbb E A_1\widetilde f
\le(\mathbb E A_2A_1\widetilde f)^{1/N_2}.
$$

Continuing through all directions, whose reflections commute with each other, gives

$$
\mathbb E_\mu f
\le\left[\mathbb E_\mu
\prod_{t\in\prod_\nu\mathbb Z/N_\nu\mathbb Z}f^{(t)}\right]^{1/V}.
\tag{3}
$$

The conjugacy (1) ensures that these are exactly the original physically reflected link functions. Equal side lengths, a power-of-two side count, block independence, a positive density on every decorated spin, and invariance under all single-site translations are not additional hypotheses of this application.

## 4. Effect on G.18

For a plaquette in the $12$-face $x_3=0$ of the original unit cube, the disseminated event visits all $N_1N_2$ plaquette positions in its active directions and the $N_3/2$ even transverse planes. Every visited plaquette occurs twice. Thus the number of distinct constrained plaquettes is $V/2$, while the chessboard exponent remains $1/V$. The duplicated indicators satisfy $f^2=f$.

Writing the roughness threshold as $\eta$, positivity of the remaining plaquette energies and normalized Haar measure give

$$
Z\,\mathbb P(\text{all disseminated plaquettes rough})
\le e^{-\beta\eta V/2}.
$$

With (3), this yields exactly the factor required in G.18:

$$
\mathbb P(s_p\ge\eta)
\le e^{-\beta\eta/2}Z^{-1/V}.
\tag{4}
$$

The already stated entropy estimate $Z\ge v(\rho)^{3V}e^{-24\beta\rho^2V}$ then supplies the displayed G.18 bound. No alteration of its exponent or constants is needed. The explicit missing link-to-spin chessboard justification is now supplied; this is an addition to the source's proof record, not a newly found defect in its formula.

This receipt resolves that conditional input only. It supplies no small-field partition-function comparison, toron analysis, uniform gap, or four-dimensional Yang–Mills construction. The exact source coverage and file identities are recorded in the companion manifest.
