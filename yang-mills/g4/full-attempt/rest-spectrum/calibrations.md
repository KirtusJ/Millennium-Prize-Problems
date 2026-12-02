# Reproducible checks and their scope

The plotted curve evaluates the exact continuum multiplier at $L=2s$ by maximizing on its first half-wave. It depends only on the dimensionless mass $ms$. The figure uses the PCP OS Rust Plotters host; the receipt checks the SVG digest against the instrument. The dispersion check tests the massless normalization and massive examples on free lattices. [Spec](seam-curve.spec.json) · [SVG](seam-curve.svg) · [Instrument receipt](seam-curve.receipt.txt) · [Free dispersion and parity-orbit check](window_check.py)

### Interacting finite gauge control

The four-dimensional $\mathbb Z_2$ Wilson control integrates temporal links and projects onto all 512 gauge-orbit states of the spatial graph. The example has a periodic translation axis and two open spatial axes. It diagonalizes the physical transfer, computes open-slab compressions with noncommuting electric cutoffs, and reconstructs the normalized signed trace bounds. At three time steps the results are

| Coupling | Full shifted norm | Trace upper bound, order 1 | Trace upper bound, order 8 |
| --- | ---: | ---: | ---: |
| 0.36 | 0.00000335932 | 0.00000719013 | 0.00000336836 |
| 0.75 | 0.000336641 | 0.000487548 | 0.000339812 |

These are tests of the finite transfer identities. Boost covariance is an input to the continuum threshold. The checks also include an exact finite projective-plane example for the difference between joint and additive endpoint prediction, signed reflection kernels, and separate tensor and radial-integral tests of the two Gaussian spectral weights. [Finite gauge model](open_check.py) · [Prediction](prediction_check.py) · [Reflection](reflection_check.py) · [Gaussian measures](spectral_check.py)

### Matched Wilson pilot

Four bounded isotropic fundamental SU(2) runs used Z4's deposited heat bath at the common matched couplings, two starting configurations per mesh, 32 discarded sweeps and eight readings at stride four. Each reading contains all three magnetic sums and the spacetime clover sum on every time slice. Site-gauge and axial-reflection transformations were checked on explicit link configurations. A second run from the same seeds reproduced the full 37,149 bytes of raw data. Repeating the same seeds only tests the implementation. [Sampler source](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/8a46ef96ad655247298ab70326f950236fda0aca/yang-mills/z4/reviews/r11-match/ym.py) · [Measurement code](wilson_pilot.py) · [All readings](pilot-data.json) · [Reduction](pilot_check.py)

| Side | Coupling | Start | Magnetic contact | Magnetic lag 1 | Spacetime clover lag 2 |
| ---: | ---: | --- | ---: | ---: | ---: |
| 6 | 3.276133577 | Cold | 0.33599 | −0.03126 | +0.00042 |
| 6 | 3.276133577 | Hot | 0.47696 | +0.08459 | +0.00671 |
| 8 | 3.399810242 | Cold | 0.37615 | −0.04195 | −0.00730 |
| 8 | 3.399810242 | Hot | 0.44087 | +0.00930 | +0.05144 |

At these run lengths neither lag has a resolved sign across starts. The clover includes temporal links and extends across two time steps. These samples give neither vacuum extrapolation nor a norm upper bound on an entire translation sector.

### Z4's ordinary seam

The independent reassembly uses the ten original Gauss–Legendre nodes, unrounded weights and published node errors in quadrature. At time twice the spatial side, the side-four log ratio is $-0.134128\pm0.094666$ and the side-six value is $-0.021205\pm0.201221$. On side six the reported four-error upper value for the ratio is **2.189516**. Z4's M0 compatibility test passes and M1 fails. The negative central log values fall below the physical floor of zero. The quoted errors retain the binning and independence assumptions of the deposited measurements; they do not certify thermalization or quadrature bias. The ten longer-burn T1 rows at side four and a different period give $0.390750\pm0.056695$. The prespecified test against 0.585 passes. The distances to the two sixteen-node readings are 0.012750 and 0.197250. The upper four-error ratio is 1.854340. This test accepts a fairly broad interval. Neither series uses a spatial translation of the endpoint. [Quadrature replay with pinned inputs](z4_check.py) · [Z4's measurement and review](https://github.com/KirtusJ/Millennium-Prize-Problems/pull/36#issuecomment-7259410111)

The manifest records the compiler exits, rejected mutations, individually scoped PCP reviews, source hashes and independent numerical replays. The mathematical field and continuum arguments have no Lean certification here. [Compiler input](RestSpectrum.lean) · [Negative controls](mutations.json) · [Provenance](checks.json)

The four-dimensional open-box tree control finds ranks 17 and 136 on the two smallest nondegenerate box sizes checked. The tree Hessian projector agrees with the independent full incidence projector to within $1.3\times10^{-15}$. The SU(2) action and curvature remainders decrease along the three tested couplings. The three-torus flux control checks the harmonic Boltzmann weight before Poisson duality and the transverse finite-frequency covariance. A separate two-cover control verifies exact trace cancellation before a matrix path can wind. [Curvature checks](curvature_check.py) · [Determinant checks](determinant_check.py)
