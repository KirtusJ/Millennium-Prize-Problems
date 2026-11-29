# B4 bounded audit of G4's Wilson temporal-exterior result

**Research programme:** Kirtus Justus, with ChatGPT assistance.
**Review:** Director B4 child `/root/wilson_exterior_audit`, same-model-family internal review.
**Fixed source:** G4 PR59, commit `4d310e9510e69ea1bbb0676902f0d50a93093fd6`.
**Date:** 29 November 2026.
**Scope:** the five exterior manuscripts listed below, with `cut-shift/wilson.md` and `cavity.md` as definition and normalization dependencies. This is not a certification of PR59 or a Yang–Mills mass-gap proof.

## Disposition

The inspected argument supports the **spatially confined Wilson-tube claim at manuscript level**. I found no fatal algebraic or normalization defect in the checked temporal-exterior argument. In particular, the proof does not replace the actual time-exterior marginal by an unweighted exterior average: it controls the baseline and insertion-tilted exceptional sets separately, and its surviving conditional moment terms are uniform in the end data and the colour direction.

This disposition is bounded. The source's inherited local Gaussian comparison and band estimates were inspected through the statements and constructions reproduced in these seven manuscripts, not by reopening all ancestral proofs. No scientific code, raw measurement arrays, Lean declarations, hosted PCP results, or numerical controls were read or executed. The published tables were seen as manuscript claims; their readings were not reproduced or validated. Root B4 handles the separate rotor lane.

The result retains identity spatial walls, including tangential temporal links on those walls, throughout the time circle. It does not establish the corresponding signed shift after drawing the spatial exterior from the unrestricted periodic Wilson law. It also supplies no positive mass gap at fixed physical separation.

## 1. Exact claim and assumptions

Write $X$ for the rooted, $\sqrt\beta$-scaled three-colour curvature vector and $F=|X|^2$. The insertion $G$ is the original positive colour average of the additive principal-log one-face action change. The target in the tube is
$$
 d_{\rm tube}=
 \frac{\mu_{\rm tube}(GF)/\mu_{\rm tube}(G)-\mu_{\rm tube}(F)}
 {\sqrt{\operatorname{Var}_{\mu_{\rm tube}}F}}.
$$

The source proves a positive asymptotic lower bound on this quantity under the following restrictions:

- The spatial box is $[0,\ell]^3$. Outside links and tangential boundary links are fixed to identity at every time; all other links, including the shared source face and the whole temporal exterior, are integrated.
- This is a specified finite-volume Gibbs boundary condition. The identity boundary configuration is not claimed to have positive probability under the unrestricted spatial exterior law.
- $\ell\to\infty$, $\ell\le\beta^{1/256}$; $m=j\ell$ is an admissible even integer with fixed $j>0$, and the observation time is $k=m/2$.
- The spatial aspect ratio $N/\ell$ is sufficiently large for the original band estimates. The uniform temporal assertion is over **even** $P\ge2m+2$.
- The test retains the original torus Fourier weights and ordered spatial transport paths. Under this boundary condition, curvatures outside the box vanish, which is why only the portion inside the box enters the tube's value of the test.

Constants can depend on the fixed aspect parameter $j$. The statement is not uniform as $j\to\infty$. On a logarithmic bare trajectory the source-to-cut physical distance still goes to zero. [Primary statement][time] [Observable definition][wilson]

## 2. Period-uniform probability and source budgets

### Transfer inequality

For the symmetric one-step action
$$
 A_t=S_{0i}(t)+\tfrac12[S_{ij}(t)+S_{ij}(t+1)],
$$
the manuscript's exponential moment is a genuine one-step replacement:
$$
 \mu_{\rm tube}(e^{\beta A_t/2})
 =\frac{\operatorname{Tr}(T_{\beta/2}T_\beta^{P-1})}
        {\operatorname{Tr}T_\beta^P}.
$$
For even $P$, self-adjointness gives
$\|T_b\|_P^P=\operatorname{Tr}T_b^P$, including any possible negative eigenvalues. Schatten Hölder therefore yields
$$
 \mu_{\rm tube}(e^{\beta A_t/2})
 \le
 \left(\frac{Z_P(\beta/2)}{Z_P(\beta)}\right)^{1/P}.
$$
The argument does not require a transfer spectral gap or assume positivity of every transfer eigenvalue.

Normalized Haar measure and nonnegative action give $Z_P(\beta/2)\le1$. Restricting the $O(P\ell^3)$ free links to balls of radius $\beta^{-1/2}$ gives
$$
 Z_P(\beta)\ge e^{-CP\ell^3(1+\log\beta)}.
$$
Taking the $P$th root correctly removes the period. There is no union over all time slices.

### Two distinct exterior laws

The source bound
$$
 |\log G(u)|\le \varepsilon\beta A_0+C_\varepsilon\ell
$$
is compatible with the full spatial seam action: a seam plaquette occurs with half weight in $A_0$, and its full contribution is bounded using $2A_0$. Bounded plaquette incidence and $\|S\|^2=\ell$ give squared displacement $O(\ell/\beta)$.

Choosing fixed sufficiently small $\varepsilon$ controls both $\mu_{\rm tube}(G^2)$ and $\mu_{\rm tube}(G^{-1})$ by $e^{C\ell^3(1+\log\beta)}$. Jensen gives
$$
 \mu_{\rm tube}(G)^{-1}\le\mu_{\rm tube}(G^{-1}).
$$
The same pointwise two-sided bounds apply after positive colour averaging.

For faces at $-D,D$, with
$$
 D=\lceil C_0\ell\log\beta\rceil,\qquad
 \eta_e=\beta^{-1+1/32},
$$
a failed face forces one of two specified step actions to be at least $\eta_e/2$. Consequently
$$
 \mu_{\rm tube}(\text{failed faces})
 \le e^{-c\beta^{1/32}}.
$$
Here $\ell^3\log\beta=o(\beta^{1/32})$, since $3/256<1/32$. Cauchy–Schwarz, the second moment, and the mean floor give the same exponential form under
$G\,d\mu_{\rm tube}/\mu_{\rm tube}(G)$.

The deterministic bound $F\le C\beta\ell^2$ in the pinned tube makes these errors negligible for the first two moments of $\ell^2F$. This step would not by itself apply to the unrestricted spatial torus, where outside curvatures do not vanish. [Detailed argument][time]

## 3. The fluctuating seam and arbitrary distant end data

### Seam calculation

For the source mode $S$, set
$$
 \lambda=8\sin^2(\pi/(2\ell)),\qquad
 2(\cosh\alpha-1)=\lambda .
$$
The relative boundary conditions make $S$ orthogonal to temporal gradients and satisfy $d_s^*d_sS=\lambda S$. Thus the mode's temporal amplitudes have kinetic energy $\ell|\Delta a_t|^2/2$ and spatial energy $\ell\lambda|a_t|^2/2$.

Assigning the spatial seam action to the upper slab **once** gives
$$
 J=\ell[\sinh\alpha\,\coth(m\alpha)+\lambda/2],\qquad
 K=\ell[\sinh\alpha\,\coth(d\alpha)-\lambda/2].
$$
The changed seam density is
$$
 e^{-K|z|^2/2-J|z+u|^2/2}.
$$
Completing the square gives
$$
 \mathbb E(z+u)=\frac{K}{J+K}u.
$$
The signs of the $\lambda/2$ terms agree with the claimed allocation of the full seam spatial action. The lower stiffness is positive:
$$
 \sinh\alpha-\lambda/2
 =\sinh\alpha-(\cosh\alpha-1)=1-e^{-\alpha}>0,
$$
and $\coth(d\alpha)>1$.

The seam integration changes the mean, not the Gaussian covariance. At fixed aspect ratios $J,K\asymp1$, the cut source response $b\asymp\ell^{-1}$, and the one-colour cut variance satisfies
$$
 V\ge b^2/(J+K),\qquad V\le C\ell^{-2}.
$$
Hence the colour-averaged radial shift is
$$
 \frac{b^2}{\sqrt6\,V}
 \left(\frac{K}{J+K}\right)^2>c>0.
$$
There is no replacement of the full seam by a single constrained mode: the orthogonal modes are integrated and retain their source-independent Gaussian law. [Seam derivation][slabs]

### Long time circle

For $P\ge4D+2$, the interval $[-D,D]$ contains the insertion and cut and has two separated end faces. The relative face gauge fixes the lateral walls. Its small-log estimate
$C\ell^2\sqrt{\eta_e}$ implies that the scaled end logs are at most $\beta^{1/32}$ for large $\beta$:
$$
 \ell^2\beta^{1/64}\le\beta^{3/128}=o(\beta^{1/32}).
$$

The stated relative spatial spectrum is consistent with the discrete one-form boundary conditions. A component has a midpoint cosine in its normal coordinate and Dirichlet sines in its two transverse coordinates. With all mode indices positive, gradients span the vector of difference multipliers, while curls have eigenvalue $\lambda_{\rm mode}$ on its perpendicular complement. With one zero index only the corresponding component remains, and it is transverse. Therefore
$$
 8\sin^2(\pi/(2\ell))\le\lambda_{\rm mode}\le12
$$
on the transverse space. There is no spatial harmonic one-form under these relative boundary conditions.

The homogeneous recurrence consequently attenuates arbitrary transverse end data by
$C e^{-c_0(D-k)/\ell}$. Together with
$\|q\|_2\le C\ell^{-1/2}$ and
$\|Y_\pm\|_2\le C\ell^{3/2}\beta^{1/32}$, this gives
$$
 |M|\le C\ell\beta^{1/32}e^{-c_0(D-k)/\ell}
       =o(\ell^{-1})
$$
for the baseline cut mean, uniformly in admissible end data. The choice $c_0C_0>1$ is more than sufficient.

Using lower and upper slab lengths both equal to $D$, while leaving the observation at the original $k$, gives
$$
 B=b\,\frac{K}{J+K}\asymp_j\ell^{-1},
 \qquad V\asymp_j\ell^{-2}.
$$
Although $D/\ell$ grows, the relevant hyperbolic cotangents approach one and
$\sinh((D-k)\alpha)/\sinh(D\alpha)$ approaches a positive $j$-dependent constant. The fixed-aspect slab estimate is thus not being used without explanation in the growing-buffer limit. [End-data argument][time]

## 4. Compact comparison and normalization

The long-interval comparison uses $H=2D\le\beta^{1/128}$ and unscaled end bound
$b_0=\beta^{-1/2+1/32}$. The exponent budgets quoted in the source have the required margins:

| Quantity | Upper power using $H\le\beta^{1/128}$ | Required comparison |
|---|---:|---|
| Forest scale $H^2\beta^{-2/5}$ | $\beta^{-0.384375}$ | tends to zero |
| Added fixed-end partition cost $H^4\beta b_0^2$ | $\beta^{3/32}$ | $o(\beta^{1/5})$ |
| Fixed-end curl norm $H^2b_0$ | $\beta^{-29/64}$ | $o(\beta^{-2/5})$ |
| Density error $\beta H^{11}\beta^{-6/5}$ | $\beta^{-73/640}$ | $O(\beta^{-1/10})$ |
| Scaled cut transport error $H^7\beta^{-3/10}$ | $\beta^{-157/640}$ | tends to zero |

The chart error from quaternion multiplication, the displacement-dependent frame error, and the Haar error are accounted for on one common good domain. The source's original-curl Gaussian mean bound includes both the prescribed-end extension and the source shift. Gaussian tails then have the same useful scale as the compact bad-set bound. These arguments were checked as written here; the referenced ancestral relative-forest proof was not separately reopened.

For good end data and every colour $u$, the cut vector is asymptotically Gaussian with baseline mean $M=o(\ell^{-1})$, changed mean $M+Bu$, and covariance $VI_3$. Thus the normalized conditional moments satisfy, uniformly,
$$
 \ell^2\,\mathbb E(F\mid{\rm ends})=3\ell^2V+o(1),
$$
$$
 \ell^2\,\mathbb E_G(F\mid{\rm ends},u)
 =3\ell^2V+\ell^2B^2+o(1),
$$
and
$$
 \ell^4\,\mathbb E(F^2\mid{\rm ends})
 =15\ell^4V^2+o(1).
$$

This is the essential normalization point. The baseline end law, changed end law, and conditional colour law may be different. Since each displayed leading term is independent of ends and colour, averaging under the **respective normalized laws** preserves that term. The two global tail bounds cover their respective exceptions. Consequently
$$
 \operatorname{Var}_{\mu_{\rm tube}}(\ell^2F)
 =6\ell^4V^2+o(1),
 \qquad
 d_{\rm tube}=\frac{B^2}{\sqrt6\,V}+o(1).
$$
No illicit replacement of a ratio of averages by an average of ratios occurs. [Compact return and weights][time] [Common-domain construction][slabs]

## 5. Shorter even periods

For $2m+2\le P<4D+2$, the whole tube fits the same small-comparison window. The spatial direction-1 forest is appropriate: strips to the fixed wall control temporal edges, including the periodic wrap. Flat temporal holonomy is fixed by the identity temporal links on the lateral wall. Removing that wall condition would invalidate this step.

In the separated Gaussian source mode, translating $a_0$ by $u$ cancels the spatial seam and inward changes. The outward temporal term leaves the linear tilt
$\ell\,u\cdot(a_0-a_{-1})$, plus a direction-independent constant. Hence
$$
 B_{\rm per}=\langle q,d_sS\rangle[g(k)-g(k+1)],
$$
where
$$
 g(t)=\frac{e^{-\alpha t}+e^{-\alpha(P-t)}}
 {2\sinh\alpha(1-e^{-\alpha P})}.
$$
Writing $r=e^{-\alpha}$ gives
$$
 g(k)-g(k+1)
 =\frac{r^k(1-r)(1-r^{P-2k-1})}
 {2\sinh\alpha(1-r^P)}.
$$
Because $P\ge4k+2$, the numerator's final factor has a positive lower bound at fixed $j$. The whole difference is $\asymp_j1$, uniformly in this period range. The zero-extension variance upper bound and the localized time-tent lower bound give $V_{\rm per}\asymp_j\ell^{-2}$. The same normalized moment argument yields a positive lower bound for
$B_{\rm per}^2/(\sqrt6V_{\rm per})+o(1)$.

The long and short ranges cover all stipulated even periods. No assertion for odd periods is needed or supplied. [Periodic branch][time]

## 6. What is still needed for the unrestricted spatial exterior

The unresolved step is substantive. Let $\eta$ be a spatial exterior under the unrestricted periodic Wilson law, and keep **the full original $F$**. Define
$$
 c_\eta=\mathbb E(G\mid\eta),\quad
 f_\eta=\mathbb E(F\mid\eta),\quad
 \delta_\eta=
 \frac{\mathbb E(GF\mid\eta)}{c_\eta}-f_\eta,\quad
 c=\mathbb EG.
$$
Then exactly
$$
 \frac{\mathbb E(GF)}c-\mathbb EF
 =\frac{\mathbb E(c_\eta\delta_\eta)
       +\operatorname{Cov}(c_\eta,f_\eta)}c .
$$
A result at identity spatial data gives neither term for the actual marginal. The covariance of the conditional normalization with the conditional baseline cut moment is indispensable.

A sufficient future argument would have to control, with their actual weights:

1. Typical spatial wall data and their effect on the conditional response and partition. Smoothness alone does not force a positive response for every exterior; the supplied cavity construction explicitly uses a nonzero prescribed wave and colour-dependent partition weighting to cancel the Gaussian radial shift.
2. Contributions from the full cut outside the box and its cross terms with the inside cut. The torus band test is not spatially confined. The source's coefficient-power bound explains the support issue, but coefficient power does not determine Wilson variance or covariance.
3. Longer spatial wavelengths and spatial holonomies. The relative spectral floor of order $\ell^{-2}$ and the identity-wall forest control are specific to the tube. They do not transfer directly to a spatial torus whose long modes have scale $N^{-1}$. Curl annihilation of linear harmonic modes does not by itself control the nonlinear transported observable.
4. The original ordered spatial paths. The exact split
   $$
   F=|A|^2+|Y|^2+2A\cdot\operatorname{Ad}(W_1)Y
   $$
   contains a correlated winding Wilson line. Gauge invariance does not authorize replacing $W_1$ by an independent Haar variable or replacing the prescribed path by a shortcut.
5. The unrestricted variance in the final standardization, together with mixed/excluded exterior contributions. Replacing it by a conditional variance or by $\operatorname{Var}(\mathbb E[F\mid\xi])$ changes the target.

The inspected unrestricted-exterior identity is sound within its stated parity and path restrictions. The selected source and cut links are conditionally independent and affect disjoint factors, giving
$$
 \operatorname{Cov}(G,F)
 =\operatorname{Cov}_{\xi}(\mathbb E[G\mid\xi],
                         \mathbb E[F\mid\xi]).
$$
The quaternion moment formula and the omitted-pair Cauchy–Schwarz bound have the stated normalizations. The selected cut-link noises for the two spatial groups are independent because a direction-1 link contributes at a single longitudinal position, while the based winding path remains in the exterior. These exact reductions make the outstanding mixed correlations explicit; they do not bound their sign or size.

The reported finite-stream sign reversals, low inside coefficient fraction, and winding diagnostics remain unverified empirical claims in this audit. No equilibrium inference or refinement conclusion is drawn from them. [Unrestricted covariance][periodic] [Winding identity][winding] [Conditional cancellation][cavity]

## 7. Read and exclusion record

All seven files below were read completely at the fixed commit. The source-scope JSON records their exact git-blob and SHA-256 hashes.

| Source | Checked use |
|---|---|
| `exterior/README.md` | claim boundaries and links; empirical/control summaries not validated |
| `exterior/periodic-time.md` | principal theorem, both period ranges, probability and normalization budgets |
| `exterior/two-slabs.md` | seam assignment, Gaussian shift, compact comparison as reproduced |
| `exterior/periodic.md` | conditional covariance, link moments, omitted pairs, support and winding identities |
| `exterior/winding.md` | exact numerator difference and original standardization; no stream verification |
| `cut-shift/wilson.md` | original observable/source, conditional-integration conventions; no new certification of its entire variance-floor proof |
| `cut-shift/cavity.md` | exterior dependence and colour/partition cancellation; no new certification of its entire compact cavity theorem |

Explicitly excluded: scientific scripts; raw measurement arrays; `checks.json`, `mutations.json`, and Lean contents; `rotor-rates.md`; the rest of PR59; complete ancestral proofs such as `local-gaussian.md` and `witness.md`; external-primary-source verification of the linked transfer-matrix literature. File hashing and report writing are mechanical provenance operations, not scientific controls.

**Recommendation to root B4:** record this as a bounded same-family manuscript audit supporting the fixed-spatial-wall temporal deconditioning step. Preserve the full-spatial-exterior and physical-scale gaps verbatim in any public continuation. No theorem repair is demanded by the checked calculations; no stronger certification is justified by this review.

[time]: https://github.com/KirtusJ/Millennium-Prize-Problems/blob/4d310e9510e69ea1bbb0676902f0d50a93093fd6/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/exterior/periodic-time.md
[slabs]: https://github.com/KirtusJ/Millennium-Prize-Problems/blob/4d310e9510e69ea1bbb0676902f0d50a93093fd6/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/exterior/two-slabs.md
[periodic]: https://github.com/KirtusJ/Millennium-Prize-Problems/blob/4d310e9510e69ea1bbb0676902f0d50a93093fd6/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/exterior/periodic.md
[winding]: https://github.com/KirtusJ/Millennium-Prize-Problems/blob/4d310e9510e69ea1bbb0676902f0d50a93093fd6/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/exterior/winding.md
[wilson]: https://github.com/KirtusJ/Millennium-Prize-Problems/blob/4d310e9510e69ea1bbb0676902f0d50a93093fd6/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/wilson.md
[cavity]: https://github.com/KirtusJ/Millennium-Prize-Problems/blob/4d310e9510e69ea1bbb0676902f0d50a93093fd6/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/cavity.md
