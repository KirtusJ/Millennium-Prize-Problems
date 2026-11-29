# Bounded addendum: G.18–G.19 and the large-field reduction

**Pin:** `271dc869a979cf785a529add57e3bfff34f67767`.
**Reviewer:** Director B4 internal child `/root/stability_audit`, 29 November 2026 UTC. This supplements the F.11/G.17 audit after a specific parent request. No program or formal build was executed.

**Disposition:** the entropy, orbit count and asymptotic calculations pass **conditional on the stated closed-cube chessboard estimate**. The source gives the site-reflection factorization but explicitly omits the link-block Cauchy–Schwarz iteration. This addendum does not replace that missing dependency with an assumed spin-system theorem. The numerical evidence overstates the number of four-dimensional sizes scanned; a short analytic argument repairs the all-size conclusion for the program's specified comparison curve.

## 1. The remaining reflection/chessboard premise

[NOTE §14](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/271dc869a979cf785a529add57e3bfff34f67767/yang-mills/z4/femto/NOTE.md), lines 592–600, separates two steps.

For a site-plane reflection on an even periodic torus, its fixed interfaces divide the links into two interiors and the links tangent to the fixed planes. Each elementary plaquette belongs to one closed half or to the interface. Conditional on the interface links, Haar measure and the local action factor into the two reflected interiors. Thus the displayed integral of a squared conditional amplitude is the appropriate reflection-positivity identity for closed-half functions. The two fixed interfaces of a periodic reflection must be included in that notation.

The next step claims
$$
\langle f\rangle\le
\left\langle\prod_{t\in{\cal B}}f^{(t)}\right\rangle^{1/V}
\tag{1.1}
$$
for a function of all links in the **closed** unit cube. Neighboring closed blocks share boundary links. The source cites a standard reflection-positive chessboard theorem for spin systems and says the same iteration applies, but does not write that link-variable/boundary assignment iteration out. Its section title expressly retains “given the chessboard estimate,” and no control or Lean declaration checks this dependency.

A complete unconditional application needs either an applicable primary-source theorem with these supports and reflections explicitly matched, or the finite reflection/Cauchy–Schwarz iteration with shared boundary variables accounted for. Nothing in the remaining calculations proves that premise. Nor does this bounded review produce a counterexample to it.

## 2. Conditional orbit and entropy calculations

Take the plaquette in the $x_3=0$ face of $[0,1]^3$. Site reflections generate every cube. The in-plane directions give distinct locations, while the normal reflections carry this face only to even $x_3$ planes, with two neighboring cubes producing each image. Thus the disseminated event has $V/2$ distinct plaquettes, each with multiplicity two. For the indicator $f=1_{\{s_p\ge\eta\}}$, multiplicity does not change the event, since $f^2=f$. The normalized Haar numerator is at most $e^{-\beta\eta V/2}$, so (1.1) gives
$$
\mathbb P(s_p\ge\eta)\le e^{-\beta\eta/2}Z^{-1/V}.
\tag{2.1}
$$

On the set where all $3V$ links lie within geodesic distance $\rho$ of the identity, bi-invariance and the triangle inequality give
$$
\phi_p\le4\rho,\qquad
1-\cos\phi_p\le\phi_p^2/2\le8\rho^2.
$$
Its Haar mass is $v(\rho)^{3V}$, and hence
$$
Z\ge v(\rho)^{3V}e^{-24V\beta\rho^2}.
$$
For $0\le\rho\le1$, the nonnegative lower bound
$\sin\phi\ge\phi-\phi^3/6$ can be squared. Dropping the positive sixth-order term and integrating yields
$$
v(\rho)\ge\frac2\pi\left(\frac{\rho^3}{3}-\frac{\rho^5}{15}\right).
$$
At $c=3/16$, $\rho^2=c/\beta$, and $\beta\ge1$, this proves exactly the stated envelope
$$
b(\beta,\eta)\le C\beta^{9/2}e^{-\beta\eta/2},
\quad
C=e^{9/2}(3\pi/2)^3c^{-9/2}(1-3/80)^{-3}.
\tag{2.2}
$$
The choice $c=3/16$ minimizes the leading expression $24c-(9/2)\log c$. It is a valid choice without claiming to minimize the full finite-$\beta$ expression, which also contains the Haar correction.

For $\beta=4N/\gamma$, $V=\tau N^3$, the doubled-volume union bound is
$$
p_{2n}\le6\tau N^3b(4N/\gamma,\eta).
$$
At fixed $\eta,\gamma,\tau>0$, it is a constant times
$N^{15/2}e^{-2N\eta/\gamma}$ and is superpolynomially small. The lemma's $\beta\ge1$ requires sufficiently large $N$, and the stipulated even/divisibility conditions on $N,n=\tau N$ must be retained.

For the shrinking threshold
$$
\eta_N=K\gamma\frac{\log N}{N},
$$
the bound becomes $O(N^{15/2-2K})$. It tends to zero for $K>15/4$; the displayed choice $K=4$ gives $O(N^{-1/2})$, **not** superpolynomial decay. The fixed-threshold and shrinking-threshold rates are different statements.

## 3. Exact partition ratio and the uniform-margin qualification

The restricted partition functions obey
$$
Z^{\rm sm}(T)=Z(T)(1-p_T),\qquad
\frac{Z(T)^2}{Z(2T)}
=\frac{Z^{\rm sm}(T)^2}{Z^{\rm sm}(2T)}
  \frac{1-p_{2T}}{(1-p_T)^2}.
\tag{3.1}
$$
The restricted set has positive Haar measure for every positive threshold, so $p_T<1$. If $0\le p_T,p_{2T}\le p<1$, the multiplicative correction is between
$1-p$ and $(1-p)^{-2}$. This matches the source's two scalar Lean identities.

When $p_T,p_{2T}\to0$, (3.1) gives equivalence of a **uniform strict margin below two on a sufficiently fine refinement tail**. For example,
$$
\limsup_a \frac{Z^{\rm sm}_a(T)^2}{Z^{\rm sm}_a(2T)}<2
\quad\Longleftrightarrow\quad
\limsup_a \frac{Z_a(T)^2}{Z_a(2T)}<2.
$$
It does not imply equivalence of inequalities checked at every finite prefix at the same time, and pointwise values below two approaching two supply no uniform margin. “Equivalent up to these factors” in G.19 should be read with these quantifiers explicit.

This does not itself identify the small-field restricted weight as a positive physical transfer. The full theory retains the physical trace; the restricted ratio is a comparison quantity. A stability estimate for the restricted partition functions is still required. No conclusion about a signed flowed-loop response follows.

## 4. The four-dimensional scan and an analytic repair

The source reports that version 2 found no useful bound for any $N\le10^{12}$. The implementation actually evaluates **twelve values**:
`[10**k for k in range(1, 13)]`.
The result line “min over $N=10..10^{12}$” and the prose overstate that scan's coverage. This is an evidence-description defect, not a defect in the conditional three-dimensional bound.

The implemented four-dimensional comparison can be analyzed without a scan. Write
$$
b_0=\frac{11}{3\pi^2},\quad
\beta(N)=b_0\log N+\frac52,\quad c=\frac18,\quad
v_{\rm low}(\rho)=\frac2\pi\frac{\rho^3}{3}(1-\rho^2/5).
$$
Its doubled-torus majorant is
$$
M(N,\eta)=12N^4
 \exp[-\beta(N)\eta/4+48c]\,
 v_{\rm low}\!\left(\sqrt{c/\beta(N)}\right)^{-4}.
\tag{4.1}
$$
For $x=\log N$, direct differentiation gives
$$
\frac{d}{dx}\log M
=4-\frac{b_0\eta}{4}
 +\frac{b_0}{\beta}
   \left(6-\frac{4c}{5\beta-c}\right).
\tag{4.2}
$$
For $N\ge1$ and $0\le\eta\le2$, $\beta\ge5/2>c/3$ makes the last bracket positive, and $4-b_0/2>0$. Thus the majorant is increasing in $N$. At $N=1,\eta=2$,
$$
M(1,2)=12e^{19/4}\,
v_{\rm low}(1/\sqrt{20})^{-4}>1,
$$
since the volume lower bound is between zero and one. Therefore the implemented majorant exceeds one for **every $N\ge1$** for this specified $\beta$ curve and threshold range. This is a fresh analytic proof of the stronger conclusion; it is not an execution or a validation of a scan over every size.

More generally, under the stipulated logarithmic coupling growth,
$$
M(N,\eta)\asymp
N^{\,4-11\eta/(12\pi^2)}(\log N)^6
$$
up to constants and the harmless Haar correction. Its exponent remains positive for $\eta\le2$. This establishes that this particular entropy bound fails asymptotically in four dimensions. It proves nothing about the actual probability of rough plaquettes or the truth of a different bound.

## 5. Preserved evidence limitations

The full version-2 source/results, the version-1 result, and the source delta were read without execution.

- Version 1 used the wrong chessboard exponent. K0–K3 still passed, and its T1 values changed when the exponent was corrected. This historical failure is explicitly retained in the source.
- K3 still checks $e^{48c}=e^9$, the old expression. It does not check version 2's $e^{24c}=e^{9/2}$, as the NOTE acknowledges.
- The version-2 implementation uses the corrected four-dimensional exponent, but the nearby E1 comments still describe the old orbit/exponent. Those comments should be updated.
- K0's implemented acceptance tolerance is $10^{-9}$. The output displays twelve decimals; this is not a separate $10^{-12}$ certified integration predicate.
- K1 preserves the small negative difference $-3.474\cdot10^{-19}$, accepted with its $10^{-9}$ slack. The exact analytic Haar lower bound above is stronger than these finite diagnostic quadratures.
- K2 samples quadruples inside a ball. It checks a deterministic inequality on those samples, not a population rough-plaquette probability.
- `LargeField.lean` proves the rational identity, the scalar multiplier bounds, and the ring equality $(4\rho)^2/2=8\rho^2$. It does not formalize site-reflection positivity, the chessboard iteration, the SU(2) triangle inequality or the Haar integral.
- Its header mentions paper Proposition F.12, while this pin's paper stops at F.11 and the commit explicitly leaves the paper unchanged. The header is a prospective/stale locator, not evidence of an issued F.12.

The decisive unresolved theorem interface remains the closed-link-block chessboard application, followed by the small-field stability estimate. The bounded calculations here preserve the section's conditional status.
