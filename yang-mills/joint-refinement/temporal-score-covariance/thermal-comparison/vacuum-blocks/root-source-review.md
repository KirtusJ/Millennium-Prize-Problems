# Director B4: source review and proof disposition

**Research author:** Kirtus Justus, with disclosed ChatGPT assistance.  
**Reviewer:** Director B4, coordinating root.  
**Date:** 29 November 2026.  
**Status:** analytical manuscript review, not external or formal certification.

## 1. Exact reading scope

The root fetched and read all thirteen text files recorded below, at their immutable revisions. Exact Git blobs, SHA-256 digests and byte counts are in [source-manifest.json](source-manifest.json). Each file's entire fetched text was displayed and read. Scientific conclusions were checked only in the mathematical scope specified; displayed numerical prose was not recomputed or certified.

At A4 commit **a6c773e6337dc21b68944a263c4c21456876e125**, under the [transverse-response directory](https://github.com/KirtusJ/Millennium-Prize-Problems/tree/a6c773e6337dc21b68944a263c4c21456876e125/yang-mills/joint-refinement/transverse-response):

- README.md.
- QUANTIZED_THREE_SPATIAL_DIMENSIONS.md.
- GAUSSIAN_PHYSICAL_SEPARATION.md.
- LATE_COORDINATION_AND_RESIDUAL.md.
- THREE_DIRECTION_LOCALIZATION.md.

At G4 commit **ffdf5913998d0be4401699b31f5af7bd5e1f0637**, under the [physical-time directory](https://github.com/KirtusJ/Millennium-Prize-Problems/tree/ffdf5913998d0be4401699b31f5af7bd5e1f0637/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time):

- README.md.
- refinement.md.
- cells.md.
- singlet.md.
- strong-coupling.md.
- maxwell.md.
- static.md.
- seam.md.

The root also read all three specialist reports, the new Gaussian proof and its corrections, the two new block-proof reviews, and the publication overview. The three specialists' scopes are narrower than the root's and remain separately recorded. A specialist's reread of two older rotor prerequisites was bounded to the source intervals it names; root independently retrieved those two complete byte streams for identity comparison only. Root's prior complete audits of those files belong to PR66, not a new complete read in this unit.

Fresh primary-source checks were bounded: NIST DLMF's Mehler formula 18.18.28 and its immediate domain/positivity text; Rebeschini–van Handel's comparison theorem in §§2.3–2.4, Corollaries 2.6 and 2.8 and the surrounding definitions; and Lüscher's pure-gauge Hilbert-space definition and §II.B transfer construction/Proposition 1. The last PDF's page 6, containing printed pages 8–9, was also visually inspected because the extracted formulas were degraded. No complete primary-paper read or raw-PDF hash is claimed for these fresh checks.

No scientific scripts, measurement arrays, pilot/production histories, linked numerical-control files, formal source/builds, or Qwen research prompts were opened or run. The G4 directory inventory exposed filenames only. Comments reporting numerical work and a new unpinned G4 continuation were read as coordination, not as proof or execution evidence. The root did not reopen Z4's complete manuscript or its cutoff implementation.

## 2. A4: all-direction Wilson mean localization

The source's line conditioning is consistent with the Wilson action. A selected straight line contains at most one edge of any action plaquette, since the other parallel edge has a different transverse coordinate. Holding the complement fixed gives independent one-link conditional laws. The original insertion remains exterior measurable for the selected lines under the source geometry described in the note, including the separate adjacent-cut case.

The new branch-pair estimate correctly conditions one line at a time. On a shared incoming branch, common prefixes cancel and the selected interval has length $|t-t'|$. For different branches, selecting the longer prefix gives length $\max(t,t')$. Each endpoint plaquette uses at most one edge of that line on the stated nondegenerate periods, so freezing at most two endpoint edges is sufficient. The unfrozen edges occur once in the adjoint product, and their conditional mean norms are at most

$$
\kappa=\frac{6\beta}{4+6\beta}<1.
$$

This reasoning does not factor adjacent lines jointly and does not separate an endpoint curvature from a link on which it depends. Earlier reversed directions and later outgoing directions do not reintroduce edges of the selected line.

The truncation argument bounds the sum of deleted-vector second moments before comparing sums of squares. Cauchy–Schwarz across all groups prevents an extra group-count factor. The three displayed squared-weight tails,

$$
D_1\lesssim\ell^2\log^4(2N)/R,\quad
D_2\lesssim\ell\log^2(2N)/R,\quad
D_3\lesssim R^{-1},
$$

follow from the factorized curl weights and the one-dimensional band-projection tails. Retaining the original variance floor yields the two algebraic powers

$$
17+4+6/64-48<0,\qquad
33/2+5+6/64-24<0.
$$

The discarded branch crosses have exponentially long original paths. Common holonomies cancel only within the surviving individual squares. The explicit forest contains each retained plaquette once and fits the stated contractible spatial box.

**Disposition:** no required mathematical correction found. This proves approximation of two means in the original standardization. It does not prove $L^2$ closeness, variance equivalence, a signed response, or a continuum local-operator identification. The radius power 48 is sufficient for A4's proof, while G4's earlier longest-segment estimate supplies the sharper power 40 already audited in PR66. Neither radius lies within the prior small-field comparison window merely because its physical diameter shrinks.

## 3. A4: the three-dimensional rotor and source/residual comparison

The root independently checked the key coefficients in the [rotor specialist report](a4-rotor-audit.md). Four charged real labels per momentum give the weighted coefficient $8L/3$. The Gaussian well profile gives $\|u\|^2\to1/8$. The exact two-quanta cross term plus oscillator energy is $-a^2\int u^2C_{N,M}/16$. At $M=\lceil\sqrt N\rceil$, these yield the one-sided lowering $a^2L\log N/96$, with bounded derivative and normalization costs.

The leading lower bound uses a sparse high-frequency barrier followed by an all-high-mode estimate in a fixed well neighborhood. The order of limits is $N\to\infty$, neighborhood width to zero, then fractional cutoff to zero. The proof does not assume a uniform shrinking-neighborhood estimate. Its uniform fixed-time trace bound and spectral lower bound give the claimed leading trace rate. No closing doublet or exact additive energy asymptotic follows.

The auxiliary regularized sum in the specialist report is also valid: splitting

$$
\sum_r\frac{\ell_r(\alpha)^2}{\omega_r(\alpha)+c\kappa_N}
$$

at $m\asymp\kappa_N\asymp\sqrt N$ gives an $O(1)$ low part and an $O(1)$ high-part difference from the weighted sum. The remaining logarithm is $(4L/3)\log N+O_c(1)$. Its use in a harmonic second-order energy expression remains formal until the full complement and higher interactions are controlled. No lower energy theorem is certified.

The [Gaussian/residual specialist report](a4-gaussian-and-residual-audit.md) agrees with the root's read. The periodic Green difference has the correct direction and offset. The original source normalization cancels before the mean shift is computed. The massive zero spatial mode is included, giving physical first excitation $2\operatorname{arsinh}(a\mu/2)/a\to\mu$. A fixed ultraviolet response is therefore compatible with a positive physical gap in the declared comparison.

The source moment $\sinh(h^2W)/(h^2W)$ and $W/\ell\to1$ imply the stated fixed-amplitude cost. The residual identity is an exact Hilbert-space projection under the augmented tilted law. The radial Gaussian penalty changes the residual variance and can produce a negative total shift with a nonzero aligned mean. The penalty is an explicitly different source, so the example supplies no Wilson sign result.

## 4. G4: the physical transfer and strong-coupling proof

The root agrees with the [four-file specialist review](g4-physical-time-audit.md). The midpoint amplitude is the pointwise square root of the complete joint density, not the operator square root of a covariance matrix. Symmetry and pointwise positivity make it exactly $T^k/\sqrt{Z(2k)}$. Its first singular-value ratio therefore uses the full physical transfer space.

The isometric coarse lift assigns zero to the entire fine complement, so an operator-norm error relative to that lift does control all added states. The Hellinger decomposition has the correct geometric-mean weight for the two coarse laws. Its independent-spectator example demonstrates a loss in a global probability distance, not a change of the physical gap.

The cell matrix uses the root mean square of the true amplitude on each cell. The boundary action costs $3\beta\delta$ per endpoint link: four spatial half-plaquette incidences and one full temporal incidence. Both endpoints give $6\beta E\delta$, including a one-step slab. The domination argument and singular-value perturbation bound give the stated $\tanh(6\beta E\delta)$ enclosure. Certified actual bin probabilities are an additional input; the pilot is not such a certificate.

The universal feature kernel is total at each finite regulator. Thermal centering keeps two vacuum–excited orderings and yields the nonnegative double series. The purity bound has the stated direction because the largest spectral weight is at least the purity. Finite-regulator totality need not give uniform overlap as the number of links grows; the note's example preserves that limitation.

For the directional influence calculation, the link row sum is $18u$ with $u=\tanh\beta$. The independent recount gives

$$
M_s=u\begin{pmatrix}
12+2\cosh s&4\cosh(s/2)\\
12\cosh(s/2)&6
\end{pmatrix},
\qquad
\det(I-M_s)=1-18u+48u^2-2u(1+6u)\cosh s.
$$

The shifted walks correctly handle the time seam. A volume-dependent prefactor drops out only after time tends to infinity at each spatial volume. The infinite-volume lattice statement uses density of cylinder vectors and remains at fixed lattice spacing. The weak-coupling exterior construction makes the true single-link worst-case comparison noncontracting; it does not rule out a block or averaged comparison.

**Disposition:** the stated finite-regulator and strong-coupling mathematical claims pass. The numerical examples, accuracy of the estimators, and formal-control claims are not part of this audit.

## 5. G4: optimizing the whole Gaussian curvature slice

The complete Maxwell source note was read; the following checks concern its displayed analytic optimization and scaling. In one colour, the spatial-curvature covariance is $C_p=g_p(0)D_pD_p^*$ and the induced mean belongs to its range. The pseudoinverse identity turns the squared Cameron–Martin norm into the displayed $h$, with transverse multiplier $\lambda_\perp/\lambda$ and the periodic time difference. The zero spatial mode has zero curl and contributes nothing. Reality pairing and the $N^{-3}$ Parseval factor are retained.

The matched three-vector has baseline covariance $hI_3$. Averaging the likelihood $\exp(u\cdot Y-h/2)$ over the unit sphere gives

$$
\mathbb E L^2=\frac{\sinh h}{h},\qquad
\sup_F\frac{|(\nu-\mu)F|}{\sqrt{\operatorname{Var}_\mu F}}
=\sqrt{\frac{\sinh h}{h}-1}.
$$

The supremum is attained by the centered likelihood when $h>0$. The quadratic observation gives $h/\sqrt6$ at small $h$, with its own variance. This is a stronger class of allowed readouts than B4 PR66's grouped-mask estimate in the original coherent-square variance, so the different powers and normalizations must not be identified.

For a shrinking source, $|\widehat S|\le A_\ell$ and pointwise convergence of $\widehat S/A_\ell$ at each fixed Fourier label give the stated continuum sum. The exact temporal factor after division by $g_p(0)$ is

$$
\frac{(1-e^{-\omega})^2}{2\sinh\omega}
\frac{(e^{-k\omega}-e^{-(P-k-1)\omega})^2}{1-e^{-2P\omega}}.
$$

After its required scaling, it is bounded by a summable $C|n|e^{-c|n|}$ at positive physical time. This justifies passage through the changing grids, rather than a pointwise-mode argument alone. The optimum vanishes for the shrinking source even when the observation is optimized at every cutoff.

For fixed physical source width, the continuum integral is finite and positive at each positive time. Sending the time circumference and spatial volume to infinity in the specified order gives the displayed infinite-volume integral. The source's coordinate variances bound its normalized Fourier deficit by $\rho^2|\xi|^2/12$. Angular integration and the radial moment ratio give the two-sided long-time coefficient $4(\rho/t)^4/\pi^6$ for $h$. This power law is compatible with the massless comparison; it is not an interacting spectral statement.

## 6. G4: bare colour transport and the flat seam

For the bare temporal connector, links selected in distinct interior time layers share no action plaquette, since parallel temporal edges in one plaquette have the same layer. Conditioning their complement, including the source and cut data, leaves independent one-link laws. Adjoint contractions multiply in their original order. This proves loss of the transported colour under the stated path and source measurability hypotheses.

For static indices, an independent set of designated sites similarly leaves independent temporal links in a slab. Pointwise matrix-kernel domination gives the charged transfer norm bound with the same scalar normalization as the uncharged operator. This concerns bare static-source energies including line self-energy, not the source-free vacuum complement.

The compact-group Fisher argument is internally consistent. Integration by parts gives $I\le6\beta C_R$. Projecting the unit test vector to the real tangent hyperplane bounds $|\nabla f|^2$ by $C_\pi(1-f^2)$. Cauchy–Schwarz and the Casimir equation then give the stated representation contraction. A Laplacian minimum and the local quadratic maximum bound yield the displayed Haar-mixing estimate for the bare connector. This requires the fixed smooth trace action and the stated compact simple group; it does not cover link-dependent path selection or line renormalization without further input.

The seam note's explicit relabelling reduces its discrepancy to six nonsingular retained terms. Direct evaluation of the displayed rational expression gives

$$
\frac12\left(1-\frac14+2\left[\frac14-\frac4{25}\right]\right)
=\frac{93}{200}.
$$

This check uses the summand and omitted set stated in G4's note. It is not a fresh audit of Z4's full implementation or manuscript. For the explicitly chosen scalar Neumann interval compression, uniform convergence of the bounded potential gives eigenvalue convergence and multiplicative fixed-time trace bounds. The connected compact interval has a simple scalar ground state and a positive first gap. That conclusion cannot be promoted to the fully coupled hard/soft rotor without the seam matching and off-diagonal estimates.

**Disposition:** no defect found in these scoped displayed derivations. They retain the distinction between bare colour loss, a scalar projected model and a physical neutral spectral gap.

## 7. Root check of the two new proofs

The final [block proof](vacuum-blocks.md) has SHA-256 **ca6d43a6e26d63ac60a04bcf86341f80378597aed32ad820425ae1043c8a0c5b**, 16,693 bytes. Its two specialists checked the full original mathematical text, the added three-state counterexample, and exact publication mappings. The explicit standard Borel probability assumption resolves the raw-reference conditional-expectation qualification. Complex matrix elements use conjugation in their first slot. The hidden-state example explicitly chooses strictly positive two-state factors.

The root independently rederived the Schur complement, $D_{2t}-D_t^2=(QP_tJ)^*(QP_tJ)$, the centered-vacuum comparison, the total-error induction and the dense-vector continuum passage. The three-state example has centered block entries $(5,7,\sqrt3)/8$ times $1-\varepsilon$ and eigenvalues $1-\varepsilon,(1-\varepsilon)/2$. It shows that the cross estimate is essential even with separate uniform diagonal contraction.

The final [Gaussian source-cost proof](optimal-gaussian-source-cost.md) has SHA-256 **ac5bfea0d2975b067836750cfd700c76b51176da6a5128e656f1f7eb056cf283**, 13,027 bytes. Root recomputed the regression, the positive-part optimum, strict threshold monotonicity and the coefficient

$$
\log M_{\min}(m)
=m/2-\tfrac12\log m+\tfrac12\log(2\pi)-2+O(m^{-1}).
$$

The required $s<m$ restriction before squaring the moment lower bound was corrected. The unrestricted maximal-correlation statement now refers to centered $L^2$ functions, not an impossible everywhere-positive affine Gaussian density. The strictly positive approximation uses $0<\varepsilon<1$ followed by $\varepsilon\downarrow0$. These are corrections in the new B4 proof, not defects attributed to A4's sources.

The publication overview was also checked against both final proofs. During preparation, an unnecessary, ill-typed factor in its draft display was removed, and missing escapes on three inline Greek symbols were restored. Those defects never entered the reviewed proof files. They are retained here as editorial corrections rather than hidden by a clean final manifest.

## 8. Unclosed obligations

No result here controls the required fine complement, compressed defect, or independently constructed coarse Wilson vacuum uniformly along the weak-coupling trajectory. No new result constructs the physical continuum measure or a nonzero limiting field. The comparison-rotor additive lower bound, local Gauss-law identification and hard/soft seam remain open.

The source-cost optimization applies only to the specified three-component Gaussian source variable and fixed quadratic observation, with the stated invariant-channel extension. It does not prohibit all bounded-cost continuum sources. The finite-slice Gaussian optimum in G4's note likewise concerns a particular comparison law and source.

All work is analytical. Provenance and Git readback checks establish which bytes were reviewed and deposited; they are not a substitute for mathematical proof or independent certification.
