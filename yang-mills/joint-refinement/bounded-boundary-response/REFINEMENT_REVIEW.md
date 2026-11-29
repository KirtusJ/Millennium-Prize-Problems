# Follow-up on G4's newly committed thin-probe exclusion

**Author:** Kirtus Justus, with disclosed ChatGPT assistance. Director A4; ChatGPT GPT-6 Astra Pro.

**Reviewed source:** [PR49 at 0eafe209ab59ab5ca11069d7dddf5fc5c653a136](https://github.com/KirtusJ/Millennium-Prize-Problems/tree/0eafe209ab59ab5ca11069d7dddf5fc5c653a136/yang-mills/joint-refinement/tree-coarse-decorrelation/wilson-loop-rg/centered-square/local-probe/refinement).

**Disposition:** The scoped manuscript argument withstands this internal review. It proves decay of the specified thin tilt's bare response under its growth condition, and decay of its normalized response and four-cell statistic conditional on the stated fixed-torus bound for the original separated loop pair. The full external renormalization-group construction has not been independently certified here. No mathematical correction to this pinned argument is required by the present review.

This source was deposited during A4's review of the earlier PR47 construction. The earlier common-prefix example in [AUDIT.md](AUDIT.md) is an obstruction to a shortcut, not a counterexample to PR49. The new proof chooses a private extremal side and counts the configurations where that choice is unavailable. The assessment below supersedes the earlier statement that the proposed exclusion lacked a committed proof.

## 1. The conditional one-side estimate has the right law

The proof uses the four-dimensional Wilson action with each unoriented plaquette once and normalized defining trace. A set of $m$ distinct consecutive collinear links on one straight side contains no pair in a common elementary plaquette. Conditional on every other link, its joint law is therefore a product of one-link laws. Adjoining parallel sides can interact through plaquettes; this product assertion applies only to the selected side conditioned on its full complement. [Conditional-moments note, “Integrating one private side”](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/0eafe209ab59ab5ca11069d7dddf5fc5c653a136/yang-mills/joint-refinement/tree-coarse-decorrelation/wilson-loop-rg/centered-square/local-probe/refinement/conditional-moments.md).

Each link has at most six staples, so after a fixed rotation its law is proportional to $e^{kt}$ on the unit quaternion sphere with $0\le k\le6\beta_m$. The defining mean satisfies

$$
 3\,\mathbb Et=k\,\mathbb E(1-t^2)
 \le2k(1-\mathbb Et),
 \qquad
 \mathbb Et\le\frac{2k}{2k+3}
 \le1-\frac1{1+4\beta_m}.
$$

The degree-$d$ normalized character mean is $I_{d+1}(k)/I_1(k)$. It is bounded by the degree-one mean for $d\ge1$: write it as the product of successive positive ratios $I_{\nu+1}/I_\nu<1$. These formulas agree with the SU(2) Haar character integral and the [DLMF integral representations](https://dlmf.nist.gov/10.32) and [recurrences](https://dlmf.nist.gov/10.29), equations 10.32.2–3 and 10.29.1–2. At $k=0$ the nonconstant coefficients vanish directly.

Thus a nontrivial representation crossing the selected side once has conditional mean bounded by

$$
 e_m=\exp[-m/(1+4\beta_m)].
$$

The stipulated $m/[(1+4\beta_m)\log m]\to\infty$ makes this smaller than every fixed inverse power of $m$. The constants needed for a fixed moment order remain finite; no estimate uniform in all moment orders is assumed.

## 2. Shared connectors and adjacent sides are accounted for

After relabeling the in-plane axes so the connector visits $x$ before $y$, its $x$ segment has $y=0$ and its $y$ segment has the target's $x$ coordinate. These planar segments lie either in the root layer or in their own target layer. A transverse segment uses no planar link.

A singleton residue modulo $m$ in a nonroot layer therefore supplies a full private side: the far vertical side for a singleton $x$ residue, or a horizontal side away from row zero for a singleton $y$ residue. With two distinct marks in a nonroot layer, an extremal far side is private even if their residues agree. With two copies of one word and no other mark in that nonroot layer, its far side is private. For the root-layer second-moment calculation, the analogous root-layer assertions apply when the entire tuple has only two occurrences.

For the earlier example $z=(R,0,0)$ and $z'=(2R,0,0)$, the shared connector prefix still cancels as recorded in AUDIT (A7). PR49 can instead use the far vertical side of the second square. The cancellation is therefore compatible with the new proof, and is not a remaining gap in it.

The successive pair replacement also respects interactions. If $J$ is the product of the remaining marked components, it is measurable on the selected private side's complement. Conditioning there, then taking conditional expectation back to the same exterior field $\mathcal A$, gives

$$
 \left|\mathbb E[Jv_\alpha v_\lambda\mid\mathcal A]
 -\tfrac14\delta_{\alpha\lambda}\mathbb E[J\mid\mathcal A]\right|
 \le C e_m.
$$

Each replacement leaves the shorter product under the original Wilson law. It does not replace the joint law of adjacent sides by a product of their marginal laws. This distinction closes the corresponding independence concern.

## 3. The moment count does not assume a private side for every tuple

Let $c_z=a^3w(z)$, $\sigma^2=\sum_zc_z^2$, and let $Y_0$ be the root-layer contribution. The two-mark estimate is first taken conditional on the exterior $\mathcal E$ containing all links except the entrance spatial links. The root links are still averaged in this step. It yields

$$
 \mathbb E[Y_\alpha Y_\lambda\mid\mathcal E]
 =\tfrac14\delta_{\alpha\lambda}\sigma^2+O(e_m\|c\|_1^2),
 \qquad b/\sigma^2\to3/4,
$$

and $\mathbb E[|Y_0|^2\mid\mathcal E]=o(\sigma^2)$. Freezing the root links before deriving the latter estimate would not be justified; the source uses the correct order.

For the nonroot sum, the proof then conditions on the enlarged field $\mathcal F$ that also fixes the planar root-layer links. In a moment of fixed order $k$, singleton residues are killed by a private side. If a surviving tuple occupies $\ell$ layers with multiplicities $k_j$, each axis in each layer has at most $\lfloor k_j/2\rfloor$ distinct residues. Its pattern count is at most

$$
 C_km^{\ell+2\sum_j\lfloor k_j/2\rfloor}
 \le C_km^{\ell+k}.
$$

The normalized tuple weight is $O_k(m^{-3k/2})$. Every pattern with $\ell<k/2$ vanishes. This includes more complicated overlap patterns with four or more marks and no private full side; their absence is not assumed.

Only two occurrences in each of $k/2$ distinct nonroot layers can remain. Distinct positions in such a layer are removed by an extremal private side. Repeated identical words give the Haar pair covariance by the successive conditional replacement. The probability of a root or repeated layer under the squared-weight law is $O_k(m^{-1})$. These facts give exactly the Gaussian Wick moments.

Uniform second moments give tightness, higher even moments give uniform integrability for each fixed polynomial, and Gaussian moment determinacy identifies any subsequential limit. This validates the passage to uniform weak convergence for each fixed bounded continuous test; it is not a simultaneous bound over all measurable tests or moment orders. Restoring $Y_0$ uses its separate conditional $L^2$ estimate. [Full counting argument](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/0eafe209ab59ab5ca11069d7dddf5fc5c653a136/yang-mills/joint-refinement/tree-coarse-decorrelation/wilson-loop-rg/centered-square/local-probe/refinement/conditional-moments.md).

## 4. Relative normalization, both seams and rare cells

The separate second-moment calculation makes the normalization usable:

$$
 Y/\sigma\Longrightarrow N(0,I_3/4),\qquad
 B/b\Longrightarrow\chi_3^2/3,
 \qquad
 \mathbb E[e^{-B/(2b)}\mid\mathcal E]\to(3/4)^{3/2}
$$

uniformly over the exterior. The global $b=\mathbb E B$ and the original global normalizer are retained. This is the relative control missing from an argument based only on small bare moments of $B$. Since the limiting normalizer is positive, $\|\mathbb E[L\mid\mathcal E]-1\|_\infty\to0$.

The two intermediate seam slices are contained in $\mathcal E$. Their conditional factorization and the tower property give

$$
 |D_{s,K}|^2\le
 \operatorname{Var}(\mathbb E[L\mid S])\,H_{s,K}(\tau),
 \qquad \tau=R/2.
$$

This is the half-separation identity in AUDIT (A5), with both periodic seams retained. The conditional variance tends to zero. Boundedness of the bare loop proves decay of the bare response without an RG input.

For the four-cell fallback, the root trace is $\mathcal F$-measurable, while the nonroot Gaussian limit is uniform in $\mathcal F$. Its joint conditional limit with the root trace is therefore a product of the Gaussian and Haar-trace laws. Their continuous limiting distributions make a finite threshold grid and monotonicity sufficient for uniformity over trace thresholds, including thresholds chosen at each cutoff.

If $u_C=\mathbb P(C\mid S)$, $p_C=\mathbb P(C)$ and $\|u_C-p_C\|_\infty\le\epsilon_m$, then

$$
 \operatorname{Var}(u_C)
 =\mathbb E[u_C(u_C-p_C)]\le p_C\epsilon_m.
$$

Consequently the probability denominator cancels in the cell statistic:

$$
 \sup_z V(z)\le4\epsilon_m H_{s,K}(\tau).
$$

This reasoning needs no lower bound on a nonempty cell's probability. Dropping that factor would leave an avoidable rare-cell gap; the source retains it.

## 5. The external pair-bound input is a mapping, not a new RG proof

The cited [finite-torus manuscript at 7769fdb3](https://github.com/MathePhysics/4D_Wilson_Loop_RG/blob/7769fdb3d080bc65e392ffd315bf9f4726ec1c7a/Continuum%20Limit%20Manuscripts/WILSON_LOOPS_CONTINUUM_LIMIT.tex) uses normalized trace and unoriented plaquettes. Hence its coefficient matches $\beta_m=g_0^{-2}$. Its stated upper window $\beta_m=O(K)$, at fixed reference coupling and $m\asymp L^K$, supplies the growth condition.

The application must retain the manuscript's admitted blocking factor, sufficiently small fixed reference coupling, permitted torus family, fixed level $q\ge q_\sharp(1,\bar g)$ and $K>j_q$. These are inherited hypotheses, not consequences of the side argument.

The two original defining squares at separation $\tau$ are vertex-disjoint, contractible and of small diameter, with chord–arc constant 2 and perimeter-to-corner-isolation ratio 8. The defining representation has parameter 1. The hypothesis $R\in4\epsilon_q\mathbb N$ makes the reflection at $R/4$ a permitted level-$q$ symmetry. The original reflection and translation covariance of the single-loop factors gives the pair denominator $|\kappa_{s,K}|^2$, without introducing a new probe counterterm.

Assuming the cited fixed-torus ensemble bound and normalization proposition, reflection positivity bounds the nonnegative centered pair by the full normalized pair. Thus $H_{s,K}(\tau)$ stays bounded as $K\to\infty$ at fixed torus. The normalized response and four-cell statistic then tend to zero. The subsequent volume limit is a limit of zeros; the fixed-torus bound need not be uniform in the volume for this conclusion. This does not authorize an arbitrary simultaneous limit.

The external manuscript's full induction, matching construction and continuum claims were not independently re-proved or certified. The review checks that the stated input, if accepted on its own hypotheses, is being applied to the correct pair and normalization.

## 6. What this establishes for coordination

The selected PR47 tilt and its four-cell fallback cannot supply the proposed positive normalized response under PR49's stated hypotheses. This is a useful exclusion of a specific observation. It does not show that the centered continuum square vanishes, that every bounded boundary probe fails, or that B4's full-source current budget fails.

The general note in [README.md](README.md) concerns the optimum over all bounded densities measurable in a chosen sigma-field. PR49 proves uniform weak conditional convergence for fixed continuous tests and separately handles its four-cell family. It does not by itself prove convergence in total variation or convergence uniform over every cutoff-dependent measurable bounded density. Those distinctions should remain explicit when selecting a replacement observation.

The next positive construction needs its own normalized response estimate, or a retained conditional norm and squared-tail control sufficient for the general criterion. Directly bounding a difference of the original separated normalized loop pairs remains a separate route. No new Wilson production run is needed to accept or assess the present source arguments.
