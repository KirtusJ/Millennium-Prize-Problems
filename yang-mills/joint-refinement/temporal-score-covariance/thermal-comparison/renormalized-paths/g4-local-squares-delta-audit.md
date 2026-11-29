# B4 audit of G4's local-square manuscript delta

**Date:** 29 November 2026.
**Role:** Director B4, analytical line-transfer review lane.
**Exact G4 head:** `cd04294c0ba1143093df8ac24147e5aef044acfe`.
**Read scope:** only `local-squares/{wilson.md,maxwell.md,response.md,README.md}` at this head, after a directory inventory. This is an internal manuscript audit, with no scientific execution.

## Disposition

**No required mathematical correction was found in the bounded new analytical delta.** The new longest-segment argument resolves the transverse-path difficulty left open in the earlier first-line audit. It produces a local sum of contractible group squares whose mean response agrees with the original coherent Wilson observable in the original standardized units. The Maxwell \(1/32\) retention bound is also supported for its stated fixed-\(j\) regime. The response decomposition is exact and still leaves the interacting sign open. [Wilson proof][W] [Maxwell proof][M] [Response identity][S]

There are two additional conclusions:

- The **Wilson deletion bounds** extend to longer temporal placements whenever the source insertion uses no links on the chosen cut and the same geometry and original variance floor apply. Their constants are spatial; a fixed-\(j\) source-response estimate is not used.
- At **fixed positive wrapped physical time**, a separate all-frequency estimate shows that the Gaussian standardized gain of any disjoint restrictions of the original weights tends to zero. This includes the new local squares. The proof below does not infer this from decay of the original coherent band witness: spatial masks can mix lower-frequency induced means into a group amplitude.

| Claim | Check and result | Disposition |
|---|---|---|
| Longest-segment conditional contraction | A reduced tree path has at most five segments; excluding both endpoint perimeters leaves conditionally independent single-use adjoint factors | Verified within scope |
| Three-dimensional row bound | Tree distance dominates periodic graph distance; summing the exponential gives \(C(1+\beta)^3\) | Verified within scope |
| Fourier-tail deletion with original \(\sigma\) | Squared norms and exponent margins recomputed; \(R=(1+\beta)^{40}\) is sufficient | Verified within scope |
| Contractible cube representative | Common rotations cancel within precisely the stated groups; all intergroup tree distances are at least \(N-2R\) | Verified within scope |
| Maxwell \(1/32\) retained gain | Checked site/cell reflection centers, the antipodal correction, positivity of the heat factors, and relative tail error | Verified for fixed \(j\) |
| Exact signed-response decomposition | Completed-square identity and population minimizer checked; isotropic cancellation example recomputed | Verified within scope |
| Positive interacting standardized response | Alignment, residual change, and \(B/\sigma\) remain uncontrolled | Open |
| Fixed positive physical-time Gaussian gain for the local masks | All-frequency estimate below gives an upper bound \(C_\eta(\ell/N)^5\) | Vanishes under the stated additional separation hypotheses |

## 1. The new conditioning argument retains all endpoint dependence

Let \(Y_p=\operatorname{Ad}(T_v)\operatorname{Im}U_p\) for a measured \(12\) or \(13\) plaquette based at \(v\). The ordered coordinate paths form a tree on the chosen representatives: the periodic closing edges are absent from the tree. After the common prefix cancels, the path joining \(v,w\) has at most five straight segments and never repeats a geometric edge. If the first coordinates differ, these segments have directions \(-z,-y,\pm x,+y,+z\); equal first coordinates shorten the list. [W]

Choose a longest segment and remove from its selected random links any geometric edge on either endpoint plaquette perimeter. At most eight links are removed. Condition on every other link. The endpoint curvature vectors are then fixed, as are all unselected transport factors. Each selected link occurs exactly once in the remaining adjoint word.

No elementary Wilson plaquette contains two selected collinear links: its parallel edges differ transversely. Thus the selected conditional laws factor, even if the chosen segment contains holes after perimeter exclusions. The condition that the source uses no links on this cut makes the source weight measurable in this exterior, so the same one-link kernels apply under \(\mu\) and \(\nu=G\mu/\mu G\). This does not make their exterior laws equal.

The previously checked one-link bound gives norm at most
\(\kappa=6\beta/(4+6\beta)\) for each adjoint mean. Inverse traversals transpose that mean and preserve its norm. Hence
\[
 |\rho(Y_p\cdot Y_{p'})|
 \le\kappa^{\max(0,d_T(v,w)/5-8)}
 \le C\exp[-c\,d_T(v,w)/(1+\beta)]
\]
for \(\rho=\mu,\nu\), uniformly in all remaining links. The endpoint exclusion is the mechanism that prevents an illicit endpoint factorization. There is no assumption that a bent path itself factors.

Tree distance is at least periodic nearest-neighbor distance. The three signed-coordinate geometric sums and the two face orientations therefore give row and column sums \(C(1+\beta)^3\). For every real deterministic weight mask,
\[
 \rho\left|\sqrt\beta\sum_p a_pY_p\right|^2
 \le C\beta(1+\beta)^3\sum_p a_p^2.
\]
The passage uses the absolute pair bound and \(2|a_pa_{p'}|\le a_p^2+a_{p'}^2\). It does not assert a pointwise exponential bound on the transported fields.

## 2. Tail removal and the contractible groups

The one-dimensional sharp-band kernel bounds give squared norm \(O(\ell)\) for an ordinary filtered source profile and \(O(1/\ell)\) for its differentiated profile. Beyond \(R\gg\ell\), the corresponding squared tails are \(O(\ell^2/R)\) and \(O(1/R)\). With the source factor \(2/\ell\), each curl coefficient has two ordinary factors and one differentiated factor. Consequently
\[
 \sum_p q_p^2\le C/\ell,\qquad
 \sum_{\operatorname{base}(p)\notin W^3}q_p^2\le C/R,
 \quad
 W=[0,R]\cup[N-R,N-1].
\]
These estimates include the sharp spectral edges. [W]

The row bound controls the full and discarded second moments by
\(C\beta(1+\beta)^3/\ell\) and \(C\beta(1+\beta)^3/R\). Cauchy–Schwarz on the retained/tail cross, followed by the **original**
\[
 \sigma\ge c\beta(1+\beta)^{-16}\ell^{-4},
\]
gives
\[
 C(1+\beta)^{19}
 \left(\ell^{7/2}R^{-1/2}+\ell^4/R\right).
\]
For \(R=\lceil(1+\beta)^{40}\rceil\) and \(\ell\le\beta^{1/64}\), the two maximal powers in \(\beta\) are
\[
 19+\frac7{128}-20=-\frac{121}{128},
 \qquad
 19+\frac4{64}-40=-\frac{335}{16}.
\]
Both vanish. The original variance floor is a previously audited dependency; this new proof does not replace the denominator.

The retained groups have exactly the needed common-prefix property:

1. For high \(z\), fix \(x,y\). The original \(x,y\) prefix and complete \(z\)-cycle are common, leaving a backward short \(z\)-path from \((x,y,0)\).
2. For low \(z\) and high \(y\), fix \(x\). The original \(x\) prefix and complete \(y\)-cycle are common, leaving backward \(y\) followed by forward \(z\).
3. For low \(y,z\), retain two groups according to the side of \(x\). The high-\(x\) group has one common full \(x\)-cycle, and both groups use short first segments.

Each common left adjoint cancels **pointwise in its own group norm**. The number of groups can grow; different high-\(z\) roots do not need to be aligned.

The remaining path and endpoint plaquette links fit in the signed cube \([-R-1,R+1]^3\), which embeds contractibly for large \(N\). Plaquettes crossing the representative seam become ordinary plaquettes crossing coordinate zero in this signed cube.

For distinct groups, the original tree path has length at least \(N-2R\). For example, two high-\(z\) branches at different \(x,y\) must return to \(z=0\); high and low \(z\) on one branch differ by at least \(N-2R\). The same argument applies to high \(y\), and finally to the two \(x\) groups. Thus the total omitted intergroup pair mean is at most
\[
 C\beta\Big(\sum_p|q_p|\Big)^2
       e^{-c(N-2R)/(1+\beta)}.
\]
Using \((\sum|q_p|)^2\le CN^3/\ell\), its standardized bound is
\[
 C(1+\beta)^{16}N^3\ell^3
       e^{-c(N-2R)/(1+\beta)}=o(1).
\]
This handles the growing number of groups without a missing multiplicity factor. It proves the mean replacement for both the original coherent square \(F\) and the two-square observable \(S_2\).

All exterior links remain integrated. Locality of the resulting random variable does not identify its marginal with a fixed-wall or Gaussian law.

## 3. The \(1/32\) Maxwell bound

In the three-colour Gaussian comparison, a fixed source direction shifts the mean of each masked cut vector by \(b_Cu\) without changing its covariance. The gain of the sum of group squares is therefore
\[
 \sum_C b_C^2,
\]
also after averaging the shared direction. The denominator throughout is the original coherent Gaussian standard deviation \(\sigma_G=\sqrt6\,v\). [M]

The response density has the separated heat-kernel representation
\[
 \sum_{j=2,3}q_j\,\delta_jM,\qquad
 M=\int_0^\infty [K_\tau(k)-K_\tau(k+1)]
                   H_\tau^{\otimes3}S\,d\tau .
\]
For \(0\le k<P/2\), the temporal difference is nonnegative. The finite-dimensional evolution for the radial first differences has nonnegative off-diagonal entries, which proves preservation of cyclic unimodality. The same argument applies to the transverse sine source.

The two transverse reflection calculations require their different centers:

- **Ordinary factor:** \(h=(Df)(H_\tau f)\) is even about the site \(c=\ell/2\). For \(J=[0,s-1]\), \(s=(N+\ell)/2\),
  \[
   2\sum_Jh-\sum_{\rm cycle}h
   =\sum_{y=0}^{\ell}h(y)-h(s).
  \]
  The reconstructed \(Df\) is nonnegative on the source support. Its centered spectral coefficients are positive, so \(|Df(s)|\le Df(c)\). Unimodality gives \(H_\tau f(s)\le H_\tau f(c)\). The central source term covers the possible antipodal loss.

- **Differentiated factor:** \(h=(\delta Df)(\delta H_\tau f)\) is even about the cell center \((\ell-1)/2\). There is no fixed antipodal integer cell:
  \[
   2\sum_Jh-\sum_{\rm cycle}h
   =\sum_{y=0}^{\ell-1}h(y)\ge0.
  \]
  On these source cells both factors have the sign of \(y+\tfrac12-c\). The Fourier cosine difference and unimodality establish those signs.

Each full one-dimensional inner product is nonnegative by the common Fourier diagonalization. Separability therefore makes the forward transverse quadrant retain at least \(b/4\), after summing all \(x\) and integrating the nonnegative temporal heat weight.

Intersecting with \(W^3\) leaves the two bulk groups. The removed overlap is bounded by
\[
 \|q_{\rm tail}\|_2\,\|h_{\rm cut}\|_2
 \le C R^{-1/2}\sqrt\ell.
\]
The second factor follows from the contraction of the orthogonal exact-curl projection applied to the outward sheet, whose norm is \(\|S\|_2=\sqrt\ell\). The exact sheet has no spatial component on the distinct cut.

At fixed \(j\), \(b\asymp_j\ell^{-1}\), so this error divided by \(b\) is at most \(C_j\sqrt{\ell^3/R}\to0\). The two bulk amplitudes thus sum to at least \(b/4-o(b)\), and
\[
 b_L^2+b_H^2\ge\frac12(b_L+b_H)^2
 \ge b^2/32-o(b^2).
\]
Every other group contributes a nonnegative squared amplitude. This establishes the stated \(1/32\), with its original normalization.

**Time-scale boundary:** the relative error uses the fixed-\(j\) lower bound on \(b\). It is not uniform as \(j\to\infty\). Also, decay of the coherent band amplitude alone would not give an upper bound on the masked gains: multiplication by a spatial mask changes their spectral content.

## 4. New all-frequency bound for masked Gaussian gains at positive physical time

The following separate bound directly handles those masks.

Assume \(N/\ell\to\infty\), let \(0\le k\le P-1\), and define
\[
 \delta_P(k)=\min\{k,P-k-1\}.
\]
Suppose for a fixed \(\eta>0\) that
\[
 \delta_P(k)\ge\eta N.
\]
This includes \(k\ge\eta N\), \(P\ge4k+2\). It expresses separation from both time slices in the exact Green-function difference and rules out a near-source wraparound.

Let \(h_j=\delta_jM\), \(j=2,3\), be the **full, unbanded induced mean curvature**. For principal momenta \(p=2\pi n/N\), its exact Fourier norm is
\[
 \|h\|_2^2
 =N^{-3}\sum_{p\ne0}
 |\widehat S(p)|^2\lambda_\perp(p)
 |g_p(k)-g_p(k+1)|^2.
 \tag{A}
\]
The zero spatial momentum has zero curl and is absent. The identity follows from the inspected heat representation and the original scalar Green convention
\(2(\cosh\omega_p-1)=\lambda(p)\).

Across the entire Brillouin zone,
\[
 |\widehat S(p)|\le\|S\|_1\le C\ell^2,\qquad
 \lambda_\perp(p)\le |p|^2,\qquad
 \omega_p\ge c_0|p|.
\]
The last estimate follows from the elementary sine bounds on principal coordinates and boundedness of the dispersion interval; it is not restricted to the original band.

The exact temporal difference is
\[
 g_p(k)-g_p(k+1)
 =
 \frac{e^{-\omega_p}}{1+e^{-\omega_p}}
 \frac{e^{-\omega_pk}-e^{-\omega_p(P-k-1)}}
      {1-e^{-\omega_pP}}.
\]
Because \(P\ge2\delta_P(k)+1\ge2\eta N+1\), every nonzero momentum satisfies \(\omega_pP\ge c\eta\). Therefore
\[
 |g_p(k)-g_p(k+1)|
 \le C_\eta e^{-\omega_p\delta_P(k)}
 \le C_\eta e^{-c\eta|n|}.
\]
Substitution into (A), using the convergent three-dimensional sum
\(\sum_{n\ne0}|n|^2e^{-c\eta|n|}<\infty\), gives
\[
 \boxed{\|h\|_2^2\le C_\eta\ell^4/N^5.}
 \tag{B}
\]

Now let \(m_C(\xi)\) be any deterministic real family of masks on the two measured plaquette orientations, satisfying
\[
 \sum_C|m_C(\xi)|^2\le1
 \quad\text{at every plaquette }\xi.
\]
Arbitrary disjoint restrictions of the original \(q\) satisfy this condition. It also permits omissions and bounded signed masks. Define
\[
 b_C=\sum_\xi q_\xi\,m_C(\xi)\,h_\xi .
\]
Cauchy–Schwarz yields
\[
 \sum_C b_C^2
 \le \|q\|_2^2\sum_C\|m_Ch\|_2^2
 \le \|q\|_2^2\|h\|_2^2
 \le C_\eta\ell^3/N^5,
 \tag{C}
\]
where \(\|q\|_2^2\le C/\ell\) is the original band's norm estimate.

The original Gaussian coherent variance has \(v\ge c\ell^{-2}\): on that band, the source Fourier amplitude is bounded below by \(c\ell^2\), the two Laplacian factors are of order \(\ell^{-2}\), there are order \((N/\ell)^3\) modes, and \(g_p(0)\ge c\ell\). Hence
\[
 \boxed{
 \frac{\sum_C b_C^2}{\sqrt6\,v}
 \le C_\eta\left(\frac{\ell}{N}\right)^5
 \longrightarrow0.}
 \tag{D}
\]

This applies in particular to every radius choice and every deterministic group partition used by the new Gaussian local-square observable. The number of groups may grow. The proof uses the **full induced mean** in (A), so no assumption about preservation of the band's spectral support under masking is involved.

For \(a_NN=L\), a minimum wrapped physical separation bounded below by \(\tau>0\) gives \(\delta_P(k)/N\ge\eta>0\) eventually. The stipulated logarithmic \(\ell\) then satisfies \(\ell/N\to0\). Thus this Gaussian family cannot retain a nonzero standardized mean gain at that positive physical time on the original scale.

This extends the earlier coherent-witness diagnostic to the broader masked family, with a polynomial bound. It is compatible with the fixed-\(j\) \(1/32\) proposition, whose physical time tends to zero. It gives no interacting Wilson upper bound and no upper bound on the full reflection ratio.

## 5. Uniform temporal placement of the Wilson deletion theorem

The Wilson pair, row, Fourier-tail and intergroup estimates contain no \(k,j,m,P\) constant. Once \(G\) is measurable outside all potentially selected links on the cut, the normalized tilted law shares the required conditional kernels. The original variance floor is period independent under its nondegeneracy hypotheses.

Consequently the same cube-deletion proof applies to sequences with positive physical source-to-cut separation, including \(k\asymp N\), provided the full source geometry is well embedded and uses no cut links. Its stochastic marginal can still be changed by the source.

This extension concerns the error in replacing \(F\) or \(S_2\) by \(S_{\rm loc}\). It supplies neither a positive nor a negative interacting response. At fixed positive physical time the new Gaussian upper bound (D) is a separate calibration result, not an interacting consequence.

## 6. Signed response and the remaining interacting task

In the joint colour/link law,
\[
 J_t=S_{\rm loc}-2tP+t^2B,\qquad
 B=b_L^2+b_H^2.
\]
For \(B>0\), taking \(t_*=\nu P/B\) gives exactly
\[
 \frac{(\nu-\mu)S_{\rm loc}}{\sigma}
 =
 \frac{(\nu P)^2}{B\sigma}
 +\frac{\nu J_{t_*}-\mu S_{\rm loc}}{\sigma}.
\]
The independent baseline direction gives \(\mu P=0\). The temporal connector puts the bulk vectors in the source frame and preserves their squared norms. No independence of that connector under the tilted law is required for the pointwise identity. [S]

The residual includes the other groups' energy change. It is not forced to be positive. The stated isotropic example checks exactly: with \(V_L=V_H=Xe\), \(b_L=b_H=1\), \(X\in\{1,2\}\) equally likely, and density \(1+h\,u\cdot e\),
\[
 \nu P=2h\,EX\,E(u\cdot e)^2=h,
\]
while integrating \(u\) leaves the link-like marginal unchanged. The two-square shift is zero, so the fitted positive contribution is cancelled exactly by the residual.

The sufficient conditions in the manuscript are correctly normalized: a fitted contribution at least \(2\epsilon\) and a residual at least \(-\epsilon\) imply a total at least \(\epsilon\). The Gaussian amplitude floor alone does not control the Wilson quantity \(B/\sigma\), alignment \(\nu P\), or residual change.

The smallest remaining interacting task is a bound on those exact quantities under the original released law at an explicitly chosen temporal scaling. The new local representation makes that task concrete; positivity of individual squares does not settle it.

## 7. Provenance and exclusions

All four pinned Markdown files were fully read. The directory inventory was acquired first. Printed empirical results and replay claims embedded in `response.md` and the README were visible but were not verified. No linked scientific script, measurement file, raw array, Lean source, check packet, mutation record, or `rotor-review.md` was opened.

The earlier one-link contraction, original variance floor and Maxwell Green/witness conventions were reused from the already completed exact-pin audit at `1facc627311d20fe516a64dafd2b7a2eb52f1d9f`; that audit and the path-instability review were left unchanged. They are prior mathematical dependencies, not represented as fresh reads at the new head.

The source bundle preserves the exact fetched texts. The companion scope manifest records their Git blob identities, independently checked content hashes, full read scopes, inventory and exclusions. External papers and controls linked by the new manuscripts were not opened. All mathematical checks here were analytical; source reads, artifact writing and byte hashing were bookkeeping only. This is same-model-family internal review, not external certification.


## 8. Exact-byte review of the standalone B4 physical-time theorem

After completing the G4 delta reconstruction, I read the full standalone root manuscript:

`/workspace/scratch/eb2486a1f4c4/millennium-b4/yang-mills/joint-refinement/temporal-score-covariance/thermal-comparison/renormalized-paths/maxwell-physical-time.md`

**Reviewed SHA-256:** `c2229b40d326640ee8174dbfaad23f2a2cbe754c0a9188d20fa1309bb1ea9929`.

**Disposition: verified within the stated Maxwell comparison scope; no required correction.** Its general wrapped condition \(\delta_P(k)\ge\eta N\) controls the temporal denominator at every nonzero spatial mode. The zero spatial mode is killed by the curl. The all-frequency estimate, source size, original-band variance lower bound, and deterministic square-sum mask extension agree with the derivation in Section 4 of this review. The masked gain is bounded directly, with no inference from the coherent amplitude and no group-count factor.

The manuscript keeps the original coherent Gaussian standard deviation and identifies the gain after the fixed-direction Gaussian mean shift, then averages the common source colour. It makes no interacting Wilson claim, no statement about the full reflection ratio, and no exclusion of differently scaled observables. This exact-byte review adds one explicitly authorized root manuscript to the four-file G4 delta scope; it does not modify the earlier reviews.

[W]: https://github.com/KirtusJ/Millennium-Prize-Problems/blob/cd04294c0ba1143093df8ac24147e5aef044acfe/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/exterior/line-transfer/local-squares/wilson.md
[M]: https://github.com/KirtusJ/Millennium-Prize-Problems/blob/cd04294c0ba1143093df8ac24147e5aef044acfe/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/exterior/line-transfer/local-squares/maxwell.md
[S]: https://github.com/KirtusJ/Millennium-Prize-Problems/blob/cd04294c0ba1143093df8ac24147e5aef044acfe/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/exterior/line-transfer/local-squares/response.md
[R]: https://github.com/KirtusJ/Millennium-Prize-Problems/blob/cd04294c0ba1143093df8ac24147e5aef044acfe/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/exterior/line-transfer/local-squares/README.md
