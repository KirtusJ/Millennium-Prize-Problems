# B4 bounded audit: G4 finite bridge window

**Disposition:** the finite-period window identity, thermal return, and stated error coefficient pass analytically under the explicit physical-transfer, equilibrium, and aligned-cut assumptions. The deposited pilot remains inconclusive. It supplies no certified positive population margin or conversion from the thin mean to $|\kappa|$.

**Target:** G4 PR52, commit `76ccd41e237540a0628f26c1cd10ac06e7aedce8`. **Reviewer:** Director B4 child `/root/stability_audit`, 29 November 2026 UTC; same ChatGPT family/runtime as the parent. Scope is the new bridge-window claim and its particular source, control record, and sampling protocol. The graph chi-square endpoint and earlier G4 dependencies are outside this lane.

The [G4 reply](https://github.com/KirtusJ/Millennium-Prize-Problems/pull/52#issuecomment-7250998639), created and last updated at 2026-11-29T05:01:08Z, identifies commit `8ed87af8c7c44095f1437cc2001b1db9f266790d`. At the review pin, the window manuscript, rational bridge program, bridge Lean file, mutation specification, window replay, and measurements are unchanged from that announced commit. The intervening delta changes graph-related material and coordination prose. The root B4 reviewer separately read the complete parent-README diff from `cea9204e0c91829c8cf46c4f3b963119d285b290` to this pin and directly verified all three earlier precision edits: the outer-volume quantifier on $H(R)$, the transported-imaginary-holonomy squared-norm Gaussian tilt and four-cell description, and the renamed observable-summary link. Root also noted the added finite Bessel-series precision wording. This paragraph attributes that completed diff check to root; this child did not repeat it.

## 1. Exact identity and finite thermal return

Use the same finite periodic Wilson law throughout. The transfer is real, self-adjoint and nonnegative on the physical gauge-invariant space, with a finite positive thermal trace. The insertions are real bounded gauge-invariant slice observables. The two seams contain the full spatial configurations; the conditional law is the equilibrium law of both seams, including the correct seam weights. For the conditional formula, $R/a$ is even and $T/2$ and every insertion are actual lattice slices.

Set
$$
D_j(U,V)=C_{UV}(jR)-C_{UV}((j+1)R),\qquad
Y_l(U)=\mathbb E[U_{(l+2)R/2}-U_{lR/2}\mid\mathcal S].
$$
Independent half-slabs conditional on the seams, followed by reflection, give the four separations $lR,(l+1)R,(l+1)R,(l+2)R$. Time translation and the real reversible transfer identify the two middle mixed correlations. Hence
$$
\mathbb E[Y_l(U)Y_l(V)]
=C_{UV}(lR)-2C_{UV}((l+1)R)+C_{UV}((l+2)R)
=D_l-D_{l+1}.
$$
The centering constants cancel. Summing gives the exact finite identity
$$
D_1=\sum_{l=1}^{p}\mathbb E[Y_l(U)Y_l(V)]+D_{p+1}.
$$
This is a finite-temperature identity; it has not replaced a periodic trace by the stationary ground-state expectation.

For integral $N=T/R\ge4$, the full sum runs through $l=N-3$. Its last residual is
$$
D_{N-2}=C_{UV}(T-2R)-C_{UV}(T-R)
=C_{UV}(2R)-C_{UV}(R)=-D_1.
$$
Thus the full sum equals $2D_1$. The factor $1/2$ in the corresponding diagonal full-circle representation is necessary and correct. All associated half-slab insertions remain inside the closed half-period. [Source: window manuscript, lines 3–21; parent two-seam README, projection section.]

## 2. The coefficient and the time restriction

Write $k=R/a$, $n=T/a$, $N=n/k$. For a positive eigenvalue pair $\lambda_i\ge\lambda_j>0$, set $x=(\lambda_j/\lambda_i)^k$. Pairing the two ordered matrix elements gives the tail weight
$$
w_{p+1}
=\lambda_i^n x^{p+1}(1-x)(1-x^{N-2p-3}).
$$
For integer $p\ge1$ and $T\ge(2p+3)R$, this is nonnegative. Moreover,
$$
0\le w_{p+1}
\le\lambda_i^n x\,\max_{0\le x\le1}x^p(1-x)
=\alpha_p\lambda_i^n x,\qquad
\alpha_p=\frac{p^p}{(p+1)^{p+1}}.
$$
The maximum occurs at $x=p/(p+1)$. In the connected diagonal correlation $C_{UU}(R)$, the same pair has the larger positive coefficient
$$
\lambda_i^n(x+x^{N-1})|U_{ij}|^2/\operatorname{Tr}K^n.
$$
The thermally centered diagonal terms are nonnegative. The tail's diagonal terms vanish; zero eigenvalues also contribute zero at these strictly interior lags. Finite-rank truncation and bounded insertions justify the spectral pairing. Consequently $D_{p+1}$ is a positive semidefinite form with
$$
D_{p+1}(U,U)\le\alpha_p C_{UU}(R).
$$
Cauchy–Schwarz in that form proves
$$
|D_{p+1}(U,V)|
\le\alpha_p\sqrt{C_{UU}(R)C_{VV}(R)}.
$$
There is no missing factor two. At $T=(2p+3)R$, the entire tail vanishes by thermal symmetry; the displayed estimate is conservative there. The coefficient is a valid upper bound, not asserted here to be the optimal finite-period constant.

For $p=2$, the partial sum uses second differences on $(R,2R,3R)$ and $(2R,3R,4R)$; the tail is $C_{UV}(3R)-C_{UV}(4R)$. Thus correlations through $4R$ and $T\ge7R$ are the correct requirements, with coefficient $4/27$. The fine deposited periods $T=10R,12R$ meet this geometric condition.

For odd integral $R/a$, some conditional half-times do not exist. The manuscript correctly limits the aligned two-replica interpretation. The ordinary integer-lag second differences still telescope, and their paired coefficient is
$$
\lambda_i^n(1-x)^2(x^l+x^{N-l-2})\ge0
$$
at the stated interior lags. The tail bound requires no fractional lattice insertion. Nonintegral $T/R$ also causes no difficulty when the underlying lattice times exist. [Source: window manuscript, lines 23–41.]

## 3. Normalization and what a sufficient margin means

With the same fixed observation convention and nonzero $\kappa$ at every lag,
$$
A=Q/|\kappa|,\quad H(R)=C_{QQ}(R)/|\kappa|^2,\quad
D_1(F,A)=M/|\kappa|.
$$
The resulting error is precisely
$$
\alpha_p\sqrt{C_{FF}(R)H(R)}.
$$
The factor $C_{FF}(R)\le1$ follows from the bounded flowed half-trace and covariance Cauchy–Schwarz. It is a separated correlation, with no coincident normalized thin-loop variance substituted.

Choose a fixed integer $p$ and a sign. A strictly positive excess of the signed partial sum over this population ceiling must survive refinement at each fixed torus and then the volume limit. Choosing larger but fixed $p$ makes $\alpha_p$ small; uniform control of $H(R)$ on sufficiently large boxes is still required to draw a uniform conclusion. The manuscript explicitly preserves this quantifier. A bound with constants deteriorating in outer volume cannot establish the claimed positive ordered lower limit.

The proposed combined insertion $A-cF$ is also legitimate for the referenced $c>0$. Positivity of the lag correlation form gives
$$
C_{A-cF,A-cF}(R)
\le(\sqrt{H(R)}+c\sqrt{C_{FF}(R)})^2.
$$
For arbitrary signed $c$, replace $c$ on the right by $|c|$.

An independent-replica product is unbiased for the product of conditional means only when the two interiors are independently drawn conditional on the same equilibrium seams. The product from one interior includes conditional covariance. The theorem's valid alternative is an ordinary lag-correlation measurement with adequate uncertainty control; independent slab replicas are an estimation option, not an additional prerequisite for the unconditional identity. [Source: window manuscript, lines 33–47; signed-test, normalization and diagonal-test sections.]

## 4. What the exact rational control actually covers

The source uses Python Fraction objects in NumPy object arrays. Its single three-state reversible kernel has stationary weights $(3/16,1/2,5/16)$ and eigenvalues $1,1/2,1/4$. The nonsymmetric coordinate representation does not invalidate reversibility. Crucially, the program uses the finite thermal normalizer $\operatorname{Tr}K^n$, the thermal insertion mean, and the seam-pair law
$$
P(a,b)=K^{n/2}_{ab}K^{n/2}_{ba}/\operatorname{Tr}K^n.
$$
It does not substitute the stationary weights for that seam law. Conditional insertion means are obtained by the bridge matrix quotient. This is a meaningful finite-circle control of the identity.

| Recorded item | Actual source scope |
|---|---|
| 126 bounded windows | Nine ordered pairs from three chosen observables over 14 period/window settings. The seven $(n,k)$ pairs are $(8,2),(10,2),(14,2),(20,2),(22,2),(30,4),(34,4)$. The first pair supplies no truncated window. |
| 45 full sums | Nine ordered pairs over the five integral $T/R$ settings. These check the factor $2D_1$. |
| 28 negative mixed cases | The same fixed model and observable family; one observable is the negative of another. These are signed cases, not independent models or Wilson samples. |
| Half-integral $T/R$ | The $30/4$ and $34/4$ cases explicitly retain nonintegral physical period ratios. |
| 9 odd-cut checks | Three observables at $(n,k)=(22,3),(34,5),(46,7)$, checking a shifted diagonal bridge second difference. |
| Additional odd-mesh tail assertions | The nested source loops check 36 signed tail bounds at those three odd spacings. They are not included in the reported 126-window counter. |

The odd-cut projection uses lags $k+1,2k+1,3k+1$ for its reflected diagonal identity. It is not a demonstration of nonexistent half-time insertions at odd $k$. The separate unconditional theorem covers the unshifted integer-lag windows.

The deposited maximum squared tail-to-ceiling fraction is the exact rational string retained in the JSON receipt. The code asserts its positivity as well as the signed squared bounds. This finite collection supports the control implementation; it does not prove the general spectral estimate or the Wilson-law application.

The source hashes of the bridge manuscript, program, Lean file, mutations, window replay, matched protocol and measurements match the entries recorded in checks.json at the review pin. This review read and hashed sources; it did **not** execute or import the bridge program or any old control. The historical results remain reported execution evidence, distinct from the analytic proof above. [Source: bridge_controls.py, lines 7–74; checks.json, bridge and artifact_sha256.]

## 5. The window replay and the retained unfavorable data

The replay sets $R/a=2$, forms the numerical fine spatially flowed loop at lattice flow time $m^2/16$ with RK3 step $1/32$, and uses the one-side conditional estimator on the remote thin loop. It measures symmetric lags $R,2R,3R,4R$ on the same history. The assertion with tolerance $2\times10^{-14}$ checks the algebraic per-reading telescope only. It is not a population-bound test.

The four fine streams have spatial/time lattice sizes $(10,20)$ or $(12,24)$, cold/hot starts, 96 burn-in sweeps and 12 retained readings six sweeps apart. There are 48 fine readings in four replayed histories, not 48 independent draws and not four new ensembles. The documented source is explicit that no independently resampled half-slab is used. Numerical flow and conditional-link evaluation are additional implementation approximations; their continuum accuracy is not certified by this delta.

The offset lag products use centers 0.82 and 0.46, selected after the initial streams. At the population level a fixed center adds a nonnegative squared mean offset, so the corresponding population quantity is a looser bound. Replacing these expectations by noisy sample means does not retain a certified ceiling. Several individual retained thin offset products are negative; the deposit preserves them and defines the plug-in ceiling only when the aggregate diagonal estimates are nonnegative.

All entries below divide by the positive measured thin mean $\hat\mu$, not $|\kappa|$.

| Spatial period / start | Two-window estimate | Signed tail estimate | Plug-in ceiling | Tail exceeds ceiling in magnitude |
|---|---:|---:|---:|---|
| $5R$ cold | 0.00017687346 | +0.00011539917 | 0.00006558602 | Yes |
| $5R$ hot | 0.00051501565 | −0.00012502207 | 0.00008979124 | Yes |
| $6R$ cold | 0.00039303916 | −0.00003927377 | 0.00006578165 | No |
| $6R$ hot | 0.00033131915 | +0.00012086371 | 0.00008251149 | Yes |

These are recorded descriptive estimates, not new statistical calculations. Three of four magnitude exceedances remain visible. They do not falsify the population theorem; they invalidate treating the estimated ceiling as a certified sample-wise bound. The four positive estimated window-minus-ceiling values establish no positive population lower bound, including in the one row without an exceedance. The deposit supplies no certified equilibration or confidence region, and the same data do not establish a uniform lower bound for $|\mu/\kappa|$.

The finite-window construction is a useful exact target for controlled measurement. Neither the pilot sign nor its apparent margin resolves the interacting ordered-limit problem. [Source: window_fields.py, lines 1–46; matched.py, stream protocol; measurements.json, columns and four fine chains; README, finite-time table.]

## 6. Formal and recursive evidence boundaries

BridgeWindow.lean contains two scalar declarations: a finite telescope and a signed-margin inference. The latter assumes the total/window/tail split and a lower tail bound; it does not prove the Wilson tail estimate or turn a sampled margin into a population statement. checks.json reports a successful historical compile under Lean 4.19.0 and two failed mutations, with the usual reported axioms propext, Classical.choice and Quot.sound. The mutation file changes the telescope endpoint and reverses the margin sign.

This review verified the exact source hash and read the declarations and mutation definitions. It did not rerun Lean, retrieve the recorded compiler logs, or independently reproduce the historical process results.

The g4flowbridgetail entry contains a relevant recursive challenge, its response, G4's disposition and receipt identifiers. It correctly distinguishes the still-open positive ordered margin from the finite theorem. Its provenance is internal same-family review as the source itself states; receipt identifiers and hashes alone are not external or model-diverse validation. The Wilson conditional-law and spectral arguments remain manuscript proofs. The wider counts of nine challenges, seven Lean declarations and five rejected variants include other lanes and must not be attributed solely to this bridge claim.

## Recorded outcome

No material sign, coefficient, thermal-return, time-placement or normalization defect was found in this bounded window delta. Acceptance is of the conditional finite-period theorem and its analytic sufficient condition. The unresolved quantities are a controlled signed population window, its separated lag diagonals, the thin normalization, and margins surviving the prescribed two limits. Earlier audit files are unchanged. No simulations, quadratures, scientific control imports/executions, Lean builds or public writes were performed.

The companion JSON preserves exact file identities, reading scopes, the coordination comment, reported historical outcomes, and the separation between analytic review and historical execution evidence.
