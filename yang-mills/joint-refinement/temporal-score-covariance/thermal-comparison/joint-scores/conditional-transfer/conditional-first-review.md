# Independent B4 review: conditional transfer and simultaneous score removal

**Research author:** Kirtus Justus, with disclosed ChatGPT assistance.  
**Reviewer:** /root/a4_rotor_continuation, internal specialist for Director B4.  
**Date:** 29 November 2026.  
**Review type:** source-first analytical review within the same model family; not external certification.

## 1. Exact artifact and disposition

**Verified within the stated hypotheses. No mathematical correction remains required.**

The final manuscript reviewed is conditional-transfer.md, **17,268 bytes**, 339 lines, SHA256 **d3476bbc8c59ea11b1f4d8e664051edabac54407ccfa3b845c5636ddae485441**, locally computed Git blob **bdf17bdbb2024c9398245bde487dec34d803e5e4**. It was hashed before its final full read and preserved unchanged in sources/conditional-transfer-reviewed-final.md.

The initial complete read concerned 17,181 bytes, SHA256 **d3da00c3088683a39b76ad143f36c446c01c17af39b98579519103093e1a4191**, blob **41d7e9424ea4b12e2c35f4b3d8c6c24868ae0c3f**. I requested one minor abstract-domain clarification in §4: explicitly require $a>0$, $K_s\ge0$, and either exclude a vacuum-only Hilbert space or define its full gap separately. The author added the nonzero-vacuum-complement condition and the two parameter conditions in one sentence. An exact text diff confirms that this was the only change; the entire resulting manuscript was then reread.

The clarification addresses the otherwise undefined $E_1$ in a one-dimensional Hilbert space allowed by the initial wording. It does not repair an error in the nontrivial spectral argument. No manuscript edit was performed by this reviewer.

The principal claims pass:

| Claim | Disposition and reason |
|---|---|
| Common-reference TV error gives $\|C_0\|\le\sqrt{\min(1,2\epsilon)}$ | Verified; posterior mixtures give the same reference distance, and positive spectral oscillation gives the $L^2$ bound |
| Common two-sided density bound gives $\|C_0\|\le\epsilon$ | Verified; both forward and reverse row diameters are at most $\epsilon$ |
| Both constants are sharp | Verified; exact finite probability examples attain the bounds in their stated ranges |
| The next-slice exterior permits a one-step transfer bound | Verified; tower property and reversibility apply directly |
| Graph and score removal preserves a whole low spectral cluster | Verified; exact orthogonality and the projection-angle identity give the min–max estimate with multiplicity |
| Energy counts and retained-gap test | Verified at the fixed time and under $\eta_\Lambda\le1/2$ |
| Graph error is generally absolute, not relative | Verified by the four-state construction, including its injective extension |
| Fractional powers of the injective extension remain Markov | Verified from the explicit kernel for every real positive time |
| A positive interacting retained gap has been established | Not claimed and not established; this remains the missing input |

The closing statement about two completed internal reviews was identified by the author as prospective bookkeeping. This report supplies one completed review of the exact final bytes; it does not independently certify completion of the other review.

## 2. Sources and what was actually checked

Four pinned prerequisites were freshly retrieved through GitHub, saved exactly, hashed against their Git blobs, and read completely:

- **A4 criterion:** GRAPH_CONDITIONAL_TRANSFER.md at c85cb26051e63abd1552a738bb1ac7d2f1721811.
- **G4 graph:** thin-graphs/graph.md at 2e631d31df57a6b21ef0ac5afe327b3ccee07601.
- **G4 combination:** thin-graphs/directors.md at the same commit.
- **B4 score theorem:** joint-score-threshold.md at f23da31a84331b387f042dce5cc876953b1f0b8e.

A4 explicitly assumes that the exterior contains the next physical slice and that the observation is the complete joint graph algebra. Thus the new tower bound does not require an unstated strengthening of that source. G4's graph file already uses the same one-step tower argument, as the new manuscript accurately acknowledges.

G4's combination file explicitly requires graph inclusion in the same induced-coarse isometry used by B4's score theorem. Its existing deficit comparison is the source of the joint-removal estimate; the new manuscript reproduces the geometric argument and derives its energy, count and gap consequences.

The score theorem's application is specifically the stated isotropic four-dimensional $SU(2)$ regime, spatial side divisible by four and sufficiently large, sufficiently large coupling, fixed polynomial degree, actual induced coarse marginal, and the threshold projection. Its cost has order $O_D((1+\beta)^6/\theta)$. The new manuscript preserves these qualifications.

This review independently rederives the abstract conditional and operator arguments. It does not repeat every foundational Wilson estimate linked by the four prerequisite texts. In particular, the one-link group Fourier bound, actual Wilson score Gram estimates, transfer construction and geometric selection proofs remain the declared source-specific inputs. No new primary-paper reading of the linked classical comparison theorem is claimed; the row-diameter facts needed here are proved directly below.

## 3. The positive spectral oscillation lemma and null sets

Let $C:L^2(p)\to L^2(\pi)$ be the conditional expectation channel and $K=C^*C$. The posterior representation is
$$
K(z,dz')=\int q_\xi(dz')\,B(z,d\xi),
$$
where $B$ is the conditional law of the exterior given $Z=z$. This is a stationary Markov kernel for $p$, and $K$ is positive self-adjoint as an operator.

The essential row formulation is legitimate. If $E_*$ is a full $\pi$-measure set of exterior rows on which a given uniform bound holds, then
$$
\int B(z,E_*)\,p(dz)=\pi(E_*)=1.
$$
Consequently $B(z,E_*)=1$ for $p$-almost every $z$. Posterior mixtures do not charge an exceptional exterior set on the relevant full set of $z$. Stationarity likewise ensures that iterates of $K$ avoid exceptional $p$-null sets. Taking a countable intersection over the iterations suffices for the spectral proof.

For a bounded real $f$,
$$
\operatorname{osc}(Kf)\le\alpha(K)\operatorname{osc}(f).
$$
If $pf=0$, stationarity preserves its mean, so the essential supremum of the absolute value is at most the oscillation. Therefore $\alpha(K)\le b\le1$ gives
$$
\|K^nf\|_\infty\le b^n\operatorname{osc}(f),
$$
$$
0\le\langle f,K^nf\rangle
\le\|f\|_1\operatorname{osc}(f)b^n.
$$
By positivity, the spectral measure is supported in $[0,1]$. If it had positive mass in $(b,1]$, some interval $[b+\delta,1]$ would have positive mass, contradicting the displayed estimate as $n$ grows. Thus every bounded centered real vector has spectral support in $[0,b]$. Density and complexification give
$$
\|K|_{1^\perp}\|\le b,\qquad \|C_0\|^2\le b.
$$
At $b=0$, positivity and the $n=1$ estimate imply the same conclusion. At $b=1$ the result reduces to contraction. Neither a pointwise bound on the input function nor absolute continuity of the conditional laws is needed.

For composition, one can state the signed-measure argument without any factor-of-two ambiguity. A zero-mass signed measure $\sigma$ has Jordan masses $\sigma^+(X)=\sigma^-(X)=t$, and can be written $t(\mu-\rho)$. With the manuscript's convention $\operatorname{TV}(\mu,\rho)=\sup_A|\mu(A)-\rho(A)|$, applying a kernel of row diameter $\alpha$ gives total Jordan mass at most $\alpha t$. Applying this to the difference between two rows proves
$$
\alpha(L_1L_2)\le\alpha(L_1)\alpha(L_2).
$$
In the posterior/forward application, the necessary full sets are compatible because the intermediate marginals are $\pi$ and $p$. No unjustified supremum over exceptional rows is introduced.

## 4. Sharp common-reference TV bound

If $\operatorname{TV}(q_\xi,\lambda)\le\epsilon$ on a full exterior set, each relevant posterior mixture is also within $\epsilon$ of the same $\lambda$. Thus
$$
\alpha(K)\le\min(1,2\epsilon),
$$
and the preceding lemma gives
$$
\|C_0\|\le\sqrt{\min(1,2\epsilon)}.
$$
The comparison uses the fixed reference directly; first replacing it by the marginal and then estimating a symmetric signed kernel would lose a constant.

For the sharp example with $0<\epsilon\le1/2$,
$$
q_\pm=(1-2\epsilon)\delta_0+2\epsilon\delta_\pm,\quad
p=\lambda=(1-2\epsilon)\delta_0+\epsilon\delta_++\epsilon\delta_-,
$$
one has $\operatorname{TV}(q_\pm,p)=\epsilon$. The function
$$
f=\frac{\mathbf1_{\{+\}}-\mathbf1_{\{-\}}}{\sqrt{2\epsilon}}
$$
has $pf=0$, $\|f\|_{L^2(p)}=1$, and $Cf=\sqrt{2\epsilon}\,\xi$. This attains the claimed norm. The growing magnitude on rare inputs is allowed because the theorem is over all of $L^2(p)$.

At $\epsilon=0$, every conditional law equals the reference, so the centered channel vanishes. At $\epsilon=1/2$, the common atom disappears harmlessly as a null point and the norm is one. For any error allowance $\epsilon>1/2$, the same endpoint construction satisfies the weaker hypothesis and attains the cap one. The statement of sharpness therefore covers the full TV range.

This sharpness concerns the abstract conditional expectation problem. The separate four-state construction demonstrates approximation of the same constant by injective positive reversible Markov examples; exact attainment by such a strictly positive irreducible model is not needed for the abstract claim.

## 5. Sharp density bound and the posterior tilt

Suppose $r_\xi=dq_\xi/d\lambda$ lies in $[1-\epsilon,1+\epsilon]$, with $0\le\epsilon<1$. The forward channel has
$$
\alpha(q)\le\frac12\int 2\epsilon\,d\lambda=\epsilon.
$$

A jointly measurable version of the densities can be chosen on the standard Borel spaces. Fubini provides a full $\lambda$-measure set of $z$ on which $r_\xi(z)\in[1-\epsilon,1+\epsilon]$ for $\pi$-almost every $\xi$. Because $\bar r(z)=\int r_\xi(z)\pi(d\xi)\ge1-\epsilon>0$, this set is also full for $p$, and each posterior there is equivalent to $\pi$.

For two such $z,z'$, the posterior
$$
B(z,d\xi)=\frac{r_\xi(z)}{\bar r(z)}\pi(d\xi)
$$
is a normalized tilt of $B(z',d\xi)$ by $g(\xi)=r_\xi(z)/r_\xi(z')$. On a full common set,
$$
R^{-1}\le g\le R,\qquad R=\frac{1+\epsilon}{1-\epsilon}.
$$
The denominator $\bar r$ is exactly the normalizing factor for the tilt and is not omitted.

For a base probability and $g\in[m,M]$, let $a=\mathbb E g$. The TV distance to its normalized tilt is
$$
\frac{\mathbb E(g-a)_+}{a}.
$$
Convexity of the positive part and its chord on $[m,M]$ imply
$$
\mathbb E(g-a)_+\le\frac{(M-a)(a-m)}{M-m}.
$$
After dividing by $a$, the maximum is attained at $a=\sqrt{mM}$ and equals
$$
\frac{\sqrt M-\sqrt m}{\sqrt M+\sqrt m}.
$$
For equal endpoints the distance is zero; the formula extends continuously. Substituting $m=R^{-1}$, $M=R$ gives $\alpha(B)\le\epsilon$. Therefore
$$
\alpha(K)=\alpha(Bq)\le\epsilon^2,\qquad
\|C_0\|\le\epsilon.
$$

The sign model $r_\xi(z)=1+\epsilon\xi z$, with uniform reference signs, has unchanged uniform marginals and $Cz=\epsilon\xi$, so equality holds. Its associated two-state reversible Markov operator has eigenvalues $1,\epsilon$ and is positive. The $\epsilon=0$ endpoint is valid; the proof deliberately excludes $\epsilon=1$, where a uniform positive lower density and posterior equivalence would be lost.

This check rules out the principal suspected flaw: the reverse-channel normalization does not degrade the constant to $\epsilon/(1-\epsilon)$ or $\epsilon/\sqrt{1-\epsilon}$. The normalized-tilt estimate handles it sharply.

## 6. The one-step tower bound and source response

For $f\in L^2(p)$ centered, reversibility identifies the conditional expectation in the reverse time direction with the same slice operator:
$$
U(f\circ Z)(X_1)
=\mathbb E[f(Z(X_0))\mid X_1].
$$
Since $X_1$ is measurable with respect to the stated exterior,
$$
\mathbb E[f(Z(X_0))\mid X_1]
=\mathbb E[Cf\mid X_1].
$$
Contraction of conditional expectation proves $\|UG\|\le\|C_0\|$. Contraction of $U$ then gives
$$
\|U^kG\|\le\|UG\|\le g,\qquad k\ge1.
$$
No lag-divergence assumption appears. A4's source already has the required exterior; G4's source already used this argument. The manuscript accurately distinguishes the improved abstract constants from prior use of the tower property.

For $U=e^{-aH}$, the inverse of $U$ is bounded by $e^{a\Lambda}$ on the spectral subspace $H\le\Lambda$, yielding
$$
\|\mathbf1_{[0,\Lambda]}(H)G\|\le e^{a\Lambda}g.
$$
For integer $k\ge2$,
$$
|\langle f,U^kf\rangle|
=|\langle Uf,U^{k-2}Uf\rangle|
\le\|Uf\|^2\le g^2\|f\|^2.
$$
The latter inequality itself needs self-adjoint contraction, not positivity. Positivity and the exponential representation are needed for the indicated physical-energy interpretation, as the text distinguishes.

For a normalized nonnegative density $w$, $\|w-1\|_2^2=M-1$. Centering and preservation of the mean give
$$
|\langle w,U^kf\rangle|
=|\langle w-1,U^kf\rangle|
\le\sqrt{M-1}\,g
$$
for a centered unit graph vector. The necessary cost $M\ge1+d^2/g^2$ is correct when $g>0$, with zero response at $g=0$. No optimizer or sufficient source construction is claimed.

The product-edge substitution is also properly conditional. For an actual conditional product law with $m$ edges,
$$
(1-\epsilon_{\rm edge})^m\le r_{\rm joint}\le(1+\epsilon_{\rm edge})^m.
$$
The binomial identity with nonnegative even terms gives a joint two-sided bound with $\epsilon_{\rm joint}=(1+\epsilon_{\rm edge})^m-1$, when this is below one. Separate marginals do not imply this product law. The manuscript explicitly preserves that restriction and the potentially better G4 Hellinger bound for growing edge count.

## 7. Simultaneous deletion and multiplicity

Under the final §4 assumptions, $P=S+G$ is an orthogonal projection because $SG=0$ and hence $GS=0$. Also $P\Omega=0$, so $R\Omega=\Omega$ and the excited comparison remains in $\Omega^\perp$. This centering is necessary: deleting the constant graph component would invalidate the vacuum-based comparison.

For the first $j$ excited eigenspace $F_j$, including an arbitrary choice inside a repeated eigenvalue,
$$
\|SF_j\|^2\le K_s(1-x_j).
$$
The graph estimate uses self-adjointness and invertibility on this finite-dimensional eigenspace:
$$
GF_j=GU\,U^{-1}F_j,\qquad
\|GF_j\|\le g/x_j.
$$
Thus $\|PF_j\|^2\le\eta_j$ with
$$
\eta_j=K_s(1-x_j)+g^2/x_j^2.
$$

For unit $u\in F_j$ and $q=\|Pu\|^2<1$,
$$
\langle u,F_jPu\rangle=q,\qquad \|F_jPu\|^2\ge q^2.
$$
Hence
$$
\left\|(I-F_j)\frac{Ru}{\|Ru\|}\right\|^2
=\frac{q-\|F_jPu\|^2}{1-q}\le q\le\eta_j.
$$
This is the exact improvement over the weaker ceiling $q/(1-q)$. Every vector in $RF_j$ arises from some $u\in F_j$, and $\eta_j<1$ makes $R|_{F_j}$ injective. The trial space therefore has dimension $j$.

The projection $F_j$ reduces $U$ even if its boundary splits a degenerate cluster, since $U$ is scalar on that cluster. Positivity of $U^k$ and the outside-mass bound give a Rayleigh quotient at least $x_j^k(1-\eta_j)$ on all of $RF_j$. Min–max and restriction yield
$$
x_j^k(1-\eta_j)\le\lambda_j^R(t)\le x_j^k.
$$
This proves the complete cluster comparison with multiplicities, not just separate eigenvector tests. No commutation of $S$ or $G$ with $U$ is used.

Taking logarithms gives the stated energy inequality. The deficit inequality follows from
$$
k x^k(1-x)\le1-x^k
$$
and has graph error $(1-d_j)g^2/x_j^2$, which is absolute. Setting $g=0$ recovers the score-only relative comparison. Setting $K_s=0$ gives $S=0$ and the graph-only formula. If both vanish, nothing is removed because injectivity makes $UG=0$ imply $G=0$.

The condition $\eta_j<1$ is needed for the injection statement. The manuscript does not claim the same conclusion at $\eta_j=1$.

## 8. Counts, gap bound and physical scaling

For $E_j\le\Lambda$,
$$
\eta_j\le\eta_\Lambda
=K_s(1-e^{-a\Lambda})+g^2e^{2a\Lambda}.
$$
If $\eta_\Lambda\le1/2$, then
$$
E_j^R(t)-E_j
\le\frac{2\eta_j}{t}
\le\frac{2K_s}{k}E_j+\frac{2g^2e^{2a\Lambda}}t.
$$
This gives $E_j\le E_j^R(t)\le cE_j+b$. Compactness makes every bounded-energy excited count finite. For each full energy at most $L\le\Lambda$, the same-index compressed energy exists and is at most $cL+b$. Thus
$$
N_R(cL+b)\ge N(L),\qquad N_R(s)\le N(s),
$$
with multiplicities retained. Interpret both counts with the same endpoint convention, for example energies at most the displayed threshold.

For $\Delta=E_1$, either $\Delta\le\Lambda$ and the first-index energy bound applies, or $\Delta>\Lambda$. These two cases give
$$
\Delta\ge
\max\left(0,\min\left\{\Lambda,\frac{\Delta_R-b}{c}\right\}\right).
$$
If the retained centered space is empty, the given $\Delta_R=+\infty$ convention is consistent: the small-$\eta_\Lambda$ hypothesis would force a retained eigenvalue whenever the original gap were at most $\Lambda$, so in the empty case the original gap must exceed $\Lambda$.

At fixed positive time $t=ak$, if $K_s/k\to0$ and $g\to0$, then
$$
K_s(1-e^{-a\Lambda})\le t\Lambda\,K_s/k\to0.
$$
Also $a=t/k\le t$, so $g^2e^{2a\Lambda}\to0$ without needing an extra exponential-control assumption. Consequently the small-$\eta_\Lambda$ condition holds eventually, $c\to1$, and $b\to0$. Choosing $\Lambda=m>0$ proves the claimed sufficient transfer from $\Delta_R\ge m$ to $\liminf\Delta\ge m$.

For the actual source regime, fixed $\theta>0$ and $\beta=O(\log(1/a))$ give
$$
K_s/k=O_D\!\left(a(1+\log(1/a))^6/\theta\right)\to0
$$
at fixed physical time. A fixed physical graph with finitely many positive-length edges has selected-link number of order $1/a$, and the source's uniform exponential conditional estimate gives $g\to0$. These inputs must concern the same aligned coarse observation isometry $J$:
$$
S\le I-JJ^*,\qquad G\le JJ^*.
$$
Different coarse embeddings would not establish orthogonality.

The retained-gap criterion is a sufficient reduction, not a proof of the missing lower bound. The fixed-time compression is not asserted to form a semigroup. No identification between cutoff Hilbert spaces, construction of a continuum theory or infinite-volume gap transfer follows from this finite-regulator comparison.

## 9. Exact four-state counterexample and continuous Markov powers

Let the four states carry masses $(1-2e)/2,e,(1-2e)/2,e$ as in the manuscript, with $0<e<1/2$. The sign $\xi$ is centered and unit. The operator
$$
U=\Pi_\nu+\ell|\xi\rangle\langle\xi|,\qquad0<\ell<1,
$$
has positive transition density $1+\ell\xi\xi'$, row mass one, detailed balance, and spectrum $1,\ell,0,0$.

Conditioning on the complete next state gives
$$
q_{\xi'}^{\,U}=p+\ell(q_{\xi'}-p),
\qquad
\operatorname{TV}(q_{\xi'}^{\,U},p)=\ell e.
$$
The centered graph projection has dimension two and
$$
G\xi=\mathbf1_{\{Z=+\}}-\mathbf1_{\{Z=-\}},
\qquad\|G\xi\|^2=2e.
$$
Thus, on centered vectors,
$$
U^kG=\ell^k|\xi\rangle\langle G\xi|,
\qquad\|U^kG\|=\ell^k\sqrt{2e}.
$$
For every $k>1$ this exceeds $\|UG\|^k=\ell^k(2e)^{k/2}$. The graph range is not invariant under $U$.

The retained centered space is one-dimensional. The fraction of $\xi$ lying in it is $1-2e$, so its compressed eigenvalue is $\ell^k(1-2e)$. The added deficit is $2e\ell^k$. This is much larger than the original deficit when $1-\ell\ll e$ at fixed $k$, despite the vanishing uniform conditional TV error.

For the injective extension,
$$
U_\zeta=\zeta I+(1-\zeta)U,\qquad
\vartheta=\zeta+(1-\zeta)\ell,\qquad0<\zeta<1,
$$
the centered spectral decomposition is
$$
U_\zeta=\zeta I+(\vartheta-\zeta)|\xi\rangle\langle\xi|.
$$
Restricting $G U_\zeta^2G$ to the two graph directions gives largest eigenvalue
$$
2e\vartheta^2+(1-2e)\zeta^2.
$$
Compressing to the retained direction gives
$$
\lambda_1^R(k)=(1-2e)\vartheta^k+2e\zeta^k.
$$
These verify both formulas in (5.5). The conditional law is the mixture of the deterministic identity channel and the preceding $U$ channel, giving the valid TV ceiling $(1-\zeta)\ell e+\zeta$.

For every real $s>0$, the kernel of $U_\zeta^s$ is
$$
\zeta^s\frac{\mathbf1_{x=x'}}{\nu(x')}
+(1-\zeta^s)+(\vartheta^s-\zeta^s)\xi\xi'.
$$
For opposite signs its off-diagonal value is $1-\vartheta^s>0$. For equal signs it is
$$
1+\vartheta^s-2\zeta^s\ge1-\zeta^s>0,
$$
and diagonal entries have the additional positive identity term. Its row integral is one. Therefore the spectral powers are Markov for every positive real time. In finite dimension they are strongly continuous at zero; the self-adjoint operator $H=-\log U_\zeta$ is nonnegative, and $-H$ is its conservative reversible Markov generator. The abstract exponential representation is consequently genuine in this example.

As an explicit analytic family, take $e\downarrow0$,
$$
\ell=1-e^2,\qquad\zeta=e^2,\qquad
\vartheta=1-e^2+e^4.
$$
At a fixed positive integer $k$, the full deficit is asymptotic to $ke^2$, while the added compressed deficit is asymptotic to $2e$. Their ratio diverges. The conditional-TV ceiling is asymptotic to $e$ and $\|U_\zeta G\|^2$ is asymptotic to $2e$, approaching the sharp TV constant. Also
$$
\|U_\zeta^kG\|^2
=2e\vartheta^{2k}+(1-2e)\zeta^{2k},
$$
so a repeated $g^k$ contraction fails in the injective examples as well. These statements follow algebraically from the displayed eigenvalues; no diagonalization program or numerical limit was used.

This example is a finite auxiliary probability model. It refutes an abstract relative-graph-error implication; it is not a counterexample to any Wilson mass-gap claim.

## 10. Source identities, retained exceptions and execution limits

| Snapshot | Bytes | Full read lines | Git blob | SHA256 |
|---|---:|---|---|---|
| Initial root manuscript | 17181 | 1–339 | 41d7e9424ea4b12e2c35f4b3d8c6c24868ae0c3f | d3da00c3088683a39b76ad143f36c446c01c17af39b98579519103093e1a4191 |
| Final root manuscript | 17268 | 1–339 | bdf17bdbb2024c9398245bde487dec34d803e5e4 | d3476bbc8c59ea11b1f4d8e664051edabac54407ccfa3b845c5636ddae485441 |
| A4 graph criterion | 8219 | 1–175 | 3663390cb532ba5ec5cc5abe0a2121fb111fefac | d8eea427c5aae9638533b2348e97b3c85592fce5950f4c6f988d937e288cf3c2 |
| G4 graph theorem | 6983 | 1–34 | 6552ff799b89623f6d16dde2952a8121ba4e84c3 | f7bb8e7e7a1d472647521b2e42d624a698eb780ea9a72f0d301dc5a4c0ca3be3 |
| G4 combination | 4002 | 1–18 | 3efe94075cf7533346bfd1efc53b0d7b21f080a4 | 6eec2f821c34ed538de328b82932cde1646b0ab193692ff93888f0573eef3787 |
| B4 joint score theorem | 18638 | 1–308 | bd77bd3946c8b06b29e324c1e7d069da69a4ca36 | 58cfe8e32c1d2c03801569ac455843a97496a862ae9ec7d8722b078645f0a0cf |

The full repository paths, immutable commits, URLs, byte identities and analytical usage are in source-manifest.json. All six snapshot versions were read fully. No bounded-only prerequisite read is represented as complete.

G4's combination source contains an unrelated paragraph reporting an earlier numerical measurement. That paragraph was incidentally exposed during the full text read; its values were not recomputed, verified, quoted as evidence, or used in any disposition. No linked measurement file or replay script was opened.

No scientific program, control, array, numerical diagonalization, simulation, formal build or external-model research prompt was used. The only execution was source retrieval, text reads and snapshots, exact text diffing, report drafting, JSON parsing and file hashing. No external write occurred. The root manuscript and peer files were not edited by this reviewer.

The final technical disposition is a pass after the resolved minor parameter/domain clarification. All conditional-law and finite-regulator operator conclusions remain subject to their explicit hypotheses; the interacting retained-gap estimate remains open.
