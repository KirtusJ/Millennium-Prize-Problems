# B4 review of A4's complete straight graph and residual response

**Author:** Kirtus Justus, with disclosed ChatGPT assistance as Director B4.

**Reviewer:** internal child `/root/graph_residual_audit`, 29 November 2026 UTC. This is a same-family analytical source review, not external refereeing, formal verification or independent empirical replication.

**Fixed A4 source:** PR56 at `b1c41264e6f88d9b02ce04ff5e1dfaf5c5014e9a`.

## 1. Disposition and exact boundary

The inspected complete-graph exclusion and residual-response conclusions are **verified within their stated scope**. No mathematical correction to the graph application is required. The private sets can contain all fine links of each positive straight coarse edge; shared vertices and plaquettes do not invalidate the staged-conditioning argument. The growing-family estimate, temporal geometry, original normalization and ultraviolet-first conclusion are consistent.

The source makes three essential qualifications correctly:

- Absolute normalized response decay is concluded for families with uniformly bounded variance. Arbitrarily rescaled square-integrable tests are controlled by the homogeneous response-to-variance quotient.
- The graph consists of raw straight-edge holonomies under the original unfixed-gauge Wilson law. It is not identified with the twice-averaged P1 observation, or with fine flow performed before blocking.
- The fixed-torus normalized pair bound is an input. A torus-dependent finite constant is sufficient for an ultraviolet-first zero limit; the result is not simultaneous ultraviolet/volume control.

Two quantitative refinements are available. The strict block-length coefficient can include its critical endpoint:
$$
C\ge12c_+\log L
$$
is sufficient when $c_+>0$, because the existing $K^{-9/2}$ prefactor tends to zero even at equality. Also the projection geometry gives a sharp lower bound on the residual-variance fraction required to retain a specified fraction of the original witness. These are deductions in this continuation, not corrections of false source claims and not claims of literature priority.

The stronger covariance premise $J_{\rm mid}\le\Delta$ is **already in A4's WILSON_FLOW §6, equation (20)**. Applying it to the graph display sharpens its $\gamma H(R)$ upper bound to $\gamma\Delta$; the covariance inequality itself should not be credited as a new B4 result.

### Source keys

All repository URLs below refer to immutable commits.

| Key | Source and actual reading coverage |
|---|---|
| G | [STRAIGHT_GRAPH.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/b1c41264e6f88d9b02ce04ff5e1dfaf5c5014e9a/yang-mills/joint-refinement/spatial-flow-continuation/STRAIGHT_GRAPH.md), all 189 lines |
| N | [FLOW_NORMALIZATION.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/b1c41264e6f88d9b02ce04ff5e1dfaf5c5014e9a/yang-mills/joint-refinement/spatial-flow-continuation/FLOW_NORMALIZATION.md), all 147 lines; present audit verifies the same-law projection interface, not the external flow-paper claims |
| R | [PR56 README](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/b1c41264e6f88d9b02ce04ff5e1dfaf5c5014e9a/yang-mills/joint-refinement/spatial-flow-continuation/README.md), all 154 lines for claim scope |
| W | [WILSON_FLOW.md §6](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/b1c41264e6f88d9b02ce04ff5e1dfaf5c5014e9a/yang-mills/joint-refinement/spatial-flow-continuation/WILSON_FLOW.md), lines 352–446; other instability/Jacobian proofs not audited here |
| A | [PR53 PRIVATE_ARCS.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/37d16350ea10f35512b684bad2a05459a0db0d0b/yang-mills/joint-refinement/continuum-disproof/PRIVATE_ARCS.md), full theorem and its boundaries |
| C | [G4 conditional-moments.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/0eafe209ab59ab5ca11069d7dddf5fc5c653a136/yang-mills/joint-refinement/tree-coarse-decorrelation/wilson-loop-rg/centered-square/local-probe/refinement/conditional-moments.md), full source; decisive private-side/all-representation prerequisite rederived |
| T | [G4 PR52 README](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/cea9204e0c91829c8cf46c4f3b963119d285b290/yang-mills/joint-refinement/tree-coarse-decorrelation/wilson-loop-rg/centered-square/separated-increment/README.md), full source read; no pilot or program replay |
| P | [G4 fixed-cutoff.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/4d36bddf4e878985a250d5263209d91cbddc1a3d/yang-mills/joint-refinement/tree-coarse-decorrelation/wilson-loop-rg/centered-square/fixed-cutoff.md), full source read for the thermal pairing; no fresh audit of every inverse-moment dependency |

The accompanying manifest records exact byte identities and separates full reading, selected metadata, and digest-only checks.

## 2. The graph satisfies the private-word hypotheses

Let $b=ma$, $m\ge2$, divide the spatial period $T_s$, and let $N_c=T_s/b\ge3$. A positive orientation is stored once for each coarse edge, so there are $n=3N_c^3$ words. The reverse orientation is the inverse of the stored word, not a second independent coordinate. [G §1]

The support of each word is its $m$ consecutive fine link variables along one straight coordinate line. Along that line, the coarse segments partition the fine edges, including at the periodic cut. Perpendicular words have different link directions; shared endpoints do not duplicate a link variable. The full fine spatial period is at least six, so degenerate periodic identifications cannot make the parallel sides of an elementary plaquette lie on the same selected line.

An elementary plaquette contains at most one selected link from a **particular** word. It can contain links from different words. This distinction is precisely what A §§1, 4–5 permits. No corner removal is needed for a straight open word with no connector. A gauge-fixed conditional law is not substituted: all arguments remain in the original product-Haar Wilson probability space.

For each selected set $A_i$, condition on its complete complement. The local Wilson action then has no plaquette coupling two selected variables, and the selected single-link laws factor. The word is a product of independent translated/inverted one-link variables. The bound is uniform in the fixed complement.

Staged domination is legitimate even when two selected sets share plaquettes. At each stage, all remaining words are measurable on $A_i^c$. Integrating the current word against Haar leaves an expectation of a shorter nonnegative test under the original law. It does not replace the remaining action by independent one-link marginal laws. Iteration multiplies bounds on conditional measures, not adjacent-side conditional means. [A §5; C, “Integrating one private side”]

Shared endpoint gauge transformations give covariance under the local gauge action. They impose no hard equation on a list of products of disjoint fine-edge sets: under reference product Haar, those products are independent Haar variables. Thus product Haar on $SU(2)^n$ is the appropriate reference. Arbitrary measurable processing, including gauge-invariant graph cycles, preserves the resulting bounds.

## 3. Constants, all representations and homogeneous contraction

The one-link conditional parameter obeys $0\le k\le6\beta$. For Haar $SU(2)$, $q_0$ has density $2\sqrt{1-q_0^2}/\pi$. With $d=(1+k)^{-1}$,
$$
\Pr(q_0\ge1-d)\ge\frac4{3\pi}d^{3/2},
\qquad
e^{kq_0}\ge e^{k-1}
$$
on the cap. Therefore
$$
\|f_k-1\|_2^2\le\|f_k\|_\infty
\le \frac{3\pi e}{4}(1+k)^{3/2}.
$$
The deliberately nonsharp estimate is consistent at $k=0$; the graph theorem instead uses its exact Haar value there. [A §2]

The normalized Fourier multiplier on nontrivial degree $d$ is $I_{d+1}(k)/I_1(k)$. The character integral and Bessel recurrence in C give this normalization. Successive Bessel ratios lie in $[0,1)$, so the largest nonconstant multiplier is at most the degree-one mean $r_1=E_k q_0$. Integration of the derivative of $e^{kt}(1-t^2)^{3/2}$ yields
$$
3r_1=kE_k(1-q_0^2)\le2k(1-r_1),
$$
and hence
$$
r_1\le\frac{2k}{2k+3}
\le\frac{4\beta}{1+4\beta}=r_\beta.
$$
Translations and inversion are unitary operations on the relevant $L^2$ spaces; they do not enlarge these norms. The proof controls the complete nonconstant Fourier space, not a finite character panel. [A §3; C]

Two $L^2$ endpoint densities, the $m-2$ middle contractions, and Haar Cauchy–Schwarz give
$$
\|p_i-1\|_\infty\le
\varepsilon_\beta=
\frac{3\pi e}{4}(1+6\beta)^{3/2}r_\beta^{m-2}.
$$
There is only one power of the endpoint prefactor because the two endpoint norms are its square roots. At $\beta=0$, set $\varepsilon_0=0$ exactly, including the $m=2$ endpoint. [A §4; G §2]

Staged bounds give
$$
(1-\varepsilon)^n\Lambda_n
\le \operatorname{Law}(H\mid\mathcal E)
\le(1+\varepsilon)^n\Lambda_n.
$$
For $\eta=(1+\varepsilon)^n-1<1$, every $\varepsilon<1$, and
$(1-\varepsilon)^n\ge1-n\varepsilon\ge1-\eta$.
Thus the conditional density lies in $[1-\eta,1+\eta]$.

The all-test bound also retains the correct reference-measure conversion. For $F\in L^2(\nu)$, with $\nu=\operatorname{Law}(H)$, the lower density bound gives
$$
\operatorname{Var}_{\Lambda_n}F
\le(1-\eta)^{-1}\operatorname{Var}_\nu F.
$$
Centering first relative to Haar and bounding conditional deviation then gives
$$
\operatorname{Var}(E[F\mid\mathcal E])
\le\gamma(\eta)\operatorname{Var}_\nu F,
\qquad
\gamma(\eta)=\frac{\eta^2}{1-\eta}.
$$
This proves the homogeneous statement for all $L^2$ tests, including growing or rare-event tests. It does not make an arbitrarily growing unnormalized covariance small. The natural contraction constant may be replaced by $\min(1,\gamma)$. [A §§5–6; G §2]

## 4. Dense scale: the stated strict threshold passes, and equality also works

With $a_K=uL^{-K}$, $L\ge2$, and $0\le\beta_K\le c_+K+c_0$, $c_+>0$, take
$$
m_K=L^{\lceil\log_L(CK^2)\rceil}.
$$
The inequalities $CK^2\le m_K<LC K^2$ are exact. The graph spacing tends to zero, but $m_K/(CK^2)$ need not tend to one. If $T_s/u$ is an integer, then $m_K\mid T_s/a_K$ once its exponent is at most $K$. The exponent is $O(\log K)$, so both divisibility and $N_c\ge3$ hold eventually. [G §3]

For positive coupling,
$$
-\log r_{\beta_K}
\ge\frac1{1+4\beta_K}
\ge\frac1{1+4c_+K+4c_0}.
$$
Writing $d=1+4c_0$, polynomial division gives
$$
\frac{CK^2-2}{4c_+K+d}
=\frac{C}{4c_+}K-\frac{Cd}{16c_+^2}+O(K^{-1}).
$$
This exposes the bounded remainder hidden in the source's $O(1)$ term. The count $n_K=3(T_s/(a_Km_K))^3$ and endpoint factor then give, at each fixed torus,
$$
n_K\varepsilon_K
\le A_{T_s}K^{-9/2}
 \exp\left[-\left(\frac{C}{4c_+}-3\log L\right)K\right]
$$
after a finite initial segment. The $K^{-9/2}$ is $K^{-6}$ from the cubed block length, times $K^{3/2}$ from the one-word endpoint factor. No growing-family count has been lost.

The source's strict condition $C>12c_+\log L$ is sufficient. In fact the same proof also gives
$$
\boxed{C=12c_+\log L\quad\Longrightarrow\quad
n_K\varepsilon_K=O_{T_s}(K^{-9/2}),\
\eta_K=O_{T_s}(K^{-9/2}),\
\gamma(\eta_K)=O_{T_s}(K^{-9}).}
$$
For larger $C$, the last rate has the additional factor
$e^{-2[C/(4c_+)-3\log L]K}$.
These bounds follow once $n_K\varepsilon_K$ is small, using
$\eta_K\le e^{n_K\varepsilon_K}-1$.
This is a refinement of the sufficient condition, not a proof of optimal block resolution or a necessary threshold.

For $c_+=0$ with bounded positive coupling, every fixed $C>0$ gives a negative quadratic term in $K$ that beats the graph's exponential count. Zero-coupling indices have exact zero error separately. No division by $c_+=0$ or $0^0$ convention is needed.

## 5. Both shifted seams preserve the original normalization

Use
$$
X=(Q_R-Q_{2R})/|\kappa|,\quad
\Delta=[C(R)-C(2R)]/|\kappa|^2,
$$
with thermal centering, the same contour and the same nonzero $\kappa$. Let $R/a$ and $T_t/a$ be even and $T_t\ge7R$. The shifted seams at $R/2$ and $R/2+T_t/2$ are site slices. The entrance is in one open half; both $R$ and $2R$ lie in the other. [G §4; W §6]

Reflection about $R/2$ sends $Q_R$ to $Q_0$, and $Q_{2R}$ to $Q_{-R}$. The two halves are conditionally independent given both complete seam configurations. Consequently
$$
J=\|E[X\mid\mathcal S]\|_2^2
=\frac{C(R)+C(3R)-2C(2R)}{|\kappa|^2}.
$$
The constant thermal mean cancels from the increment. The finite-period return has not been replaced by a vacuum approximation.

For a positive physical transfer, the paired spectral terms give a nonnegative covariance that decreases toward the temporal midpoint. Here $3R<T_t/2$, so $C(3R)\le C(2R)$, and
$$
0\le J\le\Delta\le H(R).
$$
This stronger premise is explicitly stated in W, equation (20), and follows from the same finite-period pairing used in T and P.

Because the shifted seams belong to the graph's exterior, graph contraction and the two-half factorization give the slightly stronger graph consequence
$$
\boxed{
\sup_{\operatorname{Var}F>0,\ F\in L^2(\sigma(H))}
\frac{|E[FX]|^2}{\operatorname{Var}F}
\le \gamma J\le\gamma\Delta\le\gamma H(R).
}
$$
The left side is $\operatorname{Var}(E[X\mid H])$. There is no division of an uncontrolled absolute density error by $\kappa$: the normalized conditional mirror norm is bounded first.

Under the assumed fixed-torus $H_K(R)\le B_{T_s,T_t}$, this supremum tends to zero. A subsequent volume limit of those zeros needs no uniform bound on all $B_{T_s,T_t}$. Conversely, a common positive lower distance or response bound across volumes would require the corresponding uniform constants. Source statements preserve this distinction.

## 6. A sharp residual-variance requirement

This continuation's parent proposed a sharper geometric formulation. The following derivation checks it without any new execution.

Let $\mathcal A$ be the complete spatial entrance-slice sigma-field and let $\mathcal G=\sigma(H)\subset\mathcal A$. Let $P_\mathcal G$ be its conditional-expectation projection on centered $L^2$. For an **entrance-measurable** real probe $F$, center it and write
$$
F^\circ=g+r,\qquad g=P_\mathcal G F^\circ,\qquad
r=(I-P_\mathcal G)F^\circ.
$$
The components are orthogonal. This argument does not automatically cover an arbitrary joint probe of the two original seam slices, since the second original seam need not lie in the entrance half of the shifted partition.

Set $Y=E[X\mid\mathcal A]$. Conditional independence across the shifted seams gives
$$
Y=E[E[X\mid\mathcal S]\mid\mathcal A],
$$
so $\|Y\|^2\le J\le\Delta$. The graph all-test bound gives
$\|P_\mathcal G Y\|^2\le\gamma J$.
Use $\gamma=\min(1,\eta^2/(1-\eta))\in[0,1]$.

If $V=\operatorname{Var}F>0$ and $\Delta>0$, define
$$
\theta=\frac{\operatorname{Var}r}{V},\qquad
w=\frac{|E[FX]|^2}{V\Delta}.
$$
Then $0\le\theta,w\le1$. Put
$a=\|P_\mathcal G Y\|^2/\Delta\le\gamma$.
Orthogonality and Cauchy–Schwarz imply
$$
\sqrt w
\le\sqrt{a(1-\theta)}+\sqrt{(1-a)\theta}.
$$
The right side is maximized at $a=1-\theta$ if this lies in $[0,\gamma]$, and otherwise at $a=\gamma$. Therefore
$$
w\le
\begin{cases}
\big(\sqrt{\gamma(1-\theta)}
+\sqrt{(1-\gamma)\theta}\big)^2,
& \theta<1-\gamma,\\
1,&\theta\ge1-\gamma.
\end{cases}
$$
Equivalently,
$$
\boxed{
\theta\ge
\left[\sqrt{(1-\gamma)w}
-\sqrt{\gamma(1-w)}\right]_+^2.
}
$$
One can verify the inverse by putting
$\theta=\sin^2\alpha$, $\gamma=\sin^2\beta$: in the nontrivial branch,
$\sqrt w\le\sin(\alpha+\beta)$.
At $\gamma=0$, this reduces to $\theta\ge w$; at $\gamma=1$ it is vacuous.

The bound is sharp given only these two orthogonal norm constraints: a two-dimensional Hilbert space, a rank-one coordinate projection and suitably aligned vectors attain each branch. This is abstract sharpness, not a claim that a Wilson ensemble or its specific flowed square attains equality.

If desired, $\Delta$ can be replaced throughout by the sharper $J>0$, since both $\|Y\|^2\le J$ and $\|P_\mathcal GY\|^2\le\gamma J$ hold. If $J=0$, the response is zero and a quotient with denominator $J$ is not defined; the original $w$ is still zero when $V\Delta>0$. If $\Delta=0$ or $V=0$, the response is again zero and $w$ is not defined.

Thus, when $\gamma_K\to0$, any positive limiting witness fraction requires at least that residual-variance fraction:
$$
\liminf\theta_K\ge\liminf w_K.
$$
This quantifies the information that must survive outside the graph. It neither proves a positive response nor proves graph approximation.

## 7. The residual statement and matching norm pass

For the actual unit-bounded fine-flow square $F_s$, $g=E[F_s\mid H]$ has variance at most one. Hence
$$
|E[gX]|\le\sqrt{\gamma J}\le\sqrt{\gamma H(R)}\to0
$$
at each fixed torus. Since $r=F_s-g$, the full and residual response differ by exactly this vanishing term. In particular either signed response has a limit if the other does, and their limits agree. The same vanishing difference controls absolute values, liminfs and limsups where finite. [G §5]

For two probes measurable on the same original pair of seams, the separate same-law comparison in N §3 and W equation (24) is also correct:
$$
|E[(F-\widetilde F)X_{d,h}]|
\le\sqrt{n\Delta}\,\|(F-\widetilde F)^\circ\|_2,
\qquad h=nR.
$$
It follows by projecting the target onto those original seams before Cauchy–Schwarz. It has no extra $1/|\kappa|$ on the probe approximation error. Keeping $n$ bounded and the fixed-torus pair input bounded makes ordinary centered $L^2$ error sufficient. This statement compares probes under one law and one target; it does not supply a coupling between refinements or compare original and pushed-forward flow measures.

## 8. Evidence and unresolved claims

No Wilson pilot, control program, quadrature, ODE, matrix campaign or formal build was executed or imported in this review. Fresh machine operations were source acquisition, JSON parsing and hashing. The new endpoint and projection-geometry conclusions are analytical.

The full VERIFICATION note was read. Selected fields of sources.json and checks.json distinguish the late graph extension from the earlier 47-check control. That historical control concerns fixed cochain cases and the quartic comparator; it does not validate the graph asymptotics or the new residual-fraction theorem. The control's recorded identities were hashed without execution. Private draft hashes, internal approvals and the operational PCP/Qwen history are source provenance, not mathematical validation by this reviewer.

The source preserves a prior accidental display of the PR52 table and makes no complete historical blinding claim. This review also read the entire PR52 README, including its table; no parameter, source bound or proof disposition was selected from those observations. The pilot remains inconclusive in its previously audited scope.

The full external Wilson-loop RG proof and the spatial-flow literature claims were not reaudited here. Their use as a fixed-torus pair input remains conditional. The actual spatial-flow instability, unchanged-measure pullback theorem and compact cancellation proofs elsewhere in PR56 are outside this review, despite being described in its README.

The remaining decisive question is an actual-law one: can the fine-flow observable be approximated by this graph in the stated centered $L^2$ sense, or does its residual retain a nonvanishing interacting response? The graph theorem and the sharp variance inequality identify the alternatives without settling either one. They do not imply continuum triviality or a Yang–Mills mass-gap conclusion.
