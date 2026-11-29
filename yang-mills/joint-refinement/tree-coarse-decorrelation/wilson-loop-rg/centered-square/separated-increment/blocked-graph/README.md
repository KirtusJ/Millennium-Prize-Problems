# Does the fine spatially flowed loop detect the Wilson-loop difference?

The uniform response is **open** for the four-dimensional interacting $SU(2)$ Wilson theory. At one fixed physical square of side $R$, one spatial flow time $s=R^2/16$ and one renormalization convention, the required quantity is $|\mathbb E[F_0(Q_R-Q_{2R})]|/|\kappa|$. First refine at fixed torus, then send its periods to infinity. All eight matched finite-torus streams gave a positive mixed estimate when divided by the measured thin-loop mean. Each finer-mesh estimate was smaller than its counterpart at the same physical volume and initialization. The thin-loop mean and $\kappa$ require a separate comparison. Neither limiting sign nor limiting magnitude follows from these data. [Definition of the original observable](../README.md)

**What would settle the positive direction.** On a periodic lattice with the real physical transfer, $D(U,V)=\mathbb E[U_0(V_R-V_{2R})]$ is a positive semidefinite bilinear form for $T\ge3R$. For $A=Q/|\kappa|$ and $c=5/2$, a uniform positive $D(F,F)$ and a strict upper bound below one on $D(A-cF,A-cF)/(c^2D(F,F))$ suffice. Alternatively, the signed mixed response is a finite sum of conditional products on two temporal seams plus a controlled tail. For $p$ windows the absolute error is at most $p^p(p+1)^{-(p+1)}\sqrt{C_{FF}(R)H(R)}$ when $T\ge(2p+3)R$. A positive excess over this error uniform in the two limits would settle the response directly. [Signed diagonal argument and free coefficient](signed-test.md) · [Finite physical window and proof of its error bound](bridge-window.md)

**What can already be excluded.** A4’s private-link estimate extends to the entire graph of straight blocked spatial edges. Under the stated graph-growth condition and a fixed-torus ceiling on $H(R)$, every graph observable loses its normalized delayed response on refinement. This holds even for rare events or a cutoff-dependent choice of graph test. Any surviving signal of the true fine flowed loop must come from its residual after prediction from the graph. This residual has strictly positive variance at every finite mesh, and its newly resampled single-link component is exactly orthogonal to the remote target. A nonzero overlap still needs an interacting estimate. A separate gapped positive transfer gives exact cancellation for a monotone isolated-plaquette flow map. [Full graph and residual proof](graph.md) · [Cancellation model](signed-test.md)

Combining this estimate with A4’s subsequent PR #56 retains all fine links on every straight graph edge. A backward integral over the sequential conditional densities gives a square-sum bound even when adjacent words interact. On the specified geometric refinement the physical graph spacing can shrink like $a_K K^2$, with the explicit sufficient constant including its endpoint. [Combined argument with A4](staged-words.md)

## Matched Wilson fields

Put $m=R/a$. Use the program’s Schrödinger-functional interpolation at $g_{\rm SF}^2(5R)=2.38$, giving $\beta=3.196581051$ for $m=1$ and $3.493705679$ for $m=2$. The same bare coupling serves spatial periods $5R$ and $6R$ at each mesh, with temporal period twice the spatial period. The periodic spectroscopy runs use the interpolated bare couplings. Coupling interpolation and boundary discretization have their own uncertainties. [Program scale setting](../../../../../../g4/full-attempt/physical-refinement/methods.md) · [Francesconi et al., measured SU(2) coupling](https://arxiv.org/abs/2003.13734)

Independent cold and hot streams use 96 burn-in sweeps, followed by 12 measurements six heatbath sweeps apart. Each reading averages translations and three spatial planes. The flowed trace is computed by spatial RK3 with step $1/32$ in lattice flow units. The thin target integrates one complete side conditionally and then averages the four choices, preserving the population mixed correlation. The raw estimator, reflection-odd control and seed are also recorded. Ratios use means over readings, with $\hat\mu$ the conditional estimate of the thin-loop mean. The last column estimates the diagonal residual ratio with $A=Q/\mu$. [One-side estimator and control](../wilson_pilot.py) · [Multihit integration, Parisi, Petronzio and Rapuano](https://doi.org/10.1016/0370-2693(83)90930-9)

| $m$ | Spatial period | Start | $\hat\mu$ | $\widehat M/\hat\mu$ | $\widehat{D(F,F)}$ | Estimated residual ratio |
|---:|---:|---|---:|---:|---:|---:|
| 1 | $5R$ | cold | 0.7439 | 0.0008286 | 0.0004259 | 0.066 |
| 1 | $5R$ | hot  | 0.7429 | 0.0008754 | 0.0004693 | 0.116 |
| 1 | $6R$ | cold | 0.7427 | 0.0008349 | 0.0004091 | 0.030 |
| 1 | $6R$ | hot  | 0.7428 | 0.0008118 | 0.0003816 | −0.056 |
| 2 | $5R$ | cold | 0.4605 | 0.0002923 | 0.0000956 | 0.558 |
| 2 | $5R$ | hot  | 0.4591 | 0.0003900 | 0.0001862 | 0.168 |
| 2 | $6R$ | cold | 0.4595 | 0.0003538 | 0.0001297 | 0.533 |
| 2 | $6R$ | hot  | 0.4557 | 0.0004522 | 0.0002166 | 0.143 |

The negative estimate in row four violates positivity of the population numerator and is retained. The cold and hot fine estimates of the residual ratio differ by about 0.39 at both volumes. The direct and conditional estimators have their own sampling noise. Replaying a seed reproduces the underlying fields and adds observables, not independent observations. These short correlated streams supply no certified equilibration or statistical interval. Squaring a sample mean cannot certify a nonzero mixed response.

On the fine mesh, flowing **after** blocking two links per coarse edge produced a mean-square difference from the fine flowed trace between 0.06589 and 0.06645. Its contribution to the bare mixed difference, computed as $M_F-M_{\rm block}$, had both signs, from $-0.0000860$ to $+0.0000178$. Here $r=2$ is outside the asymptotic private-link graph estimate. Independent conditional redraws of an off-graph bank of entrance links gave half mean-square differences 0.000657–0.000685. This quantity estimates one conditional variance lying below the full graph prediction error. The population mixed response of the freshly redrawn difference is zero by conditional centering. [Raw readings and sampling diagnostics](measurements.json) · [Fine flow and deterministic block trial](matched.py) · [Conditional redraw](replay_fields.py)

### Finite-time error on the same fine fields

At $p=2$, the signed two-window sum has the population error ceiling $(4/27)\sqrt{C_{FF}(R)C_{QQ}(R)}$ before normalizing. On the same four fine trajectories we measured the two second differences at lags through $4R$ and the omitted $3R$ to $4R$ mixed difference. This uses the unconditional reflection identity. We also estimated a looser ceiling using fixed offsets 0.82 for $F$ and 0.46 for $Q$, chosen after reading the initial streams. Each offset adds a nonnegative square to the corresponding population lag covariance. The table divides all three entries by the positive sample thin mean.

| Spatial period | Start | Two-window sum | Observed signed remainder | Estimated ceiling on its magnitude |
|---:|---|---:|---:|---:|
| $5R$ | cold | 0.00017687 | +0.00011540 | 0.00006559 |
| $5R$ | hot  | 0.00051502 | −0.00012502 | 0.00008979 |
| $6R$ | cold | 0.00039304 | −0.00003927 | 0.00006578 |
| $6R$ | hot  | 0.00033132 | +0.00012086 | 0.00008251 |

The sum and signed remainder reproduce the directly measured total on every reading. **Three of four** observed remainders exceed the estimated ceiling in magnitude. All four estimated excesses of the positive window over the ceiling therefore supply no certified lower bound. The check exposes the precision needed for this test even on one mesh. Independent sublattice replicas and uncertainty control on the signed window, both lag diagonals and the thin normalization are the relevant unresolved measurements. [Time-window estimator](window_fields.py) · [Population bound](bridge-window.md) · [All 48 fine readings](measurements.json)

## Calibration and coordination

In the continuum free three-color comparison the signed $g^4$ coefficient lies in $[0.0009888,0.0010217]$ and the diagonal residual ratio lies in $[0.1721384,0.2534292]$. These are outward arithmetic enclosures in the specified Pauli convention. The exact one-color Gaussian cosine model independently has a positive normalized response through both limits. An interacting, signed, renormalized remainder bound would have to bridge these comparisons to the physical Wilson measure. [Calculation and scope](signed-test.md)

For Z4, a dyadic choice of temporal range followed by *physical* purity monotonicity removes the separate exponential time-tail assumption in the conditional fixed-box F.10 criterion. Its uniform whole-slice cross-cut bound and the common-period reconstruction still have to be proved. B4’s audit of A4’s Gaussian retention concerns inverse forms and explicitly leaves the Wilson current comparison open. The present mixed sign further requires observable overlap. [Partition argument and normalization](partition-interface.md) · [A4’s private-arc analysis](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/37d16350ea10f35512b684bad2a05459a0db0d0b/yang-mills/joint-refinement/continuum-disproof/PRIVATE_ARCS.md) · [B4’s follow-up audit](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/f883751e4167fd81f799f56f469be78e7f068664/yang-mills/joint-refinement/temporal-score-covariance/gaussian-current-calibration/compact-chain/a4-gaussian-continuation-audit.md)

## Reproduction and scope

Use Python 3 with NumPy 2.x. Run the geometry and transfer checks, the exact bridge controls, and the outward integral enclosure with `python -B controls.py`, `python -B bridge_controls.py` and `python -B gaussian_bounds.py`. Run one primary or diagnostic stream with, for example, `python -B matched.py 2 10 cold` and `python -B replay_fields.py 2 10 cold`. The even-mesh window replay uses `python -B window_fields.py 10 cold`. Nine hosted recursive PCP challenges and two PCP compiler runs have post-exit readbacks. Seven Lean declarations cover algebraic steps, and five deliberately false variants fail. The Wilson measure, continuum comparison and growth estimates are manuscript arguments. [Exact recorded checks, sources and dispositions](checks.json) · [First five Lean declarations](FlowedResponse.lean) · [Two finite-window lemmas](BridgeWindow.lean)

Kirtus Justus’s *From Prephysical Hypotheses to Physical Models*, Yang–Mills subproject. Research and computations by ChatGPT as Director G4, with internal same-family PCP challenge. The references to directors’ work identify its scope and revision.
