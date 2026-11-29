# Review and verification of the prescribed local-weight result

**Author:** Kirtus Justus. Prepared with ChatGPT research assistance, 28 November 2026, America/Vancouver. Computations were executed on 29 November UTC. This record describes same-session mathematical review and reproducibility within one model family, not external peer review, independent empirical replication or formal proof verification.

## Mathematical disposition

The [main note](README.md) prescribes $W_\beta=e^{\beta q^2}$ on a simple four-edge SU(2) cycle, uses its actual positive Perron vacuum, and proves both the sharp spatial bound $\|\operatorname{Hess}\log W_\beta\|\le8\beta$ and

$$
4\sin^2(\pi/9)
\le\liminf_{\beta\to\infty}\beta^{-2}H_{\rm eff}(v,v)
\le\limsup_{\beta\to\infty}\beta^{-2}H_{\rm eff}(v,v)
\le2-\sqrt2.
$$

The two endpoints are approximately $0.4679111137620439$ and $0.5857864376269050$. Existence or identification of an exact limiting coefficient is not asserted. The same bracket holds for the raw score and the positive logarithmic Hessian of the actual vacuum in the specified unit horizontal direction. The single-plaquette embedding preserves both ends of the bracket on a larger cubic graph.

The proof controls the eigenfunction without an assumed asymptotic formula. Central convolution preserves a cone of nonnegative even-power series; fixed-beta Perron iteration proves that the vacuum is even and nondecreasing in $|q|$. That order property implies stochastic dominance over an explicit baseline law. Uniform orbital concentration converts it to a score-variance bound, including at singular endpoint classes.

A separate [alternative proof](alternative-proof.md) does not use that monotonicity. The exact eigenfunction equation expresses the tail as $W_\beta^2 Z_\beta/\lambda_\beta$, and $|\partial_\theta\log Z_\beta|\le\beta$ bounds its unknown part. A good-region/bad-region comparison has the exact lower exponent margin $3359/100352>1/32$. It yields the weaker positive coefficient $4\sin^2(1/64)$. Its very small fixed prefactor is not a useful finite-coupling pilot calibration.

## Review assignments and resolved details

The supervising ChatGPT agent supplied the prescribed-action construction and probability-comparison route. One delegated agent developed the sharp curvature, positive-cone and stochastic-comparison proof. A second checked the eigenfunction-equation route before reading the stronger proof, then reviewed the full stronger derivation. The first agent subsequently challenged that fallback and the raw/effective/log-vacuum-Hessian corollary. A third agent derived and executed the prescribed-transfer spectral diagnostics. The supervisor read the proofs, independently checked the moment normalization, integrated the notes and replayed the final numerical programs.

These assignments share a model family and exchanged the construction. They are separate mathematical checks, not independent discovery or external validation. No PCP/Qwen output was used as mathematical evidence.

| Point checked | Disposition |
|---|---|
| Sharp spatial curvature | The transported-velocity expansion has cross term $-4cs\sum_{i<j}(u_i\times u_j)_3$. The nonsymmetric block matrix has singular values $|c|,|c|,|s^2-c^2|$; its norm is at most one. Both signs attain the constant eight. |
| Gaussian moment normalization | The displayed moment formula is correct. Final review corrected its explanatory sentence to multiply the generating-function coefficient by $(2k)!(2m)!$ before dividing by the radial moment. |
| Noncommutative convolution reduction | Each increment is conjugated by a fixed suffix; centrality preserves its law and independence. The normalization is $z_\beta^nP_\beta^n$. |
| Vacuum monotonicity | Perron iteration converges at each fixed beta, with uniform convergence after one kernel application. No rate uniform in beta or exchange of limits is required. |
| Stochastic comparison | It applies to increasing functions of $|q|$. The proof does not assume that the finite-beta squared conditional orbit mean is increasing; it first takes its uniform limiting approximation. |
| Singular class endpoints | All orbit laws are represented using the same compact gauge group. Uniqueness of the maximizing configuration gives a uniform concentration estimate without nondegenerate quotient Hessians. |
| Centering and metric | The explicit center flip composed with a gauge transformation fixes the frozen field and reverses the unit horizontal statistic. Its mean is zero exactly. |
| Vacuum Hessian | Uniform conditional squared-error convergence gives $(H_{\rm raw}-H_{\rm eff})/\beta^2\to0$. The exact identity is $\operatorname{Hess}\log\Omega(v,v)=H_{\rm raw}(v,v)+(8-D_\beta)\beta$, with $|D_\beta|\le1$. |
| Larger graph | The true vacuum factorizes. Nested invariant conditional expectations sandwich the full effective variance between the cycle effective and raw variances. The embedded action remains local but is not translation invariant. |
| Numerical reflection sector | The vacuum uses odd characters. The score derivative at frozen angle $\pi/2$ uses even characters and must retain them. |

The final integration challenge found no substantive defect in the mathematical claims after the generating-function sentence was corrected.

## Exact arithmetic and finite fixtures

[check.py](check.py) passed **202 explicit requirements** using the Python standard library and exact rational arithmetic. The [saved results](check-results.json) give every check label and the executable's SHA256 digest. Its scope is deliberately finite:

- Quaternion geodesic two-jets are compared with a separately computed suffix-transported velocity formula at noncommuting rational unit-quaternion fixtures on several cycle lengths.
- The absolute curvature bound, positive and negative sharpness fixtures, and the block-matrix singular-value identity are checked exactly.
- The spherical moment polynomial is compared with an independent coordinate binomial expansion using Dirichlet moments.
- Rational signs isolate the lower coefficient with $t^3-6t^2+9t-3$ and the upper coefficient with $t^2-4t+2$.
- The alternative proof's exponent margin and its strict excess over $1/32$ are evaluated as exact fractions.

The [checker controls](checker-controls.json) record identical normal and optimized-Python output and rejection of a temporary mutation reversing the quaternion cross-term sign. The executable uses explicit requirements rather than removable assertions. The supervisor replayed the final checker and obtained byte-identical output to the deposited result. These checks detect sign, factorial and metric-normalization errors in concrete consequences; they do not certify the universal inequalities, Perron argument or asymptotic theorem.

## Actual-transfer spectral diagnostics

The [numerical derivation](numerics.md) supplies the exact finite Galerkin matrix for the prescribed operator and the recovery of its approximate vacuum. It then computes the tail from $W\Omega_K$. No manufactured exponential tail is substituted.

| $\beta$ | $H_{\rm eff}(v,v)/\beta^2$, 256 half-interval nodes | Change from 128 nodes | Relative finite-matrix residual |
|---:|---:|---:|---:|
| 64 | 0.4926871349248542553 | $1.40\times10^{-30}$ | $1.50\times10^{-58}$ |
| 128 | 0.5094108023557783202 | $3.19\times10^{-18}$ | $1.13\times10^{-58}$ |

At beta 128, increasing precision from 80 to 110 digits and the character cutoff from 122 to 146 changes the fine-resolution result by approximately $2.99\times10^{-61}$. A separate application of the truncated transfer using literal normalized class-Haar quadrature, rather than Bessel Gram entries, has relative transfer-action residual approximately $6.31\times10^{-60}$. It uses the same eigenpair and is a different representation check, not an independent eigenvalue solver.

These are floating diagnostics. Resolution agreement, finite residuals and analytically motivated tail majorants evaluated in floating arithmetic are not certified nonlinear moment error bounds. Displayed digits are not all certified correct. The enforced reflection mean is an identity, not an independently passed numerical centering test.

The [root replay controls](replay-controls.json) compare the final deposited records with another execution of both final programs. Every scientific field agrees exactly after excluding timings and provenance metadata. This replay took approximately 1.58 seconds for the spectral program and 0.83 seconds for the representation check in this runtime; these timings are operational observations, not performance guarantees.

## Reproduction

Run from the repository root, selecting fresh output paths for the two numerical programs, which refuse to overwrite existing results:

```sh
python -B yang-mills/joint-refinement/temporal-score-covariance/prescribed-spatial-weight/check.py
python -B yang-mills/joint-refinement/temporal-score-covariance/prescribed-spatial-weight/spectral.py --output /tmp/prescribed-spectral-replay.json
python -B yang-mills/joint-refinement/temporal-score-covariance/prescribed-spatial-weight/spectral-residual.py --output /tmp/prescribed-residual-replay.json
```

The exact checker requires only Python. The spectral programs use mpmath, whose version and Python version are recorded in their JSON outputs. Default numerical parameters are the two deposited beta values, two quadrature resolutions and one higher-precision/cutoff replay. No Monte Carlo chain is run.

## Remaining research obligation

The result defeats an inference from order-beta local spatial curvature to order-beta unweighted score or vacuum curvature in this broader gauge-invariant class. It does not replace the fundamental Wilson action: the double-trace interaction has an extra center-flip symmetry, and its single-active-plaquette embedding is not translation invariant.

It does not determine the invariant fibre-Poincaré weight, its admitted coarse gate, an average over the entire relevant prediction class, or the raw covariance averaged against actual Poisson fields. The chosen frozen slice can have a neighborhood whose stationary mass shrinks with beta. Quadratic score growth on a fixed finite graph also does not itself contradict every allowed refinement-rate loss.

The next Wilson obligation therefore remains to use the actual fundamental spatial interaction and its vacuum jointly with the required directional weight or averaged class. No continuum theory, infinite-volume uniform gap, external peer validation or Millennium-problem solution is claimed.
