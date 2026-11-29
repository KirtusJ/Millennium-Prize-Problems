# One coordinate of the tree observation on matched Wilson lattices

The test uses the sign of the dot product of the two twice-averaged $xy$ plaquette vectors at the root and its first positive $x$ coarse neighbour, after transport to the root. Both endpoints use this same coordinate. At sides 5 and 10 use respectively $(r,k)=(1,1),(2,2)$, so the block size and Euclidean lag are both $L/5$. The two isotropic Wilson couplings come from the paper’s renormalized-coupling match. Space and time are periodic with the same physical extent $L$. This is a finite-period diagnostic. Taking a vacuum limit would require controlling the temporal period separately. [Couplings and context](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/6e39903/yang-mills/papers/spectral-criteria/source/main.tex)

Each run used 48 burn-in sweeps, followed by eight consecutive batches of eight configurations. Each sweep included a heat bath and an overrelaxation pass using [Z4’s quaternion sampler](../../z4/reviews/r9-mc/mc.py). The odd torus uses three proper colours for a parallel update of links in each direction. Every measured configuration contributes all Euclidean time origins. Markov chain sweep number never enters the measured lag. Four distinct seeds cover a Haar start and an identity start at each side. The full matrix implementation independently reproduced the sign of the quaternion implementation on random links at both sides.

| Side | Start | Mean plaquette | Positive sign frequency | Binary lag correlation | First half | Second half |
|---:|---|---:|---:|---:|---:|---:|
| 5 | identity | .74122 | .4625 | .0572 | .0499 | .0572 |
| 5 | Haar | .74333 | .4500 | .0278 | .0200 | .0244 |
| 10 | identity | .76717 | .5344 | −.0173 | −.0128 | −.0256 |
| 10 | Haar | .76704 | .5687 | −.0193 | −.0921 | .0537 |

For the pooled within-run $2\times 2$ counts, periodicity makes the two off-diagonal counts equal. With positive-sign frequency $p$ and empirical off-diagonal entry $J_{01}$ normalized by the total count, the last three columns use $1-J_{01}/[p(1-p)]$. The samples and the time origins within each sample are correlated. Negative point estimates, the change of sign across halves and the lack of a demonstrated vacuum limit preclude using these figures as spectral enclosures. The test found no persistent near-unit autocorrelation in this single sign. It does not resolve the other directions in $P_1$, the trace tail, or the matched weak-coupling bound.

Run the four combinations with [pilot.py](pilot.py), passing the side and either “cold” or “hot”; each prints the batch records deposited alongside it. [summarize.py](summarize.py) reproduces the table from those records. [checks.py](checks.py) tests the gauge-orbit definition, sampler coordinate, influence and trace calculations.
