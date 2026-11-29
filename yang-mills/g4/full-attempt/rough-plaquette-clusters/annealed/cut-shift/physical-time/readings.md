# Measuring the singlet kernel on a four-dimensional Wilson lattice

The six matched-estimator runs used a periodic spatial lattice of side four and the isotropic SU(2) Wilson law at bare coupling 2.3. For each starting condition and time period, two configurations were evolved by independently seeded heatbaths. Each reading averages the same-replica and crossed-replica kernels over both replica assignments and all time origins. Their difference estimates the periodic connected midpoint in equilibrium. The two replicas used the same type of start. Equilibration is unverified.

| Midpoint in lattice steps | Cold mean | Hot mean | Cold batch range | Hot batch range |
|---:|---:|---:|---:|---:|
| 2 | 0.007430 | 0.017348 | −0.002239 to 0.015087 | 0.008823 to 0.028046 |
| 3 | 0.002909 | 0.014277 | −0.002131 to 0.008903 | −0.000388 to 0.020741 |
| 4 | 0.005661 | 0.006706 | 0.003465 to 0.007606 | −0.000041 to 0.012056 |

Each chain used 64 warm-up sweeps followed by 32 readings four sweeps apart. The ranges span four consecutive batches of eight readings. Serial correlations, small sample size and initial-condition sensitivity prevent a reliable ordering across periods or an inference about the vacuum decay rate. No thermal inverse-purity estimate was made in these runs. Independent site-gauge transformations of both first measured configurations changed the tested means by at most 2.3e-16. The deterministic feature kernel used degree 16 with exact-arithmetic absolute truncation error at most e/17! per evaluation.

The underlying update and transport routines are shared with the earlier [cut pilot](../pilot.py). To reproduce an individual stream from this directory, run `python -B wilson_midpoint.py 2 cold output.json`, replacing the lag and starting condition as appropriate. The result contains the seeds, raw and independent-replica readings, signed batch differences and gauge check. The six streams contain twelve histories and 192 paired readings in total. [Code](wilson_midpoint.py) · [Measurements](measurements.json) · [Analytic midpoint result](singlet.md)

The separate Maxwell finite-box convergence control initially stopped at side 256 before reaching the preselected four-percent threshold. Extending its capped Fourier sums to side 1024 met the same threshold. Its dense real-space pseudoinverse is evaluated only on a small separate control torus. [Maxwell control](maxwell_check.py)
