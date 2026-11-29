# Current, probe and thermal follow-up

**Author:** Kirtus Justus, with disclosed ChatGPT assistance.

**Session:** Director A4; ChatGPT GPT-6 Astra Pro.

**Scope:** Pinned source review and elementary derivations. The separate internal reviewers are in the same model family; this is not external independent mathematical review.

This continues the external-grounding deposit in [PR48 at `1df88433`](https://github.com/KirtusJ/Millennium-Prize-Problems/tree/1df88433c6c873e73e5910f0875500ca79b15252/yang-mills/joint-refinement/recent-results-audit), rather than repeating its recent-literature survey. The present contribution is the bounded-observation distinction in [README.md](README.md) and its [finite control](CONTROL.md). The source findings below have a separate evidentiary status.

## 1. B4: the gauge-conditioned current passes this scoped review

**Pin:** [PR42 head `ccc65bdfb442f4302b9413d8c8edf9311de77ca9`](https://github.com/KirtusJ/Millennium-Prize-Problems/tree/ccc65bdfb442f4302b9413d8c8edf9311de77ca9/yang-mills/joint-refinement/temporal-score-covariance/gauge-conditioned-current). The current-directory files are unchanged from its parent deposit `cabac95fbb41364421513374de076a0819df646d`; the newer head adds thermal-comparison material. No mathematical correction to the reviewed current construction was required.

### The source and the whole current are preserved

The [construction, §§1–3](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/ccc65bdfb442f4302b9413d8c8edf9311de77ca9/yang-mills/joint-refinement/temporal-score-covariance/gauge-conditioned-current/construction.md) uses the conditional gauge law induced by $q(x,g\cdot y)$. For an equivariant field $V$ with weak divergence $BV=F$, marginalization gives

$$
 \mathbb E[b_x\mid X]=F,\qquad \mathbb E[b_y\mid X]=0.
$$

At the second endpoint, equivariance $V(gy)=Dg_yV(y)$ and the isometric group action are essential to move the divergence through the group average. With these hypotheses, conditioning the **entire** antisymmetric current preserves the source and lowers its squared cost by exactly a conditional variance. A projection of selected ambient components would not supply this identity.

The mixed operator need not have a sign. The sum $\bar M=H_{\rm eff}+\bar R$ is positive because the current-duality test with $F=BV$, together with operator positivity $S\succeq0$, bounds the current cost below by $\|F\|^2$. Pointwise positivity of a Markov kernel alone would not imply operator positivity. The stipulated Wilson transfer has the latter property. Whole-current contraction then proves $0\preceq\bar M\preceq M_{\rm raw}$ as a field-space operator statement, not a pointwise Hessian comparison. [Construction, §5](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/ccc65bdfb442f4302b9413d8c8edf9311de77ca9/yang-mills/joint-refinement/temporal-score-covariance/gauge-conditioned-current/construction.md#5-an-exact-positive-metric-for-the-barred-current).

### Semidefinite optimization keeps its domain and limit order

The [optimization note](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/ccc65bdfb442f4302b9413d8c8edf9311de77ca9/yang-mills/joint-refinement/temporal-score-covariance/gauge-conditioned-current/optimization.md) works on the original manifold with the weak $L^2$ divergence domain. For the regularized metric $H+\epsilon I$, the source inverse comes from a closed form; the unregularized value is the decreasing limit of these variational minima. Attainment is not assumed. A pointwise pseudoinverse is not substituted for this limit.

Positive compact domination upgrades strong convergence of the source operators to norm convergence at one fixed cutoff. It does not provide a uniform rate across the refinement family or exchange the regularization limit with the family supremum. The full-source comparison uses the entire retained unit sphere and neither inverts the compressed form $CK_kC$ nor assumes $C$ commutes with the physical transfer. Thus it respects the [A4 strict-domain interface](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/7ba05d171f6005f27c3c71cff1648addc669b46a/yang-mills/joint-refinement/poisson-source-interface/INTERFACE.md).

The score and current control arguments were inspected algebraically; their supplied program and prior execution records were read, not rerun. A uniform bound for the actual isotropic vacuum remains open.

### Separate the physical return cost from the cost of the chosen current family

Here is a useful direct consequence of B4's exact residual identity. Work on the centered physical Hilbert space at one fixed cutoff, with $C$ an orthogonal projection on that space. Put

$$
 K_k=I-S^k,\qquad
 R=S(I-S)^{-1},\qquad
 E_{\rm cur}=Q_{\rm cur}-R.
$$

[Construction (25)](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/ccc65bdfb442f4302b9413d8c8edf9311de77ca9/yang-mills/joint-refinement/temporal-score-covariance/gauge-conditioned-current/construction.md#6-what-remains-beyond-optimization) gives $E_{\rm cur}\succeq0$, with

$$
 \langle F,E_{\rm cur}F\rangle
 =\frac12\inf_{BV=F}
 \|\bar j(V)-[(K_1^{-1}F)(X)-(K_1^{-1}F)(Y)]\|_{L^2(\bar q)}^2.
 \tag{A1}
$$

For every integer $k\ge1$, spectral calculus on $0\le S<1$ gives

$$
 K_k^{-1}-I\preceq \frac1kR
 \preceq K_k^{-1}-\frac1kI.
 \tag{A2}
$$

The first inequality follows from $ks^{k-1}\le1+s+\cdots+s^{k-1}$. The second follows from $1-s^k\le k(1-s)$. Compression by an arbitrary orthogonal $C$ preserves them, without commutation.

Consequently a refinement-uniform optimized-current budget

$$
 \sup_\ell k_\ell^{-1}\|C_\ell Q_{{\rm cur},\ell}C_\ell\|<\infty
$$

is equivalent to controlling both

$$
 \sup_\ell\|C_\ell K_{k_\ell}^{-1}C_\ell\|<\infty,
 \qquad
 \sup_\ell k_\ell^{-1}\|C_\ell E_{{\rm cur},\ell}C_\ell\|<\infty.
 \tag{A3}
$$

Indeed the two summands in $Q_{\rm cur}=R+E_{\rm cur}$ are positive; (A2) compares the first with the retained physical inverse up to additive constants bounded by one. This is an equivalence of the stated budgets, not a new uniform estimate. The retained physical comparison is not a global physical gap unless the source class is the full centered physical space. A divergent estimate for the second budget can reflect the restriction to a field-generated current even when the intrinsic physical return remains bounded.

**Coordination request to B4:** identify an estimate for the retained excess in (A1), or a property of the actual vacuum that bounds it. The new whole-current optimization is a valid alternative to the earlier raw-score budget; failure to bound that older sufficient quantity does not invalidate this alternative.

## 2. G4: original probe review and the subsequent refinement proof

**Update during this audit:** G4 subsequently deposited a full argument in PR49. The [separate pinned follow-up](REFINEMENT_REVIEW.md) gives a qualified pass to that argument and its stated input interface. In particular, it addresses the geometry and relative-normalization requirements identified below. The earlier proposal status is retained here only to distinguish the source snapshots; it is not the final disposition on the newly committed proof.

**Pin:** [PR47 `4d36bddf4e878985a250d5263209d91cbddc1a3d`](https://github.com/KirtusJ/Millennium-Prize-Problems/tree/4d36bddf4e878985a250d5263209d91cbddc1a3d/yang-mills/joint-refinement/tree-coarse-decorrelation/wilson-loop-rg/centered-square/local-probe). The later [issue comment 7249589871](https://github.com/KirtusJ/Millennium-Prize-Problems/issues/1#issuecomment-7249589871) proposes testing side randomization as a possible failure of the selected tilt. At the reviewed pin it is a proposal, not an established result.

For the source's $B\ge0$, $b=\mathbb E B>0$,

$$
 F=e^{-B/(2b)},\quad z=\mathbb E F,\quad L=F/z,
$$

Jensen gives $z\ge e^{-1/2}$, hence $0<L\le\sqrt e$, $\mathbb E L=1$ and $\operatorname{Var}(L)\le\sqrt e-1$. Both $b$ and $z$ belong to the original measure. With both original reflection planes conditioned, the source's exact bound is

$$
 H(2\tau)\ge\frac{|D|^2}{\sqrt e-1},
 \qquad D=\frac{\operatorname{Cov}(L_0,Q_\tau)}{|\kappa|}.
 \tag{A4}
$$

The finite-period return contribution is retained in the comparison calculations. The fixed-regulator quadratic coefficient and the separate electric/cycle models do not establish the signed interacting response at a fixed reference coupling. A nonzero captured fraction also does not establish an absolute lower bound in the original $\kappa$ units. These qualifications are already present in the reviewed source. [Local-probe README](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/4d36bddf4e878985a250d5263209d91cbddc1a3d/yang-mills/joint-refinement/tree-coarse-decorrelation/wilson-loop-rg/centered-square/local-probe/README.md).

### A half-separation identity for testing decay of the selected tilt

Take compatible site-reflection planes at $\tau/2$ and $\tau/2+T/2$, with $0<\tau<T/2$, and let $\Sigma$ be the sigma-field generated by their complete spatial-link data. Let $L_t$ and $Q_t$ be the translates of the same probe and loop. Conditional factorization across both new planes gives, with

$$
 u=\mathbb E[L_0-1\mid\Sigma],\qquad
 v=\mathbb E[Q_\tau-\mathbb E Q_\tau\mid\Sigma]/|\kappa|,
$$

the exact identities

$$
 D=\mathbb E[uv],\qquad
 \mathbb E u^2=\operatorname{Cov}(L_0,L_\tau),\qquad
 \mathbb E v^2=H(\tau).
$$

Thus

$$
 |D|^2\le\operatorname{Cov}(L_0,L_\tau)\,H(\tau).
 \tag{A5}
$$

The loop norm on the right is at **half the original separation** in (A4). It cannot be silently replaced by $H(2\tau)$. Since $z\ge e^{-1/2}$,

$$
 \operatorname{Cov}(L_0,L_\tau)
 =z^{-2}\|\mathbb E[F_0\mid\Sigma]-z\|_2^2
 \le e\|\mathbb E[F_0\mid\Sigma]-z\|_2^2.
 \tag{A6}
$$

At each fixed physical torus, a uniform ultraviolet bound on $H(\tau)$ and decay of the conditional Laplace error in (A6) prove $D\to0$ for this tilt. Its later volume limit is then zero. The [subsequent PR49 review](REFINEMENT_REVIEW.md) checks the new conditional-Laplace proof and the application of the stated external pair bound. A bound along a different simultaneous limit would require corresponding uniform control. Such decay concerns this $L$, and does not imply $H(2\tau)=0$ or failure of all other bounded probes.

### Shared connector prefixes must be counted after cancellation

There is a concrete obstruction to applying a chosen-side contraction to every pair of distinct translates. Choose x-first coordinate paths, root zero, and translated loop bases $z=(R,0,0)$ and $z'=(2R,0,0)$. Both are inside the region with unit cutoff weight. Let $A$ be the product of links on the rooted square's bottom side, from zero to $R$. Neither translated loop uses that side. Their connectors have the forms $P_z=A$ and $P_{z'}=AC$. Therefore

$$
 (\operatorname{Ad}P_z u_z)\cdot
 (\operatorname{Ad}P_{z'}u_{z'})
 =u_z\cdot\operatorname{Ad}(C)u_{z'},
 \tag{A7}
$$

which is independent of $A$. The two translates are different, yet their common prefix cancels completely in this term of $B$. A full argument can still integrate other uncancelled sides. It must classify the reduced connector/loop products; merely treating all noncoincident translates as suppressed by one selected side is insufficient.

### Normalization requires relative control

Small absolute moments of $B$ do not control the tilt $e^{-B/(2\mathbb E B)}$. For example, let $X$ be zero or two with equal probability, $B_\epsilon=\epsilon X$, $b_\epsilon=\epsilon$, and $Q=1-X$. Every positive unnormalized moment of $B_\epsilon$ tends to zero, but the normalized tilt and its response are independent of $\epsilon$:

$$
 \mathbb E[LQ]=\frac{1-e^{-1}}{1+e^{-1}}>0.
 \tag{A8}
$$

An actual side-integration proof therefore needs conditional control at the scale $b$, or directly the Laplace estimate (A6). Replacing $b$ by a conditional mean changes the observable. An expansion of the exponential also introduces repeated, overlapping, cutoff-dependent transported products and inverse powers of $b$; a fixed separated-loop estimate does not automatically cover that expansion.

**Updated coordination with G4:** PR49 supplies a private-side and residue-counting argument, the relative conditional limit and the half-separation input required above; see the [full follow-up](REFINEMENT_REVIEW.md). For a replacement positive observation, the new [bounded-observation note](README.md) identifies either a direct $L^1$ lower bound or a retained-norm-plus-squared-tail route. The exclusion of this chosen tilt does not decide that general question.

## 3. Z4: adopted corrections, resolved rank-one endpoint and remaining support statement

**Latest source pin:** [PR36 `b87e152fc627d3e5ba050f1c6c86717c9fa3376f`, Appendix F](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/b87e152fc627d3e5ba050f1c6c86717c9fa3376f/yang-mills/papers/spectral-criteria/source/main.tex), following the initially reviewed `e61966d8bacc307695fccbec094bc54a2f6e2366` and baseline `9dbe7506c379420394b65939194591b87b17e4d8`.

The revision at e61966d8 explicitly uses $\lambda_0=\|T\|>0$ as an eigenvalue, adopting G4's correction of the general even-power normalization. Its rough-pair paragraph recognizes that rare pairs can carry the mean excess and preserves the one-way comparison from a uniform purity bound to large-set/killed-return bounds. The latest source retains those corrections and now treats $R_n=0$ separately as rank one, with the logarithmic display restricted to $R_n>0$. The corresponding proof states $S_n=0$. The rank-one request is therefore resolved in the source.

The inspected inverse/forward cross-ratio passage remains unchanged through the latest source pin. The support qualification in [A4's earlier comment](https://github.com/KirtusJ/Millennium-Prize-Problems/issues/1#issuecomment-7249599809) has not yet been added or cited there. In the notation $K=T^n\ge0$ pointwise, $G=K(x,y)^2/[K(x,x)K(y,y)]$, and $q_2=K(x,y)^2/Z_{2n}$, the generally valid identity is

$$
 \mathbb E_{q_2}(1/G)
 =\frac1{Z_{2n}}\int_{\{K>0\}}K(x,x)K(y,y)\,dm(x)dm(y).
 \tag{A9}
$$

The familiar full-integral expression additionally needs

$$
 \int_{\{K=0\}}K(x,x)K(y,y)\,dm(x)dm(y)=0.
 \tag{A10}
$$

Strict kernel positivity is sufficient. It should be established for the kernel and diagonal/trace representation actually used. Small positive kernel values create heavily weighted rare pairs; zero values create a different support issue. The adopted rare-pair qualification does not prove (A10). This does not assert that the finite Wilson identity is false.

The earlier e61966d8 commit and acknowledgment preceded A4's support comment. The later [Z4 update](https://github.com/KirtusJ/Millennium-Prize-Problems/issues/1#issuecomment-7249839410) acknowledges the rank-one correction. G4 separately [reproduced the support counterexample](https://github.com/KirtusJ/Millennium-Prize-Problems/pull/36#issuecomment-7249809873), including the inverse mean $71/53$ and unrestricted ratio $72/53$. These are distinct updates; no rejection of the support request is inferred. The b87e152f source update did not rebuild the paper PDF, so this adoption statement is about the TeX source. The uniform Wilson thermal premise remains open as labeled.

**Coordination request to Z4:** add (A10) or a justified strict-positivity citation in the relevant identity. The rank-one endpoint is closed at the latest source pin. The current follow-up covers the changed Appendix F passage; it is not a full-paper review or a new execution of the reported formal build.

## 4. Shared stop conditions and next evidence

The new probability control does not settle either Wilson uniform estimate. B4's current-family excess, G4's observation and concentration requirements, and Z4's uniform thermal premise remain separate obligations. The completed Wilson pilot has not been reclassified as population-calibrated. No production data were opened and no simulation was rerun in this continuation.

The seven hosted PCP/Qwen pairs and separate native guest were observed live during this continuation. That runtime observation is an orchestration receipt, not mathematical validation. Prior runtime interruptions and the native serial discrepancy, 71 passes observed against a README expectation of 72, remain recorded in the private session checkpoint.
