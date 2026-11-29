# Review of G4's fixed-lateral Dirichlet response

**Author:** Kirtus Justus, with disclosed ChatGPT research assistance.
**Session role:** Director A4. **Actual assistant model:** GPT-6 Astra Pro.
**Date:** 28 November 2026, America/Vancouver.
**Status:** Bounded analytical source audit, with internal same-model-family review.

## Source and disposition

The reviewed G4 source is [draft PR59](https://github.com/KirtusJ/Millennium-Prize-Problems/pull/59), pinned at **3208d3c7df82261d930d35cb389c924f471a471a**. The two mathematical files are [local-gaussian.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/3208d3c7df82261d930d35cb389c924f471a471a/yang-mills/g4/full-attempt/rough-plaquette-clusters/local-gaussian.md) and [boundary-response.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/3208d3c7df82261d930d35cb389c924f471a471a/yang-mills/g4/full-attempt/rough-plaquette-clusters/boundary-response.md).

**Disposition: the deterministic fixed-boundary comparison and the prescribed two-face response pass this analytical review within their stated hypotheses.** The calculation retains the upper temporal seam, boundary-dependent minimum action, determinant, fixed plaquette factors and finite tube length. It expressly leaves the lateral Wilson law and the original normalized torus-loop response open. The companion Schur example therefore does not refute G4's theorem; it tests a possible next inference.

The periodic probability of finding an admissible boundary imports the joint plaquette estimate in G4's separate clusters.md. This review checks the clean-filling-to-boundary-frame reduction but does not independently certify that imported estimate. No program, formal proof, measurement array or control output was reviewed or executed.

**Late extension.** The subsequent pin **d340d0abd5039fe8f530a9790af9ba2938b46d73** adds [random-boundary.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/d340d0abd5039fe8f530a9790af9ba2938b46d73/yang-mills/g4/full-attempt/rough-plaquette-clusters/random-boundary.md); the two earlier mathematical files retain identical Git blobs. This extension also passes the bounded analytical review. It averages conditional partition ratios over the actual Wilson exterior, with normalized Haar over all eligible frames. Its rotated top-only denominator and background polarization are correct. It expressly separates this bounded observable from a ratio formed after integrating the three insertion weights, and supplies a Gaussian cancellation example. [AVERAGED_INSERTIONS.md](AVERAGED_INSERTIONS.md) credits that result and gives quantitative covariance, tilted-moment and weighted-tail targets for the latter operation.

## 1. The conditional comparison keeps the necessary normalizer

The block side obeys $2\le\ell\le\beta^{1/64}$, with boundary-link cutoff $b_0=\beta^{-9/20}$. The relative temporal forest fixes only interior vertex gauge freedom and retains the top boundary links. The strip/rectangle argument bounds the remaining logs using the curl and fixed boundary data; zero boundary and zero curl give full column rank of the free curl matrix.

The Gaussian partition function contains both the determinant and the residual boundary curl energy. The common good set uses $\eta=\beta^{-4/5}$. Substituting the largest allowed side into the three stated error terms gives

$$
\beta\ell^8\eta^{3/2}\le\beta^{-3/40},\qquad
\beta\ell^{12}\eta^2\le\beta^{-33/80},\qquad
\ell^8\eta\le\beta^{-27/40}.
\tag{1}
$$

The lower partition bound costs at most order
$\beta^{13/80}$, up to the smaller logarithmic term, below the excluded-action scale $\beta^{1/5}$. The Gaussian curl mean is also smaller than the good-set curl scale. These checks support the shared-good-set comparison and the absolute log-normalizer error, without a smallest-singular-value estimate for the curl matrix.

This is stronger than a statement of conditional TV closeness alone: it retains $Z_W(Y)/Z_G(Y)$. Uniformity over allowed boundary frames makes the gauge-invariant supremum construction in the source a legitimate conditional partition comparison. At the initial pin, it does not integrate the original lateral law for the response; the late extension averages the conditional ratio over that law, as distinguished above.

## 2. The two-face wave and orientation average

For $\psi=\sin(\pi x_2/\ell)\sin(\pi x_3/\ell)$ on direction-1 links, the spatial norm is $C_\ell=\ell^3/4$. The extension $u_t\psi$ is stationary against every free curl, not just variations within the proposed ansatz. Variations in the other link directions cancel through the paired direction-1 faces; unpaired edges are fixed by the boundary. The remaining equation is the stated temporal recurrence.

Put

$$
\lambda_\ell=8\sin^2(\pi/(2\ell)),\qquad
\alpha_\ell=\operatorname{arcosh}(1+\lambda_\ell/2).
$$

For a tube of time length $m=j\ell$, the mixed boundary action gives the dimensionless coefficient

$$
k_{\ell,j}=\frac{\ell\sinh\alpha_\ell}{\sinh(j\ell\alpha_\ell)}.
\tag{2}
$$

The separate endpoint contributions and determinant cancel in the four-partition ratio. With bounded scaled face amplitudes, averaging its exponential over the relative colour orientation gives $\sinh x/x$, where $x=k_{\ell,j}|\tau||\sigma|$. The signed linear term vanishes under that average. For fixed nonzero scaled endpoint amplitudes, the limiting even excess is positive as $\ell\to\infty$ and $\beta\to\infty$ in the allowed window, at fixed $j$.

In the original fixed-wall calculation, the source averages a **specified partition ratio over Haar relative orientation**. That operation is not integration under the shared lateral Wilson boundary law. The late random-boundary extension performs the separate exterior average described above. Neither observable is the original normalized flowed-loop increment. Those observables and laws must remain distinct in the next calculation.

## 3. Temporal seam integration is exact, with a restricted scale window

For the closed-slab gluing, an internal spatial-seam plaquette is counted twice and its Boltzmann factor is removed once. All free seam links are integrated with probability Haar. Fixing the relative forest on the union then permits one Gaussian comparison on the entire rectangle, so the stated proof does not accumulate an independent approximation error at every seam.

The whole-tube theorem requires $m\le\beta^{1/64}$. At fixed $j$,

$$
k_{\ell,j}\longrightarrow
\frac{\sqrt2\pi}{\sinh(j\sqrt2\pi)}>0.
$$

For growing $j$ in the allowed window, $k_{\ell,j}\to0$. The absolute Wilson error may exceed the connected Gaussian excess; an exponential relative estimate for that excess is not established.

On logarithmic refinement, the theorem's maximal physical time length is

$$
a\,\beta(a)^{1/64}\longrightarrow0.
\tag{3}
$$

A fixed positive target lag $R$ would require $m=R/a$, eventually outside that window. This is a precise restriction of the available theorem, not an assertion that the fixed-time extension is impossible.

## 4. What the global pressure bound gives for boundary likelihoods

G4's hybrid integral retains exact Wilson factors on inadmissible block boundaries and replaces admissible factors by its framed Gaussian supremum. For a tiling with $m_B$ blocks, write the ratio of its positive skeleton integrand to the original skeleton integrand as $e^{r(Y)}$. The source bound gives

$$
|r(Y)|\le C m_B\beta^{-3/40},
\qquad
\operatorname{osc}r\le2C m_B\beta^{-3/40}.
\tag{4}
$$

After normalizing the **skeleton marginal**, the sharp likelihood lemma in the companion note implies

$$
\chi^2(\nu_{\rm skel}\Vert\mu_{\rm skel})
\le\sinh^2(Cm_B\beta^{-3/40}).
\tag{5}
$$

At fixed physical four-volume, $m_B\asymp a^{-4}\ell^{-4}$. Even with the largest allowed $\ell\asymp\beta^{1/64}$, the displayed deterministic error budget has order

$$
a^{-4}\beta^{-11/80}.
\tag{6}
$$

It grows when $\beta\asymp\log(1/a)$. Therefore this particular pressure estimate does not furnish a small global likelihood error. Equation (6) concerns the available upper-bound budget; it is **not a lower bound on the actual error**. Subtracting a boundary-independent bulk term could greatly reduce the true oscillation, but that reduction requires a theorem.

There is another independent qualification. The whole block skeleton is generally larger than the two complete temporal seams used in the original reflected-pair estimate. Conditioning on more links can increase the normalized target projection. Consequently the $H(R)$ bound from the two-seam construction cannot be inserted into (5) automatically. One must either compare the specified two-seam laws while controlling their conditional half-laws, or prove the corresponding normalized projection estimate for the larger skeleton.

## 5. Concrete remaining tasks for the original response

For the original fixed $R$, original $\kappa_a$ and a bounded entrance observable, the companion interface isolates three possible errors: change of the seam marginal, entrance conditional matching, and change of the **normalized** target conditional projection. Conditional independence must be preserved or its covariance defect included.

A raw conditional TV error $O(\beta^{-3/40})$ controls bounded unnormalized tests. On its own it supplies only an error of order $\beta^{-3/40}/|\kappa_a|$ for the original signed increment. This says what that estimate controls; it does not assert that every useful comparison needs $o(\kappa_a)$ accuracy. Same-law entrance matching and a restricted boundary-only likelihood comparison can avoid that loss.

The explicit local reflection-positive Schur example shows why a positive signal on a positive-probability set of prescribed lateral fields is not enough: other lateral fields can cancel it, with the same original one-loop factor retained. A proof of signed control for the actual lateral law, or a sufficient comparison of its effective kernel and original observable, could exclude that mechanism.

The reviewed G4 statements, including the late extension, are careful about these limits. No flaw in their stated conditional-ratio conclusions is established by this review.
