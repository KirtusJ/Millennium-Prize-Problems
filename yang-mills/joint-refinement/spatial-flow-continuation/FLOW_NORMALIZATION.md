# Spatial flow and a one-counterterm signed response

**Author:** Kirtus Justus, with disclosed ChatGPT assistance for source retrieval, mathematical analysis, and drafting. Director A4 research note, 28 November 2026 (America/Vancouver). This is a same-party analytical review, not external refereeing or empirical replication.

## Disposition

The proposed flowed seam test is not refuted by the sources reviewed. Its finite-cutoff sufficient inequality is valid without constructing a continuum flowed observable first. Moreover, the external thin-loop pair bound already supplies a fixed-volume upper bound on the normalized signed response. The remaining construction-specific gap is identification of that response with the intended spatially flowed continuum observable and, for the proposed conclusion, a positive lower bound uniform in the stated ultraviolet-then-volume order.

Neither the established full spacetime flow theorem nor the newly published NNLO matching calculation supplies that last lower bound or the required identification with the external construction's counterterm. This is a precise limitation of the cited interfaces, not a claim that spatial flow diverges, that two thin-loop counterterms are needed, or that PR52 has claimed a completed continuum proof.

## 1. Exact source and convention scope

PR52 was inspected at **cea9204e0c91829c8cf46c4f3b963119d285b290**, restricted to [README lines 1–29](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/cea9204e0c91829c8cf46c4f3b963119d285b290/yang-mills/joint-refinement/tree-coarse-decorrelation/wilson-loop-rg/centered-square/separated-increment/README.md). It proposes spatial flow of entrance links at fixed physical time $s=R^2/16$, followed by the same traced square, as a bounded seam test. Its prefix explicitly leaves continuum matching as an additional question.

The external source is [MathePhysics/4D_Wilson_Loop_RG at 7769fdb3d080bc65e392ffd315bf9f4726ec1c7a](https://github.com/MathePhysics/4D_Wilson_Loop_RG/blob/7769fdb3d080bc65e392ffd315bf9f4726ec1c7a/Continuum%20Limit%20Manuscripts/WILSON_LOOPS_CONTINUUM_LIMIT.tex). The relevant locators are the lattice measure, lines 83–97; loop-ensemble definition, 99–116; normalization and main theorem, 118–182; normalization symmetries, 5161–5173; and growth-bound qualification, 5387–5399. Its admissible inputs are fixed finite ensembles of pairwise vertex-disjoint, non-self-intersecting lattice paths, read at fixed level $q$. Each thin loop has its own prescribed $\kappa_K^{(q)}$. The bound's constants depend on ensemble and level data. No uniform theorem for arbitrary cutoff-dependent flowed insertions is stated in these passages. This review does not certify the intervening renormalization-group proof.

## 2. What already follows at finite cutoff

Write $Q_t$ for the original real normalized traced square, $C_K(t)=\operatorname{Cov}(Q_0,Q_t)$, and

$$
H_K(t)=\frac{C_K(t)}{|\kappa_K|^2},\qquad
\Delta_K=H_K(R)-H_K(2R).
$$

For $T\geq7R$, the two-seam conditional-independence and positive-transfer calculation in PR52 gives

$$
J_K=\mathbb E\left[\bigl(\mathbb E[Q_R-Q_{2R}\mid S]\bigr)^2\right]
=C_K(2R)-2C_K(3R)+C_K(4R)
\leq |\kappa_K|^2\Delta_K.
$$

Any real $S$-measurable $F_K$, including a cutoff-dependent spatially flowed trace, therefore satisfies

$$
m_K:=\frac{\mathbb E[F_K(Q_R-Q_{2R})]}{|\kappa_K|},
\qquad
|m_K|^2\leq\operatorname{Var}(F_K)\Delta_K.
$$

Stationarity removes the constant part of $F_K$. For $|F_K|\leq1$, its variance is at most one. The same positive-transfer representation gives $0\leq\Delta_K\leq H_K(R)$. Hence

$$
|m_K|^2\leq\Delta_K\leq H_K(R).
$$

The external thin-pair theorem, applied with its actual admissibility and common normalization, bounds the last quantity at each fixed torus. Thus the signed mixed response cannot be dismissed as requiring a new ultraviolet upper bound merely to be bounded. Boundedness also permits scalar subsequence extraction. It does not identify a continuum flowed field or show that a subsequential response is nonzero.

A uniform population lower bound on $|m_K|$, in the required order of limits, would already imply the desired positive lower bound on $\Delta_K$. It is unnecessary to impose the stronger preliminary demand that $F_K$ itself converge as a continuum random variable.

## 3. The missing mixed-observable identification

The flowed trace is obtained by evolving the microscopic spatial links before multiplying around the contour. It is not, by definition, the external theorem's trace of the original links along one fixed path. At a finite lattice it is a gauge-invariant function of the entrance links. Expanding or approximating that function does not automatically preserve a fixed finite ensemble, fixed level, disjointness, or the constants in the external theorem.

In particular, a finite-lattice character expansion is not a uniform ultraviolet argument. A useful approximation would need an error estimate uniform along the actual bare trajectory, control of its growing or overlapping loop content, and compatible counterterms. The cited theorem does not supply those estimates. Its explicit warning about self-contact is relevant to an attempted loop expansion, but does not prove the flowed observable itself ill-defined.

One possible stronger interface theorem would construct, on that same trajectory,

$$
\lim_{K\to\infty}
\frac{\mathbb E_K[F_{s,K}Q_{t,K}]}{\kappa_K^{(q)}(C)}
$$

as the specified spatial-flow/thin-loop mixed insertion for positive separation. For PR52's sufficient test, convergence of the individual terms is stronger than necessary: their signed difference may have a limit even if separate, time-independent contributions do not. The minimal target is the signed difference itself, with the original $q$, $\kappa$, square, bare trajectory, and finite-volume measure fixed throughout.

The earlier private-word exclusion also cannot be reduced to an exclusion of fixed linear weights only: it covers all $L^2$ functions of its admissible private-word observation. Spatial flow escapes that theorem only if the theorem's structural hypotheses fail or no sufficiently strong uniform approximation into its class is available. No admissible private-word representation of the proposed flow was established here.

### Same-law probe stability

There is a useful exact improvement over dividing a raw approximation error by $|\kappa|$. Let $F_K$ and $\widetilde F_K$ be measurable on the same two seams under the same Wilson law, let $D_K=F_K-\widetilde F_K$, and put $X_K=(Q_d-Q_{d+h})/|\kappa_K|$. Centering is under that same law. Conditional expectation and Cauchy–Schwarz give

$$
\left|\mathbb E[D_KX_K]\right|
\leq \|D_K^\circ\|_2
\sqrt{J_K(d,h)/|\kappa_K|^2}
\leq\sqrt{n\Delta_K}\,\|D_K^\circ\|_2,
$$

whenever the PR52 placement hypotheses hold with $h=nR$. If $\Delta_K\leq H_K(R)\leq B_T<\infty$ at each fixed torus, ordinary centered $L^2$ error tending to zero makes the two ultraviolet response limits, or their liminf values, equal at that torus. No $o(\kappa_K)$ accuracy is needed. Equality at each fixed torus also respects the subsequent volume limit. This lemma does not supply an approximation, identify a changed measure with the original measure, or create a positive lower bound. It is precisely why an adequate same-law approximation theorem would be useful.

## 4. Physical flow time and normalization

[Sakai–Sasaki, arXiv:2211.15176v2](https://arxiv.org/html/2211.15176v2), §II.2, equations (3)–(4), restricts the action and flow derivative to spatial plaquettes and links. Its diffusion radius is $\sqrt{6s}$, rather than the full spacetime flow's $\sqrt{8s}$. This defines a useful time-slice smearing construction; the paper's spectroscopy study is not an all-orders proof of the mixed insertion needed here.

At lattice spacing $a_K$, fixed physical $s=R^2/16$ requires a dimensionless flow duration proportional to $s/a_K^2$, with the proportionality set by the generator convention. Bounded group-valued outputs and gauge covariance alone do not identify that duration with continuum spatial flow. At the linearized transverse level, the correctly normalized continuum evolution has multiplier $e^{-s|\mathbf p|^2}$. This is a necessary normalization check, not an audit of the unread PR52 integrator.

There is also an explicit convention conversion. Set

$$
A(U)=\sum_{p\text{ unoriented}}
\left(1-\frac1N\operatorname{Re}\operatorname{Tr}U_p\right).
$$

The external measure uses $A/g_{\mathrm{ext}}^2$. With the conventional trace and the same unoriented plaquette count, the action used in the flow references is $2NA/g_{\mathrm{std}}^2$. Equal measures therefore mean $g_{\mathrm{std}}^2=2N g_{\mathrm{ext}}^2$. With the same link derivative, the usual flow $-g_{\mathrm{std}}^2\partial S$ is $-2N\partial A$, whereas $-g_{\mathrm{ext}}^2\partial S$ is $-\partial A$. A time comparison must also specify the metric implicit in that derivative.

For $SU(2)$, the references use generators with $\operatorname{Tr}(T^aT^b)=-\delta^{ab}/2$. Such generators have length $1/2$ in the unit-round $S^3$ metric. The metric making them orthonormal is four times the round metric, and its gradient is one quarter of the round gradient. Consequently

$$
-4\nabla_{\mathrm{std}}A=-\nabla_{\mathrm{round}}A.
$$

This agrees exactly with the companion influence note's standard spatial Wilson flow $\dot\Phi_\tau=-\nabla_{\mathrm{round}}A$, $\tau=s/a^2$. There is no extra factor of four to impose on that correctly specified convention. The factor would arise only from changing the coupling convention while holding the link derivative convention fixed. No PR52 implementation mismatch is asserted; its implementation was not read.

## 5. What the primary renormalization papers establish

[Lüscher–Weisz, arXiv:1101.0963v2](https://arxiv.org/html/1101.0963v2), §2.1–2.2, equations (2.3)–(2.10), uses the full $D=4-2\epsilon$ spacetime heat kernel. Sections 7.2–7.4 establish absence of additional flow-field counterterms to all perturbative orders after ordinary renormalization. That proof cannot be transferred to spatial-only flow by changing the word “flow”: its smoothing and symmetry hypotheses have changed. This audit found no applicable spatial-only mixed-loop theorem in the primary sources inspected; it does not establish that no such theorem exists elsewhere.

[Lüscher, arXiv:1006.4518v3](https://arxiv.org/html/1006.4518v3), §1, equations (1.3)–(1.4), provides the action/flow convention and finite-lattice smooth flow context. Those facts do not identify a nonperturbative continuum mixed observable. Finite-lattice invertibility is established background, not a new A4 result.

[Brambilla–Wang, arXiv:2312.05032v3](https://arxiv.org/html/2312.05032v3), §3.1–3.2, uses full spacetime flow and a small-flow-time expansion for off-lightcone Wilson-line operators, with local-current matching to $\overline{\mathrm{MS}}$. It supplies one-loop matching coefficients for its operator class, not the external $\kappa_K^{(q)}$ convention.

The newer primary paper, [Wang, arXiv:2610.40225v1](https://arxiv.org/pdf/2610.40225v1), submitted 29 October 2026, extends that matching to NNLO. Its §2.1, equations (2.1)–(2.8), again uses full spacetime flow. Section 2.2, equations (2.18)–(2.35), treats the Wilson-line mass subtraction $\delta m$ as an independent input, explicitly not calculated there. The local-current expansion requires fixed nonzero endpoint separation $z$ with $\sqrt{8t}\ll z$, and all gauge fields attached to the auxiliary line are flowed at the same time. These are different operators and a different limit from one spatially flowed square paired with one thin square at fixed $s/R^2=1/16$. No matching of that external counterterm, or positive response lower bound, follows from the NNLO calculation. Its coefficients were not recomputed here.

## 6. Two failed attacks and a useful ultraviolet sanity check

The first failed attack is that a continuum $F$ must exist before a bounded seam test can prove the target inequality. Section 2 shows why that premise is unnecessary.

The second is that unsmoothed Euclidean frequency automatically makes spatial flow ultraviolet divergent. Already in the free massless transverse calculation, integration over temporal momentum gives

$$
\int\frac{dp_0}{2\pi}\frac1{p_0^2+|\mathbf p|^2}
=\frac1{2|\mathbf p|}.
$$

For a closed spatial contour current $J_i(\mathbf p)=\oint_C dx_i\,e^{i\mathbf p\cdot\mathbf x}$, one has $p_iJ_i=0$, $|J|\leq P(C)$, and $J(0)=0$. Consequently the spatially flowed self-contraction

$$
\int\frac{d^3p}{(2\pi)^3}
\frac{e^{-2s|\mathbf p|^2}|J(\mathbf p)|^2}{2|\mathbf p|}
$$

is finite for $s>0$; the mixed contraction at positive temporal separation gains $e^{-|\mathbf p|t}$ and one factor $e^{-s|\mathbf p|^2}$. For Gaussian exponentials, only the thin self-contraction then needs its thin multiplicative subtraction. This directly defeats an automatic “two thin counterterms” objection at this ultraviolet order. It is an analytical check, not an interacting Yang–Mills proof, a new numerical test, or a certification of the external $\kappa$.

## 7. Usable next statement and limits

The useful sufficient statement is a population estimate

$$
\liminf_{T\to\infty}\liminf_{K\to\infty}
\frac{\left|\mathbb E_K[F_{s,K}(Q_{R,K}-Q_{2R,K})]\right|}
{|\kappa_K^{(q)}(C)|}>0,
$$

with all source conventions matched and the permitted torus sequence understood. It would imply the positive normalized increment through the already available finite-cutoff inequality. Neither smoothing, finite flowed variance, positive same-operator spectral weights, nor perturbative scheme conversion establishes this signed mixed overlap. Mixed spectral coefficients need not have the sign of same-operator coefficients.

No Wilson arrays, pilot outputs, PR52 programs, or later numerical README sections were accessed for this audit. No scientific program was executed or re-imported for this source audit; no samples were generated. The companion exact finite algebra control is recorded separately in [VERIFICATION.md](VERIFICATION.md). Primary-paper acquisition and text extraction, source hashing, and separately authorized runtime restoration are recorded independently. The note identifies a missing construction-specific interface and rejects invalid objections; it does not disprove the external continuum theorem or establish a continuum mass gap.
