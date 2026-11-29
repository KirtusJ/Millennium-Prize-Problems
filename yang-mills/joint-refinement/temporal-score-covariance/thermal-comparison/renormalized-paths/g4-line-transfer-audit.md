# B4 audit: the released Wilson line at G4 PR59

**Audit date:** 29 November 2026.
**Director:** B4; analytical line-transfer child lane.
**G4 exact head:** `1facc627311d20fe516a64dafd2b7a2eb52f1d9f`.
**A4 comparison pin:** `2c4ed56cb42d3c6d476090738cd24bc37112f12b`.
**Scope:** original periodic four-dimensional SU(2) Wilson law, first-direction winding cross, original standardization, and first-coordinate truncation. This is a manuscript audit and an independent analytical derivation, with zero scientific code runs.

## Disposition

**No required mathematical correction was found in the new Wilson line proof.** Its conditional line integration retains the endpoint dependence that an unconditional loop argument would lose. The split-weight estimate and original variance floor suffice to delete the first winding cross in the *mean response*. The common rotation also cancels exactly within each high-group squared norm. The resulting observable is a sum of two squares, and its signed source response remains open. [G4-L1][G4-L1]

Two additional conclusions follow from the inspected formulas:

1. The isolated line and first-coordinate truncation bounds are uniform in temporal separation, provided the actual source insertion remains independent of the conditioned cut-root line and the temporal lattice is nondegenerate. Their constants do not depend on \(m\), \(j\), \(k\), or the temporal period \(P\). Thus this reduction can survive \(k\asymp N\); it is the surviving signed response that requires new physical-time estimates.
2. For the **original Maxwell band and original denominator**, the particular witness loses its signal when its minimum wrapped separation from the two time slices in the Green-function difference is large compared with \(\ell\). An explicit bound is derived below. This limits continuation of the fixed-\(j\) witness argument; it does not bound the full reflection ratio or prove any statement about an interacting Yang–Mills continuum limit.

| Claim and exact scope | Check | Disposition |
|---|---|---|
| Conditional product law for the cut-root line under both \(\mu\) and \(\nu\) | Each action plaquette contains at most one line link; \(G\) is exterior measurable in the specified geometry | Verified within scope |
| Endpoint dependence and \(\kappa^{y-x-1}\) | Reconstructed the directed pair and its two endpoint moments | Verified within scope |
| One-link adjoint contraction | Re-derived \(I_3/I_1\), the Bessel recurrence bound, and the \(6\beta\) staple ceiling | Verified within scope |
| Near-split Fourier suppression | Checked circular distances, the number of crossing pairs, and the sharp-band kernel estimates | Verified within scope |
| Original normalization and variance floor | Rechecked the four-link spin-one projection and polynomial small-ball comparison | Verified within scope |
| Common high-group rotation cancellation | Pointwise orthogonal invariance of a single group's squared norm | Verified within scope |
| First-coordinate truncation | Recomputed both tail powers after division by the original \(\sigma\) | Verified within scope |
| Positive net response of the surviving squares | No comparison or signed covariance estimate is supplied | Open |
| Fixed positive physical-time response of the same band witness | New Maxwell bound shows exponential loss for this witness when wrapped separation/\(\ell\to\infty\) | Obstruction to that extrapolation; interacting response open |

## 1. Exact object, conditional law, and endpoint insertions

Write
\[
 c=\mu G,\qquad \nu=G\mu/c,\qquad
 \sigma^2=\operatorname{Var}_{\mu}F,\qquad
 F=\beta\left|\sum_x \operatorname{Ad}(P_x)v_x\right|^2,
\]
where \(P_x=U_0\cdots U_{x-1}\), and \(U_x\) is the direction-1 edge at \((x,0,0)\) on the cut. The remaining direction-2 and direction-3 transports are included in \(v_x\). The original source is the principal-log-additive local one-face insertion, with its direction average retained. [G4-L1][G4-L1] [G4-VAR][G4-VAR]

Condition on every link except this root line, and include the auxiliary source direction in the exterior if it has not already been integrated. For a nondegenerate lattice, the two parallel direction-1 edges of an elementary plaquette differ in a transverse coordinate. They cannot both belong to this root line, including at the spatial seam. The conditional action is therefore a sum of separate one-link terms, and product Haar measure makes the \(U_x\) conditionally independent.

The actual source geometry matters. The source tree is on the source time slice. A changed direction-1 link has both transverse coordinates strictly inside the face, because the transverse profile vanishes at its rims. Even when the cut is the adjacent time slice, an affected temporal plaquette touches cut direction-1 links only at such interior transverse coordinates, not at \((x,0,0)\). Consequently \(G\) is measurable with respect to the line exterior, so the normalized tilted law has the **same conditional line kernel**, even though its exterior law differs. This is an exact conditioning statement, not an approximation or a claim that \(\mu\) and \(\nu\) share an exterior distribution. [G4-L1][G4-L1]

The statement must not silently include a cut coincident with the source time modulo \(P\): its source tree can then use root-line links. Likewise a collapsed temporal period could put the same edge twice into an action plaquette. The uniform extension in Section 5 retains the nonoverlap and nondegeneracy hypotheses explicitly.

Measured \(12\) and \(13\) plaquettes based in column \(x\) can contain \(U_x\), or its inverse, but no other root-line variable. The transverse frames use no line links. Thus \(v_x\) depends only on its own line variable and the exterior; quaternion inversion is linear in real coordinates, giving the stronger displayed affine form in the manuscript. Let
\[
 L_x=\sum_{p\text{ in column }x}|q_p|,\qquad |v_x|\le L_x.
\]
For \(x<y\), prefix cancellation gives
\[
 v_x^{\mathsf T}\operatorname{Ad}(U_x)\cdots
 \operatorname{Ad}(U_{y-1})v_y.
\]
Conditional independence yields
\[
 a_x^{\mathsf T}M_{x+1}\cdots M_{y-1}b_y,\qquad
 a_x=E[\operatorname{Ad}(U_x)^{\mathsf T}v_x\mid\mathrm{ext}],
 \quad b_y=E[v_y\mid\mathrm{ext}],
\]
with \(M_z=E[\operatorname{Ad}(U_z)\mid\mathrm{ext}]\).

There are exactly \(y-x-1\) isolated interior moments. The left endpoint cannot be split into independent means; the right endpoint also retains its own curvature dependence. The manuscript uses the correct moments. In particular the bound for adjacent columns has no contraction factor.

## 2. Positive density and the precise contraction it supplies

The one-link Wilson density is proportional to
\[
 \exp(t\,p\cdot U),\qquad 0\le t\le6\beta,
\]
since there are six incident staples in four dimensions and each has unit quaternion norm. Translating the pole to the identity gives a central density. Its adjoint mean is
\[
 E[\operatorname{Ad}(U)]=r(t)\operatorname{Ad}(p),
 \qquad r(t)=I_3(t)/I_1(t).
\]
The central scalar follows by averaging the adjoint character \(4\cos^2\theta-1\) with radial Haar weight \(\sin^2\theta\,d\theta\), then dividing by dimension three. [G4-L1][G4-L1]

The independently inspected primary Bessel identities are
\[
 I_1-I_3=\frac4t I_2,\qquad
 \frac{d}{dt}(t^{-2}I_2)=t^{-2}I_3.
\]
The integral representation of \(t^{-2}I_2\) has positive weight proportional to
\(e^{tz}(1-z^2)^{3/2}\) on \([-1,1]\). Hence \(I_3/I_2\) is the corresponding tilted mean of \(z\), lying in \([0,1)\) for \(t\ge0\). It follows that
\[
 0\le r(t)\le\frac{t}{4+t}\le
 \kappa=\frac{6\beta}{4+6\beta}<1.
\]
Continuity handles \(t=0\). [DLMF recurrence and derivative identities][NIST-REC] [DLMF integral representation][NIST-INT]

As \(|a_x|\le L_x\) and \(|b_y|\le L_y\),
\[
 \left|E\!\left[
 v_x^{\mathsf T}\operatorname{Ad}(U_x)\cdots
 \operatorname{Ad}(U_{y-1})v_y\mid\mathrm{ext}
 \right]\right|
 \le L_xL_y\kappa^{y-x-1}.
\]
This is an absolute bound on a **conditional mean**, not a pointwise bound with a small exponential. Also, \(r(t)\ge0\) does not make \(r(t)\operatorname{Ad}(p)\) an order-preserving scalar operator for all vectors: its rotation can be arbitrary. Neither positivity of the density nor this norm contraction orders the signed source response of a squared observable.

## 3. The split, Fourier weights, and original denominator

Let \(u=D_N\mathbf1_{[0,\ell-1]}\), with \(D_N\) the one-dimensional symmetric sharp-band projector. Its normalized finite geometric sums imply
\[
 |u(x)|\le C\min\!\left(1,\frac{\ell}{1+d_x}\right),
\]
where \(d_x\) is circular distance to the source interval. The projector has \(\ell^1\) norm \(O(\log(2N))\). Combining the longitudinal factor with the transverse sine and forward-difference factors, including the source prefactor \(2/\ell\), gives
\[
 L_x\le C\log^2(2N)|u(x)|,\qquad
 \sum_xL_x\le C\ell\log^3(2N).
\]
Thus the sharp band does not create an unaccounted absolute-summability assumption. [G4-L1][G4-L1]

For \(s=(N+\ell)/2\) and \(x<s\le y\), put \(d=y-x\). If \(d<N/4\), both columns are at circular distance comparable to \(N\) from the source interval, provided \(N/\ell\) is sufficiently large. There are at most \(d\) such crossing pairs of directed length \(d\), and
\[
 \sum_{d\ge1}d\kappa^{d-1}=(1-\kappa)^{-2}.
\]
For \(d\ge N/4\), use total weight and the interior contraction. Each normalized law therefore has the same absolute cross-mean bound
\[
 B_N=C\beta\ell^2\left[
 \frac{(1+\beta)^2\log^4(2N)}{N^2}
 +\log^6(2N)\kappa^{\lfloor N/4\rfloor-1}
 \right].
\]

The original variance floor is
\[
 \sigma\ge c_0\beta(1+\beta)^{-16}\ell^{-4}.
\]
I checked its mechanism in the cited original note: a selected \(12\) plaquette at positive \(x_3\) has \(|q_p|\ge c/\ell^2\); its four perimeter links are outside the whole ordered tree. Projecting every one of those four variables onto spin one isolates the selected plaquette's squared term, with nonzero coefficient \(-\beta q_p^2/4\). The polynomial degree bound gives a product small-ball factor \(r^{32}\), \(r=(1+\beta)^{-1}\), while the finite local action comparison costs only a constant. This yields
\(\operatorname{Var}_\mu F\ge c\beta^2(1+\beta)^{-32}\ell^{-8}\), uniformly in nondegenerate periods. The degree, tree-avoidance and distinct-perimeter hypotheses are essential. [G4-VAR][G4-VAR]

Division by this same \(\sigma\) gives
\[
 \frac{B_N}{\sigma}\le
 C(1+\beta)^{16}\ell^6\left[
 \frac{(1+\beta)^2\log^4(2N)}{N^2}
 +\log^6(2N)\kappa^{\lfloor N/4\rfloor-1}
 \right]=o(1)
\]
on \(\beta=\Theta(\log N)\), \(\ell\le\beta^{1/64}\). For the first term the maximal power in \(\beta\) is \(22+6/64\), divided by \(N^2\); the second is at most a polynomial of that order times \(\exp(-cN/\beta)\).

No additional lower bound on \(c=\mu G\) is required for this step: a bound uniform in the common conditioned exterior survives averaging under either normalized exterior law. The tilted law is exactly \(G\mu/c\); no normalization has been discarded or replaced.

## 4. Shared rotations, tail removal, and what is left

Let \(W_1=U_0\cdots U_{N-1}\). The identity
\[
 P_x=W_1(U_x\cdots U_{N-1})^{-1}
\]
holds for every column, with no statistical assumption. If every high-group summand is expressed using the reverse first segment, its vector acquires the same left rotation \(\operatorname{Ad}(W_1)\). Orthogonality cancels that rotation in the group's squared norm **pointwise**, even though \(W_1\) depends on links appearing elsewhere in that group. The relative rotation remains in
\(2A\cdot\operatorname{Ad}(W_1)Y\). [G4-PER][G4-PER] [G4-WIND][G4-WIND]

The preceding estimate deletes the mean response of that original mutual cross. It does not justify inserting the shortcut cross \(2A\cdot Y\): the shortcut changes the directed cut of the circle, and its own cross is not covered by the same estimate. Thus the replacement is a **sum of two squares**, not the square of their sum.

For any subset \(S\) of one group, the pair estimate and \(2L_xL_y\le L_x^2+L_y^2\) give
\[
 E|V_S|^2\le C\beta(1+\beta)\sum_{x\in S}L_x^2.
\]
The same formula applies to the reverse representation of a high-group subset because its norm is pointwise unchanged. From the weight bound,
\[
 \sum_xL_x^2\le C\ell\log^4(2N),\qquad
 \sum_{d_x\ge R}L_x^2\le C\ell^2\log^4(2N)/R
 \quad(R\gg\ell).
\]
Dropping a tail from a square costs at most its second moment plus twice the retained and dropped root-mean-square product. After the original standardization,
\[
 C(1+\beta)^{17}\log^4(2N)
 \left[\frac{\ell^6}{R}+\frac{\ell^{11/2}}{\sqrt R}\right].
\]
For \(R=\lceil(1+\beta)^{48}\rceil\), the two maximal powers are
\[
 17+4+\frac6{64}-48=-26.90625,\qquad
 17+4+\frac{11}{128}-24=-2.9140625.
\]
Both are negative. These are algebraic exponent checks, not a numerical experiment.

Consequently, retaining \(x<\ell+R\) in the low group and \(x\ge N-R\) in the high group gives
\[
 \frac{\nu F-\mu F}{\sigma}
 =
 \frac{\nu F_R-\mu F_R}{\sigma}+o(1),
 \qquad F_R=|A_R|^2+|Y_R|^2.
\]
The vectors include the original \(\sqrt\beta\). Both remaining transverse path segments and the full released periodic law remain in this observable. There is no complete spatial localization theorem here.

The missing signed statement is exactly
\[
 \frac{\operatorname{Cov}_\mu(G,|A_R|^2)
       +\operatorname{Cov}_\mu(G,|Y_R|^2)}
      {c\,\sigma}.
\]
Nonnegativity of \(F_R\) does not force this covariance sum to be nonnegative. A fixed-wall response uses a different baseline; a generic common-covariance shifted-Gaussian comparison requires its own hypotheses. No supplied result establishes a positive lower bound for this released signed sum.

## 5. New extension: the reduction itself is uniform in separation

The derivation above uses spatial parameters \(N,\ell,\beta\), the nondegenerate periodic Wilson local geometry, and measurability of \(G\) with respect to the cut-root-line exterior. None of its constants use \(m\), \(j\), \(k\), \(P\), a fixed-\(j\) Taylor estimate, or a rare-exterior error depending on the source-to-cut separation.

Therefore the following extension is justified by the same proof:

> Along \(\beta=\Theta(\log N)\), \(\ell\to\infty\), \(\ell\le\beta^{1/64}\), choose any sequence of nondegenerate temporal periods and cuts for which the source remains the inspected local insertion, its spatial support fits the torus, the cut does not coincide with the source tree modulo the period, and \(G\) is independent of the conditioned cut-root line as above. Then the original winding cross and first-coordinate truncation errors remain \(o(1)\) after the original standardization, uniformly over those temporal choices.

This includes well-embedded \(m_N=2k_N\asymp N\). Under \(a_NN=L>0\), \(a_N(R+\ell)\to0\), while \(a_Nk_N\) can tend to a positive number. If reflection geometry imposes additional placement or period requirements, retain them separately; the line proof does not establish that geometry.

Temporal periodicity must be assessed using the **wrapped source-to-cut distance**, not the integer label \(k\) alone. A cut with \(k\) close to \(P\) can be close to the source across the seam. The source/cut nonoverlap hypothesis and the assertion of positive physical separation are distinct. The convention \(P\ge2m+2=4k+2\), when imposed, is sufficient to keep this positive cut well away from the temporal seam. The reduction does not require that particular stronger inequality once its actual local assumptions hold.

The new conclusion strengthens only the deletion/replacement theorem. It supplies no lower bound on the surviving source response at these longer times.

## 6. New diagnostic: the original Maxwell witness at positive physical time

This calculation uses exactly the original band
\[
 \mathcal W=\{p:1/2\le\ell|p_i|\le1,\ i=1,2,3\}
\]
in principal spatial coordinates, the original source \(S\), and the original Gaussian formulas from the witness note:
\[
 b=N^{-3}\sum_{\mathcal W}|\widehat S|^2\lambda_\perp
       [g_p(k)-g_p(k+1)],
 \qquad
 v=N^{-3}\sum_{\mathcal W}|\widehat S|^2\lambda_\perp\lambda g_p(0).
\]
The one-face tilted mean of \(F=|X|^2\) changes by \(b^2\), and its baseline variance is \(6v^2\). The standardized signal is therefore
\[
 d_{\mathrm{Maxwell}}=\frac{b^2}{\sqrt6\,v}.
\]
An overall multiplicative \(\beta\) in \(F\) cancels from this ratio; changing that convention cannot repair its time dependence. [G4-MAX][G4-MAX]

For the periodic scalar Green factor, \(2(\cosh\omega_p-1)=\lambda(p)\); its exact periodized kernel and this convention were checked against the underlying Maxwell note. [G4-MAX-KERNEL][G4-MAX-KERNEL] The inspected band has
\[
 c/\ell\le\omega_p\le C/\ell,\quad
 \lambda,\lambda_\perp\asymp\ell^{-2},\quad
 |\widehat S|\asymp\ell^2,\quad
 \#\mathcal W\asymp(N/\ell)^3.
\]
In particular this support excludes the lower spatial frequencies that could have a temporal scale of order \(N\).

Use the exact difference already present in the witness source:
\[
 g_p(k)-g_p(k+1)=
 \frac{(1-e^{-\omega_p})
 (e^{-\omega_pk}-e^{-\omega_p(P-k-1)})}
 {2\sinh\omega_p(1-e^{-\omega_pP})}.
\]
For \(0\le k\le P-1\), define
\[
 \delta_P(k)=\min\{k,P-k-1\}.
\]
This is the minimum wrapped distance appearing in that **two-slice difference**, including the omitted outward source face in its exact change-of-variables representation. A one-step shift of the geometric source support changes the corresponding lattice distance by at most one, but this exact formula should not be replaced by an unwrapped \(k\) near the seam.

The elementary identity
\[
 \frac{1-e^{-\omega}}{2\sinh\omega}
 =\frac{e^{-\omega}}{1+e^{-\omega}}\le\frac12
\]
gives, whenever \(\delta_P(k)/\ell\to\infty\),
\[
 |g_p(k)-g_p(k+1)|
 \le C e^{-c\delta_P(k)/\ell}
\]
uniformly on the band. Indeed \(P\ge2\delta_P(k)+1\), so
\(1-e^{-\omega_pP}\) is bounded away from zero eventually. Also
\[
 g_p(0)=
 \frac{1+e^{-\omega_pP}}
 {2\sinh\omega_p(1-e^{-\omega_pP})}
 \ge c\ell.
\]
The band counts and original source weights therefore yield
\[
 |b|\le C\ell^{-1}e^{-c\delta_P(k)/\ell},
 \qquad v\ge c_0\ell^{-2},
\]
and hence the explicit bound
\[
 \boxed{\displaystyle
 0\le d_{\mathrm{Maxwell}}
 \le C e^{-2c\delta_P(k)/\ell}\longrightarrow0.}
\]

Under the stronger placement \(P\ge4k+2\), \(\delta_P(k)=k\). For \(a_NN=L\), \(a_Nk_N\to\tau>0\), and \(\ell\le C(\log N)^{1/64}\), one has \(k_N/\ell\to\infty\), so the original band's standardized Maxwell signal decays exponentially. More generally the same conclusion holds if the corresponding minimum wrapped physical separation tends to a positive value.

At fixed \(j\), \(k=j\ell/2\), the source's positive witness estimate has constants depending on \(j\). The bound above shows why those constants cannot simply be treated as uniform while \(j\to\infty\) with a fixed positive physical-time target.

**Scope of the obstruction:** \(R_{\mathrm{Maxwell}}-1\ge d_{\mathrm{Maxwell}}^2\) is a lower bound. Showing this lower-bound witness tends to zero does not prove that \(R_{\mathrm{Maxwell}}-1\) tends to zero. Nor does the calculation establish an interacting Wilson upper bound, rule out a different observable, or solve or disprove the Yang–Mills mass-gap problem.

## 7. Concrete next obligation

For the original released observable, the smallest missing theorem is a **signed estimate for the sum of the two surviving group-square covariances**, uniform in the chosen spatial cutoff and the actual wrapped temporal separation. It must specify the remaining transverse transports, the source normalization \(c\), and the original \(\sigma\).

If the goal is fixed positive physical time, continuation of the old fixed-\(j\) Maxwell band estimate is insufficient. The proposed source/observable scaling needs a separate positive-time calibration: the present band has temporal decay scale \(O(\ell)\) lattice units. Altering the Fourier support, source scale, or observable would define a new candidate and require its own normalization and response proof.

A further integration of transverse path segments is a possible research route, not a completed extension. Adjacent-column plaquette endpoints and column-dependent remaining rotations prevent simply repeating the single global-root-line cancellation. Any such argument must retain those endpoint couplings and the mutual crosses generated by its new grouping.

## 8. Comparison and exposure record

The analytical reconstruction above preceded reading A4's late Wilson section. Its lines 1–75 agree on conditional factorization, endpoint moments, the split weights, common rotation, original denominator, and the absence of a signed lower bound. Agreement is a separate fact from the derivations here. A4's section on the two-dimensional rotor and its later exposure record were outside this lane. [A4 late audit, Wilson section][A4-LATE]

Read content at the exact G4 head: the new line-transfer Wilson note and README; the earlier winding, periodic exterior, cut-shift Wilson variance, Maxwell witness, and underlying Maxwell-kernel notes. The last was read to confirm the precise periodic Green function and Fourier/source conventions; its full reflection-ratio derivation is not separately certified here. Printed empirical tables or prose summaries were visible where embedded in those Markdown files but were not certified. Directory metadata was fetched before substantive source reads and refreshed for the saved inventory.

No scientific script, raw measurement array, Lean file, hosted control, old control packet, or mutation record was opened. No scientific program was run. No public comment or peer-branch change was made. Local mechanical hashing checks the fetched UTF-8 source bytes against Git blob identities and records a separate SHA-256 of the explicitly reviewed scope. The source bundle preserves the fetched texts; the manifest is the authority for what was actually reviewed.

External primary sources actually inspected were the two NIST DLMF pages identified below, limited to the recurrence, derivative and integral formulas used. Other citations carried by the source manuscripts were not opened and are not represented as independently reviewed evidence.

[G4-L1]: https://github.com/KirtusJ/Millennium-Prize-Problems/blob/1facc627311d20fe516a64dafd2b7a2eb52f1d9f/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/exterior/line-transfer/wilson.md
[G4-L0]: https://github.com/KirtusJ/Millennium-Prize-Problems/blob/1facc627311d20fe516a64dafd2b7a2eb52f1d9f/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/exterior/line-transfer/README.md
[G4-WIND]: https://github.com/KirtusJ/Millennium-Prize-Problems/blob/1facc627311d20fe516a64dafd2b7a2eb52f1d9f/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/exterior/winding.md
[G4-VAR]: https://github.com/KirtusJ/Millennium-Prize-Problems/blob/1facc627311d20fe516a64dafd2b7a2eb52f1d9f/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/wilson.md
[G4-MAX]: https://github.com/KirtusJ/Millennium-Prize-Problems/blob/1facc627311d20fe516a64dafd2b7a2eb52f1d9f/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/witness.md
[G4-MAX-KERNEL]: https://github.com/KirtusJ/Millennium-Prize-Problems/blob/1facc627311d20fe516a64dafd2b7a2eb52f1d9f/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/maxwell.md
[G4-PER]: https://github.com/KirtusJ/Millennium-Prize-Problems/blob/1facc627311d20fe516a64dafd2b7a2eb52f1d9f/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/exterior/periodic.md
[A4-LATE]: https://github.com/KirtusJ/Millennium-Prize-Problems/blob/2c4ed56cb42d3c6d476090738cd24bc37112f12b/yang-mills/joint-refinement/spatial-exterior-path-cost/LATE_COORDINATION_AUDIT.md
[NIST-REC]: https://dlmf.nist.gov/10.29
[NIST-INT]: https://dlmf.nist.gov/10.32
