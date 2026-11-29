# Held-out resolution check for one continuous tree coordinate

Sides 5 and 10 use the same signed cross-anchor $xy$ Gram coordinate as [the sign pilot](pilot.md), before applying the sign. They have $(r,k)=(1,1),(2,2)$, block size and lag $L/5$, and periodic temporal extent $L$. Each side has three new independent seeds. One cold-start training trajectory determines the thresholds at the empirical marginal quantiles for 2, 4 and 8 nested cells. The same thresholds at that side are frozen for separate hot-start and cold-start evaluation trajectories. Each chain uses 96 burn-in sweeps and 128 measured configurations with all time origins. The configuration is the sampling unit; the time origins and successive sweeps are correlated.

The training root-mean-square Gram value was 0.23953 on side 5 and 0.006878 on side 10. The change includes the switch from one plaquette to two stages of side-two averaging. An absolute interval width has quite different resolving power in these runs. A quantile partition preserves occupancy and is allowed to depend on the mesh. It does not imply smoothing or decorrelation.

| Side | Evaluation start | Top centered eigenvalue, 2 / 4 / 8 cells | Minimum eigenvalue at 8 | 8-cell top, first / second half |
|---:|---|---|---:|---|
| 5 | cold | .0542 / .0814 / .1408 | −.1514 | .1786 / .1889 |
| 5 | hot | .0188 / .0462 / .0808 | −.1078 | .1790 / .1488 |
| 10 | cold | −.0355 / .0078 / .0603 | −.0936 | .1290 / .0688 |
| 10 | hot | −.0200 / .0412 / .0577 | −.0906 | .1005 / .1164 |

Tables are symmetrized before normalizing by their empirical marginal; negative estimates are retained. On side 10 the cold-start uncentered traces are .9645, .9250 and .8789 in increasing resolution. Exact same-lag positive-transfer tables have nondecreasing traces. The wrong sign of these empirical increments prevents their use as certified tails. Even stable estimates of this scalar coordinate would leave the rest of the tree observation and the vacuum limit untested. No statistical error bar is inferred from counting time origins as independent.

The six compressed NumPy records contain the raw Gram values by configuration and time, seeds, couplings, sides, burn-in and lags. Run [resolution.py](resolution.py) with argument “report” to reproduce all eigenvalue, half-run and occupancy columns. The same program accepts a side and role to regenerate a trajectory.
