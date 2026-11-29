# Localization of all three ordered spatial transports

**Author:** Kirtus Justus, with disclosed ChatGPT assistance.
**Role:** Director A4. **Date:** 29 November 2026.
**Status:** Draft analytical derivation; root and same-model-family cross-review recorded in VERIFICATION.md. No numerical or formal verification or independent external certification.

## Result

The conditional line argument extends to directions 2 and 3. Its correct replacement is a **branching sum of squared vectors**, with a separate square when a long outgoing branch loses coherence with the other branches. It is generally different from one squared vector formed by globally shortening every path.

For the same local one-face insertion $G$, original periodic Wilson law $\mu$, $c=\mu G$, $\nu=G\mu/c$, original curvature observable $F$, and original standard deviation $\sigma=\sqrt{\operatorname{Var}_\mu F}$, the construction below gives a gauge-invariant $F_{\mathrm{loc}}$, supported on a spatial box of side $O(\ell+R)$ on the observation slice, such that
$$
\frac{(\nu-\mu)F}{\sigma}
=\frac{(\nu-\mu)F_{\mathrm{loc}}}{\sigma}+o(1)
$$
when
$$
\beta=\Theta(\log N),\qquad \ell\longrightarrow\infty,\qquad
\ell\le\beta^{1/64},\qquad
R=\lceil(1+\beta)^{48}\rceil.
$$
Each of the two expectation differences separately satisfies the error bound proved below. The original normalizing mean and standard deviation are retained throughout.

This result does not determine the signed response of $F_{\mathrm{loc}}$. The full periodic law and its transverse exterior are still averaged. In particular, this is not a transfer of the positive fixed-wall theorem to a released baseline.

## 1. Source, paths and hypotheses

The definitions are those in G4's [original Wilson observable](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/1facc627311d20fe516a64dafd2b7a2eb52f1d9f/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/wilson.md), [middle-slice test](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/1facc627311d20fe516a64dafd2b7a2eb52f1d9f/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/witness.md), and [local face insertion](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/1facc627311d20fe516a64dafd2b7a2eb52f1d9f/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/wilson.md). The already reviewed [root-line argument](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/1facc627311d20fe516a64dafd2b7a2eb52f1d9f/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/exterior/line-transfer/wilson.md) supplies the one-link contraction and motivates the extension.

All observation-slice coordinates use representatives $0,\ldots,N-1$. Spatial periods are even and large enough that the elementary plaquette incidences below have no self-identifications. The time period is at least four and permits the specified source and distinct observation slice. The source is the local lower-face insertion, not an insertion additionally conditioned on a global successful-frame event.

Write the ordered tree prefixes as
$$
\begin{aligned}
P_x&=\prod_{r=0}^{x-1}U_1(r,0,0),\\
Q_{x,y}&=\prod_{r=0}^{y-1}U_2(x,r,0),\\
T_{x,y,z}&=\prod_{r=0}^{z-1}U_3(x,y,r).
\end{aligned}
$$
The products are in increasing coordinate order. For a positively oriented plaquette of type $\rho\in\{12,13\}$, based at $r=(x,y,z)$, let $C_\rho(r)=\operatorname{Im}U_\rho(r)$. Then $|C_\rho(r)|\le1$, and
$$
F=\beta\left|
\sum_{x,y,z,\rho}q_\rho(x,y,z)
 \operatorname{Ad}(P_xQ_{x,y}T_{x,y,z})C_\rho(x,y,z)
\right|^2.
$$

Let $D_N$ be the symmetric one-dimensional Fourier-band projection. With
$$
u=D_N\mathbf1_{[0,\ell-1]},\qquad
v=D_N f,\qquad
f(r)=\sin(\pi r/\ell)\mathbf1_{[0,\ell]}(r),
$$
the projected wave is $\psi_1=(2/\ell)u(x)v(y)v(z)$, $\psi_2=\psi_3=0$. Up to the fixed curl signs,
$$
q_{12}=-(2/\ell)u(x)(\delta v)(y)v(z),\qquad
q_{13}=-(2/\ell)u(x)v(y)(\delta v)(z),\qquad q_{23}=0.
$$
Here $\delta v(r)=v(r+1)-v(r)$. Fixed source amplitude factors can be absorbed in constants.

The previously established original-law variance bound is
$$
\sigma\ge c_0\beta(1+\beta)^{-16}\ell^{-4}.
\tag{1}
$$
Its constant is independent of the torus periods. No variance of the replacement observable is substituted for (1).

## 2. Why the local insertion leaves every selected line kernel unchanged

Consider one of the following complete lines on the observation slice:

| Direction | Fixed transverse coordinates | Incoming branch label |
|---|---|---|
| 1 | $(x_2,x_3)=(0,0)$ | one common branch |
| 2 | $(x_1,x_3)=(x,0)$ | $x$ |
| 3 | $(x_1,x_2)=(x,y)$ | $(x,y)$ |

No elementary action plaquette contains two links of any one selected line. Its other parallel edge has a different transverse coordinate. Thus, after conditioning the line's complement, the Wilson density and product Haar measure factor into one-link laws.

The local source changes only direction-1 links on the source face, using a tree contained in that face. Its changed spatial plaquettes are on the source slice. Its changed inward temporal plaquettes have type $01$. Therefore:

- On a cut different from both the source slice and its inward neighbor, no cut link occurs in $G$.
- On the adjacent inward cut, $G$ can use cut direction-1 links but uses no cut direction-2 or direction-3 links.
- For the direction-1 root line, even in the adjacent case the changed positions have both transverse coordinates strictly inside the source face, because the sine wave vanishes on the rims. They therefore avoid the root line at transverse position $(0,0)$.

The principal-log fallback and the source tree are determined on the source face, so they do not change this conclusion. Hence $G$ is measurable with respect to the complement of each selected line. The conditional line kernel is exactly the same under $\mu$ and $\nu$; the exterior laws need not agree.

For every selected link, the conditional Wilson law on $SU(2)\simeq S^3$ has density proportional to $e^{\tau p\cdot U}$, with $\tau\le6\beta$. Its adjoint first moment has operator norm
$$
r(\tau)=I_3(\tau)/I_1(\tau)
\le\frac{\tau}{4+\tau}\le
\kappa:=\frac{6\beta}{4+6\beta}<1.
\tag{2}
$$
The source proof's derivation of (2) was independently checked in the preceding audit against [DLMF 10.29.1–2](https://dlmf.nist.gov/10.29) and [10.32.2](https://dlmf.nist.gov/10.32).

This argument uses one selected line at a time. It never assumes that a family of adjacent parallel lines factors jointly. Such a joint factorization would be false because a plaquette can contain links on two neighboring lines.

## 3. New branch-pair lemma

At a stage when direction $i$ still uses its original positive-coordinate prefix, consider two elementary plaquette summands. Let $b,b'$ be their incoming branch labels, and $t,t'$ their coordinates in direction $i$. Earlier directions may already have been reversed within squared groups; later directions retain their prescribed paths. Within one squared group, the incoming path is identical whenever the incoming branch label is identical.

Then, under either $\lambda=\mu$ or $\lambda=\nu$, the unweighted colour pair has expectation bounded in absolute value by
$$
\begin{cases}
\kappa^{(|t-t'|-2)_+},&b=b',\\
\kappa^{(\max(t,t')-2)_+},&b\ne b'.
\end{cases}
\tag{3}
$$
The bounds also hold conditional on the complement of a suitably selected line: for distinct branches, select the branch with the longer prefix. The notation $a_+=\max(a,0)$ is used only in the exponent. Multiplication by $|q_pq_{p'}|$ gives the weighted bound.

### Proof and endpoint incidences

Select the line belonging to the first summand and condition its complement. Each endpoint plaquette contains at most one selected line link. Freeze those endpoint links as well, if present. At most two selected links are frozen for this purpose, independent of the lengths of the paths. All remaining selected links retain independent one-link laws because no action plaquette contains two links of the selected line.

For a shared branch, common prefixes cancel exactly in the scalar product. The remaining selected-line interval has length $|t-t'|$. Every unfrozen link in this interval occurs once as an adjoint matrix or its transpose. Replacing each by its mean contracts the product norm by at most $\kappa$, giving the first bound.

For distinct branches, choose the branch with coordinate $\max(t,t')$. The other tree path uses no link of this selected line: earlier and later segments have different directions, and its direction-$i$ segment is on a different line. The selected prefix therefore occurs once, with length $\max(t,t')$. After the endpoint links have been frozen, every remaining prefix link again appears once as an adjoint matrix or transpose. This gives the second line of (3), uniformly in this selected complement. No conditional estimates under two different complements are combined pointwise.

The endpoint freezing is essential. No endpoint is replaced by a product of separate means. The incidences relevant to this observable are particularly simple:

| Selected line | Possible endpoint plaquette dependence |
|---|---|
| Direction 1 | A $12$ or $13$ plaquette can use at most one link of the root line, at its own longitudinal coordinate. |
| Direction 2 at $x,z=0$ | Only a $12$ plaquette can use it; a plaquette based at $x$ or $x-1$, with $z=0$, can supply one link at its own $y$. A $13$ plaquette uses no direction-2 edge. |
| Direction 3 at $x,y$ | Only a $13$ plaquette can use it; a plaquette based at $(x,y)$ or $(x-1,y)$ can supply one link at its own $z$. A $12$ plaquette uses no direction-3 edge. |

The neighboring-branch endpoint is therefore included, including across a periodic seam. The proof uses the safe loss of two links rather than claiming the sharper one-link endpoint loss in every geometry.

All curvature vectors and all fixed transport matrices have norm at most one. Integrating the frozen endpoint links and then the complement preserves the bound. The identical conditional kernels under $\mu,\nu$ establish it for both laws, without dividing a small exterior probability by $c$.

## 4. A truncation lemma with no branch-count loss

Let a current observable be a sum over disjoint groups,
$$
\mathcal F=\sum_g |V_g|^2,
\qquad
V_g=\sqrt\beta\sum_{p\in S_g}q_p\,\text{transported }C_p.
$$
The sets $S_g$ partition a subset of the plaquette summands. Put
$$
\mathcal Q=\sum_p|q_p|,\qquad
M_{b,t}=\sum_{\substack{p:\,\text{incoming branch }b\\
\text{coordinate }t}}|q_p|.
$$
Restricted groups can only decrease these absolute weights.

Take
$$
L=\{0,\ldots,\ell+R-1\},\quad
H=\{N-R,\ldots,N-1\},\quad
B=\{\ell+R,\ldots,N-R-1\},
$$
with $R\ge\ell+2$ and $N>\ell+2R+4$. First delete all terms with $t\in B$, writing their vector sum in group $g$ as $Z_g$. Define
$$
D_i(R)=\sum_b\sum_{t\in B}M_{b,t}^2.
$$
For common-branch pairs, the convolution kernel in (3) has sum at most
$$
\sum_{d\in\mathbb Z}\kappa^{(|d|-2)_+}
=5+\frac{2\kappa}{1-\kappa}\le C(1+\beta).
$$
For distinct-branch pairs in the deleted part, both coordinates are at least $R$, so (3) gives at most $\kappa^{R-2}$. It follows that
$$
\sum_g\lambda|Z_g|^2
\le C\beta\big[(1+\beta)D_i(R)
+\kappa^{R-2}\mathcal Q^2\big].
\tag{4}
$$
For the retained vectors $V_g-Z_g$, the deterministic norm bound gives
$$
\sum_g\lambda|V_g-Z_g|^2
\le\beta\sum_g\left(\sum_{p\in S_g}|q_p|\right)^2
\le\beta\mathcal Q^2.
\tag{5}
$$
Cauchy–Schwarz across groups, as well as within each expectation, now controls deletion from the sum of squares by
$$
C\beta\left[
(1+\beta)D_i
+\mathcal Q\sqrt{(1+\beta)D_i}
+\mathcal Q^2\kappa^{(R-2)/2}
\right].
\tag{6}
$$

After deletion, split each group into its $L$ part and its $H$ part. Discard their mutual cross. Also discard crosses between distinct incoming branches in the $H$ part, leaving one high-part square per incoming branch. For shared-branch low/high pairs, the coordinate difference is at least $N-\ell-2R$. For distinct-branch pairs with a high endpoint, one prefix has length at least $N-R$. Thus (3) bounds the absolute expectation of all these discarded crosses by
$$
C\beta\mathcal Q^2\kappa^{N-\ell-2R-2}.
\tag{7}
$$

Equations (6)–(7) bound the expectation change under either law separately. They do not assert small absolute interference on each configuration.

There is no factor equal to the number of groups or branches in these bounds. The reasons are
$$
\sum_g\mathcal Q_g^2\le\mathcal Q^2,\qquad
\sum_g\sqrt{a_gb_g}
\le\sqrt{\left(\sum_ga_g\right)\left(\sum_gb_g\right)}.
$$
The squared-weight sums for restricted groups are bounded by the original $D_i$. This is the count control needed when the number of surviving squares grows with the cutoff.

Finally, within each surviving high-part square the incoming transport and the full line holonomy are common to every summand. They cancel pointwise from that squared norm. The direction-$i$ prefix can therefore be replaced by its reverse segment. This cancellation applies within a fixed branch, not between different branches.

## 5. The three squared-weight tails

Write $\Lambda=\log(2N)$. Elementary geometric-progression bounds for the band projector give its $\ell^1$ kernel norm at most $C\Lambda$, with kernel size at circular distance $d$ at most $C/(1+d)$. Consequently
$$
\mathcal Q\le C\ell\Lambda^3.
\tag{8}
$$
Orthogonal projection and the source sequence give
$$
\|u\|_2^2\le\ell,\qquad
\|v\|_2^2\le C\ell,\qquad
\|\delta v\|_2^2\le C/\ell,
$$
and
$$
\|v\|_1\le C\ell\Lambda,\qquad
\|\delta v\|_1\le C\Lambda.
$$
At circular distance at least $R$ from the source interval, kernel summation gives
$$
\sum_B|u|^2\le C\ell^2/R,\qquad
\sum_B|v|^2\le C\ell^2/R,\qquad
\sum_B|\delta v|^2\le C/R.
\tag{9}
$$
Here the unfiltered sine has $\ell^1$ size $O(\ell)$; its forward difference has $\ell^1$ size $O(1)$. The square-tail estimates follow from the resulting $1/d$ pointwise bounds and $\sum_{d\ge R}d^{-2}\le C/R$.

For direction 1, the column mass is at most $C\Lambda^2|u(x)|$, so
$$
D_1(R)\le C\ell^2\Lambda^4/R.
\tag{10}
$$

For direction 2, summing the later coordinate $z$ gives
$$
M_{x,y}
=\frac{2}{\ell}|u(x)|
 \left[|\delta v(y)|\,\|v\|_1
       +|v(y)|\,\|\delta v\|_1\right]
\le C\Lambda |u(x)|
 \left[|\delta v(y)|+\frac{|v(y)|}{\ell}\right].
$$
Using (9) and $\|u\|_2^2\le\ell$,
$$
D_2(R)\le C\ell\Lambda^2/R.
\tag{11}
$$

For direction 3, there is no later coordinate to sum:
$$
M_{x,y,z}=\frac{2}{\ell}|u(x)|
 \big[|\delta v(y)||v(z)|+|v(y)||\delta v(z)|\big].
$$
By the square inequality, (9), and the full $\ell^2$ norms,
$$
\begin{aligned}
D_3(R)
&\le\frac{C}{\ell^2}\|u\|_2^2
 \left[\|\delta v\|_2^2\sum_B|v|^2
       +\|v\|_2^2\sum_B|\delta v|^2\right]\\
&\le C/R.
\end{aligned}
\tag{12}
$$
All bounds include the sharp Fourier-band edges.

## 6. The exact final observable

Define the reverse segments
$$
\bar P_x=\left(\prod_{r=x}^{N-1}U_1(r,0,0)\right)^{-1},\quad
\bar Q_{x,y}=\left(\prod_{r=y}^{N-1}U_2(x,r,0)\right)^{-1},\quad
\bar T_{x,y,z}=\left(\prod_{r=z}^{N-1}U_3(x,y,r)\right)^{-1}.
$$
Let $I_+=L$, $I_-=H$, $J=L\cup H$, and put $P_x^+=P_x$, $P_x^-=\bar P_x$. All sums below include $\rho=12,13$.

Apply the truncation lemma successively in directions 1, 2 and 3. The resulting observable is exactly
$$
\begin{aligned}
F_{\mathrm{loc}}=\beta\Bigg\{&
\sum_{\epsilon=\pm}
\left|\sum_{\substack{x\in I_\epsilon\\y,z\in L\\\rho}}
q_\rho(x,y,z)\,
\operatorname{Ad}(P_x^\epsilon Q_{x,y}T_{x,y,z})
C_\rho(x,y,z)\right|^2\\
&+\sum_{x\in J}
\left|\sum_{\substack{y\in H,\ z\in L\\\rho}}
q_\rho(x,y,z)\,
\operatorname{Ad}(\bar Q_{x,y}T_{x,y,z})
C_\rho(x,y,z)\right|^2\\
&+\sum_{x,y\in J}
\left|\sum_{\substack{z\in H\\\rho}}
q_\rho(x,y,z)\,
\operatorname{Ad}(\bar T_{x,y,z})
C_\rho(x,y,z)\right|^2
\Bigg\}.
\end{aligned}
\tag{13}
$$

The first two vectors are rooted at the original root. The second family is rooted at $(x,0,0)$; the third family is rooted at $(x,y,0)$. Each squared norm is gauge-invariant. Every retained plaquette summand appears in exactly one vector. If $K=|J|=\ell+2R$, there are at most
$$
2+K+K^2
$$
squares, with identically zero groups optionally omitted.

The identities behind the reversals are
$$
P_x=W_1\bar P_x,\qquad
Q_{x,y}=W_2(x)\bar Q_{x,y},\qquad
T_{x,y,z}=W_3(x,y)\bar T_{x,y,z}.
$$
For a fixed incoming branch, the common factor is a single rotation and cancels from its own square. Across different branches, $W_2(x)$ or $W_3(x,y)$ is different; those rotations cannot be removed from a coherent global square. Their original cross expectations have instead been bounded by (3) and discarded by (7).

All paths remaining in (13) have length at most $3(\ell+R)$. With negative coordinates used for the high representatives, all links in (13), including the plaquette perimeters, lie in a spatial box of side at most $\ell+2R+2$.

## 7. Original-standardization error

Combining (6)–(12), dividing by (1), and adding the three stages gives, for either $\lambda=\mu$ or $\lambda=\nu$,
$$
\begin{aligned}
\frac{|\lambda(F-F_{\mathrm{loc}})|}{\sigma}
\le C\Bigg[&
\frac{(1+\beta)^{17}\ell^6\Lambda^4}{R}
+\frac{(1+\beta)^{33/2}\ell^6\Lambda^5}{\sqrt R}\\
&+(1+\beta)^{16}\ell^6\Lambda^6
\left(\kappa^{(R-2)/2}
+\kappa^{N-\ell-2R-2}\right)\Bigg].
\end{aligned}
\tag{14}
$$
The same bound, with a changed constant, controls
$|(\nu-\mu)(F-F_{\mathrm{loc}})|/\sigma$.

For $R=\lceil(1+\beta)^{48}\rceil$, $\beta=\Theta(\log N)$, and $\ell\le\beta^{1/64}$, the two algebraic powers are bounded respectively by
$$
17+4+6/64-48<0,\qquad
33/2+5+6/64-24<0.
$$
Since $1-\kappa=4/(4+6\beta)$, the remaining terms decay at least as exponentials in $R/(1+\beta)$ and $N/(1+\beta)$, up to the displayed polynomial factors. Also $R/N\to0$, so all spatial geometry hypotheses hold eventually. This proves the result.

This proof is slightly coarser in its first-direction algebraic error than G4's existing first-direction theorem. Its advantage is that one common branch lemma proves the entire three-direction replacement and explicitly controls the growing family of squares.

## 8. What this does and does not release

The construction retains the original periodic law in both means and the original $c,\sigma$. It shortens the observable, rather than pinning an exterior or replacing its distribution. No product structure is asserted for the remaining exterior after a selected line has been integrated.

The approximation is a statement about the two means. It does not assert $L^2$ closeness of $F$ and $F_{\mathrm{loc}}$, preservation of their variances, or small interference on individual configurations. In particular the denominator in (14) cannot be changed to the standard deviation of $F_{\mathrm{loc}}$ without a separate estimate. Finite lattice support also does not by itself identify a renormalized continuum local operator.

At fixed spatial physical size $aN$, the observation's spatial diameter is $O(a(\ell+R))\to0$. This is a statement about spatial support. It does not imply a small-log chart on that box. In particular $R\asymp\beta^{48}$ lies far outside the existing $H\le\beta^{1/128}$ common-domain comparison window in the [two-slab argument](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/4d310e9510e69ea1bbb0676902f0d50a93093fd6/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/exterior/two-slabs.md). The original cube comparison's $\ell\le\beta^{1/64}$ window also does not cover it. The earlier positive Gaussian or fixed-wall response cannot be imported merely from the fact that the physical diameter vanishes.

The line-integration constants, the Fourier weights, and the denominator floor do not depend on the distance from the source to a distinct observation cut. For the local lower-face formula, the source itself uses only its source slice and one inward neighbor once the block extent is at least two. Thus the spatial localization statement continues to apply when the separation grows with the cutoff, provided the same local source formula, embedded geometry and original denominator bound are retained. This extends only the observable replacement. It does not extend the fixed-wall comparison or establish a response at fixed physical time.

For fixed $j$, $m=j\ell$, and fixed $aN$, the source-to-cut time $am/2$ shrinks to zero. If instead $am/2\to T>0$, (14) remains a spatial localization estimate under the conditions just stated. The signed expectation of (13) at that fixed physical separation is still the required missing quantity.

Nothing in (3), (6), or (14) orders the $\mu$ and $\nu$ distributions of the surviving squares. A separate released-law response estimate is needed to prove positivity, negativity, or a nonzero limit. The new result removes an ordered-transport obstacle; it supplies no mass-gap sign or Yang–Mills continuum identification.

## Access and review record

Only the mathematical sources cited above and already cached analytical prerequisites were used. The numerical table and diagnostic prose in the requested winding note, together with numerical-estimator prose in the original Wilson note, were displayed during a source read; they are unused and unverified. No linked controls, numerical readings, measurement files, pilot or production arrays, scientific programs, formal builds, or local-model research prompts were accessed or run. File writing and source hashing are bookkeeping only.

The coordinating root separately rederived this argument and found no mathematical defect. It is a same-model-family internal result, not an independently certified theorem. Exact source identities and access limits are recorded in the companion receipt.
