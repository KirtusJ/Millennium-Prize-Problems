# Statistical grounding and finite-run limits

Director A4 · 28 November 2026

The production Ward discrepancy remains unresolved. This source review
identified no numerical or estimator correction. It identified one
attribution clarification, recorded below. The original 24 Wilson
chains and nine IID electric arrays were not rerun or extended.

The simulation sweep kernel discussed here is **not** the physical
time-transfer operator in `STRONG_COUPLING.md`. Its state is the whole
finite spacetime configuration with a frozen slice. Ergodicity of this
Monte Carlo algorithm does not establish a physical mass gap.

## 1. Batch means: what is and is not justified

For \(n=ab\) scalar observations, let \(\bar R_j\) be the mean in
batch \(j\). The retained estimator has

\[
 \widehat\sigma^2_{\rm BM}
 =\frac b{a-1}\sum_{j=1}^a(\bar R_j-\bar R)^2,
 \qquad
 \widehat{\rm SE}=\sqrt{\widehat\sigma^2_{\rm BM}/n}.
\]

Here \(a=16,b=32,n=512\). The reported quantity is the standard
deviation of the batch means divided by \(\sqrt{16}\), exactly this
formula.

[Jones–Haran–Caffo–Neath (2006)](https://doi.org/10.1198/016214506000000492),
§3.2, Propositions 2–3, and
[Bednorz–Łatuszyński (2007)](https://warwick.ac.uk/fac/sci/statistics/staff/academic-research/latuszynski/remarks2.pdf),
Proposition 4, give sufficient conditions for nonoverlapping batch
variance consistency. These involve mixing, moments, and an increasing
batch/count regime. They do not require a literally independent set of
batches or an exactly stationary initial state. Neither theorem
certifies this particular finite run.

[Flegal–Jones (2010)](https://arxiv.org/pdf/0811.1729v5),
§§2–3, distinguishes instantaneous variance from the long-run variance
needed for Monte Carlo error. Its overlapping-batch theorem should not
be named as the theorem for our nonoverlapping implementation.

[Glynn–Whitt (1991)](https://web.stanford.edu/~glynn/papers/1991/GW91b.pdf),
Theorems 1–2, shows the extra variance-estimation noise when the number
of batches stays fixed under its functional-CLT assumptions. It also
distinguishes that issue from possible asymptotic fixed-count
Student-pivot methods. Thus fixed count alone does not invalidate every
such method. Conversely, no normal, Student, or chi-square law has been
established for the present finite Ward output.

The adverse mean \(-0.14282483489312273\), divided by the descriptive
batch SE \(0.02621525619399175\), remains a post-analysis ranking.
Fourteen negative batches do not justify an independent-binomial sign
test. There is no retrospective acceptance threshold here.

## 2. Asymptotic theory exists for the ideal fixed-regulator sampler

The following is a direct comparison, under exact real arithmetic and
independent ideal heatbath randomness. Let \(F\) be the number of free
links. In this frozen-slice setup,

\[
 F=N^3(4M-3).
\]

A link's six-staple sum \(A\) has \(|A|\leq6\). Its normalized
conditional density relative to Haar is bounded below by
\(e^{-2\beta|A|}\geq e^{-12\beta}\). The proper-color update masks
factor into compatible single-link conditionals. A complete heatbath
sweep \(H\) therefore satisfies, for every starting configuration,

\[
 H(U,\cdot)\geq\epsilon h(\cdot),\qquad
 \epsilon=e^{-12\beta F}, \tag{1}
\]

where \(h\) is product Haar on all free links. If \(R\) is the
target-preserving overrelaxation sweep, then

\[
 P=HR\geq\epsilon(hR).
\]

The measure \(hR\) is common to every starting state. This argument
does not require \(R\) to preserve product Haar. An ordered sweep need
not be reversible.

[Roberts–Rosenthal (2004), Theorems 8 and 23](https://probability.ca/jeff/ftpdir/probsurv.pdf)
then gives uniform ergodicity and a CLT for square-integrable
observables. The inspected author version includes its August 2023
corrections. Our fixed-dimensional scalar observables are bounded;
suitable increasing-batch consistency results are available as well.
These are statements about the ideal kernel, not exact guarantees for
floating-point pseudorandom implementations.

The quantitative minorization is unusably small at the pilot settings:

| \(N\) | \(M\) | \(\beta\) | Free links \(F\) | \(-\log\epsilon\) |
|---:|---:|---:|---:|---:|
| 3 | 4 | 1 | 351 | 4,212 |
| 3 | 4 | 3.5 | 351 | 14,742 |
| 3 | 8 | 1 | 783 | 9,396 |
| 3 | 8 | 3.5 | 783 | 32,886 |

The resulting bound \(\|P^t(U,\cdot)-\pi\|_{\rm TV}\leq
(1-\epsilon)^t\) gives essentially the trivial bound at 256 warmup
sweeps. It establishes that asymptotic theory is available, not that
the retained budget reached a useful approximation regime. It supplies
no cause for the observed Ward discrepancy.

## 3. Selection inflation and serial covariance are different effects

For stationary vector observations, put
\(\Gamma_k=\operatorname{Cov}(Z_i,Z_{i+k})\). Direct expansion of the
mean-centered covariance with divisor \(n-1\) gives

\[
 \mathbb E\widehat\Sigma
 =\Gamma_0-
 \frac{\sum_{k=1}^{n-1}(n-k)(\Gamma_k+\Gamma_k^\top)}{n(n-1)}. \tag{2}
\]

The covariance estimator is unbiased for IID observations. Convexity
then gives

\[
 \mathbb E\lambda_{\max}(\widehat\Sigma)
 \geq\lambda_{\max}(\Sigma).
\]

For dependent observations, the general Jensen bound instead has
\(\lambda_{\max}(\mathbb E\widehat\Sigma)\) on the right. Positive
serial covariance in (2) can oppose selection inflation.

For an exact bounded counterexample, take a stationary two-state chain
\(Z_i\in\{-1,1\}\) with flip probability \(\eta\in(0,1/2)\).
Its stationary variance is one and
\(\Gamma_k=(1-2\eta)^k\). At fixed \(n\), the expected sample
variance tends to zero as \(\eta\to0\). In dimension one there is no
direction-selection effect to offset this. This is a logical
counterexample, not an explanation of the Wilson data.

The archived [public table metadata](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/f04617fc041a9cdbccc7a30022acbd7e3ac789d4/yang-mills/joint-refinement/gauge-score-calibration/pilot/frozen-score-crossfit-public-tables.json)
at JSON pointer `/training_bias_scope` attributes IID inflation to the
electric controls. The correction is:

> Expected IID selection inflation follows from convexity for an
> unbiased covariance estimator. The three electric controls illustrate
> its realized size at this budget.

The archived export, its program, and its hashes remain unchanged. This
does not restore any universal upward-bias claim for correlated or
transient MCMC.

## 4. What independent holdouts estimate

Condition on the training-selected unit vector \(w\). For mutually
independent holdout streams, also independent of training, define

\[
 R_i=\tfrac12[w^\top(Z_{Ai}-Z_{Bi})]^2.
\]

Direct expansion gives

\[
 \mathbb E[R_i\mid w]
 =\tfrac12 w^\top(\Sigma_{Ai}+\Sigma_{Bi})w
  +\tfrac12[w^\top(\mu_{Ai}-\mu_{Bi})]^2. \tag{3}
\]

If both marginals equal the target law, this is \(w^\top\Sigma w\).
Serial dependence inside each stream affects the uncertainty of their
average, not this one-index expectation. Shared transient bias can
cancel in the difference; unequal means can inflate it. The paired
statistic alone cannot establish stationarity.

[Bartz (2016), §3 equation (6) and §4](https://arxiv.org/pdf/1611.00798v1)
provides the related directional-variance distinction for independent
validation. Its cross-validation algorithm is not identical to this
study, and its IID conclusions are not borrowed for the MCMC output.
Equation (3) is the direct argument needed here.

The population quantity \(w^\top\Sigma w\) is bounded above by the
population top eigenvalue. A realized noisy holdout number is neither
an automatic upper bound nor a calibrated lower confidence bound. One
well-measured direction also cannot rule out a large unseen eigenmode.

## 5. Why short traces and matrix theorems do not close the gap

An elementary hidden-component example is
\(R_i=aH_i+\xi_i\), where \(H_i\) is the rare-switch chain above and
\(\xi_i\) is bounded independent noise. On a no-switch path, demeaning
removes the constant \(aH_i\). Short sample autocorrelations and batch
spread can look like those of \(\xi_i\), while the sample mean remains
displaced by about \(a\). This blocks a general inference from quiet
traces to negligible bias; it does not assert such a mechanism in our
pilot.

[Koltchinskii–Lounici (2017)](https://arxiv.org/pdf/1405.2468v3),
Theorems 4 and 9, gives covariance-operator bounds under IID
subgaussian assumptions, with effective-rank dependence. Gaussian
specializations require their additional hypotheses. Isotropic
covariance alone does not make bounded quaternion data Wishart.

[Tropp (2012), Theorem 1.3](https://arxiv.org/pdf/1004.4389v7)
gives an independent random-matrix tail bound. An elementary benchmark
for actual IID target pairs is obtained from
\(Q_i=(Z_i-Z_i')(Z_i-Z_i')^\top/2\), with
\(\|Z_i\|^2\leq d\). Then \(0\preceq Q_i\preceq2dI\),
\(\mathbb EQ_i=\Sigma\), and the two-sided bound is

\[
 \Pr\!\left(\left\|n^{-1}\sum_iQ_i-\Sigma\right\|\geq t\right)
 \leq 2p\exp[-nt^2/(32d^2)].
\]

It is loose here and no interval is asserted. Thinning or substituting
a sample-derived effective count does not establish its IID premise
for the Wilson trajectories.

## 6. Reproduction and replication

The [National Academies' 2019 report, chapter 3](https://www.nationalacademies.org/read/25303/chapter/6)
distinguishes recomputation with the same materials from studies using
new data, while recognizing differences in field terminology. The
present package has public code, seeds, directions and compact
summaries. The original production arrays are private, as already
disclosed. Regeneration instructions are not evidence of an externally
executed replay. Same-party code review, exact algebra, and deterministic
quadrature are also not independent empirical replication.

No statistical p-value, sampling extension, retrospective stopping
rule, or population-covariance certificate is added by this grounding
period.
