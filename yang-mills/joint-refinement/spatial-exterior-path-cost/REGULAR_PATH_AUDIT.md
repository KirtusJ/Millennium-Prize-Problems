# Regular-path and rotor source audit

**Author:** Kirtus Justus, with disclosed ChatGPT assistance.  
**Director A4 internal reviewer:** regular-paths audit.  
**Date:** 29 November 2026. Same-model-family challenge; not external certification.

## Inspected targets

At B4 PR62 pin bfbbc4f526acd61dc1bf9bee425de3a788b9e464:

- regular-path-gaussian.md, read in full.
- fixed-purity-endpoint-sharpness.md, read in full.

At G4 PR59 pin 4d310e9510e69ea1bbb0676902f0d50a93093fd6:

- annealed/cut-shift/global.md, read in full.
- annealed/cut-shift/rotor.md, read in full.
- annealed/cut-shift/exterior/rotor-rates.md, read in full.

The filenames here refer to the original repository paths recorded in sources.json. No linked controls, scientific programs, measurement/checks JSON, production arrays, README pilot reports, or Lean files were opened or executed. No mathematical calculation was delegated to a local model. Previously displayed rendezvous summaries are not scientific evidence for this audit.

## Findings

| Target and claim | Check and disposition | Boundary |
| --- | --- | --- |
| B4 exact periodic oscillator trace | The invariant Riccati interval, contraction of two positive solutions, Gaussian transformation and diagonal integral are consistent. The interval kernel matrix has positive lower-right entry and determinant; positive-length kernels are Hilbert–Schmidt. **Verified within the stated analytical scope.** | Trace class is obtained from kernel composition, not from an assumed bounded Gaussian similarity. |
| B4 left-evolution time convention | Direct differentiation gives $v_t=v_{xx}/2-q(t)xv_x$, $b'=-qb$, $c'=b^2$. The apparent variance discrepancy with a forward inhomogeneous OU transition disappears when the stipulated left PDE is retained. **Challenge resolved.** | Do not replace $c(t)=\int_0^t b(s)^2ds$ by the differently ordered forward-process variance. |
| B4 derivative budget and lattice sum | $w=q-\omega$ satisfies $w'+(q+\omega)w=-\omega'$; periodic testing and $q\ge\mu$ give loss at most $\int\lvert\omega'\rvert^2/(16\mu^3)$. Charged count $32m$, gradient bound $2\pi/L$, and $\mu\ge2m/L$ give the displayed shell coefficient. **Verified within scope.** | The spatial index set is two-dimensional. H1 support of an actual quantum background measure is not established. |
| B4 fixed-reference-purity sharpness | Heavy mass $h_J$, equal dust $(1-h_J)/J$, and $h_J^2+(1-h_J)^2/J=P$ preserve the exact reference purity. Heavy/light multipliers reach both endpoint limits. The common orthogonal basis change has positive entries when the heavy eigenvalue dominates. **Verified within scope.** | Dimension and reference spectrum vary; this is not sharpness for one fixed operator, fixed dimension, or Wilson family. |
| G4 whole-path H1/2 criterion | The interpolation-functional upper bound follows from the periodic energy estimate. The chosen plus-branch wedge has an invertible frequency map with derivative bounded below, yielding the lower shell sum. Summing the multipliers over two-dimensional shells gives the H1/2 criterion. Fixed-mode convergence and summable tails justify the positive limit. **Verified within the fixed scalar chart and fixed canonical coordinates.** | The path is fixed as cutoff changes. Winding/chart changes, local Gauss projection and complete physical partition functions are outside the assertion. |
| G4 single residual Cartan projection | Each charged conjugacy orbit has equal widths and a two-dimensional rotation twist. Its excitation denominator has nonnegative Fourier coefficients, including a constant coefficient at least one. Product averaging retains the same vacuum loss. **Verified for that one global U(1) projection.** | This does not establish a local nonabelian Gauss projection. |
| G4 Brownian rotor and vanishing traces | At each finite cutoff the scalar potential is smooth, bounded below, and uniformly confining in hard coordinates. Circle periodization of the Brownian-bridge kernel and positive Fubini integration give the factorization. The Brownian H1/2 argument has mean divergence and a uniformly bounded standard deviation; Chebyshev is summable along $\epsilon=e^{-k}$. A local bi-Lipschitz segment of $f$ transfers the failure. **Verified within the chosen rotor model.** | $Z_N(t)\to0$ entails divergent absolute ground energy. It does not establish any claim about the excitation gap or the inverse-purity limit. |
| G4 two-period leading rate | The uniform short-time heat estimate is obtained before selecting a cutoff-dependent time. $A_N(t)=e^{tE_N}Z_N(t)$ is decreasing and at least one; minimizing $sE_N+C/s^2$ yields the stated $O(E_N^{2/3})$ bound. **Verified within scope.** | The exponent controls a remainder, not a finite limiting excitation trace. |
| G4 $E_N=O(\sqrt{\log N})$ | The normalized Gaussian product has derivative metric $\frac18\sum(\partial_\theta\log\omega)^2$. It is Cartan invariant. A bump of width $(1+\log N)^{-1/4}$ near a zero of $f'$ gives both kinetic and metric costs $O(\sqrt{\log N})$. **Verified as an upper bound.** | This is not a matching asymptotic rate; the two critical points do not by themselves establish spectral degeneracy. |
| G4 neutral inverse-purity factor | A neutral coordinate at $n=(2,0)$ is an exact tensor factor and survives the Cartan projection. Its frequency is at most $4\pi/L$, giving the displayed lower bound. **Verified from the Hamiltonian and shell conventions.** | The linked finite control was not opened or relied on. |

## Primary-source grounding actually inspected

1. H. Kleinert and A. Chervyakov, *Simple Explicit Formulas for Gaussian Path Integrals with Time-Dependent Frequencies*, quant-ph/9803016v2, 10 July 1998, Phys. Lett. A245, 345–357. The abstract/version metadata, operator conventions in §II, and periodic determinant formulas in §IV, equations (58)–(62), were inspected. The source fixes periodic boundary data and normalization through fundamental solutions. It does not replace the direct Euclidean trace derivation in B4/G4.
   https://arxiv.org/pdf/quant-ph/9803016

2. K. Broderix, H. Leschke and P. Müller, *Continuous integral kernels for unbounded Schrödinger semigroups and their spectral projections*, math-ph/0209020v3, 5 July 2004; J. Funct. Anal. 212, 287–323. Definition 1.1, the Brownian-bridge formula in Lemma 1.7 (1.11), Theorem 1.10, and the bounded-below/Kato-decomposable distinction in Remark 1.11(v) were inspected. For the finite rotor system the smooth positive quadratic part is locally bounded and the negative part is bounded; after the constant kinetic rescaling, these hypotheses apply on the lifted coordinate. Circle images and the remaining positive integrations are then justified separately. The whole 41-page proof was not audited.
   https://arxiv.org/pdf/math-ph/0209020
   https://doi.org/10.1016/j.jfa.2004.01.009

3. A. Jaffe and E. Witten, *Quantum Yang–Mills Theory*, official Clay problem description, §4. The four-dimensional existence/axiomatic and mass-gap target was checked. Neither audited comparison is asserted to meet it.
   https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf

The initial journal open returned 403, and version-suffixed arXiv requests were disabled. The unsuffixed arXiv PDF subsequently returned the explicit v3 header and the required theorem text. The failed retrievals are not treated as missing mathematical evidence once that primary version was inspected. No correction/retraction notice appeared in the inspected metadata; no exhaustive publication-status investigation is claimed.

## Failed attacks and preserved limits

The following tempting objections did not survive checking: replacing the left-evolution Gaussian variance by the forward OU variance; rejecting the trace formula merely because its intermediate Gaussian multiplier is unbounded; treating Brownian continuity as H1/2 membership; treating absolute ground-energy divergence as excitation-gap divergence; and inferring an inverse-purity limit from the ratio of leading trace logarithms.

No mathematical negative result was found against the inspected source claims on their written hypotheses. The current open physical prerequisites were not promoted to assumptions that count as established evidence.

## New analytical continuation

THREE_SPATIAL_DIMENSIONS.md defines a three-dimensional spatial version of the same oscillator model. Its shell cost is $\sum mJ_{m/L}$, rather than $\sum J_{m/L}$. It proves:

- every fixed bounded nonconstant periodic path has a vanishing unsubtracted hard trace;
- for a fixed C2 path, the leading loss is $(L/6)\log N\int|\alpha'|^2$, with a finite conditional determinant after the stated kinetic subtraction;
- the amplitude window $a+u/\sqrt{\log N}$ has a finite nontrivial Gaussian kinetic factor;
- exact repetition of a prescribed path cancels its loss in the two-period quotient; with temporal reflection symmetry the transfer is positive and the quotient is genuinely inverse purity.

These are analytical manuscript results with the internal review scope recorded in VERIFICATION.md. They concern a declared comparison model; they do not disprove physical Yang–Mills existence or the mass-gap assertion. A stable common physical action, the actual global-mode path law, local Gauss constraints, and continuum transfer/observable identification remain open.
