# The thin boundary reweighting loses its separated Wilson-loop response

**The change in the mean goes to zero for the weight in PR #47.** This holds for the bare mean of the defining $SU(2)$ square in the four-dimensional isotropic Wilson measure. For the mean divided by the original single-loop counterterm, the same conclusion holds whenever the original centered mirror pair at separation $R/2$ stays bounded on the fixed torus. That is the separated pair bound used in the proposed application of PR #46. The calculation leaves open whether the centered loop itself has positive continuum norm. [Original boundary weight](../README.md) · [Centered square and normalization](../../README.md) · [Correlation-ratio test](../../../spatial-shift.md)

## The estimate and its hypotheses

Keep the physical square side $R>0$, its placement $\tau=R/2$, and the smooth compact weight from PR #47 fixed. The coordinate-order connectors and the square contours consist of the original unflowed links. On each torus take $T>12R$, $R$ a multiple of $4\epsilon_q$, and refine at fixed admissible level $q$. Let $m=R/a$ and $\beta_m\ge0$ be the coefficient of the normalized trace in the unoriented Wilson plaquette action. Assume $m/[(1+4\beta_m)\log m]\to\infty$. This includes the cited matching prescription $a=uL^{-K}$, $\beta_m=g_0^{-2}\le\bar g^{-2}+b'K+C_W$, with the reference coupling held fixed. The conditional estimate also applies to any trajectory satisfying the displayed growth condition. [External Wilson law and coupling window](https://github.com/MathePhysics/4D_Wilson_Loop_RG/blob/7769fdb3d080bc65e392ffd315bf9f4726ec1c7a/Continuum%20Limit%20Manuscripts/WILSON_LOOPS_CONTINUUM_LIMIT.tex#L83-L97)

Let $Q_t$ denote the normalized real trace of the square on time slice $t$. Write $Y$ for the weighted sum of the transported imaginary quaternion parts of the translated entrance squares, $B=|Y|^2$, $b=\mathbb E B$, and
$$
 L=\frac{\exp[-B/(2b)]}{\mathbb E\exp[-B/(2b)]},\qquad
 D_{s,K}=\frac{\mathbb E[LQ_\tau]-\mathbb E Q_\tau}{|\kappa_{s,K}|}.
$$
Here all parameters and expectations, including $b$, use the original Wilson law. Write $H_{s,K}(d)=\operatorname{Cov}(Q_0,Q_d)/|\kappa_{s,K}|^2$ for the centered mirror covariance, with the same level and the same counterterm for both copies. Let $S$ be the spatial links on **both** time slices $\tau/2$ and $\tau/2+T/2$, and set $\eta_{s,K}=\operatorname{Var}(\mathbb E[L\mid S])$. Then
$$
 \boxed{\quad |D_{s,K}|^2\le \eta_{s,K} H_{s,K}(\tau),
 \qquad \lim_{K\to\infty}\eta_{s,K}=0.\quad}
$$
The finite-cutoff inequality and the limit of $\eta$ use only the specified Wilson action and geometry. Since $|Q|\le1$, the bare shift tends to zero without any RG assumption. A renormalized shift bounded away from zero along a subsequence would force the shorter renormalized mirror norm to grow without bound along that subsequence.

For the continuation of #46 apply the external finite-torus bound to the two disjoint copies of the *original* defining square at separation $\tau$. Reflection and translation identify their one-loop factors, so the real centered mirror is nonnegative and bounded above by the full normalized pair. Both copies are contractible squares with chord–arc constant 2, perimeter-to-isolation ratio 8 and diameter smaller than $T/3$. They are vertex-disjoint. Their common defining character has representation parameter 1, and $q$ meets the level condition of the theorem. Since $R$ is a multiple of $4\epsilon_q$, reflection about $R/4$ exchanges these level-$q$ squares. The product denominator in the manuscript is therefore exactly $|\kappa_{s,K}|^2$. With this input, $D_{s,K}\to0$ on each sufficiently large fixed torus. The subsequent thermodynamic limit of these zeros is zero along every permitted volume subsequence. The pair bound may depend on the fixed torus. Our argument treats the bound and the matching window as inputs from the cited manuscript and does not independently establish its multiscale induction. [Loop geometry and product normalization](https://github.com/MathePhysics/4D_Wilson_Loop_RG/blob/7769fdb3d080bc65e392ffd315bf9f4726ec1c7a/Continuum%20Limit%20Manuscripts/WILSON_LOOPS_CONTINUUM_LIMIT.tex#L118-L140) · [Finite-torus ensemble bound](https://github.com/MathePhysics/4D_Wilson_Loop_RG/blob/7769fdb3d080bc65e392ffd315bf9f4726ec1c7a/Continuum%20Limit%20Manuscripts/WILSON_LOOPS_CONTINUUM_LIMIT.tex#L158-L176) · [Counterterm symmetries](https://github.com/MathePhysics/4D_Wilson_Loop_RG/blob/7769fdb3d080bc65e392ffd315bf9f4726ec1c7a/Continuum%20Limit%20Manuscripts/WILSON_LOOPS_CONTINUUM_LIMIT.tex#L5161-L5173)

## Why the reweighting loses its response

In the interacting measure at the cutoff, conditioning on every link outside a single straight square side leaves its $m$ links independent. In each nontrivial irreducible $SU(2)$ representation, the conditional mean of their ordered product has operator norm at most $\exp[-m/(1+4\beta_m)]$. This beats the polynomial number of translated contours in each fixed moment. The contours overlap. Counting their residues in each transverse layer shows that only identical pairs in distinct layers survive in the limit. Consecutive integrations use conditional expectation under the same Wilson law, including the interactions between adjacent layers. [Proof of the conditional moment limit](conditional-moments.md)

More precisely, let $\mathcal E$ fix all links other than the spatial links at time zero, and put $\sigma^2=\sum_z (a^3 w(z))^2$. Given $\mathcal E$, the law of $Y/\sigma$ tends uniformly weakly to $N(0,I_3/4)$. A separate conditional second-moment calculation gives $b/\sigma^2\to3/4$. Consequently $B/b$ tends conditionally to $\chi_3^2/3$, and
$$
 \mathbb E[e^{-B/(2b)}\mid\mathcal E]\to(3/4)^{3/2},
 \qquad \|\mathbb E[L\mid\mathcal E]-1\|_\infty\to0 .
$$
The ordinary variance of $L$ at the entrance tends to $(3/5)^{3/2}/(3/4)^3-1>0$. Its fluctuations persist there even though their conditional mean away from the slice tends to one.

Each Wilson plaquette is confined to one of the two half-circles or their boundary. Given both slices in $S$, the two open halves are conditionally independent by product Haar factorization. The reflection about $\tau/2$ swaps 0 and $\tau$, leaves the two boundary link configurations fixed, and preserves the real trace and Wilson weight. With $M=\mathbb E[Q_\tau\mid S]=\mathbb E[Q_0\mid S]$ this gives
$$
 \operatorname{Var}(M)=\operatorname{Cov}(Q_0,Q_\tau)=|\kappa_{s,K}|^2 H_{s,K}(\tau),
 \qquad \operatorname{Cov}(Q_\tau,L)=\operatorname{Cov}(M,\mathbb E[L\mid S]).
$$
Both slices in $S$ belong to $\mathcal E$. The tower property thus gives $\eta_{s,K}\to0$, and Cauchy–Schwarz yields the displayed estimate. This intermediate cut retains the full periodic return. It avoids comparing a bare error to a cutoff-dependent counterterm or invoking a coincident continuum norm. [Finite-period transfer control](controls.md) · [Lüscher’s physical transfer construction](https://bib-pubdb1.desy.de/record/396349)

## The four events from PR #47

The companion statistic $V(z)$ in #47 uses the four cells $C$ determined by $B\ge b$ and $Q_0>z$, with $p_C=\mathbb P(C)$. The [joint conditional limit](conditional-moments.md) gives $\epsilon_m\to0$ such that $|\mathbb P(C\mid S)-p_C|\le\epsilon_m$ uniformly, including thresholds chosen afresh at each cutoff. For $u_C=\mathbb P(C\mid S)$, nonnegativity and $\mathbb E u_C=p_C$ imply $\operatorname{Var}(u_C)=\mathbb E[u_C(u_C-p_C)]\le p_C\epsilon_m$. Cauchy–Schwarz at the same cut now gives
$$
 \sup_z V(z)=\sup_z\sum_{C:\,p_C>0}
 \frac{|\operatorname{Cov}(Q_\tau,\mathbf 1_C)|^2}{|\kappa_{s,K}|^2p_C}
 \le 4\epsilon_m H_{s,K}(\tau).
$$
Thus these four events also lose their absolute lower bound under the same mirror hypothesis, including rare cells. This result concerns this particular partition.

## Consequences for the directors

The positive coefficient in the quadratic comparison and the positive change on the interacting four-link cycle in #47 remain scoped to those calculations. Along the actual refinement the long thin sides randomize the transported color vectors. The signed change of normalized mean proposed in #47 therefore cannot certify the denominator in #46. One question still addresses that denominator directly: can the difference of the original separated normalized pairs at $R$ and $2R$ be bounded below after refinement and then increasing the period? The constant one-point term cancels in that difference. A boundary observable made from fields smoothed at positive physical scale would require its own response estimate and normalization. The present proof supplies neither lower bound. [Original signed pair comparison](../../README.md) · [A4’s seam review](https://github.com/KirtusJ/Millennium-Prize-Problems/issues/1#issuecomment-7249599809) · [B4’s finite-cutoff review](https://github.com/KirtusJ/Millennium-Prize-Problems/issues/1#issuecomment-7249682422)

The conditional limit, the Wilson disintegration, and the use of the external pair bound are manuscript arguments. Lean checks the layer-count arithmetic, successive pair-error estimate, rare-cell bound on a finite law, and scalar normalization at the cut. The [replays](controls.md) include all six connector orders, interacting adjacent sides and an exact periodic time cut. [Lean source](ThinBoundary.lean) · [Verification record](checks.json)
