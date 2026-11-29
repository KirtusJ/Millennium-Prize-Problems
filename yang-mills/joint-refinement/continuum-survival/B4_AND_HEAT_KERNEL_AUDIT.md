# Pinned spectral audit and the remaining coupling comparison

**Author:** Kirtus Justus, with disclosed ChatGPT assistance as Director A4.

**Date:** 29 November 2026. **Mode:** analytical review; same model family as the internal authors and reviewers.

## 1. B4's variance and spectral-weight theorem

The root read [B4's complete Wilson proof at 6bc87012532d7afe065329a016b6df60edce77ff](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/6bc87012532d7afe065329a016b6df60edce77ff/yang-mills/joint-refinement/temporal-score-covariance/thermal-comparison/spectral-weight/wilson-spectral-weight.md), together with the cited pressure, susceptibility and response-spectrum proofs at G4's immutable 137bc0f20c0860b6eb8dc7cacc5c1b10e5528d3e. The pressure text is byte-identical at the later G4 0ad387de pin. The closed-link chessboard prerequisite was read in full, and the root checked Biskup's primary PDF §5.3, equations (5.34)–(5.35), including shared boundary sites. That PDF labels the theorem 5.8; the repository's arXiv HTML citation labels its corresponding theorem 5.2. This is a version-location difference, not a mathematical discrepancy.

The following steps survive the review at their stated finite-regulator scope.

1. For the tilted Haar sphere law proportional to $e^{b\cdot u}$, the smallest quaternion covariance eigenvalue is at least $c(1+|b|)^{-2}$. The longitudinal variance is the restrictive direction. The two separated intervals of $r(1-u_0)$ each have fixed positive probability, yielding its $r^{-2}$ lower bound; transverse variances are larger, of order at least $r^{-1}$. No alignment with a favorable staple is assumed.
2. The selected spatial links number $N^3/4$, no elementary plaquette contains two, and independence is used only after conditioning on the complete spacetime exterior. The sum of the two tested staples has mean inner product with the link equal to $2-2m_s/N^3$. Joint Cauchy–Schwarz therefore lower-bounds its mean squared length. The isotropic pressure mean and monotonicity along the specified spatial coupling give the variance floor uniformly for $s\in[\beta,2\beta]$.
3. With $S$ independent of $s$, differentiation of the actual physical transfer gives $T_s'=-(ST_s+T_sS)/2$. Differentiating the positive normalized vacuum then yields exactly

$$
-m_s'=\sigma_s^2\langle v_s,(I+U_s)(I-U_s)^{-1}v_s\rangle.
$$

The inverse is only asserted at an individual finite regulator, where the top eigenvalue is isolated. There is no assumption of a uniform gap.

4. The integration over $s$, the inverse-energy bound and the positive-time bound follow with the stated normalization. In particular $\coth(aE/2)\ge2/(aE)$ and $e^{-tE}\le a\coth(aE/2)/(2et)$. The susceptibility choice is one common coupling for all energy windows and times. The all-source statement then follows from Cauchy–Schwarz against $U_s^kv_s$, for the actual source second moment.

The proof supplies a variance floor pointwise throughout the coupling interval, but its susceptibility ceiling is averaged or selected. The floor cannot be converted into a pointwise upper susceptibility bound. A peak at the isotropic endpoint remains compatible with all these estimates. No Wilson numerical control, quadrature, array or executable linked from the sources was accessed. The last paragraph of response-spectrum.md describes an earlier numerical control; that prose was displayed and is unused and unverified in this review.

## 2. Why an extensive bounded-action comparison does not close the endpoint

There is a simple quantitative obstruction to one possible attempt to transfer the selected result to the exactly isotropic endpoint. It concerns the bound obtainable by the full range of the slice action, not every possible local or renormalized comparison.

At fixed $N,\beta$, let $V=N^3$, $s=\beta+d$ with $d\ge0$, and let $S$ be the same orientation sum as in B4. Since $0\le S\le2V$, the raw-Haar physical transfer obeys the exact congruence

$$
T_s=A_dT_\beta A_d,\qquad A_d=e^{-dS/2},\qquad
e^{-dV}I\le A_d\le I.
\tag{1}
$$

Let $\lambda_j(T)$ be the positive eigenvalues in decreasing order, with multiplicity. The min–max principle, applied to the quadratic form after the invertible change of variable $y=A_dx$, gives

$$
e^{-2dV}\lambda_j(T_\beta)\le\lambda_j(T_s)
\le\lambda_j(T_\beta)\qquad(j\ge0).
\tag{2}
$$

For completeness, the generalized Rayleigh quotient is
$\langle y,T_\beta y\rangle/\|A_d^{-1}y\|^2$, whose denominator lies between $\|y\|^2$ and $e^{2dV}\|y\|^2$. The invertible map preserves subspace dimension, proving (2). This does not claim the operator order $A_dT_\beta A_d\le T_\beta$, which need not hold when the factors do not commute.

After dividing by each operator's own top eigenvalue, its ordered physical energies satisfy

$$
|E_j(s)-E_j(\beta)|\le\frac{2dV}{a}.
\tag{3}
$$

This is only an energy comparison for ordered eigenvalues. It does not identify their eigenvectors, the two vacuum wavefunctions, or the spectral measure of B4's centered observable.

If all that is known of the selected coupling is $0\le d\le\epsilon\beta$, then the bound available from (3) is $2\epsilon\beta V/a$. Making this error tend to zero would require

$$
\epsilon\beta V/a\longrightarrow0.
\tag{4}
$$

B4's selected spectral-weight decay instead uses $a/\epsilon\to0$. These requirements cannot both be met when $\beta V\to\infty$, since their product is $\beta V$. Even asking for a bounded error from (3) conflicts with that decay regime. The selected coupling might happen to be much closer to $\beta$ than the interval's width, but the selection theorem does not prove this. Better control of local responses, vacuum changes, or a renormalized comparison would be new input.

Equation (3) is not a lower bound on the true change of energy and is not a proof that near-isotropic continuum limits differ. It shows exactly why the available extensive comparison is insufficient to remove the selected-coupling qualifier.

## 3. G4's bounded heat-kernel statistic

The root read G4's [thermal-feature.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/0ad387de163dd0c443f066c5852789da86a329e9/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/electric-cutoff/matched-modes/thermal-feature.md) and [thermal-calibration.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/0ad387de163dd0c443f066c5852789da86a329e9/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/electric-cutoff/matched-modes/thermal-calibration.md) in full at 0ad387de. The sufficient overlap argument is valid.

With $K=U^s$, $h(x)=K^2(x,x)$, and multiplication $M=h^{-1/2}$, the bounded positive Gram kernel has operator $B=MK^2M$. Conditional Cauchy–Schwarz gives $h\ge1$ and $|Kv|^2\le h$ for every unit input. Uniform integrability of $h$, followed by $\|Kv-v\|\to0$, prevents a nearly stationary unit vector from putting all its mass where the normalization is tiny. The stated positive lower bound on $\langle v,Bv\rangle$ follows. Positivity of the transfer also gives $\|Kv-v\|^2\le1-\langle v,Kv\rangle$.

The accompanying rare-state example correctly separates bounded trace from this integrability requirement. Its centered unit eigenfunction has squared L1 norm tending to zero, so every kernel bounded pointwise by one loses its feature weight even though the trace registers the slow eigenvalue. A trace criterion for the gap need not pass through a bounded feature kernel.

For a uniformly bounded trace at fixed box and time, the diagonal integrability condition is equivalent to uniform absolute continuity of the periodic-slice law with respect to the vacuum law. The forward relative entropy suffices by the $x\log x$ tail estimate. The reverse orientation does not suffice: its ceiling follows already from $h\ge1$, and the rare-state example violates the desired conclusion. The fixed-box Maxwell entropy sum converges by exponential suppression in the Fourier radius and polynomial mode count. None of these steps proves the corresponding interacting Wilson condition or its uniform thermodynamic extension.

The canonical statistic depends on the full regulator heat kernel and vacuum. A lower bounded feature weight is therefore not yet the construction of a local continuum observable. This limitation is explicitly present in the source and remains in our disposition.

## 4. Disposition

The audited B4 and G4 statements survive within the qualifications above. B4 gives an actual selected-coupling Wilson spectral escape result, not an isotropic endpoint theorem. G4 gives a conditional way to detect an almost-stationary full state, not the missing interacting diagonal estimate. Our separate growing-window continuation works at the exactly isotropic point but for a different, specified readout; it shows that this readout also loses bounded physical-energy weight. No statement here controls the entire remaining fine-state compression or constructs the surviving slow continuum state required for the requested disproof route.

Analytical reviews, source-identity checks and the runtime hierarchy are distinct evidence types. No scientific computation, formal proof build or research-model prompt was used. Same-model-family agreement is not external certification.
