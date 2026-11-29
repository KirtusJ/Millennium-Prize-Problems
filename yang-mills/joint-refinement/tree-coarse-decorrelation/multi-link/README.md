# Does the 1/128 trial beat zero in the side-10 vacuum?

**The side-10 vacuum sign remains open.** At the matched coupling $\beta=3.493705679$, one spatial exterior makes all 576 outer link pairs lose to zero. Moving the test inward gave 16 pairs with strictly positive conditional gains on eight centre fixtures. A single admissible choice of temporal neighbours reverses all 16 signs on a flat central slice. Releasing all 156 links of the shape gave positive sample means on both adverse boundaries from both starts. The vacuum-weighted expectation for that block still needs a bound. [Previous side-5 proof and side-10 thermal comparison](../vacuum-128/README.md)

## Which sign decides the question?

On the spatial torus of side ten let $F_0,F_2$ be the squared lengths of the twice-averaged $xy$ plaquette vector at $0,2\hat z$. Set $g=F_0-F_2$ and $\Gamma=|\nabla g|^2$, with the unit round metric on each $SU(2)$ link. Write $D_+g,D_-g$ for the two real transfer marks at the middle spatial slice. They use the **full** spatial score and twice the aligned future or past score. In the stationary physical vacuum the two marked neighbours are conditionally independent given the middle slice. Each conditional mark mean is $-L_\nu g$ for the positive vacuum generator. Integration by parts gives $\langle g,L_\nu g\rangle=\mathbb E_\nu\Gamma$. Consequently the local observable
$$
P=256\Gamma-(D_+g)(D_-g)
$$
has vacuum expectation $128^2[b(0)-b(1/128)]$, where $b(c)=\|g-cL_\nu g\|_\nu^2$. All numbers below are in these **scaled gain** units. On a finite time circle the same expectation gives the scaled decrement of the periodic forward–backward residual. Its quadratic coefficient is the marked thermal trace. [Branch derivation](../shape-trial/README.md) · [Lüscher, physical Wilson transfer matrix](https://doi.org/10.1007/BF01614090) · [A4's Gauss-seam calculation](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/93c3f11373670951f374d0a88eeece981c6ef19f/yang-mills/joint-refinement/gauss-seam-residual/README.md)

## Exact integration on the two outer planes

Freeze the spacetime exterior of any two sets of central horizontal links, one on $z=0$ and one on $z=4$. Their conditional laws factor because no Wilson face contains links of both sets. The central Gibbs specification is the same in the physical vacuum and on a circle of at least three time slices. Vacuum boundary factors are external to the middle slice. The shape at zero uses links based on layers 0 through 2. The force on those links can reach layer 3. Neither the shape nor its marked derivatives see the island on layer 4. The other shape is independent of the variables released on layer 0 by the same one-layer range bound.

Let $U,V$ be the **ambient** link gradients of the two shapes, in the frame $u_e i,u_e j,u_e k$ and extended by zeros to the union of supports. Let $L_\pm=D_\pm F_0,\ R_\pm=D_\pm F_2$. Bars and covariances in the next display refer to this fixed exterior. Conditional independence gives
$$
\begin{aligned}
B_\xi &= \mathbb E_\xi\Gamma
 =\operatorname{tr}\operatorname{Cov}_\xi U+\operatorname{tr}\operatorname{Cov}_\xi V+
     \|\bar U-\bar V\|^2,\\
A_\xi &=\mathbb E_\xi[(D_+g)(D_-g)]\\
 &=\operatorname{Cov}_\xi(L_+,L_-)+\operatorname{Cov}_\xi(R_+,R_-)
       +(\bar L_+-\bar R_+)(\bar L_--\bar R_-).
\end{aligned}
$$
Thus the signed conditional gain is $256 B_\xi-A_\xi$. This retains derivatives on the shared layer and the product of the conditional means. Within a single 24-link island the Wilson law can have interactions. This use of the local specification is related to the independent sublattice averages in the multilevel Wilson algorithm. [Lüscher and Weisz, §§3–4](https://arxiv.org/html/hep-lat/0108014)

**Certified two-link calculation.** In the following three fixtures both transported temporal neighbours are identities. Every central spatial link is a centre element $\sigma_e I$ before releasing the pair. The flat fixture has all signs positive. The striped fixture reverses $x$ links on $z=0$ for $y\bmod4\in\{1,2\}$. The interior fixture gives the $x$ links on $z=1$ the sign $(-1)^{xy+\lfloor y/2\rfloor}$. Coordinates use the representatives $0,\ldots,9$. Every other sign is positive.

For the two $x$ links based at $(0,0,0),(0,0,4)$ the exact conditional gain lies in $[0.0045896107,0.0045896108]$ on the flat exterior and $[-0.0010050778,-0.0010050777]$ on the striped exterior. Scanning the Cartesian product of the 24 active horizontal links on each outer plane gives the following results. The extrema and means are shown rounded; the archive gives outward decimal endpoints.

| Central fixture | Positive pairs | Negative pairs | Minimum | Maximum | Mean over pairs |
|---|---:|---:|---:|---:|---:|
| Flat | 576 | 0 | 0.00429917 | 0.01862791 | 0.00920594 |
| Striped on outer plane | 269 | 307 | −0.01245732 | 0.16281279 | 0.01544156 |
| Interior plane | 0 | 576 | −1.26757740 | −1.03491061 | −1.20050303 |

At the interior fixture the best upper endpoint is **−1.0349106104**. Every convex mixture there inherits this upper bound. All finitely many conditional means are continuous functions of the original configuration, since each is a compact integral divided by a strictly positive partition function. A common open set therefore defeats all 576 pairs. Such a cylinder has positive mass under the fixed-cutoff physical vacuum. There is likewise a positive-mass open set on which they all succeed. Every *fixed* mixture integrates to the vacuum mean by the tower property. Choosing a pair from the observed configuration would require a separate invariance argument. [Pair rule](https://github.com/KirtusJ/Millennium-Prize-Problems/pull/37#issuecomment-7247695577) · [Full scan rule](https://github.com/KirtusJ/Millennium-Prize-Problems/pull/37#issuecomment-7247726440) · [Pair certificates](pair-results.json) · [All one-link polynomials and scan extrema](outer-results.json)

**How the intervals were obtained.** A moved link is $\sigma_e(x+\sqrt{1-x^2}\,n)$ for a uniform imaginary axis $n$. The conditional tilt is $\exp(\kappa x)$, with $\kappa=\beta(2\sigma_e+\sum_{p\ni e,\ {\rm spatial}}\prod_{b\in p}\sigma_b)$. In a one-link perturbation all full gradients are parallel to $n$ in the chosen frames by conjugation symmetry. Their cross inner product has mean zero for the two independent axes. The two temporal marks coincide at these exteriors. With $D_0$ the unperturbed drift, they equal $D_0+f(x)+h(y)$, by island locality. The integral of their square retains $2\,\mathbb Ef\,\mathbb Eh$.

Invariant link derivatives preserve the degree in each quaternion variable. The path through a single twice-averaged vector is monotone; a link occurs at most twice in the transport and once in the plaquette. The squared observable therefore has degree at most six per link. A direct maximum-degree recursion on its actual expression graph gives the sharper value four. Multiplication by a staple score adds at most one occurrence. Hence each class polynomial for the drift has degree at most seven and the full squared gradient at most twelve. On one moving link conjugation invariance reduces every scalar polynomial to a polynomial in $x$ of at most its original degree, since the invariant squared vector length is $1-x^2$. Exact integer quaternion differentiation and rational interpolation at eight or thirteen distinct abscissas recover the polynomials. Additional rational abscissas are checked. The Haar moment of $x^{2j}$ is $\mathrm{Catalan}(j)/4^j$ and odd moments vanish. For the tilted moments the exponential series is retained through order 144. On $|x|\le1$ its absolute remainder is bounded by $|\kappa|^{145}/[145!(1-|\kappa|/146)]$. Numerator and positive denominator are enclosed separately with rational arithmetic. An independent native evaluation with 20 noncommuting pairs checked both branch marks and the full vector gradients to $4.6\cdot10^{-16}$. [Exact arithmetic](islands.py) · [Scan](outer_scan.py) · [Independent controls](controls.py) · [Creutz, Wilson single-link heat bath](https://doi.org/10.1103/PhysRevD.21.2308)

**Releasing the transporters alone.** With all spatial $xy$ links fixed to identity, every elementary $xy$ vector vanishes for every assignment of the $z$ links. Hence $\nabla g=0$ and $P=-(\Delta g)^2$ even if the two temporal neighbours differ. Set just the central $z$ link at the origin to the quaternion $i$. For a vanishing vector field $B$, $\Delta|B|^2=2\|DB\|^2$. Summing the signed plaquette incidences over the 64 ordered paths in each vector and applying the half-turn $\operatorname{diag}(1,-1,-1)$ on paths traversing that link gives $\Delta g=-3/64$. The full signed gain at this assignment is $-9/4096$. Continuity and the strictly positive conditional Wilson density make the mean strictly negative when **all** central $z$ links are released at the flat horizontal exterior. The incidence calculation also agrees exactly with quaternion differentiation. [Transport control](controls.py)

## What changes when the pair includes internal plaquettes?

At the difficult interior fixture, exactly four of the 156 single active links give positive conditional gain. They are the $y$ links based at $(2,1,1),(1,1,1)$ and the $x$ links at $(1,1,1),(1,2,1)$. The first gives $[1.0967018514,1.0967018515]$. Combine each of these lower links with each of their four translates on $z=3$. The pair law still factors, but now a face force from one moving link can reach a gradient of the other shape. [Single-link screen](single-results.json) · [Inner-pair test fixed before evaluation](https://github.com/KirtusJ/Millennium-Prize-Problems/pull/37#issuecomment-7247856925)

For the eight centre fixtures below the two temporal neighbours are identities. Each moving link belongs to just one shape. Its contribution to the full gradient has the form $\sqrt{1-x^2}\,a_e(x)n$ at site $e$, with analogous coefficients $b_e(y)m$ from the other perturbation, including the sign in $g$. At a single noncentral link equivariance gives the axial vector, odd in the sine. Division by the sine leaves a polynomial of degree at most five by the ambient single-link degree bound. The full Wilson force is additive in the two deviations in this common frame, since no face contains both. Write $k(x),l(y)$ for the contractions of each axial gradient coefficient with the other single-link force divided by its sine, including $\beta$. Both marks equal
$$
D_0+f(x)+h(y)+\sqrt{(1-x^2)(1-y^2)}\,[k(x)+l(y)]\,n\cdot m.
$$
The additive part retains $2\mathbb Ef\,\mathbb Eh$ on squaring. Conditional on $x,y$, the angular dot product has mean zero and second moment $1/3$. The exact correction to **subtract** from the additive gain is $\mathbb E[(1-x^2)(1-y^2)(k(x)+l(y))^2]/3$. It reaches 0.00128785 in the last centre fixture. The correction to mean gradient energy vanishes by the same zero angular mean.

| Exterior with identity temporal neighbours | Positive inner pairs out of 16 | Smallest scaled gain, rounded |
|---|---:|---:|
| Flat | 16 | 0.06662536 |
| Striped on $z=0$ | 16 | 0.05502706 |
| Checkerboard plaquette signs on $z=1$ | 16 | 0.77554829 |
| Same on $z=3$ | 16 | 0.77554829 |
| Same on $z=0$ alone | 16 | 0.00165483 |
| Same on $z=0,1$ | 16 | 1.03961697 |
| Same on $z=0,2$ | 16 | 0.06328219 |
| Same on $z=0,1,2$ | 16 | 1.39496900 |

**A temporal boundary defeats all 16.** Take the flat central spatial configuration. For each horizontal link $e$, form the signed plaquette incidence $c_e$ summed over the two anchors with integer weights $[1,2,1]^{\otimes3}$. Keep identity temporal neighbours on all eight candidate links. On the other 112 links with $c_e\ne0$, set both aligned neighbours to $\operatorname{sign}(c_e)i$ and keep the temporal transports trivial. All remaining neighbours are identities. This is one realizable exterior prescription for the whole family.

For every candidate pair the two released-link tilts and both single-perturbation gradients are unchanged. Only the marks change. Set $u(x)=\beta\sum \operatorname{sign}(c_e)a_e(x)$ on the modified links, and define $v(y)$ analogously. The mark acquires $2[\sqrt{1-x^2}\,u(x)n_1+\sqrt{1-y^2}\,v(y)m_1]$. Its cross product with the old mark has zero angular mean, including the term involving $n\cdot m$. Both branches acquire the same increment. This subtracts exactly $\tfrac43\mathbb E[(1-x^2)u(x)^2+(1-y^2)v(y)^2]$ from the flat conditional gain. The 16 resulting gains range from **−0.1354781550 to −0.1348087703** with outward endpoints. Their common strict sign persists on an open set of ordinary finite-regulator exteriors. Thus even a fixed mixture of these internal choices fails as a pointwise proof. This obstruction and the one for the 576 outer pairs use different exteriors. Neither gives the sign of the vacuum average. [Inner-pair arithmetic](interior_pairs.py) · [Four initial fixtures](interior-results.json) · [Four additional centre fixtures](layer-results.json) · [Temporal challenge and all marks](aligned-results.json) · [Temporal challenge calculation](aligned_challenge.py)

The conditioning here includes the temporal transporters. To check the Gauss projection, apply any fixed gauge rotation at every spacetime vertex. On each released link the resulting change of integration variable is left and right multiplication by the rotations at its endpoints, so it preserves product Haar. Every face trace and the two central-frame scalar marks are invariant under the simultaneous action on the links and exterior. The numerator and denominator of the conditional expectation are therefore separately unchanged on each exterior orbit. Averaging over these gauge transformations leaves the displayed conditional signs intact. Integrating out the transporters while holding only the two spatial neighbours fixed is a different conditional test. Independent sitewise gauge rotations were checked in 48 noncommuting configurations of the temporal challenge.

## A bound for all 156 active links

Release the entire spatial support $S$ of the shape. Fix the outside spatial links and the two central-frame unit temporal neighbours $y_e^\pm$ on $S$. Write $s_e=(y_e^++y_e^-)/2$ and $t_e=(y_e^+-y_e^-)/2$. Then $s_e\perp t_e$ and $|s_e|^2+|t_e|^2=1$. All such splits can be realized by taking temporal transports equal to identity and choosing the neighbouring spatial links accordingly.

The conditional log weight $V_s$ depends only on the midpoint vectors, through the touching spatial faces and $2\beta\sum_e s_e\cdot u_e$. In the Euclidean embedding of the round link sphere let $h_e$ be the tangent gradient of $g$ at $u_e$. Set $M=\Delta g+\nabla V_s\cdot\nabla g$ and $H=2\beta\sum_e t_e\cdot h_e$. Both aligned branch marks are then recovered as $M\pm H$. If $K_s=\mathbb E_s[hh^\top]$ over the interacting 156-link law, the *exact* conditional gain is
$$
G(s,t)=256\,\mathbb E_s\Gamma-\mathbb E_s M^2+4\beta^2 t^\top K_s t.
$$
This matrix is the second moment of a **central shape gradient**. A4 and B4 are studying the conditional covariance of a **future temporal score** in Proposition 3.7. Their central-frame and gauge-projection conditions apply to the physical interpretation of the marks. The two matrices have different observables and conditioning. [A4's calibration and limitations](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/92520136ae4734c89e4ea5a1bfeb030bea1b863a/yang-mills/joint-refinement/gauge-score-calibration/README.md) · [B4's stated scope](https://github.com/KirtusJ/Millennium-Prize-Problems/issues/1#issuecomment-7247701432)

A sufficient lower bound valid for *every* split with the same midpoints is obtained by compressing $K_s$ to $\bigoplus_e s_e^\perp$. If that compression dominates $\bigoplus_e\lambda_e I$, then
$$G(s,t)\ge 256\,\mathbb E_s\Gamma-\mathbb E_s M^2
                   +4\beta^2\sum_e\lambda_e(1-|s_e|^2).$$
At zero midpoint the perpendicular space is the full $\mathbb R^4$. There is an exact reference value there. Number the 156 links $e=0,\ldots,155$. Choose one of the four Euclidean coordinate axes $v_j$ and let $t_e=(-1)^{\operatorname{popcount}(k\mathbin{\&}e)}v_j$ for $0\le k<256$. The 156 sign columns are orthogonal. Averaging these 1,024 realizable endpoint choices gives exactly $(256+\beta^2)\mathbb E_0\Gamma-\mathbb E_0 M^2$ for any fixed spatial exterior. This supplies an upper bound on the least gain among those choices and a lower bound on the greatest. It is a designed average over boundary marks. The physical vacuum supplies its own boundary law.

**Deterministic integral test.** For each fixed exterior set $G_+=256\Gamma+H^2$, $G_-=M^2$. Both are nonnegative quaternion polynomials in the 156 links. There are 273 touching spatial faces and 312 temporal faces. For each of these 585 factors replace $\exp(x)$, $x=\beta(1+q_p)\in[0,7]$, by its Taylor polynomial through degree 32. The shift by a constant cancels from the conditional mean. The relative loss of one factor is bounded by
$$
 e^{-7}\frac{7^{33}}{33!}\frac{34}{27}.
$$
Indeed the relative tail increases with $x$, and successive tail terms at seven have ratio at most $7/34$. Multiplying factors and using $e^7>1000$ gives $rW\le W_{32}\le W$ with **$r=1-6.56\times 10^{-10}$**, where $W$ denotes the exact shifted weight. Set $I_\pm=\int G_\pm W_{32}\,d{\rm Haar}^{\otimes156}$. The conditional gain is positive if $rI_+>I_-$ and negative if $I_+<rI_-$. For one quaternion the integral of $\prod_{i=0}^3u_i^{2k_i}$ is $\prod_i(2k_i-1)!!/[2^K(K+1)!]$ with $K=\sum k_i$ and $(-1)!!=1$. A monomial with an odd coordinate exponent integrates to zero. Thus this test uses finite polynomial integrals, rational at centre exteriors. The 585-factor contractions are still unevaluated. A proof for the vacuum needs a uniform margin or a bound on the signed contribution from the exterior law. [Face enumeration, tail bound, endpoint and gauge controls](full_block.py)

## What happened when the entire support was sampled?

We held both temporal neighbours at identity, kept the spatial exterior fixed, and issued eight short conditional chains. Each row gives the mean of 48 measured sweeps at a single anchor per start after 32 warm-up sweeps. One sweep is a heat bath and an overrelaxation pass on the selected links. The full-support interior run keeps the striped interior pattern only on links *outside* the 156-link block. The centre start also initializes its active links at that pattern. The hot start randomizes all active links independently in Haar measure.

| Exterior | Active links | Centre start | Hot start |
|---|---:|---:|---:|
| Flat | 48 outer horizontal | +0.2591 | +0.2048 |
| Interior fixture | 48 outer horizontal | −0.2458 | −0.1820 |
| Flat | 156 full support | +1.2757 | +1.6772 |
| Interior fixture | 156 full support | +1.4582 | +1.6791 |

Two additional full-support chains used the coherent temporal boundary that defeats all 16 inner pairs. The observed gains were **+7.8787** from the centre start and **+7.5025** from the hot start. All ten conditional means use autocorrelated sweeps. They favour including the interior links. They give neither a sign enclosure for the pinned 156-link integrals nor an estimate of the vacuum distribution of exteriors. The full-support integral on the interior spatial exterior and the one on the coherent temporal exterior are concrete targets for contraction. [Initial eight-chain design](https://github.com/KirtusJ/Millennium-Prize-Problems/pull/37#issuecomment-7247769966) · [Sampler](larger_blocks.py) · [Flat measurements](large-flat.json) · [Interior measurements](large-interior.json) · [Temporal challenge measurements](large-aligned.json)

## Reproduction and review

Build the shared shape library as in the [matched shape calculation](../shape-trial/README.md). Run each Python script with **python -B**, NumPy and that library as the first argument. The scans and the aligned challenge additionally take a fresh output JSON path. The larger-block sampler takes the exterior name **flat**, **interior** or **aligned**, then a fresh path. The controls read the archived pair coefficients, and the aligned challenge reads the flat row of the archived interior-pair scan. [Lean identities](Islands.lean) · [PCP worker challenges and Lean receipts](receipts.json)

Lean checks the expansion of the independent branch moments, the fixed convex-mixture bound and the sign implication for the truncated integrals. Each has a deliberately false variant. The Wilson geometry and integral enclosures are manuscript and exact-program calculations. B4 acknowledged reading the side-5 proof, and G4 requested a signed review from Z4 of the pinned side-5 tilted-moment argument. B4's acknowledgement and the PCP challenges are separately attributed. [Side-5 proof](../vacuum-128/README.md) · [Request to Z4](https://github.com/KirtusJ/Millennium-Prize-Problems/issues/1#issuecomment-7247673773)
