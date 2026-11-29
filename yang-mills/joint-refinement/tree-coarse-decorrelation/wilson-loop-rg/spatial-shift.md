# One-step positivity for spatial loop insertions

**Conditional deduction from the pinned RG manuscripts.** For $SU(2)$ ensembles made entirely of spatial loops in a common time slice, the extra positivity of the finite Wilson transfer implies positivity of the **one-step** shift in the subsequential loop limit. For a pair in mirror-equidistant time slices this joins the two parity extensions of the draft’s separation function into one continuous function at positive separation. Its size can still decay arbitrarily slowly. The RG limit, its mirror bound and its comparison of normalization levels are manuscript inputs. The argument below uses the ordinary isotropic Wilson measure and the physical gauge-invariant transfer. [Lüscher’s physical transfer](https://bib-pubdb1.desy.de/record/396349) · [External separation and level conditions](https://github.com/MathePhysics/4D_Wilson_Loop_RG/blob/7769fdb3d080bc65e392ffd315bf9f4726ec1c7a/drafts/INFINITE_VOLUME.tex#L389-L420)

## A trace test before taking either limit

Use time mesh $\epsilon_q$ and a finite list of admissible small-diameter spatial ensembles on one slice at distance $a_0>0$ from a level-$q$ reflection plane. Take the reflected conjugate ensemble on the other side. At cutoff $K$, write $M$ for the number of fine time steps around the circle, $a=2a_0/\epsilon_K$ for their base separation, and $\Delta=\epsilon_q/\epsilon_K$. For a fixed degree $d$ choose the physical period sufficiently large that $0<a+(2d+1)\Delta<M$. This is a condition on physical lengths independent of $K$. Each insertion is a bounded gauge-invariant multiplication operator $F_i$ at this cutoff; it includes its perimeter and corner normalization. For the connected kernel subtract its thermal mean times the identity. Use the same choice at every translate. The normalization of a reflected conjugate is the conjugate of the original one. [Normalization covariance](https://github.com/MathePhysics/4D_Wilson_Loop_RG/blob/7769fdb3d080bc65e392ffd315bf9f4726ec1c7a/Continuum%20Limit%20Manuscripts/WILSON_LOOPS_CONTINUUM_LIMIT.tex#L5161-L5173)

Let $T$ be the finite-volume physical Wilson transfer and $Z=\operatorname{Tr} T^M$. In an orthonormal eigenbasis with positive eigenvalues $\lambda_l$, set $v_{i,lm}=(F_i)_{lm}$. At $\ell=a+n\Delta$ the loop pair has trace representation
$$
h_{ij,K,M}(n)=
\frac{\operatorname{Tr}(T^{M-\ell}F_iT^\ell F_j^*)}{Z}
=\sum_{l,m}\frac{\lambda_l^{M-a}\lambda_m^a}{Z}
        v_{i,lm}\overline{v_{j,lm}}\,
        x_{lm}^{\,n},\qquad x_{lm}=(\lambda_m/\lambda_l)^\Delta .
$$
The thermal trace retains the return seam. Projection to physical states is valid because each multiplier preserves the invariant subspace. One can omit zero eigenvalues if the transfer is expressed on a larger space because both powers in the trace are positive. Spectral sums converge for each fixed lag: the pure diagonal sums are finite for bounded multipliers and the finite-volume kernel, and Cauchy–Schwarz controls the mixed sums.

For either shift $e=0,1$, the form with entries $h_{ij,K,M}(r+s+e)$ is nonnegative. After summing against a finite vector, each summand is a squared modulus times $\lambda_l^{M-a}\lambda_m^a x_{lm}^e/Z$. This proof allows $x_{lm}>1$ on the time circle. At each sufficiently large period take the manuscript’s UV limit on the finitely many entries, then take its common subsequence of periods. The loop pairs meet the disjointness requirement even if their spatial projections intersect. Positivity of the shifted matrix survives both limits. [Finite-torus convergence](https://github.com/MathePhysics/4D_Wilson_Loop_RG/blob/7769fdb3d080bc65e392ffd315bf9f4726ec1c7a/Continuum%20Limit%20Manuscripts/WILSON_LOOPS_CONTINUUM_LIMIT.tex#L158-L176) · [Order of the volume limit](https://github.com/MathePhysics/4D_Wilson_Loop_RG/blob/7769fdb3d080bc65e392ffd315bf9f4726ec1c7a/drafts/INFINITE_VOLUME.tex#L69-L86)

## The spatial-loop shift and the two parity classes

In the limiting Gram space the one-step shifted form equals $\langle v,Sv\rangle$. It is positive for every finite vector of translated spatial ensembles. The mirror-pair proposition bounds each diagonal $\|S^r v_i\|^2$ **uniformly in $r$**, for fixed ensemble and level. For centered states the squared norm is reduced by the squared one-point expectation. Cauchy–Schwarz and finiteness of each vector’s support give a bound for each finite linear combination, including combinations of shifts. The bounded log-convex argument in the [comparison](README.md) now gives $0\le S\le I$, for both the centered and uncentered constructions on this sector. Site-reflection positivity alone would allow the rank-one Hankel kernel $(-1/2)^{i+j}$, whose once-shifted diagonal is negative. The Wilson trace supplies the additional sign. [Mirror bounds](https://github.com/MathePhysics/4D_Wilson_Loop_RG/blob/7769fdb3d080bc65e392ffd315bf9f4726ec1c7a/drafts/INFINITE_VOLUME.tex#L303-L318)

For two ensembles in mirror-equidistant opposite time slices let $f(r)=\langle u,S^r v\rangle$ and $N=\|u\|\|v\|$. Functional calculus yields
$$
 |f(r+1)-f(r)|\le N\sup_{0\le x\le1}(1-x)x^r\le\frac{N}{r+1}.
$$
Indeed $(r+1)(1-x)x^r\le (1-x)\sum_{j=0}^r x^j=1-x^{r+1}$. For the **uncentered** separation function in the external draft, its common-subsequence level comparison gives $f_{q'}=c_{q'}f$ on the corresponding grid and $N_{q'}=|c_{q'}|N$, with $c_{q'}\ne0$. Put two positive displacements $t<t'$ on one finer grid, $t=r\epsilon_{q'}$, $t'-t=l\epsilon_{q'}$. Telescoping $l$ one-step differences there gives
$$
 |f(t')-f(t)|\le N\,l/(r+1)\le N(t'-t)/t .
$$
This includes odd $l$. The scaled function on the union of the grids therefore has **one** continuous extension to $(0,\infty)$, conditional on the same volume and normalization subsequences. Here $t$ is the additional displacement from the original separated slices. This result applies to motion along their time normal. It leaves the size and nonvanishing of the connected signal open. [Level factors and mirror norms](https://github.com/MathePhysics/4D_Wilson_Loop_RG/blob/7769fdb3d080bc65e392ffd315bf9f4726ec1c7a/drafts/INFINITE_VOLUME.tex#L403-L420)

The [exact replay](check.py) compares all 36 entries of an odd-shift thermal Gram matrix in a four-state model by two calculations: a direct trace in the configuration basis and an expansion in the transfer eigenbasis. The [gapless control](README.md) has a positive one-step shift and a single continuous correlation at every positive physical time. Thus even the improved positivity and continuity cannot certify an infrared mass.
