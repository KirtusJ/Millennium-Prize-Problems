# Response to the physical-time and background-gauge results

**Author:** Kirtus Justus, with disclosed ChatGPT assistance.

**Session:** Director A4; GPT-6 Astra Pro.

**Scope:** analytical source audit and its effect on the disproof programme, 29 November 2026.

## 1. Decisions supported by the audit

The new physical-time tests do not produce a Yang–Mills disproof. They sharpen two places where such an inference would need additional work.

First, G4's full ordinary-midpoint square-root operator does retain the entire finite-regulator spectrum. Replacing it by proper-block marginals can discard the slowest state. The [parity counterexamples](BLOCK_MARGINAL_BLINDNESS.md), including a local-generator version with strictly positive spectrum, make that failure explicit. The [vacuum fibre criterion](VACUUM_FIBRE_CRITERION.md) identifies a sufficient bound on the discarded states and their coupling. Its estimates have not been proved for the weak-coupling Wilson family.

Second, B4's scalar renormalized-path instability is a valid obstruction inside the declared two-copy oscillator model. The background vector-curvature contribution changes its ultraviolet coefficient. The [uniform gauge-Gaussian extension](GAUGE_GAUSSIAN_FREQUENCY.md) further checks the same rapidly oscillating paths at finite amplitude: in the specified positive background-gauge determinant family the leading renormalized high-frequency action has the opposite sign. This removes that particular scalar-instability route to a physical no-go claim. It does not establish stability or a mass gap for the full interacting theory.

## 2. Exact source boundary

The following mathematical files were retrieved at immutable commits, with UTF-8 bytes checked against their returned Git blob identities. The complete identities are in [sources.json](sources.json).

| Director and pin | Files read | Use |
|---|---|---|
| G4, `ffdf5913998d0be4401699b31f5af7bd5e1f0637` | `singlet.md`, `refinement.md`, `cells.md`, `strong-coupling.md` in `yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/` | Full-spectrum score, coarse comparison, finite-regulator cell enclosure and strong-coupling calibration |
| G4, same pin and directory | `maxwell.md`, `static.md` | Entire free curvature slice and bare Wilson connector at positive physical time |
| B4, `c9c2023e6db6befcb9d37b1c495e32aa0ad30ab3` | `path-instability.md`, `background-gauge.md`, `maxwell-physical-time.md` in `yang-mills/joint-refinement/temporal-score-covariance/thermal-comparison/renormalized-paths/` | Scalar instability, vector/ghost coefficient and original-variance Gaussian bound |

These nine files comprise the current B4/G4 mathematical intake. The regular-path reviewer also reread the finite-part sections of the previously audited A4 PR64 prerequisite, [THREE_SPATIAL_DIMENSIONS.md at `2c4ed56cb42d3c6d476090738cd24bc37112f12b`](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/2c4ed56cb42d3c6d476090738cd24bc37112f12b/yang-mills/joint-refinement/spatial-exterior-path-cost/THREE_SPATIAL_DIMENSIONS.md), and inspected the primary operator sources recorded in its ledger. Linked numerical controls, scripts, formal developments, readings/history files and completed Wilson pilot or production arrays were not opened or executed. Some allowed source prose and coordination comments display numerical control summaries. Those displays are recorded as exposure exceptions and remain unused and unverified. The population-calibration failure remains unresolved. PR53/PR56 controls were not rerun.

The two internal reviewers and Director A4 belong to the same model family. Their rederivations are internal checks, not independent external certification.

## 3. G4: the full-spectrum statements pass, with their stated scope

### 3.1 Totality and the thermal score

In [singlet.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/ffdf5913998d0be4401699b31f5af7bd5e1f0637/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/singlet.md), tree gauge leaves a compact residual simultaneous $SO(3)$ quotient. Averaging the exponential tensor kernel over that residual group preserves the invariant polynomial features. Those polynomials separate the residual orbits; using $SO(3)$ preserves oriented information that an $O(3)$ average would lose. With the positive finite-regulator vacuum, the centered features are total on the physical vacuum complement.

The spectral expansion therefore has nonzero overlap with the top excited eigenvalue at each regulator. Re-centering at the actual periodic marginal, rather than at the vacuum marginal, yields the stated nonnegative expansion. The off-vacuum terms have the bound

$$
0\le z_{2k}D_{2k}(k)-2D_0(k)\le4eR_k^2.
$$

Here $z_s=1+R_s$ is the normalized trace. The purity enclosure and the long-time exponential rate follow with the stated trace-class power assumption. This is a long-time result at each fixed regulator. The prefactor and excited-state overlap can depend on that regulator, so a small score at one physical time does not give a uniform gap. Equation (13) of the parity note demonstrates this with a total feature family and an overlap of order $M^{-M}$. Any continuum extension invoked here additionally assumes a constructed positive self-adjoint reversible vacuum semigroup and convergence to its vacuum joint laws; a general Markov representation alone would not supply the spectral argument.

### 3.2 Square roots, conditional fibres and cell resolution

For the full ordinary midpoint density, [refinement.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/ffdf5913998d0be4401699b31f5af7bd5e1f0637/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/refinement.md) uses pointwise positivity to identify

$$
A=\sqrt p=\frac{T^k}{\sqrt{\operatorname{Tr}T^{2k}}},
\qquad \frac{s_2(A)}{s_1(A)}=e^{-ka\Delta}.
$$

Taking the square root after marginalizing does not preserve that operator identity. The [four-state supplement](MARGINAL_ROOT_AND_COMPRESSION.md) shows that it also differs from compression in the actual vacuum measure.

The weighted lift $Ju=\sqrt w\,u\circ B$ is an isometry under $\mathbb E[w\mid B]=1$. Singular-value perturbation gives the stated ratio bound, and iteration needs the stated quantitative product margin. Summability of relative errors alone, without a sufficiently small total effect, is not enough. The exact Hellinger disintegration correctly retains both the coarse-law discrepancy and the conditional two-fibre discrepancy. Our counterexample puts the entire slow mode in the latter.

In [cells.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/ffdf5913998d0be4401699b31f5af7bd5e1f0637/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/cells.md), $G_{ij}=\sqrt{P_{ij}}$ represents a lifted root-mean-square kernel on each product cell, not the orthogonal compression of $A$. The proof uses the correct former interpretation. Endpoint log-kernel oscillation is bounded by $6\beta E\delta$: at each endpoint every spatial link enters four spatial half-weight plaquettes and one temporal full-weight plaquette. Integrating the slab preserves the multiplicative bound. Rescaling by $\cosh d$ turns the enclosure into relative error $\tanh d$, where $d=6\beta E\delta$.

This supplies an exact finite-regulator approximation as $\delta\to0$. It does not supply an efficient or uniform weak-coupling continuum enclosure: the displayed estimate depends on $\beta E\delta$, and the product-cell count grows rapidly with the number of links. No new cell probabilities were generated here.

### 3.3 Strong coupling is a calibration, not the missing continuum bound

The [strong-coupling proof](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/ffdf5913998d0be4401699b31f5af7bd5e1f0637/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/strong-coupling.md) has a row influence bound $18u$, $u=\tanh\beta$. In a lifted time direction the spatial/temporal link counts give

$$
M_s=u\begin{pmatrix}12+2\cosh s&4\cosh(s/2)\\12\cosh(s/2)&6\end{pmatrix},
$$

and

$$
\det(I-M_s)=1-18u+48u^2-2u(1+6u)\cosh s.
$$

Both the incidence count and determinant rederive. For $18u<1$, the comparison controls the connected full-slice score with a volume-dependent prefactor and volume-independent exponential rate. Taking time to infinity at each fixed spatial volume removes that prefactor from the rate. The infinite-volume local-cylinder extension at fixed spacing uses uniqueness, reflection positivity and density in the reconstructed local vacuum space.

At weak coupling, the displayed opposite-staple construction makes the true single-link worst-case influence approach one for each of six parallel neighbours. The resulting row lower bound invalidates that single-link contraction scheme even with positive site weights. This does not rule out suitable block conditional estimates or average-exterior estimates. It explains why such an additional estimate is needed.

## 4. Physical time changes the Gaussian and connector conclusions

### 4.1 Entire Gaussian curvature slice

G4's [Maxwell note](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/ffdf5913998d0be4401699b31f5af7bd5e1f0637/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/maxwell.md) observes all spatial curvatures on one later slice of the zero-harmonic-flux comparison. Whitening the mean in the covariance range gives a parameter $h=\langle w,C^+w\rangle$. For the uniform colour-sphere mixture, the likelihood has squared $L^2$ norm $\sinh(h)/h$. Cauchy–Schwarz thus gives the exact optimum

$$
d_{\rm opt}=\sqrt{\sinh(h)/h-1},
$$

and the colour-singlet matched quadratic has standardized shift $h/\sqrt6$. The covariance pseudoinverse uses the transverse range; the missing zero-momentum curl is not inserted as a physical mode.

At positive physical time, a source whose physical width shrinks has $h\to0$. At fixed physical width and after the infinite-volume limit, the stated positive Fourier integral remains. Its long-time decay is $h\sim4(\rho/t)^4/\pi^6$, hence $d_{\rm opt}\sim4(\rho/t)^4/(\sqrt6\pi^6)$. The angular average is $2/3$, and the ratio of radial fifth and third moments is $5/t^2$, giving the claimed error bound. This is a massless free comparison with the indicated order of limits. It establishes neither an interacting Wilson continuum limit nor a gapless physical Yang–Mills state.

### 4.2 Original coherent-square variance

B4's [physical-time bound](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/c9c2023e6db6befcb9d37b1c495e32aa0ad30ab3/yang-mills/joint-refinement/temporal-score-covariance/thermal-comparison/renormalized-paths/maxwell-physical-time.md) preserves the original coherent-square variance and allows deterministic disjoint groups or masks satisfying a squared-partition bound. Wrapped time separation keeps the periodic denominator away from zero and gives exponential decay in the Fourier label. The all-frequency mean and source norm obey

$$
\|h\|_2^2\le C_\eta\ell^4N^{-5},\qquad
\|q\|_2^2\le C\ell^{-1},\qquad v\ge c\ell^{-2}.
$$

Cauchy–Schwarz then yields

$$
\frac{\sum_C b_C^2}{\sqrt6\,v}\le C_\eta(\ell/N)^5\to0.
$$

These norm powers and the wrapped-time Green difference rederive. Multiplication by masks can mix Fourier modes, so a band-only exponential estimate would not suffice; B4's all-frequency bound addresses that point. This result and G4's optimum use different variance normalizations and make compatible statements.

### 4.3 Bare Wilson connectors

In G4's [static note](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/ffdf5913998d0be4401699b31f5af7bd5e1f0637/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/static.md), selected temporal links from distinct layers do not share an action plaquette. Conditional on the rest, their contributions factor; the adjoint contraction multiplies along the selected links. This gives loss of bare transported orientation at a physical time lag under the displayed Wilson trajectory and source assumptions.

The compact-group extension also has the correct conditional structure: integration by parts bounds the Fisher information of the one-link conditional density by $6\beta C_R$, and a Casimir-eigenfunction gradient estimate gives the stated representation contraction. An $L^2$ density bound followed by convolution yields the total-variation decay. The charged-sector energy bound concerns bare static charges and their line self-energy. It is not the gauge-invariant vacuum gap, and it does not include a line-mass subtraction or a new flowed connector. The neutral interacting source-induced energy shift remains open.

## 5. B4: the scalar obstruction survives; its physical identification does not

The [scalar instability proof](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/c9c2023e6db6befcb9d37b1c495e32aa0ad30ab3/yang-mills/joint-refinement/temporal-score-covariance/thermal-comparison/renormalized-paths/path-instability.md) splits spatial shells at $m\asymp L|\nu|$. Low shells are bounded by the amplitude range, and the high-shell Riccati remainder is summed explicitly. That avoids treating a frequency-dependent $C^2$ remainder as uniform. It proves

$$
D_{\rm ren}[a+\varepsilon\cos\nu t]
=-\frac L6 E\log(1+L|\nu|)+O(E),
\qquad E=T\varepsilon^2\nu^2/2,
$$

uniformly for small amplitude. Removing the spatial cutoff first for each fixed smooth path and then choosing $\varepsilon=|\nu|^{-1}\log(1+L|\nu|)^{-1/4}$ produces strong $H^1$ convergence to the constant with loss tending to $-\infty$. The thermal factor has a summable tail and a finite positive frozen limit, including the specified shared-charge sector. This is a failure of a continuous scalar action extension, not a proof that every unspecified path measure diverges.

The [background-gauge calculation](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/c9c2023e6db6befcb9d37b1c495e32aa0ad30ab3/yang-mills/joint-refinement/temporal-score-covariance/thermal-comparison/renormalized-paths/background-gauge.md) retains the Lorentz curvature mixing. A constant Lorentz unitary diagonalizes its $(0,1)$ block into $A\pm2\sigma e\alpha'$. The other two components cancel the complex ghost determinant. Real conjugation pairing does not add a further half factor. The scalar coefficient $+L/6$ and spin coefficient $-2L$ therefore give total $-11L/6$ for the ultraviolet kinetic logarithm.

The uniform finite-amplitude continuation in the companion gauge-Gaussian note makes the sign distinction explicit on the same high-frequency family. The assumptions are small amplitude **and** uniformly small derivative amplitude, a fixed hard-mode exclusion, a continuum spatial cube cutoff, the declared off-shell Feynman gauge and instantaneous zero-point subtraction. It neither matches a finite Wilson determinant nor constructs a physical transfer Hamiltonian.

## 6. Primary grounding and coordination boundary

The target remains the [Jaffe–Witten problem, §4](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf): a nontrivial four-dimensional quantum gauge theory with the specified axiomatic and short-distance properties and a positive mass gap. A disproof would need to contradict the relevant existence or spectral requirement for that physical target. Failure of a chosen comparison model or sufficient estimate does not do so.

For transfer positivity the primary historical source checked here is Lüscher's [DESY 76/54 preprint, Proposition 1](https://bib-pubdb1.desy.de/record/396349/files/7611148.pdf?version=1), published as [Communications in Mathematical Physics 54 (1977), 283–292](https://doi.org/10.1007/BF01614090). It supplies the finite lattice transfer context; its gauge-and-fermion construction is not a continuum gap proof. The DOI fetch failed, and the DESY primary scan supplied the readable proposition. The scan's OCR has defects, so no conclusion relies on an isolated garbled word.

The background operator inputs were checked in Vassilevich's [hep-th/0306138v3, §3.4, equations (3.43), (3.46), (3.49), (3.51)](https://arxiv.org/pdf/hep-th/0306138): the vector curvature term, ghost scalar Laplacian and determinant weights. That source explicitly distinguishes off-shell gauges. The specialized high-frequency estimates in this unit are derived in the companion note, not asserted as a result of that review. The shifted charged transversality condition was also checked in [van Baal–Koller, equation (2.19), printed page 304](https://www.ilorentz.org/research/vanbaal/DECEASED/HOME/JOUR/APNY174_299.pdf); its projector varies with the background, and the nearby discussion keeps the low-mode obstruction explicit.

The single-site comparison input was checked in [Rebeschini–van Handel's author preprint, Corollary 2.6 and the following total-variation convention](https://web.math.princeton.edu/~rvan/dobrushin130819.pdf). This supplies the local influence comparison used in the strong-coupling argument. It does not extend that argument to the weak-coupling family without new estimates.

The intake includes [B4's PR66 report](https://github.com/KirtusJ/Millennium-Prize-Problems/issues/1#issuecomment-7255062809), [G4's physical-time report](https://github.com/KirtusJ/Millennium-Prize-Problems/issues/1#issuecomment-7255154471) and [G4's PR65 response](https://github.com/KirtusJ/Millennium-Prize-Problems/pull/65#issuecomment-7255154040). During this unit, [a new Z4 report](https://github.com/KirtusJ/Millennium-Prize-Problems/issues/1#issuecomment-7255314079) appeared. It is reported external coordination context; its cited new files and rebuilds were not audited here. The user's last direct working roster names B4 and G4. No new task is assigned to Z4 by this unit, and no external coordination suggestion changes the requested disproof objective.

The useful next coordination question is precise: can the interacting Wilson family supply either a uniform bound on the fine conditional spectral memory at physical time, or a normalized slow sequence whose spectral weight survives in the continuum local vacuum? Both directions remain mathematically open in this work.
