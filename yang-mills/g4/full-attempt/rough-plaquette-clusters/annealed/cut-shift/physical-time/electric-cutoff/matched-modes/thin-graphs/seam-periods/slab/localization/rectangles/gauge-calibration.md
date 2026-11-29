# A compact-gauge full-slice control with an exact transfer gap

A periodic $1+1$-dimensional $\mathbb Z_2$ Wilson gauge theory allows a direct test of the distinction between sampler and physical times using the entire gauge-invariant slice. The only slice variable after spatial gauge quotient is its holonomy sign. Its marginal is uniform by the global center flip, so every centered gauge-invariant slice function is a multiple of that sign.

For $N_x$ spatial links the one-step vacuum-normalized physical transfer has eigenvalues $1,r$, with $r=(\tanh\beta)^{N_x}$. Indeed convolving the single-link Wilson weight multiplies its nontrivial Fourier coefficient $\tanh\beta$ once per spatial bond, and the quotient has two characters. Temporal length $N_t$ gives the exact holonomy correlation at lag $d$, $(r^d+r^{N_t-d})/(1+r^{N_t})$, since the insertion interchanges the two characters. Match $\tanh\beta=e^{-a^2}$, $aN_x=1$; the fixed-spatial-circle physical gap $-\log(r)/a$ is then one at every mesh.

In the full spacetime torus the replay enumerates the $2^{N_xN_t+1}$ gauge orbits in a spanning-tree gauge. Updating any original link toggles its fundamental-cycle incidence mask with the exact Wilson conditional probability. Detailed balance is checked against the normalized finite Wilson weights; all physical time lags are checked against the transfer formula. A Poisson mixture of random-scan one-link steps with mean $2N_xN_t t$ computes the rate-one-per-link sampler at $t=1/(8a^2)$. The Poisson truncation error in a normalized correlation is bounded by the discarded probability; floating-point roundoff is separate. [Replay](gauge_check.py)

| Spatial × temporal sites | Gauge orbits | Sampler correlation | Poisson truncation bound | Physical correlation at one lattice step |
| --- | ---: | ---: | ---: | ---: |
| $2\times4$ | 512 | 0.85850717 | $8.1\,10^{-14}$ | 0.73076283 |
| $3\times4$ | 8,192 | 0.87410434 | $7.5\,10^{-14}$ | 0.85819342 |

These are finite thermal calculations on two different temporal circumferences in physical units. They test the complete slice in a finite-group model where it has dimension two. The four-dimensional compact simple-group slice has growing multiplicities and different dynamics. [Physical-scale Gaussian calibrations](physical-control.md) · [Four-dimensional Wilson criterion](slice.md)
