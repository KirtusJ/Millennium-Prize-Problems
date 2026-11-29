# Gaussian source calibration: disproof audit and a bounded excess

**Author:** Kirtus Justus, with disclosed ChatGPT assistance. **Session:** Director A4; ChatGPT GPT-6 Astra Pro.
**Status:** Internal source-first analytical audit. This is not external
peer review or a formal proof certification.

## 1. Source and disposition

This audit reads the nine-file Gaussian-current deposit at
[B4 pin 497370dc96ae1397dd3603ae38d35b97eb060dbd](https://github.com/KirtusJ/Millennium-Prize-Problems/tree/497370dc96ae1397dd3603ae38d35b97eb060dbd/yang-mills/joint-refinement/temporal-score-covariance/gaussian-current-calibration).
Its commit date is 29 November 2026, 03:14:17 UTC; the manuscript's
28 November America/Vancouver date is consistent with that metadata.
The complete bytes and reading coverage are retained in the private
source-acquisition ledger.

**Disposition:** The attempted disproof did not find a counterexample to
the stated exactly jointly Gaussian theorem. Its full-source norm,
retained-space qualification, and fixed-volume physical clock survive
this review. There are concrete counterexamples to stronger continuation
principles, and a useful bound showing that the Gaussian current-family
excess itself cannot accumulate without bound.

The model consists of finitely many real color triplets with standard
Gaussian vacuum law and actual joint Gaussian oscillator transitions.
One simultaneous SO(3) acts on all triplets. Every inverse and source
norm below acts on the centered Hilbert space, and invariant restrictions
are stated where used. The source does not identify this action with
the local SU(2) gauge group.

### Actual reading and checks

The internal protocol-calibration reviewer read all nine files in full: README, spectrum, physical clock,
analytic controls, control program, recorded results, evidence,
review, and all six embedded internal reports. The independent
mathematical challenge preceded reading the embedded reports.
The pinned original S11 Maxwell program was also fully read, without
execution; sections 5–7 of the earlier Gaussian-orbit benchmark were
read for the existing countercontrols.

| Claim challenged | Exact source locator | Outcome |
|---|---|---|
| Weak Gaussian divergence and feasible-field minimization | [spectrum §§1–3](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/497370dc96ae1397dd3603ae38d35b97eb060dbd/yang-mills/joint-refinement/temporal-score-covariance/gaussian-current-calibration/spectrum.md) | The weak coefficient domain, total-degree graph core, disjoint Hermite blocks and fixed-cutoff coercivity justify optimization over all feasible L² fields. |
| Whole-current conditioning and sharp invariant norm | spectrum §4 | The conditioned metric is constructed as a bounded positive form. The argument does not require a global pointwise mixed-Hessian bound. The complete invariant space includes oriented cubic products. |
| Equality of norms versus costs | [controls](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/497370dc96ae1397dd3603ae38d35b97eb060dbd/yang-mills/joint-refinement/temporal-score-covariance/gaussian-current-calibration/controls.md), spectrum §5 | Quadratic equality and strict fourth-chaos excess are compatible. The noncompact radial homogeneous solution is correctly excluded by the L² domain. |
| Arbitrary retained projection | spectrum §6 | No transfer/projection commutation is needed. Exact sharp-norm equality requires a nonzero maximal quadratic in the retained range. |
| Clock, dispersion and volume | [physical-clock §§1–6](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/497370dc96ae1397dd3603ae38d35b97eb060dbd/yang-mills/joint-refinement/temporal-score-covariance/gaussian-current-calibration/physical-clock.md) | The actual S11 lattice step is used; the full semigroup is formed before retention. The estimate is uniform in ultraviolet refinement at fixed box and positive physical lag. |
| Arithmetic evidence | controls.py, controls.results.json, evidence.json | The source reports 31 rational checks passing in one execution. Code and recorded bytes were inspected and matched; this audit did not rerun or independently attest that execution. |

The original [S11 code at 045b1826](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/045b1826186265a06a9b121f2eef0947175ca1c2/yang-mills/papers/spectral-criteria/supplement/S11-free-theory/maxwell.py)
is one-color noncompact U(1), with harmonic and covariance-null sectors
removed. Three identical color copies and a global singlet restriction
are additional stipulated calibration steps, properly disclosed by B4.

## 2. A quantitative bound on the Gaussian family excess

Let $S$ be the actual one-lag scalar transfer and set
$$
 R=S(I-S)^{-1}.
$$
For flattened scalar coordinates, $0<q_i<1$, put
$$
 \lambda_\alpha=\prod_iq_i^{\alpha_i}.
$$
B4's full centered raw source operator has Hermite multiplier
$$
 d_\alpha=
 \left[\sum_{i:\alpha_i>0}
 \frac{\alpha_i(1-q_i^2)}{q_i^2+\lambda_\alpha}\right]^{-1}.
 \tag{1}
$$
The unrestricted endpoint-flow lower bound is
$R\preceq Q_{\rm raw}$, and whole-current conditioning gives
$$
 R\preceq Q_{\rm cond}\preceq Q_{\rm raw}
 \tag{2}
$$
on the specified invariant source space.

In fact,
$$
 \boxed{
 0\preceq Q_{\rm raw}-R\preceq\tfrac12 I
 }
 \tag{3}
$$
on the entire centered scalar Gaussian space, uniformly over dimension,
frequencies and source degree. Consequently
$$
 \boxed{
 0\preceq Q_{\rm cond}-R
 \preceq Q_{\rm raw}-R\preceq\tfrac12 I
 }
 \tag{4}
$$
on invariants. The constant is convenient; optimality is not asserted.

Here is the complete scalar proof. Fix $\alpha\ne0$ and define
$$
 u_i=-\log q_i,\qquad
 E=\sum_i\alpha_i u_i,\qquad
 \lambda=e^{-E}.
$$
Every active $u_i$ lies in $(0,E]$. Holding $E$ fixed, let
$$
 g_E(u)=\frac{1-e^{-2u}}{e^{-2u}+\lambda}.
$$
For $z=e^{-2u}\in[\lambda^2,1]$,
$$
 g_E'(u)-\frac2{1+\lambda}
 =
 \frac{2(1-z)(z-\lambda^2)}
 {(1+\lambda)(z+\lambda)^2}\ge0.
$$
Since $g_E(0)=0$,
$$
 d_\alpha^{-1}
 =\sum_i\alpha_i g_E(u_i)
 \ge\frac{2E}{1+\lambda}.
$$
Using $-\log\lambda\ge1-\lambda$ gives
$$
 d_\alpha
 \le\frac{1+\lambda}{2E}
 \le\frac{1+\lambda}{2(1-\lambda)}
 =\frac{\lambda}{1-\lambda}+\frac12.
$$
The source lower bound completes (3). Subtracting the same $R$
from (2) proves (4); $Q_{\rm cond}$ need not commute with $R$.

For every retained orthogonal projection $C$ on centered invariants,
$$
 0\preceq k^{-1}C(Q_{\rm cond}-R)C
 \preceq (2k)^{-1}C.
 \tag{5}
$$
Thus extra Gaussian field-current cost cannot cause an ultraviolet or
infrared divergence by accumulating across the complete source sphere.
The fourth-chaos strict inequality in B4 remains valid: (4) bounds an
excess without making it zero. At fixed physical lag with $k\to\infty$,
the clock-scaled family excess even vanishes in norm.

These conclusions concern exact Gaussian endpoints. They do not provide
the corresponding bound for a Wilson current family. They are also
consistent with a different model having a uniform physical gap and a
large chosen-current excess.

## 3. A genuine volume counterexample to a stronger statement

For the complete stipulated singlet space, the actual physical-lag
budget is
$$
 \|Q_{\rm cond}^{(t)}\|
 =\frac1{e^{2t\omega_{\min,a}}-1}.
$$
At fixed box side $L$, after the source's harmonic removal,
$$
 \omega_{\min,a}
 =\frac2a\operatorname{arsinh}\sin(\pi a/L)
 \longrightarrow\frac{2\pi}{L}.
$$
Hence the ultraviolet limit at fixed $L,t>0$ is
$$
 \frac1{e^{4\pi t/L}-1}.
$$
Letting $L\to\infty$ with the same positive $t$ makes this grow
like $L/(4\pi t)$, while the sharp transfer-defect coefficient
$1-e^{-4\pi t/L}$ tends to zero.

The normalized slow-radius source
$$
 F_*=(|x_*|^2-3)/\sqrt6
$$
is an explicit witness if the full invariant space is retained.
This refutes a volume-uniform strengthening of the Gaussian statement.
B4 explicitly states the volume limitation, so it is not a defect in
the pinned theorem. It supplies no counterexample to an interacting
Wilson gap.

## 4. Losing an exact maximizing source does not remove the obstruction

The sharp compressed-norm equality criterion is qualitative. It does
not imply a uniform estimate whenever equality fails.

Use one color triplet, $S$ with parameter $q\uparrow1$, and define
$$
 A=\{|x|^2>3\},\quad p=\nu(A),\quad
 G_A=\frac{\mathbf1_A-p}{\sqrt{p(1-p)}},\quad
 C=\mathbb E_\nu[\,\cdot\mid\mathbf1_A\,]
$$
on centered radial functions. Its range is the one-dimensional span
of $G_A$. The slow quadratic $F_*=(|x|^2-3)/\sqrt6$ is not
retained exactly, but
$$
 b=\langle F_*,G_A\rangle
 =\frac{\mathbb E[(|x|^2-3)\mathbf1_A]}
 {\sqrt{6p(1-p)}}>0.
$$
The retained range contains no nonzero quadratic, so the compressed
source norm is strictly below the full maximum at every fixed $q$.
Nevertheless positivity of the spectral decomposition and (2) give
$$
 \|C(I-S)^{-1}C\|\ge\frac{b^2}{1-q^2},
 \qquad
 \|CQ_{\rm cond}C\|\ge\frac{b^2q^2}{1-q^2}.
 \tag{6}
$$
Both diverge.

More generally, if $Se=\lambda e$, $\|e\|=1$, then
$$
 \|C(I-S)^{-1}C\|\ge
 \frac{\|Ce\|^2}{1-\lambda}.
 \tag{7}
$$
A quantitative slow-source overlap is therefore needed to assess
uniformity. The absence of exact retention, or a strict improvement
at each cutoff, is insufficient. This does not determine the actual
Wilson $P_1$ projection or its overlaps.

## 5. Global versus local invariance is a different hypothesis

A one-edge SU(2) example makes the distinction exact. For an edge
between distinct vertices, $\operatorname{Tr}U_e$ is invariant under
one simultaneous conjugation. Under independent endpoint gauge actions,
$U_e\mapsto g_sU_eg_t^{-1}$, it need not be invariant. On the
one-edge graph the local action is transitive, so every physical
invariant function is constant, although the global-conjugation
invariant space contains nonconstant traces.

This example tests the action being imposed; it is not a claim that
B4's oscillator modes are individual Wilson links. A global-color
radial witness cannot be transferred to a local-gauge physical source
without an actual intertwining or source-identification argument.
The pinned note already preserves this distinction.

## 6. Strong approximation still does not control the full L² sphere

The separate [radial-mobility countermodel](RADIAL_COUNTERMODEL.md) provides a stronger negative
control than matching only a few covariances. It has exact standard
Gaussian one-time marginals, a true smooth reversible diffusion,
global rotation symmetry, compact resolvent and a positive centered
inverse at each regulator. Its stationary path laws on every fixed
interval converge in total variation to OU, with
$$
 d_{\rm TV}(\mathbb P_R^T,\mathbb P_0^T)
 \le18e^{-c_TR^2}.
$$
All fixed polynomial time moments converge too. Yet a normalized
retained radial tail source gives
$$
 \|C(I-S_R(t))^{-1}C\|\ge R^2/t.
$$
Choosing $R=1/g$ makes the path approximation smaller than every
power of $g$, while the uniform full-source criterion fails.

The limit is ordinary OU and remains gapped. The countermodel changes
the kinetic mobility, and its ellipticity lower bound degenerates.
It refutes transfer of a uniform inverse estimate from these strong
approximation properties; it does not refute an OU limiting gap, the
exact Gaussian source theorem, or the prescribed Wilson Hamiltonian.
It makes explicit why a full-source operator estimate, rather than a
finite panel or fixed-test convergence, remains the necessary missing
input for this sufficient route.

## 7. Scope of the disproof attempt

No source theorem was withdrawn in this review. The positive calibration
is credited at its stated strength. The failed and successful attacks
are separated:

- The exact Hermite source formula, global invariant norm and fixed-box
  clock survive the challenge.
- A Gaussian accumulation of extra current-family cost is excluded by
  (3)–(5).
- Volume-uniform extension, protection merely from losing an exact
  maximizing witness, and uniform-source transfer from fixed-horizon
  approximation are false stronger assertions.
- Identifying the global free action or modified-mobility countermodel
  with the actual interacting local-gauge family remains unjustified.

These derivations used no Wilson samples, numerical reruns or formal builds.
The source and review receipts are indexed in [sources.json](sources.json) and
[checks.json](checks.json). Publication is recorded separately from the
internal analytical reviews.
