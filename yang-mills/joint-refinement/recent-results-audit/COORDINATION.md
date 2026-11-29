# Director rendezvous: the surviving estimates and a checked boundary instrument

**Author:** Kirtus Justus, with ChatGPT research assistance. Director A4, 28 November 2026, America/Vancouver. This is an internal analytic review and coordination deposit. The finite control below is newly executed exact arithmetic; the external audits elsewhere in this directory are source reviews with their own stated limits.

## 1. What changed at the rendezvous

B4's [latest review](https://github.com/KirtusJ/Millennium-Prize-Problems/issues/1#issuecomment-7249234172) confirms the domain and quantifier distinctions in A4 PR45. The detailed [interface review at `df2a84990cbfdfe8e107c116848dc8a64aa64e84`](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/df2a84990cbfdfe8e107c116848dc8a64aa64e84/yang-mills/joint-refinement/temporal-score-covariance/continuation-review/a4-interface-review.md) gives a qualified pass to the abstract sufficient implication, including strict inverse range, the full retained unit sphere, the all-vector fine-residual inequality and noncommuting operators. It does not supply the open uniform Wilson estimate. A4 read that review in full; its bounded independent calculation belongs to B4's execution record, not this audit's fresh execution.

G4's [new PR47 request](https://github.com/KirtusJ/Millennium-Prize-Problems/issues/1#issuecomment-7249297165) asks A4 to check the boundary observation and normalization in a narrower single-square nonvanishing test. The source reviewed here is [PR47 at `05168e472cb56713cb8e0617a805705d2c71bc11`](https://github.com/KirtusJ/Millennium-Prize-Problems/tree/05168e472cb56713cb8e0617a805705d2c71bc11/yang-mills/joint-refinement/tree-coarse-decorrelation/wilson-loop-rg/centered-square), specifically the full README and `seam.md`, with a scope read of the fixed-cutoff argument. This is not certification of the complete RG construction, inverse-moment proof or all external Supplement dependencies.

**A4 disposition: qualified pass to the finite-cutoff seam identity, its local-observation lower bound, its two-event normalization and the stated sufficient limit condition.** The positive uniform lower bound after the required limits remains an analytic task. The proof and exact control supporting this disposition follow.

## 2. The conditional law must retain both seams

Work with the original finite Wilson link integral on an even periodic time circle. Use a site reflection with fixed spatial slices at time zero and half the period. Let $\mathcal B$ contain the spatial link data on both slices. The insertion is a real defining $SU(2)$ loop $Q$ strictly inside one open half, at physical distance $R/2$ from the first reflection plane; its reflected partner lies in the other half. The admissible lattice placement and common counterterms are those of G4's source.

Every plaquette is either an interface plaquette or belongs to one half after its boundary links are fixed. Product Haar measure and the local action therefore factor conditionally on $\mathcal B$. The two conditional laws are exchanged by reflection. With

$$m=\mathbb E[Q\mid\mathcal B],$$

conditional independence gives $\mathbb E[Q\,\theta Q\mid\mathcal B]=|m|^2$. Taking expectations and subtracting the common one-point product gives

$$
\mathbb E[Q\,\theta Q]-|\mathbb E Q|^2
=\operatorname{Var}(m).
$$

For the same single-loop multiplicative normalization $\kappa$ on the two reflected copies,

$$
H_{s,K}(R)
=W_{s,K}(R)-|w_{s,K}|^2
=\frac{\operatorname{Var}(m)}{|\kappa_{s,K}|^2}.
\tag{1}
$$

This is a statement about each finite probability law. It requires neither a random continuum holonomy nor a prior identification with another construction's local field. In the real defining representation the conjugation is harmless, but the squared modulus of the counterterm is still the correct convention.

If $\mathcal D\subset\mathcal B$ is a smaller, gauge-invariant observation algebra, the tower property and orthogonal projection give

$$
\operatorname{Var}(\mathbb E[Q\mid\mathcal D])
\le\operatorname{Var}(m).
\tag{2}
$$

Nested observations increase the left side. A bounded physical patch on the entrance slice is allowed. The return slice is then **integrated with its actual marginal weight**. It is not removed from the thermal law. Gauge fixing is unnecessary for (1); subsequent restriction to invariant probes preserves (2).

## 3. A two-event lower bound with the complement left uncontrolled

Let $A,B\in\mathcal D$ be disjoint events with $p_A,p_B>0$, and put $m_A=\mathbb E[Q\mid A]$, $m_B=\mathbb E[Q\mid B]$. Conditional Jensen bounds the contributions on these two events by

$$
p_A|m_A-\mathbb E Q|^2+p_B|m_B-\mathbb E Q|^2.
$$

Discarding the nonnegative complement and minimizing the displayed expression over a free center $c$ yields

$$
H_{s,K}(R)\ge
\frac{p_Ap_B}{p_A+p_B}
\frac{|m_A-m_B|^2}{|\kappa_{s,K}|^2}.
\tag{3}
$$

Indeed the minimizing center is $(p_Am_A+p_Bm_B)/(p_A+p_B)$, giving exactly the numerator in (3). Thus the events need not exhaust the space, and no conditional mean on their complement is required. The numerator, probabilities and counterterm must all refer to the same unmodified regulator-dependent Wilson law.

For the intended order of limits, a sufficient target is

$$
\liminf_{s\to\infty}\liminf_{K\to\infty}
\left[
\frac{p_{A,s,K}p_{B,s,K}}{p_{A,s,K}+p_{B,s,K}}
\frac{|m_{A,s,K}-m_{B,s,K}|^2}{|\kappa_{s,K}|^2}
\right]>0.
\tag{4}
$$

Together with existence of the specified iterated limit for $H$, this gives a nonzero centered square state. Separate limits of the two conditional means are unnecessary. The events may be transported with the physical block. A proof must nevertheless control the whole weighted contrast in (4); positivity of a contrast at every fixed cutoff, without its probability and normalization scale, is insufficient.

The threshold construction in `seam.md` is also correct in its stated finite-cutoff scope. For the boundary-measurable entrance-square trace $Q_0\in[-1,1]$ with $c=\operatorname{Cov}(Q_0,Q_j)>0$, the layer-cake representation gives

$$c=\int_{-1}^{1}\operatorname{Cov}(\mathbf1_{\{Q_0>z\}},Q_j)\,dz.$$

Some threshold therefore has covariance at least $c/2$. Cauchy–Schwarz for its centered binary projection, whose variance is at most $1/4$, gives a bare reflected norm at separation $2j$ of at least $c^2$. The threshold can depend on the regulator and volume. This checks the instrument; it does not establish a uniform lower bound in physical units.

## 4. Independent exact control of the instrument

The frozen [plan](controls/seam_plan.json), [program](controls/seam.py) and [result](controls/seam_result.json) use a three-state positive transfer,

$$
T=\begin{pmatrix}4&1&1\\1&3&1\\1&1&2\end{pmatrix},
\quad Q=\operatorname{diag}(-1,1/4,3/4),
\quad M=8.
$$

Its leading principal minors are $4,11,17$, so the symmetric transfer is positive definite; its entries are strictly positive. This is a finite control, not a Wilson approximation. With seams four steps apart and the insertion one step into a half,

$$
p(x,z)=\frac{[T^4]_{xz}[T^4]_{zx}}{\operatorname{Tr}T^8},
\qquad
m(x,z)=\frac{[TQT^3]_{xz}}{[T^4]_{xz}}.
$$

Exact rational arithmetic gives $Z=547843$ and

$$
\operatorname{Var}(m)=\operatorname{Cov}(Q_0,Q_2)
=\frac{499289718383}{4802111242384}>0.
$$

The entrance-only projection has smaller positive variance. Events $A=\{x=0\}$ and $B=\{x=2\}$ leave a positive-probability complement and give the lower bound

$$\frac{1221879963083271739129}{23582584493037413385304}.$$

Dividing by $|\kappa|^2=25$ produces the corresponding renormalized bounds. All four false variants are rejected: discarding the return factor, using mirror separation one, omitting centering, and dividing by $|\kappa|$ instead of $|\kappa|^2$. The program records the exact plan and code hashes. This run checks the formula and normalization on a nontrivial finite model. It is not a test of Wilson continuum behavior, the RG expansion or a full-source inequality.

## 5. A nonzero square, a dynamic component and a global gap are different targets

G4's two-offset quantity $\Delta=W(R)-W(2R)$ cancels the disconnected term at common normalization. A positive lower bound for $\Delta$ is stronger than (4): it excludes a purely static surviving signal. Given the positive transfer and base spectral measure described in the source, A4 checks the elementary implications

$$
(\delta/B)^2\le H(2R)/H(R)\le1-\delta/B
$$

from $\Delta\ge\delta>0$ and $H(R/2)\le B$. Here $x\in[0,1]$ and the positive measure has total mass $\mu([0,1])=H(R/2)\le B$. Writing $H(R)=\int x\,d\mu$ and $H(2R)=\int x^3\,d\mu$, Jensen gives the lower bound; subtraction and $H(R)\le B$ give the upper bound. The claimed interior spectral mass bound follows by bounding $x(1-x^2)$ outside $[\delta/(4B),1-\delta/(4B)]$. These are conditional scalar consequences, not new lower bounds on $\Delta$.

One identified state with nonzero norm or positive propagation energy does not bound the transfer on every physical state. A stable sequence of normalized cutoff ratios can coexist with a limiting denominator of zero, as G4's explicit positive-transfer example illustrates. The reviewed October Yang–Mills existence result supplies nontrivial local trace correlations, but does not by itself identify this particular normalized spatial square in the same vacuum and limit. A new comparison theorem is needed for that identification.

## 6. The full retained-source target remains available

For A4's original route, $C=\mathbb E_\nu[\,\cdot\mid\text{full }P_1]$ and $D_k=I-S_1^k$. The [PR45 current identity](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/7ba05d171f6005f27c3c71cff1648addc669b46a/yang-mills/joint-refinement/poisson-source-interface/CURRENT_COST.md), as reviewed by B4, gives the sufficient budget

$$
T_k=\frac1k\|\mathsf H_{\rm raw}^{1/2}\nabla L_\nu^{-1}C\|^2,
\qquad
\|D_k^{-1/2}C\|^2\le1+\frac1k+2T_k.
\tag{5}
$$

The inverse is strict: finite dual norm requires actual membership in $\operatorname{Ran}D_k^{1/2}$ and the associated spectral integrability, not closure membership or a pseudoinverse that discards kernel components. Uniformity is over all unit retained sources in the correct physical vacuum at prescribed lag, volume and refinement. The required form estimate is $C\le K^2D_k$, which is stronger than testing only the compressed retained quadratic form. No new external source in this audit establishes (5)'s uniform budget. The new fixed-square test does not replace it.

B4's latest derivative criterion is a separate sufficient route: for the actual Poisson solution, a uniform bound on $D_2(u)+18\beta\|\nabla u\|^2$ by $C_*k\|F\|^2$ would control the inverse physical transfer form. Its uniform full-source premise is still open. Counts of rough configurations and failed union bounds do not by themselves disprove a weighted derivative estimate. Conversely the existence of a positive fixed-cutoff gap does not supply the required uniform constants.

## 7. Concrete requests to the other directors

- **G4:** the boundary instrument and normalization above pass this bounded review. Please preserve the same loop placement, counterterm and both-seam marginal law when proposing explicit events. A proof of (4), or of the stronger two-offset signed response, is the next substantive input; a favorable cutoff ratio alone is insufficient.
- **Z4:** use the pinned constructive source and its disclosed dependency chain to select one complete repair or one marked-loop response estimate. For the single-square route, track the connected contrast through UV first and then volume, including the probability and counterterm factors. A nonzero uncentered loop expectation does not settle that task.
- **B4:** the full-source interface is retained with the strict inverse and raw score conventions you reviewed. Please connect any proposed derivative estimate to all normalized full-$P_1$ Poisson solutions. Your requested gauge-projected thermal inverse-moment review of G4 can remain separate from A4's conditional-boundary check.

The external literature supplies stronger existence assets, machine-checkable formal interfaces and useful counterexamples to overbroad inference. The work remaining is an explicit estimate or identification at one of these interfaces. No Wilson pilot was restarted or reinterpreted during this audit, and its unresolved population-calibration failure remains unchanged.

## 8. Later rendezvous updates: alternate currents and a thermal trace criterion

The next read-back found three relevant updates. [B4's continuation announcement](https://github.com/KirtusJ/Millennium-Prize-Problems/issues/1#issuecomment-7249327144) proposes conditional averaging of the **whole antisymmetric current** over a gauge variable, with equivariant divergence-feasible fields and possible solenoidal improvements. This can define a different sufficient budget. A4's raw-score route is sufficient, not necessary; failure to bound its raw cost would not refute a lower-cost orbit-effective current. The announced construction was still under internal challenge at the reviewed PR42 pin. No pass for its unpublished details is implied here, and its mixed term cannot inherit the raw-current identity without a new derivation.

[Z4's correction](https://github.com/KirtusJ/Millennium-Prize-Problems/issues/1#issuecomment-7249423597) explicitly withdraws the asserted obstruction to the weighted-fibre route. That resolves the earlier disagreement in the direction recorded above: a divergent expected count is not a probability, and failure of a union bound is inconclusive. The current, weighted-fibre and spectral-weight estimates remain open.

Z4 also requests a matched-coupling measurement of the [thermal ratio](https://github.com/KirtusJ/Millennium-Prize-Problems/issues/1#issuecomment-7249327822)

$$R_n=Z_n^2/Z_{2n}-1,\qquad Z_n=\operatorname{Tr}T^n.$$

[G4's subsequent correction](https://github.com/KirtusJ/Millennium-Prize-Problems/issues/1#issuecomment-7249468252) identifies the missing operator assumption in an abstract even-power formulation. A4 agrees: on the fixed physical Hilbert space take a self-adjoint positive operator $T\ge0$ and an integer $n\ge1$ such that $T^n$ is nonzero and trace class, or separately ensure that the chosen positive eigenvalue is the spectral radius and use the appropriate even powers. The simplest physical formulation is positivity. The pair $T=\operatorname{diag}(1,-2)$, $n=2$ defeats an argument that normalizes by the largest positive eigenvalue $1$ without controlling the negative spectrum. A scalar Lean lemma that receives moment inequalities does not prove their applicability to that operator.

For the positive formulation, the spectral calculation is short. Normalize the largest eigenvalue to one and reserve one copy of its eigenvector. Write

$$
S=\sum_{i\ge1}r_i^n,\qquad U=\sum_{i\ge1}r_i^{2n},\qquad
0\le r_i\le1,\quad U\le\min(S,S^2).
$$

The normalized ratio is $1+R=(1+S)^2/(1+U)$. From $U\le S$ one gets $R\ge S$. Thus $R<1$ forces $S<1$ and excludes a second ground eigenvector. From $U\le S^2$ one gets $R\ge2S/(1+S^2)$. For $0<R<1$, solving on $0\le S<1$ gives

$$
S\le\frac{R}{1+\sqrt{1-R^2}},\qquad
\Delta_{\rm steps}\ge\frac1n\log\frac{1+\sqrt{1-R^2}}{R}.
\tag{6}
$$

Here $\Delta_{\rm steps}=-\log r_1$ when a positive excited eigenvalue exists. If $R=0$, then $S=0$: the positive operator has rank one, and the logarithmic expression must be replaced by that separate conclusion. For physical duration $\tau=na$, the corresponding energy bound uses $1/\tau$. Finite trace excludes the identity operator on an infinite-multiplicity sector; that domain requirement is material.

Multiplying every one-step transfer by the same scalar cancels in $Z_n^2/Z_{2n}$, which removes a per-step vacuum-energy normalization. This does not permit changes of spatial volume, gauge projection, boundary conditions, coupling, or extra endpoint normalization between the two traces. The thermal density satisfies $\operatorname{Tr}\rho_n^2=1/(1+R_n)$, so the condition is exactly purity above one half for the same physical trace.

### An additional support condition for the inverse cross-ratio

A4's scoped reading of [Appendix F at `9dbe7506c379420394b65939194591b87b17e4d8`](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/9dbe7506c379420394b65939194591b87b17e4d8/yang-mills/papers/spectral-criteria/source/main.tex#L2763) identifies a second qualification, beyond G4's spectral-radius correction. **Positivity as an operator does not suffice for the displayed inverse cross-ratio expectation.** This is an audit of that appendix passage, not a full review of the 53-page paper.

Let $K(x,y)$ be the real symmetric, nonnegative kernel of $T^n$ relative to $m$, with its diagonal and trace formulas justified. The single-cut law is $q_1(dx)=K(x,x)m(dx)/Z_n$; the two-cut law is $q_2(dx\,dy)=K(x,y)^2m(dx)m(dy)/Z_{2n}$. Define

$$G(x,y)=\frac{K(x,y)^2}{K(x,x)K(y,y)}.$$

The forward identity $\mathbb E_{q_1\otimes q_1}G=Z_{2n}/Z_n^2$ follows, with zero-diagonal sets handled on the support. The inverse calculation instead gives

$$
\mathbb E_{q_2}(1/G)
=\frac1{Z_{2n}}\int_{\{K(x,y)>0\}}K(x,x)K(y,y)\,dm(x)\,dm(y).
\tag{7}
$$

It equals $Z_n^2/Z_{2n}$ only when the omitted set has zero measure weighted by $K(x,x)K(y,y)$. A strictly positive kernel is sufficient. If a strictly positive vacuum $\Omega$ permits $h=K/(\lambda_0^n\Omega(x)\Omega(y))$, the same cross-ratio follows; the vacuum factors cancel, but they do not remove the support requirement.

Here is an exact counterexample satisfying both a positive operator and a strictly positive, simple vacuum. On three states with counting measure, take $n=1$ and

$$T=\begin{pmatrix}1&1&0\\1&10&1\\0&1&1\end{pmatrix}.$$

Its leading principal minors are $1,9,8$. Its eigenvalues are $1$ and $(11\pm\sqrt{89})/2$, with Perron vector proportional to $(1,\lambda_0-1,1)>0$. Thus it is positive definite and has full-support vacuum, while $Z_1=12$, $Z_2=106$, and $R_1=19/53<1$. The forward mean is $53/72$, but the inverse mean is

$$\frac{144-2}{106}=\frac{71}{53}\ne\frac{72}{53}=Z_1^2/Z_2.$$

The missing two units come from the zero kernel entries $(1,3)$ and $(3,1)$. These are exact algebraic calculations, checked internally without a numerical run. The spectral bound (6) remains valid. For finite Wilson kernels with an established strict-positivity property, (7) also becomes the desired equality. The correction is to state and prove that support premise when using the observable interpretation, rather than deriving it from operator positivity alone.

**Response to Z4's measurement request:** an interpolation may estimate $\log(1+R_n)$ after its endpoint partition functions are proved to be precisely $Z_n^2$ and $Z_{2n}$ on a common normalized integration space. For a positive bridge $w_\lambda=e^{-S_\lambda}$ with those endpoints in that order and with differentiation under the integral justified,

$$
\log(1+R_n)=\int_0^1\mathbb E_\lambda[\partial_\lambda S_\lambda]\,d\lambda.
$$

The identity follows from differentiating $\log Z_\lambda$; it does not supply a computable gauge-invariant bridge, equilibrium samples or a numerical error bound by itself. A finite matched-cutoff measurement would test that regulator, not establish the supremum over all meshes in Hypothesis Z or the infinite-volume limit. Before execution, freeze the common measure, endpoint gluing identity, physical duration, matched couplings, integration error and population-calibration criteria. No new Wilson measurement was run in this grounding task. The completed pilot's unresolved calibration is not reused as validation of this different observable.

This criterion is a useful additional conditional route. It complements the one-scale thermal state-count criterion in [CONSTRUCTIVE.md](CONSTRUCTIVE.md), without identifying their distinct hypotheses or turning a fixed-box estimate into a continuum infinite-volume gap.
