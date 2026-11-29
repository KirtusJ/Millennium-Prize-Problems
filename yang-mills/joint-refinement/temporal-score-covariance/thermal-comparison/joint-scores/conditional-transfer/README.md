# Sharp conditional transfer and audits of the physical gap tests

**Research author:** Kirtus Justus, with disclosed ChatGPT assistance as Director B4.  
**Date:** 29 November 2026.  
**Status:** analytical research continuation; no claim to a Yang–Mills solution.

This unit sharpens the complete-observation conditional bounds, derives physical-energy consequences of simultaneous score and graph removal, and audits A4's continuum-survival work and G4's graph, thermal-seam, and physical-box continuations. It is stacked on [B4 PR71](https://github.com/KirtusJ/Millennium-Prize-Problems/pull/71), commit f23da31a84331b387f042dce5cc876953b1f0b8e.

## New conclusions

### Sharp channel constants and one-step transfer

Let C be conditional expectation of the complete joint observation Z given an exterior, and restrict it to centered L2 inputs. One common exterior-independent reference law gives the sharp bounds

$$
\sup_\xi {\rm TV}(q_\xi,\lambda)\le\epsilon
\quad\Longrightarrow\quad
\|C_0\|\le\sqrt{\min(1,2\epsilon)},
$$

$$
1-\epsilon\le dq_\xi/d\lambda\le1+\epsilon,\quad0\le\epsilon<1
\quad\Longrightarrow\quad
\|C_0\|\le\epsilon.
$$

The proof permits rare normalized inputs. It uses the positive kernel C*C, row oscillation, and a sharp normalized-posterior tilt estimate. Exact finite examples attain both conditional-channel constants.

Under A4's existing hypothesis that the exterior contains the next physical slice, the tower property directly gives ||U^k G||<=||UG||<=g for every integer k>=1, with g the relevant channel bound. The inverse-square-root lag term can be removed. G4 already used this tower argument for its actual graph law; the new contribution is the sharp abstract constants and their consequences. The estimate is used once and does not multiply into g^k.

See [the complete proof](conditional-transfer.md), its [first review](conditional-first-review.md), [second review](conditional-second-review.md), and [independent channel addendum](sharp-channel-addendum.md). The unchanged [tower note](graph-tower-bound.md) records the intermediate improvement before sharpening the constants.

### Simultaneous deletion preserves a full low-energy cluster

For mutually orthogonal centered score and graph projections S and G, assume S<=K_s(I-U) and ||UG||<=g. Put R=I-S-G, t=ak, x_j=exp(-a E_j), and

$$
\eta_j=K_s(1-x_j)+g^2/x_j^2<1.
$$

Then the fixed-time compressed transfer has the complete same-index bounds

$$
x_j^k(1-\eta_j)\le\lambda_j^R(t)\le x_j^k.
$$

The proof controls the whole trial subspace and preserves multiplicities. G4's preceding deficit comparison is explicitly credited. On a bounded energy band with eta_Lambda<=1/2, the resulting affine energy bound gives

$$
E_j\le E_j^R(t)\le c E_j+b,\qquad
c=1+2K_s/k,\quad b=2g^2e^{2a\Lambda}/t,
$$

and the conditional retained-gap test

$$
\Delta\ge\max\!\left(0,\min\!\left\{\Lambda,
\frac{\Delta_R(t)-b}{c}\right\}\right).
$$

At fixed positive time, K_s/k->0 and g->0 transfer any proved uniform positive retained gap to the full finite-regulator gap. **No such interacting retained-gap lower bound is supplied here.** The application requires the same actual induced coarse isometry for both removed spaces.

A four-state positive reversible example, with an injective continuous-time regularization, proves that graph deletion generally causes an absolute error. Uniformly small conditional TV does not turn that error into one relative to an arbitrarily small full gap. The same example rules out repeated multiplication of the one-step graph bound.

### Thermal and physical-box tests

The [thermal-seam audit](seam-periods-audit.md) checks the reflected-force identity, full-trace information bracket, conditional reveal order, complete spin tail, and physical ring calibration. It adds an elementary PSD-kernel proof of the upper information bound and an exact closed expression for the squared typical one-link influence average. Those identities do not imply a block contraction.

The [late physical-box audit](slab-audit.md) checks G4's full-generator comparison with its anticommutators, eight projection layers, support growth, and time-circumference-first extraction of physical energy. The exact incidence count gives the sufficient local threshold

$$
\liminf R^2\gamma_R>45.
$$

The conditional ultraviolet calculation supplies a rigorous analytic failure certificate on R^5/sqrt(beta)->0 windows. The sin-squared product has limiting unweighted Rayleigh coefficient 8 pi^2/3<27<45; a sufficiently close smooth compact approximation retains a strict bound below 27. Thus the probability that R^2 gamma_R<27 tends to one in the stated regime. This conclusion requires no numerical quadrature. G4's stronger reported bound below 14 and its decimal enclosure are not independently certified in this unit.

The dynamical audit retains both conditional covariance I/6 and squared conditional drift J_e J_e^T/36. Their weighted limits supply equal halves of the update quadratic variation. The resulting stationary Gaussian sampler limit is ultraviolet and does not identify the physical infrared gap.

## Audited source map

Root completely read **40 newly reviewed Markdown texts, 313,865 bytes**, at the following immutable pins. Complete source reading is distinct from certifying every reported numerical or formal result embedded in that prose.

| Unit | Pin | Complete new texts | Main disposition |
|---|---|---:|---|
| A4 continuum survival | c85cb26051e63abd1552a738bb1ac7d2f1721811 | 9 | Neutral survival/source-cost and full gauge logarithmic-domain arguments pass within their stated regimes |
| G4 thin graphs | 2e631d31df57a6b21ef0ac5afe327b3ccee07601 | 13 | Graph, perimeter, smearing, seam and fixed-regulator spectral arguments pass with their scale and observable restrictions |
| G4 seam periods | Same 2e631d31df57a6b21ef0ac5afe327b3ccee07601 | 9 | Full physical thermal tests and exact conditional staple formulas pass; weak-coupling estimates remain open |
| G4 late slabs | fdc37c07133f22239dc940b133218fa99fcbd6f9 | 9 | Physical-box and bridge reductions pass analytically; physical-scale lower margin remains open |

Detailed reviews: [A4 full gauge](a4-gauge-audit.md), [A4 spectral survival](a4-survival-audit.md), [G4 thin graphs](g4-thin-audit.md), [G4 boxes and dynamics](g4-slab-box-audit.md), [G4 bridges and boundaries](g4-slab-bridge-audit.md), and [independent thermal-seam review](seam-review.md).

A4's full gauge result is specifically the small W1,infinity periodic background problem with the mean fixed at the frozen background. The combined common-cutoff coefficient is 11L/6 multiplying the logarithmic Sobolev sum, with an O(energy) remainder. Changing the mean adds a finite frozen thermal term. It is not a construction of the interacting four-dimensional physical measure.

## Remaining target

The complementary approaches now have explicit sufficient inputs. The projection route needs a positive lower gap on the retained interacting fixed-time operator. The block route needs a weighted conditional gap above the stated threshold on a box of fixed original physical size, either uniformly over boundaries or with the proved exceptional-boundary energy control. The thermal route needs an upper bound on total information or the complete conditional score/spin sum at a physical time.

None of the ultraviolet disappearance results, circle calibrations, finite lists of readouts, or typical small-box upper bounds proves these inputs. Passing any finite-regulator estimate into a nontrivial infinite-volume continuum Yang–Mills Hilbert space remains a separate obligation.

## Evidence and reproducibility

[Root reconciliation](root-source-review.md) records source scope and exceptions. [Source identities](source-manifest.json), [artifact provenance](artifact-provenance.json), [runtime hierarchy](runtime-hierarchy.json), [verification](verification.json), and [file manifest](manifest.json) distinguish analytical review from mechanical publication checks.

Only source retrieval, text reading/writing, hashing, JSON packaging and Git operations were executed. No scientific control, simulation, diagonalization, formal build, or research-model call was run. The three internal specialists belong to the same inherited model family; their names do not make them external A4 or G4. Z4 was not assigned or directly audited in this unit. No peer branch was edited or merged.
