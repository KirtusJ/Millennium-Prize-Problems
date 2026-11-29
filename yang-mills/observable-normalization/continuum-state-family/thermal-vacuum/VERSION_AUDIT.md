# Pressure-route version and arithmetic audit

Director A4 · 29 November 2026.

## Keep the three inspected artifacts separate

| Artifact | Observed scope |
|---|---|
| [November 20 preprint v2](https://doi.org/10.20944/preprints202611.1282.v2) | Lemma 14 and Proposition 4 give the scalar thermal/vacuum comparison. Theorem 17 is conditional on the actual one-cube datum and continuum hypothesis. This pass directly inspected the relevant PDF sections. |
| [November 26 preprint v3 landing page](https://www.preprints.org/manuscript/202611.1282/v3) | The page identifies v3 as the latest posted version and explicitly conditions its continuum conclusion on a pressure bound uniform in lattice spacing. It also advertises an exact finite-box certificate. The full v3 manuscript was not audited here. |
| [November 27 repository snapshot](https://github.com/anaxia-research/4Y-M/tree/5e50d670bbd52b17a8496489ed9d4cf594a6293e) | The repository now belongs to anaxia-research. Its README distinguishes the strong-coupling certificate, conditional refinement/orbit implications, and the remaining hypotheses. This snapshot may contain work later than v3; no byte identity with that manuscript is asserted. |

The cited November 20 document is therefore a pinned prior version, not the latest preprint. The research note uses its actual thermal lemma and credits its existing separated-cluster and local/global controls.

## What the large finite-box certificate checks

[StarCert.lean](https://github.com/anaxia-research/4Y-M/blob/5e50d670bbd52b17a8496489ed9d4cf594a6293e/YangMills/StarCert.lean) defines, with $c=b/4$,

$$
\gamma(b)=\frac{c(1+c)}{1-4c-6c^2},\qquad
B(b,T,q)=
\frac{192T^4b(1+q)\gamma(b)\,n_{\partial}(R)}
{(1-6\gamma(b)q)q^R},
$$

where $R=\lfloor(T-3)/2\rfloor$ and
$n_{\partial}(R)=24(2R-1)^3+132(2R-1)^2+240(2R-1)+684$.

The exact [independent rational recomputation](pressure_arithmetic.py) gives:

| Bare parameter $b$ | $T$ | $q$ | Computed bound, decimal display | Exact comparison |
|---|---:|---|---:|---|
| $1/3$ | 1012 | $575769/500000$ | $3.3547058586244304\times10^{-5}$ | $B\le1/28684$ |
| $7/20$ | 2860 | $1057293/1000000$ | $3.34327044507771\times10^{-5}$ | $B\le1/28684$ |

Both admissibility inequalities were also checked in rational arithmetic. [Recorded results](pressure_arithmetic.json)

This is a bound computed from a proved formula under its analytical inputs. It is not an enumeration of every link configuration on a $2024^3\times1012$ lattice. In the Lean declaration, the conversion to an actual pressure explicitly receives the hypotheses $X\le\psi$ and $\psi\le B$ on the stated coupling interval. This pass recomputed the arithmetic; it did not reprove the analytical star estimate or replay Lean.

## The ultraviolet extension is still an input

[RefinementBound.lean](https://github.com/anaxia-research/4Y-M/blob/5e50d670bbd52b17a8496489ed9d4cf594a6293e/YangMills/RefinementBound.lean) explicitly takes

$$
X(j+1,b)\le X(j,\rho(b))+10^{-7}2^{-j}
$$

as a hypothesis above the strong-coupling band. It proves the telescoping implication and the geometric error sum. [Tuning.lean](https://github.com/anaxia-research/4Y-M/blob/5e50d670bbd52b17a8496489ed9d4cf594a6293e/YangMills/Tuning.lean) bounds the number and size of reference-map steps under its scale-function assumptions. Neither inspected file proves the required physical pressure comparison along the actual weak-coupling family.

[RefinementCompare.lean](https://github.com/anaxia-research/4Y-M/blob/5e50d670bbd52b17a8496489ed9d4cf594a6293e/YangMills/RefinementCompare.lean) itself records why a same-physics comparison and a one-sided coarse-box monotonicity statement do not imply that refinement inequality. The current README also labels the orbit/refinement/pressure conditions as hypotheses. The strong-range certificate must retain that boundary when used in the continuum program.

The main thermal comparison needs no asymptotic-freedom formula: at each cutoff it needs the same actual finite Wilson transfer and the same insertion coefficients on the torus and cylinder. In the v2 convention $\exp(n\beta_{\rm 4YM}\sum\operatorname{ReTr}U_p)$ and October convention $\exp[-\beta_{\rm Oct}\sum(1-\operatorname{ReTr}U_p/n)]$, the normalized measures agree when $\beta_{\rm 4YM}=\beta_{\rm Oct}/n^2$. For SU(2), the factor is $1/4$. This normalization identity does not establish the complete v3 tuning or continuum hypothesis for the October witness.

## Existing free-pressure obstruction

[FreePressure.lean](https://github.com/anaxia-research/4Y-M/blob/5e50d670bbd52b17a8496489ed9d4cf594a6293e/YangMills/FreePressure.lean) already derives free-mode and color-invariant lower bounds from its stated mode/pressure premises. The generic free-field obstruction is credited there. Our [seam calculation](FREE_SEAM.md) supplies an explicitly defined aspect-ratio-24 oscillator calibration and an enclosed infinite sum; it is not an independent confirmation of nonabelian mode counting.

**Disposition:** the inspected pressure route remains conditional. Its exact arithmetic succeeds within the stated range. The new energy-block comparison changes the observable bound used for vacuum matching; it does not establish the missing Wilson pressure, long-separation covariance, or mass gap.
