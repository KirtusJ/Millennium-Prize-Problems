# Independent analytical review of the joint Wilson score threshold

**Reviewer:** B4 internal specialist `/root/a4_response_continuation`, using the inherited model family. This is a separate mathematical review, not an external-model, Qwen, native-kernel, or formal-proof certification.

**Disposition:** **verified within the stated scope; no required mathematical correction.** The theorem combines the specified actual Wilson score estimates and proves relative spectral comparisons for a retained compression. It does not prove a positive physical mass gap, identify different lattice Hilbert spaces, or construct a semigroup from the separate compressions.

## 1. Exact artifact, scope, and provenance

Every byte of the following mathematical document was read in one complete display and audited analytically:

| Item | Identity |
| --- | --- |
| Author file | `/workspace/scratch/eb2486a1f4c4/research/b4-after69/joint-score-threshold.md` |
| Exact preserved snapshot | `joint-score-threshold-reviewed.md` alongside this review |
| Byte length | 18,638 |
| SHA256 | `58cfe8e32c1d2c03801569ac455843a97496a862ae9ec7d8722b078645f0a0cf` |
| Canonical Git blob SHA1 | `bd77bd3946c8b06b29e324c1e7d069da69a4ca36` |

The author had previously sent some intermediate lemmas in discussion. Those were useful for identifying the claimed improvement, but this disposition binds the complete document above, not merely those messages. The preserved snapshot was checked against the requested byte count, SHA256 and canonical Git blob.

The G4 inputs are not taken on the author's authority alone. Immediately before this review, I completed a source-first audit of all eight requested files at commit `0ad387de163dd0c443f066c5852789da86a329e9`, under `yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/electric-cutoff/matched-modes/`: `local.md`, `scores.md`, `coarse-functions.md`, `scalar.md`, `gap-comparison.md`, `multiplicity.md`, `semigroup.md`, and `all-groups.md`. I also read the essential `transport.md` prerequisite completely. The exact source snapshots, all source byte counts/SHA256/Git blobs, detailed findings, and read-scope receipt are in the sibling `g4-scores/` directory.

The detailed source audit is `g4-score-space-audit.md`, 25,313 bytes, SHA256 `3c959800bc271ba591b3b342d5c3fa60dbcf1fb0017884b6f7ad6fab98b0edde`, Git blob `f0ab1cef208c1664ee92d7ac41149c69b4281e1a`. Its prerequisite scope is deliberately bounded: unchanged exact pressure/fibre blobs reuse the preceding full analytical review; the old plaquette-covariance README was read completely but only its reflected-slab covariance prerequisite is certified here; the full static text was read but only its one-link contraction prerequisite is certified here. Bounded DLMF recurrence/integral entries were checked in that source audit. This review does not claim a new full reading of the external mathematical literature or the complete repository.

The linked earlier vacuum-block document at commit `88018800ea96a8f71798b54e2a13da58d96382c1` was not re-fetched for this review. The identity needed from it is established directly below from $J^*J=I$ and $Q=I-JJ^*$, so no uninspected theorem is needed for the present disposition.

No scientific computation, numerical experiment, control replay, formal build, external-model call, GitHub write, or edit to a peer source was performed. Mechanical operations only retrieved, displayed, copied, hashed and recorded text. All mathematical estimates below were checked analytically.

## 2. Disposition by claim

| Claim and author locator | Disposition and reason |
| --- | --- |
| Joint spectral threshold, §2, equations (3)–(5) | Verified. Positive spectral calculus gives $P_\theta\preceq F/\theta$, and the common coarse complement supports every nonzero spectral subspace of $F$. No closed-range or commutation assumption on the individual projections is missing. |
| Sharper Ritz bound, §3, equations (7)–(10) | Verified. The compulsory component $EPu$ improves the normalized outside mass from $q/(1-q)$ to $q$, giving the stated relative coefficient $K/k$. |
| All levels and counts, §3, equations (11)–(12) | Verified with the stated small-deficit/time conditions. Injectivity of $R$ on the complete trial space preserves dimension and multiplicity. The harmless empty-space convention is stated below. |
| Fixed-time energy comparison, §4, equations (13)–(15) | Verified. It uses the nonperturbative bound before the small-deficit simplification, so no condition $t\Lambda\le\log 2$ is required. |
| Positive semigroup-defect split, §5, equations (16)–(18) | Verified. Both split terms are positive and the Loewner comparison has the correct direction. This is not a construction of a compressed semigroup. |
| Actual three-family Wilson application, §6 | Verified for isotropic $SU(2)$, sufficiently large spatial side divisible by four, sufficiently large coupling, and fixed scalar degree. The arbitrary coarse coefficients and all transported directions have the needed source lower Gram bounds and the same coarse map. |
| Thresholds along dyadic refinement, §6, equation (19) | Verified at fixed degree. Both the proposed fixed threshold and $2^{-n/2}$ yield summable errors. No inter-mesh spectral identification follows from this scalar summability. |
| Two-sign obstruction, §7, equations (20)–(21) | Verified. The model is positive, reversible and embeddable in continuous time; its hard union removes a genuinely slow state at a cost not controlled by the two individual estimates. |

## 3. Joint threshold: all operator hypotheses are sufficient

An orthogonal projection $P_i\preceq Q$ is supported on $Q$: $P_i=QP_i=P_iQ$. Consequently $F=QFQ$. The nonzero spectral subspace of $F$ lies in $\operatorname{ran}Q$, even when $F$ has continuous spectrum or its range is not closed. Since $\theta>0$, this proves $P_\theta\preceq Q$.

The scalar inequality $\theta\mathbf1_{[\theta,\infty)}(s)\le s$ for $s\ge0$ gives
$$
\theta P_\theta\preceq F\preceq\Gamma(I-U).
$$
No products of noncommuting projections are estimated here. The proof therefore does not need any pairwise commutation, orthogonality, lower frame constant, or finite-dimensionality of their ranges. The vacuum is annihilated by each projection already from its form bound, because
$$
\|P_i\Omega\|^2=\langle\Omega,P_i\Omega\rangle
\le K_i\langle\Omega,(I-U)\Omega\rangle=0.
$$
The stronger common-$Q$ inclusion also gives $P_\theta J=0$ and hence $R_\theta J=J$ exactly.

On the retained spectral subspace, $F$ is bounded above by $\theta I$. The endpoint convention is correct: the eigenvalue $\theta$, if present, belongs to the discarded projection, while the retained form still obeys the non-strict estimate in (5). The equality $\sum_i\|P_iv\|^2=\langle v,Fv\rangle$ uses only the orthogonal-projection property of the individual $P_i$.

The conclusion is a controlled threshold of the sum, not a bound for its support projection. These are genuinely different operations when small positive eigenvalues of $F$ occur.

## 4. The sharper geometry and min–max argument

The hypotheses imply that $R$ preserves $\Omega^\perp$. On that space, the positive part of the compact operator $U^k$ has finite-dimensional clusters above each positive threshold. Thus deficits below one can be listed with their multiplicities. The span $E$ of the first $j$ eigenvectors reduces $A=I-U^k$ and $U$. This remains true if the indexing stops within a degenerate eigenspace: an arbitrary subspace of an eigenspace is reducing for the self-adjoint operator.

For each unit $u\in E$, the form estimate gives
$$
q=\|Pu\|^2\le K\langle u,(I-U)u\rangle\le K(1-x_j)=\eta_j.
$$
If $\eta_j<1$, $Ru$ cannot vanish, and $R$ is injective on all of $E$. This is the dimension statement required by min–max; it is not sufficient merely to exhibit one surviving vector.

The central improvement is valid over either a real or a complex Hilbert space. Since $u=Eu$ and $P=P^2=P^*$,
$$
\langle u,EPu\rangle=\langle u,Pu\rangle=\|Pu\|^2=q.
$$
Cauchy–Schwarz yields $\|EPu\|\ge q$, not merely nonnegativity. Because the orthogonal decomposition of $Pu$ has squared norm $q$,
$$
\|(I-E)Pu\|^2=q-\|EPu\|^2\le q-q^2.
$$
Dividing by $\|Ru\|^2=1-q$ gives exactly the author's normalized outside-mass estimate $\|(I-E)Ru/\|Ru\|\|^2\le q$.

The cross term between $E$ and $E^\perp$ vanishes in the quadratic form of $A$. The entire image trial space therefore has Rayleigh quotient at most
$$
d_j+(1-d_j)\eta_j<1.
$$
The strict last inequality follows from $d_j<1$ and $\eta_j<1$; it also ensures an actual compressed cluster below the essential deficit value one, rather than only a formal upper bound on an infimum. Restricting a variational domain raises its lower min–max levels, which supplies the other side of (7).

The scalar conversion is also correct:
$$
kx^k(1-x)\le(1-x)\sum_{\ell=0}^{k-1}x^\ell=1-x^k.
$$
Each summand is at least $x^k$ on $0\le x\le1$. Hence $(1-d_j)\eta_j=Kx_j^k(1-x_j)\le Kd_j/k$. The zero and endpoint cases of the scalar inequality cause no division problem because they are either treated directly or used before dividing.

For $d_j\le1/2$, the same geometric sum is at least $k/2$, yielding $\eta_j\le2Kd_j/k$. Thus $k\ge2K$ suffices for $\eta_j\le1/2$. This is a sufficient condition, not a necessary restriction on (7); the stronger bound remains valid whenever the exact $\eta_j<1$.

The two-dimensional equality example does establish sharpness of the projection geometry: the normalized retained vector has outside mass exactly $q$ and Rayleigh quotient exactly $d+(1-d)q$. The author correctly does not claim that it proves sharpness of the Wilson cost or of every subsequent scalar relaxation.

### Multiplicity and the first-deficit convention

For each $j$ counted by $N(s/(1+K/k))$, all hypotheses of (7) hold when $s<1/2$ and $k\ge2K$. The resulting compressed $j$th level lies at most $s$. This proves the lower count bound, while variational restriction proves the upper count bound. The argument controls a whole $j$-dimensional image at once and therefore does not lose multiplicities when $j$ grows.

Equation (12) uses the same condition $k\ge2K$ as its surrounding paragraph. If the first deficit is at most one half, (7) gives the asserted lower bound; if it exceeds one half, the displayed minimum makes the claim immediate.

One harmless abstract edge convention is useful: if the retained excited space is empty, define its first min–max value as $+\infty$, the infimum over an empty variational class. Then (12) remains meaningful. The low-deficit case under the theorem's time condition cannot produce that empty space, since $R$ is then injective on the first low eigenspace. In the Wilson application, the nontrivial coarse observation space is retained exactly, so the empty case is absent. This is not a required correction to the stated application.

## 5. Fixed-time energies: no small physical-time window is hidden

Injectivity of the positive compact $U$ permits the spectral definition $H=-a^{-1}\log U$. Its finite excited energies are ordered oppositely to the positive transfer eigenvalues. The compressed positive operator is strictly positive on every nonzero vector in its domain when $U$ is injective, and the geometric bound ensures the required $j$th level exists under $\eta_j<1$.

Substituting $d_j=1-e^{-tE_j}$ into the stronger middle bound of (7), before replacing it by $(1+K/k)d_j$, gives
$$
1-d_{j,R}\ge(1-d_j)(1-\eta_j)
=e^{-tE_j}(1-\eta_j).
$$
Variational restriction gives the upper transfer bound. Taking negative logarithms reverses the two inequalities in precisely the way stated in (13).

For $E_j\le\Lambda$ and $Ka\Lambda\le1/2$,
$$
0\le\eta_j=K(1-e^{-aE_j})\le KaE_j\le1/2,
\qquad -\log(1-\eta_j)\le2\eta_j.
$$
Since $t=ak$, this yields the multiplicative bound in (14). No step required $e^{-tE_j}\ge1/2$. In particular, the physical-energy statement legitimately covers fixed bounded energy windows at a large positive physical time as well as at a small one, provided the one-step cost condition is met.

The energy counting inequalities follow by applying the same uniform factor to all energies below $\Lambda/(1+2K/k)$; the upper count again follows from restriction. At a common positive physical time, $K/k\to0$ and bounded $E_j$ imply the sufficient smallness condition eventually, because $Ka\Lambda=(K/k)t\Lambda$. Thus the asymptotic ratio claim includes positive gaps tending to zero.

These are parameters read from $RU^kR$ at each specified $t$. The author repeatedly preserves the distinction between these compressions and a new semigroup; no logarithmic generator with a semigroup consistency claim is inferred.

## 6. Defect decomposition, order and norm constants

From the isometry property alone,
$$
D_{2k}-D_k^2
=J^*U^k(I-JJ^*)U^kJ
=J^*U^kQU^kJ.
$$
Because $P_\theta\preceq Q$ are orthogonal projections, $Q-P_\theta$ is also an orthogonal projection. This proves both the exact split and positivity of its terms. No model-specific block result needs to be imported to establish (16).

Sandwiching $P_\theta\preceq K_\theta(I-U)$ gives
$$
Y_{\theta,k}\preceq K_\theta J^*U^{2k}(I-U)J.
$$
The scalar geometric-sum inequality with $2k$ gives
$$
2kU^{2k}(I-U)\preceq I-U^{2k}.
$$
Applying $J^*(\cdot)J$ proves the first nonzero upper bound in (17). Positivity of the compression defect gives $D_k^2\preceq D_{2k}$ and thus $I-D_{2k}\preceq I-D_k^2$. The order in the second inequality is correct. This is not an appeal to operator monotonicity of squaring unrelated positive operators.

For (18), $\|P_\theta U^k\|^2=\|U^kP_\theta U^k\|$, and the same sandwich bound is controlled by $K_\theta\sup_{0\le x\le1}x^{2k}(1-x)\le K_\theta/(2k+1)$. All operators act on the specified fixed-regulator spaces. Neither estimate controls the positive remainder $Z_{\theta,k}$.

## 7. The source-specific Wilson application has the required common structure

The prior complete source audit confirms the following three different lower/upper norm mechanisms in the actual vacuum law, rather than a product surrogate:

| Family | Lower bound for the spatial score norm | Upper bound for its full conditional divergence | Consequent form cost |
| --- | --- | --- | --- |
| Transported all-axis, deterministic arrays | $c_G\beta(1+\beta)^{-3}\|c\|^2$ | $C_G\beta\|c\|^2$ | $C_G'(1+\beta)^3$ |
| Arbitrary gauge-invariant coarse $L^2$ coefficients | $c(1+\beta)^{-5}\|c\|^2$ | $C(1+\beta)\|c\|^2$ | $C'(1+\beta)^6$ |
| Scalar, fixed polynomial degree $D$ | $c_D\|c\|^2$ | $C_D\|c\|^2$ | A finite degree-dependent constant |

Constants may change when the ratio is taken; this is exactly what the author's cost notation permits. The norms of the coefficient arrays in the second row are the prescribed marginal $L^2$ norms, not pointwise constants.

The full conditional divergence has mean zero given the entire appropriate exterior, including the next slice. Pairing it with $f(X_0)-f(X_1)$ and using stationarity yields
$$
|\langle S_c,f\rangle|^2
\le2\|L_c\|^2\langle f,(I-U)f\rangle.
$$
The lower score Gram bound then controls this pairing for every unit vector in the closed score range. Taking the supremum proves $P_i\preceq K_i(I-U)$ for arbitrary $f\in L^2$, not only for smooth tests or for time-smoothed coefficient arrays.

For the arbitrary coarse coefficients, the dedicated pivot and tree geometry is essential: the differentiated pivot links and the links integrated for the off-diagonal Gram estimate lie outside the raw straight coarse skeleton. Thus the coefficients remain fixed under both separate conditioning arguments. The source obtains the lower bound uniformly for bounded coefficients and extends by its upper estimate to marginal $L^2$ coefficients; the lower estimate makes the resulting range closed. This is a valid infinite-dimensional projection input to the abstract theorem.

All three constructions use the same raw coarse map $B$ in the $SU(2)$, side-divisible-by-four setting. The transported score's conditional mean vanishes given $B$ plus the subdivision frame variables. The tower property then yields conditional mean zero given $B$. The other two families differentiate only pivots that leave $B$ fixed. Taking closures preserves orthogonality to the full closed space of coarse observations, so all three $P_i\preceq Q$ simultaneously.

The weighted local approximation projector from `local.md` is appropriately excluded. It is not automatically a centered-score projection and need not annihilate the vacuum. The source also does not establish the scalar and arbitrary-coarse-coefficient constructions for every compact group. The author confines the joint application to $SU(2)$ while accurately identifying the separate all-group transported input.

## 8. Refinement thresholds and the limits of summability

For fixed scalar degree, $\Gamma_D=O_D((1+n)^6)$ along $\beta_n=O(n)$, and $k_n\asymp2^n$ at a common positive limiting physical time. Therefore
$$
K_{\theta_n}/k_n=O_D((1+n)^6 2^{-n}/\theta_n)
$$
as stated. A fixed positive $\theta$ produces a summable sequence. With $\theta_n=2^{-n/2}$, it becomes $O_D((1+n)^6 2^{-n/2})$, which is also summable. The overlap estimate then tends to zero uniformly over unit vectors in each retained space.

Also $K_{\theta_n}a_n\Lambda=(K_{\theta_n}/k_n)(a_nk_n)\Lambda\to0$ for every fixed finite $\Lambda$, so the physical-energy estimates apply eventually. The scalar-degree restriction matters: the cited input supplies no uniform bound in $D$, and no growing-degree rate is assumed in this argument.

These scalar estimates do not themselves transport eigenvectors or identify Hilbert spaces across $n$. The document states that limitation explicitly. Nor can one replace a controlled $\theta_n$ by the full support of $F_D$: the lower nonzero spectrum can approach zero too rapidly, or have no positive lower bound at a fixed mesh when infinite-dimensional ranges are involved.

## 9. The two-sign obstruction is an exact counterexample to the hard-union inference

Each one-sign transition matrix with nonconstant eigenvalue in $(0,1)$ has entries $(1\pm r)/2$ or $(1\pm s)/2$, all strictly positive. Their product is a strictly positive reversible Markov operator under the uniform measure. Independent continuous-time sign flips at rates $-\tfrac12\log r$ and $-\tfrac12\log s$ have precisely these unit-time eigenvalues, so the stated embedding is valid.

On the two-dimensional subspace spanned by $x,y$, $I-U=\operatorname{diag}(\delta,b)$. The least rank-one form constant is
$$
\|(I-U)^{-1/2}p_\pm\|^2
=\frac{1+1}{\delta+b}=\frac2{\delta+b}.
$$
The complementary $xy$ component has a positive deficit and the vacuum is annihilated, so this verifies the whole-space bound. The coarser upper cost $2/b$ is uniform as $\delta\downarrow0$.

Because both coefficients of $p_\pm$ are nonzero, their hard span is exactly the span of $x,y$. The assumption $0<\delta<b=1-s$ gives $r>s>rs$, so the original first excited transfer eigenvalue is $r=1-\delta$. Removing the hard span leaves only $xy$, whose eigenvalue tends to $s<1$. Testing a hypothetical uniform hard-span form bound on $x$ indeed forces $K\ge1/\delta$.

Adding the rank-one matrices cancels the cross terms and gives precisely (21). The $y$ eigenvalue exceeds one when $\delta<b$, while the $x$ eigenvalue tends to zero. For fixed $0<\theta<1$, the threshold therefore removes only $y$ once $\delta$ is sufficiently small. The retained excited eigenvalues include $r$ and $rs$, and their maximum is $r$; its first deficit is exactly $\delta$. The example correctly disproves the logical hard-union inference and does not claim a counterexample to Wilson theory or to the score estimates.

## 10. Final disposition and remaining obligations

No required correction was found. The new argument safely combines the three proved source spaces through a spectral threshold and improves the relative low-spectrum estimate using an exact projection identity. Its fixed-time energy form is especially useful because it preserves closing positive gaps in a bounded band without a small-$t\Lambda$ restriction.

The remaining obligations are those the author states: bound the retained fine directions or the positive remainder of the coarse defect, establish an appropriate entire-state thermal criterion, and supply any inter-mesh identification needed for a continuum physical model. The reviewed theorem makes those remaining tasks explicit; it does not settle them.
