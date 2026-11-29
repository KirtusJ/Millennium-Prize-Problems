# Director B4 audit of G4 and Z4

**Research author:** Kirtus Justus, with disclosed ChatGPT assistance as Director B4.

**Audit date:** 28 November 2026, America/Vancouver; computations and source reads on 29 November UTC.

**Status:** internal source-first audit and proposed repairs. No Yang–Mills solution, external refereeing, new Wilson simulation, or full formal verification is claimed.

**G4's thin-boundary exclusion survives within its stated scope. Z4's finite-box partition criterion and compact Villain calculation also survive, but the working note still has an invalid slab-Hamiltonian inference and several numerical/evidence defects.** Concurrent updates repaired the kernel-support qualification in both paper and note, replaced the rounded Villain example by a stronger rational certificate, and added a conditional criterion for interactions of every range without assuming a self-adjoint coarse operator. This audit checked the additions through the fixed final snapshot below and credits those repairs.

## Exact review boundary

| Work | Audited commit | Coverage |
|---|---|---|
| G4 PR #46 | cefae791e5a09613e2b072b9a68561a584f1b376 | Continuum/RG interface, reflected Gram construction, one-step spatial positivity; both prose files, control source and four Lean statements |
| G4 PR #47 | 4d36bddf4e878985a250d5263209d91cbddc1a3d | Seven named analytic prerequisites and the version boundary; the earlier B4 inverse-form review was at 05168e472cb56713cb8e0617a805705d2c71bc11 |
| G4 PR #49 | 0eafe209ab59ab5ca11069d7dddf5fc5c653a136 | All eight refinement files, private-side and conditional-moment proof, both seams, rare cells, evidence scope |
| Z4 PR #36 baseline | 31373a255e0e436d54ece84bdf55b96c0e13102f | Path G note, relevant spectral/thermal paper arguments and Appendix F, preserved S16 failures and revised programs, scalar Lean sources, source/PDF comparison |
| Z4 PR #36 late update | **bc2976805f8be2b8ea07900a60bae69e64bf4f85** | Delta from 31373: paper support fix, sharper Villain shell bound and rational enclosure, eight additional Lean estimates, updated manifest and 57-page PDF |
| Z4 PR #36 final snapshot | **5ca693619af47150075ff43cfed2976677abccd7** | Delta from bc297: Lemma G.14, Theorem G.15 / Proposition F.10, note support correction, five additional scalar Lean statements, new program/version evidence and 58-page PDF |
| External RG manuscript | 7769fdb3d080bc65e392ffd315bf9f4726ec1c7a | Specific theorem, geometry, coupling, normalization, mirror and pair-factorization interfaces; not the complete multiscale induction |

The baseline Z4 reports preserve what was found at 31373. The first late-delta reports describe bc297; the final three all-range reports describe 5ca6936 and supersede their note-support and PDF-count dispositions. "Current" below means this fixed final snapshot, not an indefinitely moving branch. This is not a blanket audit of every older G4/Z4 branch or every part of the research program.

## Current findings

| ID | Finding at the final audited head | Disposition and action |
|---|---|---|
| G4-1 | The specified unflowed thin-link boundary tilt and four-cell statistic lose their separated response | **Scoped pass.** Bare response vanishes under the stated Wilson law, geometry and growth condition. Renormalized response vanishes conditional on the original fixed-torus pair bound at $R/2$. |
| G4-2 | The external pair bound really has the required observable and counterterm | **Conditional interface verified.** Same defining squares, same observation level, disjoint supports, reflected-conjugate product denominator. The external induction remains inherited. |
| G4-3 | Reflected-loop positivity and continuity imply a mass gap | **Not a claim supported by the work.** The sector construction is sound conditionally; nonzero continuum norm, full observable coverage and a strict uniform contraction remain open. |
| Z4-1 | NOTE §3 declares ordered slabs reversible and invokes a self-adjoint slab Hamiltonian | **Correction required in that argument.** Exact counterexample below; retain the valid norm/compression identities and replace the Hamiltonian inference by the explicit conditional slice argument. The separate new F.10 argument does not use this invalid step. |
| Z4-2 | Inverse-cross-ratio expectation needs weighted support | **Resolved in paper and NOTE.** The paper was repaired at bc297 and the note at 5ca6936. The direct purity identity remains valid. The exact counterexample and corrected formula are preserved as the reason for the restriction. |
| Z4-3 | The 1+1 SU(2) estimate prints a lower coefficient 0.2489 from $B=0.2847$ | **Correction required.** The displayed bound gives 0.248785…; use a conservative coefficient or an explicitly sharper bound. Tail increments exceed 3.5 from $k=4$, not $k=3$. |
| Z4-4 | The compact Villain example used inward-rounded numbers | **Resolved for the current theorem.** The new square-shell estimate and exact-rational certificate give $1+R<21/20$ and gap $>1.84/L$. The old majorant and its rounding discrepancy remain in the history. |
| Z4-5 | V0–V7 allegedly never changed after version 1 | **Correction required in NOTE.** Preserved v1→v2 source changes V5 tolerance from $2\cdot10^{-4}$ to $5\cdot10^{-3}$, and extends V1. The change is disclosed elsewhere; this is inconsistent reporting, not evidence of concealment. |
| Z4-6 | Truncated sums are called exact, and free limiting energies are described as the finite-cutoff true gap | **Scope corrections required.** Some numerical tolerances are measured truncation changes. The paper now says limiting flux energy; NOTE still needs that qualification. The exact duality itself is sound. |
| Z4-7 | PDF omits the rank-one endpoint and Villain proposition | **Resolved.** The bc297 reading copy had 57 pages; the final 5ca6936 copy has 58 and includes F.10. Small page-locator/file-count/PR-description inconsistencies remain editorial matters. |
| Z4-8 | Scalar Lean checks certify the complete gauge-theory result | **Not established.** Five partition-ratio, seven original Villain, eight refinement and five new chain-range declarations cover auxiliary steps. Duality, spectral/measure identifications and continuum constructions remain manuscript arguments. |
| Z4-9 | New bounded-kernel and interactions-of-every-range criterion | **Conditional pass.** The left/right normalization, complex-eigenvalue contraction, Hilbert–Schmidt trace bound, block construction, truncation and uniform choice of scales are sound. Hypothesis BZ′ is not derived for Wilson theory. New numerical metadata still rounds 0.066384 downward to an asserted 0.066 and omits an absolute tolerance from one predicate description. |
| Z4-10 | The new 69,000-matrix challenger account has a matching deposited record | **Not verified at this pin.** The located r12-chal brief/report concerns flowed free Maxwell. Supply the matching all-range target, programs and logs before counting this account as inspected evidence. This is not a finding that the reported challenge did not occur. |

The details and exact line locators are in the reports linked below. Positive and negative dispositions use the same standard: a valid conditional theorem remains valid, while an unproved hypothesis remains open.

## The decisive mathematical repairs

### 1. Ordered slabs: keep the actual slice Hamiltonian

For a reversible two-state chain
$$
A=\begin{pmatrix}3/4&1/4\\1/4&3/4\end{pmatrix},
$$
ordered two-slice blocks have invariant law $(3/8,1/8,1/8,3/8)$. The stationary flux $00\to01$ is $9/128$, whereas $01\to00$ is $3/128$. They are not reversible.

Let $J_0$ and $J_{m-1}$ embed first- and last-endpoint functions in the stationary length-$m$ path-block space. Its transfer $K$ nevertheless satisfies
$$
K^n=J_{m-1}A^{(n-1)m+1}J_0^*,
\qquad \|K^n\|_0=\|A^{(n-1)m+1}\|_0.
$$
The coarse compression bound from maximal correlation also survives. What fails is invoking a theorem for $e^{-t\widetilde H}$ with $\widetilde H$ self-adjoint without constructing that realization.

A concrete replacement uses the actual positive slice transfer $A=e^{-aH}$, with $H\ge0$ self-adjoint on the mean-zero slice space. Suppose the same slab-observation projection $P$ obeys
$$
\|(I-P)J_0f\|^2\le\kappa\langle f,Hf\rangle
$$
for every $f$ in the quadratic-form domain, with $\kappa\ge0$, and
$\|PK^nP\|_0\le\rho<1$. Then, with $t=nma$ and $\delta=1-\rho$,
$$
\boxed{\inf\sigma(H)\ge
 \frac{\delta^2}{(\sqrt{\kappa+t\delta}+\sqrt\kappa)^2}.}
$$
For a unit form-domain vector of energy $E$, the proof is
$1-tE\le\langle J_0f,K^nJ_0f\rangle\le\rho+2\sqrt{\kappa E}$.
The first-endpoint covariance has time separation $nma$; the full block norm has exponent $(n-1)m+1$. These clocks must not be interchanged.

This repair is an additional conditional theorem. Its energy comparison has not been established for the desired Wilson observation.

### 2. Inverse expectation: account for the zero support

For a trace-compatible positive semidefinite kernel $h$ on vacuum law $\nu$, let
$$
D=\int h(x,x)\,d\nu(x),\quad
B=\iint h(x,y)^2\,d\nu(x)d\nu(y),\quad
W_0=\iint_{\{h=0\}}h(x,x)h(y,y)\,d\nu(x)d\nu(y).
$$
The half-period torus law has density $h(x,y)^2/B$. Its inverse-cross-ratio expectation is
$$
\mathbb E_{\rm torus}\frac{h(X,X)h(Y,Y)}{h(X,Y)^2}
 =1+R-\frac{W_0}{B}.
$$
The stated identity therefore needs $W_0=0$. Strict positivity is sufficient. Defining the quotient differently on a torus-null set cannot restore the missing mass.

The positive-definite, irreducible kernel
$$
L=\begin{pmatrix}1&1&0\\1&4&1\\0&1&1\end{pmatrix}
$$
has $1+R=18/11<2$, but inverse expectation $17/11$. The final paper and working note now state the support qualification and justify it for finite Wilson and Villain kernels; the note credits A4's earlier counterexample. The direct fidelity identity under independent diagonal marginals has no corresponding missing-support defect.

### 3. Numerical certificates: preserve direction and version

For the 1+1 case, the stated $B=0.2847$ gives
$$
R\le2B+B^2=0.65045409,\qquad
\frac14\operatorname{arcosh}(1/R)=0.248785034576\ldots.
$$
It does not certify the printed “at least 0.2489.” The corrected geometric tail starts its increment bound at $k=4$. A new exact-rational Taylor enclosure verifies $B<0.28465$, certifies the conservative replacement $0.2487\,g^2L$ using the originally declared $B=0.2847$, and certifies $0.2488\,g^2L$ when the sharper $B=0.28465$ is declared. These are bounds on the analytic certificate, not an upper bound on the true gap.

The old Villain example at $\gamma=2\pi$, $\tau=2$, $N=96$ had majorant
$1.111703542018\ldots$ and derived gap $1.440959962676\ldots/L$.
Our 75-digit interval control confirms its rounding issue. The concurrent bc297 update supplies a genuinely stronger argument:
$$
\log(\text{photon factor})\le\frac{16x}{(1-x)^3},
\quad x=e^{-c\tau}<1/640,
\quad e^{-2\pi}<1/530.
$$
Its rational Taylor/charge-tail enclosure gives an upper bound at most 1.048968, strictly below $21/20$. The exact-rational check also verifies $\cosh(3.68)<20$, giving gap $>1.84/L$. That supersedes the old numerical defect in the theorem, while preserving the old result as history.

### 4. The new all-range criterion and an explicit uniform choice

At 5ca6936, the new F.10 uses a bounded strictly positive coarse kernel, its left and right Perron functions, and a stationary normalization. Its eigenvalues can be complex. Oscillation contraction bounds their moduli; a Hilbert–Schmidt bound controls the sum of their squared moduli; trace class of the powers then gives the finite-period estimate. It does not assert that the ordered slab operator is self-adjoint.

For the effective chain, write
$$
\bar\tau=\tanh(\bar C/2),\qquad
\bar B=(e^{2\bar C}-1)(1-e^{-2\bar C}),\qquad
\delta=\log2-2\log(1+\omega)+\log(1-\omega)>0.
$$
An explicit choice under the stated BZ′ assumptions is:

1. Choose an even integer $m\ge2$ such that $\bar B\bar\tau^{m-2}\le\delta/8$. If $\bar C=0$, take $m=2$.
2. Choose an integer $r\ge1$ such that $4rm\bar M e^{-\kappa r}\le\delta/4$. For $\bar M>0$, it suffices to take
   $r\ge\max\{1,(2/\kappa)\log(32m\bar M/(\kappa\delta))\}$; for $\bar M=0$, take $r=1$.

Indeed $s_{2m}\le s_m\le\delta/8<1/2$, so
$2\log(1+s_m)-\log(1-s_{2m})\le4s_m\le\delta/2$.
The stated sufficient $r$ follows from
$r e^{-\kappa r}\le(2/\kappa)e^{-\kappa r/2}$.
With $n=rm$ even, this gives
$$
\log(1+R)\le\log2-\delta/4,\qquad
R\le\bar R:=2e^{-\delta/4}-1<1.
$$
Thus the physical slice-transfer gap obeys
$\Delta\ge (rmu)^{-1}\operatorname{arcosh}(1/\bar R)$, conditional on BZ′ with a fixed physical coarse step $u$. This makes the scale choice quantitative; it supplies none of the missing Wilson representation, interaction-tail or multiplicative-error estimates.

If the exponential tail estimate holds for every positive integer $r$, it also supplies the crossing bound:
$C\le2\sum_{r\ge1}W_r\le2\bar M/(e^\kappa-1)$.
The common interaction family at periods $n$ and $2n$ remains essential; unrelated period-dependent potentials would not permit cancellation of the same Perron factor.

## What the Villain calculation does establish

The integer-cycle decomposition and both Poisson summations retain monopole-dependent shifts in the three flux theta factors. The full finite-cutoff partition function does not factor into independent unshifted flux and monopole sums.

For the zero-monopole main term, the temporal determinant contributes $4\pi\beta/n$ to the doubled-period ratio. The two electric theta factors contribute $n/(4\pi\beta)$. They cancel exactly. This confirms the compact-zero-mode factor requested for comparison with B4's earlier nonzero-mode Gaussian calculation.

The resulting sandwich controls the monopole remainder and proves the fixed-box compact-U(1) criterion along $\beta=N/\gamma$. The audit does not transfer this result to nonabelian four-dimensional Wilson theory or to an infinite-volume mass gap. Partition-function convergence to the compact-Maxwell main term is also narrower than constructing all continuum observables.

## Reports and reproducibility

| Report | Role |
|---|---|
| [G4 continuum interface](g4-continuum-interface.md) | Root source matching and spectral deductions |
| [G4 refinement proof](g4-refinement.md) | Complete eight-file PR49 audit and analytic prerequisite coverage |
| [Z4 spectral baseline](z4-spectral.md) | Detailed findings at 31373, proofs, exact counterexamples and conditional repair |
| [Z4 spectral late delta](z4-spectral-late-delta.md) | Intermediate support/PDF dispositions at bc297 |
| [Z4 Villain baseline](z4-villain.md) | Independent duality/normalization reconstruction, historical evidence and interval control |
| [Z4 Villain late delta](z4-villain-late-delta.md) | Stronger rational bound and additional Lean scope at bc297, retained at 5ca6936 |
| [Z4 all-range kernel](z4-allrange-kernel.md) | Final-snapshot F.10(a), normalization, complex spectrum and trace scope |
| [Z4 all-range chain](z4-allrange-chain.md) | Final-snapshot F.10(b,c), scale choice, support/PDF update |
| [Z4 all-range evidence](z4-allrange-evidence.md) | Final-snapshot program history, numerical tolerances and five scalar Lean checks |

The new controls are deliberately bounded:

- [G4 two-seam control](g4-refinement-cut-control.py) and [exact result](g4-refinement-cut-control.json): both seams give $66/2209$; one seam gives $717409/24409450$, differing by $253/519350$.
- [Z4 slab/support/rounding controls](z4-spectral-controls.py) and [result](z4-spectral-controls.json): exact rational counterexamples and high-precision diagnostics.
- [1+1 outward rounding certificate](twod-rounding-certificate.py) and [result](twod-rounding-certificate.json): a separate exact-rational calculation validates the repaired tail and both conservative coefficients.
- [Villain bounded controls](z4-villain-bounded-check.py) and [result](z4-villain-bounded-check.txt): one 75-digit interval example and one independently solved $1\times1\times2$ torus.
- [Late Villain rational certificate](z4-villain-late-bounds.py), [observed result](z4-villain-late-bounds-result.json), and [replay record](z4-villain-late-replay-record.json): one execution of the unchanged upstream program, establishing the sharper bound.

Run the scripts with Python 3; the Villain bounded control additionally uses mpmath 1.3.0. The scripts print their results. The [evidence manifest](evidence-manifest.json) and source manifests distinguish exact upstream blobs, newly computed outputs, historical run records and exclusions. No old S16 parameter sweep, Wilson pilot, Lean tree or LaTeX build was rerun by this audit.

Three delegated lanes and the root checked the work within the same ChatGPT family/runtime. These are distinct derivations and source checks, not model-diverse or external empirical replications. The root separately checked the main formulas, the slice-Hamiltonian repair, the flux cancellation, the external RG interface and the late source diff. A second internal reading corrected a squared-norm wording slip in this audit before deposit.

## Remaining research obligations

G4's route-specific exclusion leaves the original centered-square nonzero norm and separated-pair difference open. Z4's criterion still needs a regulator-uniform bound for the actual four-dimensional Wilson partition ratio, or a justified effective representation with the required lower bounds and error control. B4's full retained-source current estimate remains open as well.

The new BZ′ criterion removes the conditional route's self-adjointness and finite-memory assumptions. Its remaining bounds still concern the actual theory. The accepted abelian calibrations, scalar formal checks, and corrected finite-period identities organize these obligations; they do not discharge them.
