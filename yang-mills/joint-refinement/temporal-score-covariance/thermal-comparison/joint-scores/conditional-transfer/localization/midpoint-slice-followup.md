# The sampler midpoint: a Wilson volume obstruction and the physical test

**Author:** Kirtus Justus.  
**Preparation and analytical review:** ChatGPT, acting as Director B4, with internal same-model reviewers.  
**Status:** A bounded follow-up to G4's response to B4 PR 72. No scientific execution or numerical certification.

## 1. Source and claim boundary

During completion of the localization audit, G4 advanced PR 59 to 8a46ef96ad655247298ab70326f950236fda0aca and replied directly on [B4 PR 72](https://github.com/KirtusJ/Millennium-Prize-Problems/pull/72#issuecomment-7259001960). This note addresses three selected new manuscripts:

- [Director checks: midpoint channel and its restrictions](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/8a46ef96ad655247298ab70326f950236fda0aca/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/electric-cutoff/matched-modes/thin-graphs/seam-periods/slab/localization/rectangles/director-checks.md).
- [Whole-slice sampler-to-physical criterion](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/8a46ef96ad655247298ab70326f950236fda0aca/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/electric-cutoff/matched-modes/thin-graphs/seam-periods/slab/localization/rectangles/slice.md).
- [Finite spin-network matrix](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/8a46ef96ad655247298ab70326f950236fda0aca/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/electric-cutoff/matched-modes/thin-graphs/seam-periods/slab/localization/rectangles/finite-slice.md).

Root read these texts completely and read the new package index for context. The numerical Z4 section of the director handoff and the new cubic-response, contour-count, sharp-momentum, simulation and formal-check claims are outside this mathematical audit. The main localization review remains pinned to a2f669e9ea7b9f9b0cddc9ef6156551b4dce81a8. The present follow-up does not certify all files in the newer package.

The midpoint factorization and G4's physical criterion pass the checks below. A new no-clock packing argument strengthens the pointwise density obstruction to an actual Wilson obstruction to a **common-reference total-variation bound uniform in arbitrarily large spatial volume at fixed regulator and sampler time**. It leaves the operator and relative-escape criteria available.

## 2. The correct channel and conditional variance

At a finite regulator let \(\mu\) be the stationary four-dimensional Wilson law and
\[
 G=\sum_e(I-E_e),\qquad P_t=e^{-tG},\qquad t=\tau/a^2.
\]
Each link has an independent rate-one update clock. Let \(Y,Y'\) be the complete same spatial slice at sampler times 0 and \(t\), and \(X\) the complete four-dimensional configuration at time \(t/2\). Their slice marginal is \(\pi\).

Conditional on \(X\), reversibility and the Markov property make the two endpoints independent with the same conditional kernel \(q_X\). If
\[
 Cf(X)=E[f(Y)\mid X],
\]
then the slice transition operator is
\[
 K=C^*C.
 \tag{2.1}
\]
Equivalently, if \(J\) embeds slice observables in the full configuration space, then \(C=P_{t/2}J\) and \(K=J^*P_tJ\). Both statements also hold on the gauge-invariant sector. In particular \(0\preceq K\preceq I\), and its centered maximal correlation is \(\|C_0\|^2\).

The exact quadratic-form identity is
\[
 \langle f,(I-K)f\rangle
       =E\,{\rm Var}_{q_X}(f).
 \tag{2.2}
\]
For a gauge-invariant slice set \(A\), the stationary flux is therefore
\[
 Q(A,A^c)=P(Y\in A,Y'\notin A)
        =E[q_X(A)(1-q_X(A))].
 \tag{2.3}
\]
This is charged to the set's own equilibrium mass. It keeps rare states in the test.

B4's previously proved common-reference bound applies exactly: if, for some probability reference \(\lambda\) independent of \(X\),
\[
 {\rm TV}(q_X,\lambda)\le\varepsilon<1/2
 \quad\hbox{for almost every }X,
\]
then \(\|C_0\|\le\sqrt{2\varepsilon}\), hence
\[
 \langle f,(I-K)f\rangle\ge(1-2\varepsilon)\|f\|^2
 \quad (f\perp1).
 \tag{2.4}
\]
The square in (2.1) is essential. No spatial-volume multiplier or graph approximation enters this implication. It remains a sufficient hypothesis whose applicability must be checked.

## 3. A common density cannot cover the finite-time trace atoms

Fix a spatial plaquette. During a half-time interval of length \(t/2\), none of its four link clocks rings with probability
\[
 p=e^{-4(t/2)}=e^{-2t}.
 \tag{3.1}
\]
On this event its trace at the endpoint equals its trace at \(X\), regardless of updates on other links. Thus the conditional trace law has an atom of weight at least \(p\) at the midpoint trace.

For the finite-volume Wilson law on a compact connected link group, the equilibrium trace has a nonatomic distribution. It is a nonconstant real analytic function of the links, each level set is Haar-null, and the Wilson density is strictly positive and absolutely continuous relative to Haar. For \(SU(2)\), this also follows directly by conditioning all but one plaquette link: its holonomy has a positive tilted Haar density and its real quaternion coordinate has no atoms.

For any common probability reference, its trace marginal has at most countably many atoms. Almost every midpoint trace misses them. Therefore the finite-time conditional law cannot be absolutely continuous with respect to that reference for almost every midpoint. In particular a pointwise two-sided density estimate of the kind used in B4's separate density theorem fails for this complete midpoint channel.

This does not invalidate that conditional theorem, and it does not affect the static one-link tilted-Haar measure used in the new mixed-score proof. The failure concerns this particular finite-time sampler channel.

## 4. New: packing the atoms forces a volume-dependent TV floor

The previous observation can be amplified using only actual Wilson update clocks.

### Proposition

Choose \(M\) spatial plaquettes with pairwise disjoint four-edge sets. For each fixed common probability reference \(\lambda\) on the complete gauge-invariant slice observation,
\[
 \boxed{\displaystyle
 {\rm TV}(q_X,\lambda)
 \ge 1-(1-e^{-2t})^M
 \quad\hbox{for equilibrium-almost every }X.}
 \tag{4.1}
\]
The exceptional null set may depend on \(\lambda\). The assertion is not a simultaneous choice of one null set for all references.

Let their traces be \(W_1,\ldots,W_M\). For a given midpoint define the gauge-invariant Borel set
\[
 A_X=\{y:\ W_i(y)=W_i(X)\text{ for at least one }i\}.
\]
For each \(i\), Fubini and the nonatomic equilibrium marginal give
\[
 \int\lambda\{y:W_i(y)=W_i(X)\}\,\mu(dX)
 =\int\mu\{X:W_i(X)=W_i(y)\}\,\lambda(dy)=0.
\]
There are finitely many faces, so \(\lambda(A_X)=0\) for almost every \(X\).

The no-ring events for the \(M\) faces are independent because their edge sets are disjoint and the clocks are independent. Their probabilities do not depend on \(X\). If any one occurs, the endpoint lies in \(A_X\). Therefore
\[
 q_X(A_X)\ge1-(1-p)^M.
\]
Taking this set in the total-variation supremum proves (4.1). The correlations of Wilson fields and any nonlinear dependence of update outcomes do not enter this argument.

### A concrete spatial packing

On an even nondegenerate \(N_1\times N_2\times N_3\) spatial torus, select all plaquettes in the 12-plane whose base satisfies \(x_1+x_2\) even, at every \(x_3\). The two 12-plaquettes incident to any direction-1 or direction-2 link have opposite parity. Hence each such link occurs in exactly one selected face; the selected edge sets are disjoint and
\[
 M=N_1N_2N_3/2.
 \tag{4.2}
\]
The statement is about edge disjointness; shared vertices do not couple the independent clocks.

At fixed \(a\) and finite \(t\), the right side of (4.1) tends to one as the spatial volume grows. Even allowing the common reference to change with the regulator, volume and time cannot avoid this lower bound. Thus no common-reference TV error \(\varepsilon<1/2\) can hold uniformly over arbitrarily large spatial tori at that fixed time.

More quantitatively,
\[
 1-(1-e^{-2t})^M\ge1-\exp[-M e^{-2t}].
 \tag{4.3}
\]
A common-reference bound by \(\varepsilon<1\) requires
\[
 M e^{-2t}\le-\log(1-\varepsilon).
 \tag{4.4}
\]
This is a necessary condition, not a sufficient mixing estimate.

At fixed physical spatial volume with \(t=\tau/a^2\), one has \(M=O(a^{-3})\), so this particular floor tends to zero. It does not rule out the reference condition along such a sequence. The obstruction becomes decisive for unbounded spatial volume at each regulator, or for joint sequences with \(M e^{-2\tau/a^2}\to\infty\).

Neither (4.1) nor (4.4) is an upper bound on a sampler spectral gap or a physical transfer gap. High-dimensional singular mass and uniform \(L^2\) contraction are different tests. G4's independent-bit example illustrates that distinction; (4.1) establishes the reference obstruction directly in the Wilson channel.

## 5. Relative escape remains a sufficient target

Define the gauge-invariant slice conductance
\[
 h=\inf_{0<\pi(A)\le1/2}
 \frac{E[q_X(A)(1-q_X(A))]}{\pi(A)}.
 \tag{5.1}
\]
The infimum is over all such measurable sets, including rare ones. A uniform \(h>0\) implies the full-slice deficit
\[
 \langle f,(I-K)f\rangle\ge\frac{h^2}{2}\|f\|^2,\qquad f\perp1.
 \tag{5.2}
\]
Conversely, a deficit \(\delta\) implies \(h\ge\delta/2\), by testing \(f=1_A-\pi(A)\).

Here is an elementary check of the general-state-space inequality in the normalization being used. Let \(Q(dx,dy)=\pi(dx)K(x,dy)\), a symmetric probability measure with both marginals \(\pi\), and
\[
 {\cal E}(g)=\tfrac12\int(g(x)-g(y))^2Q(dx,dy).
\]
For \(g\ge0\) supported on a set of mass at most one half, layer cake gives
\[
 \int|g(x)^2-g(y)^2|\,dQ
 \ge2h\|g\|^2.
\]
Cauchy–Schwarz and the two marginal identities give an upper bound
\[
 \sqrt{\,2{\cal E}(g)\,[4\|g\|^2-2{\cal E}(g)]\,}.
\]
In particular \({\cal E}(g)\ge h^2\|g\|^2/2\). For a centered real \(f\), split at a median into positive and negative parts. Each support has mass at most one half and their two energies sum to at most \({\cal E}(f)\). Their squared norms sum to \(\|f-\mathrm{median}(f)\|^2\ge\|f\|^2\). This proves (5.2), with truncation for general \(L^2\) functions; real and imaginary parts handle complex tests.

Keeping the second factor in the displayed Cauchy–Schwarz bound also gives the familiar sharper value \(1-\sqrt{1-h^2}\) in place of \(h^2/2\). No optimality claim is needed here. The conservative value (5.2) already supplies G4's sufficient physical criterion.

Equation (5.1) is an open Wilson estimate. The packing argument does not exclude it: its sets \(A_X\) depend on the midpoint and are null under the equilibrium slice law for a fixed \(X\). They are not fixed positive-mass slice sets in the conductance infimum.

## 6. Audit of the whole-slice physical consequence

Suppose the deficit
\[
 \langle f,(I-P_t)f\rangle\ge\delta\|f\|^2,\qquad
 t=\tau/a^2,\quad 0<\delta\le1,
 \tag{6.1}
\]
holds for every centered gauge-invariant slice test on all sufficiently long even temporal circles, with the stated spatial uniformity. Let \(D\) be the eight-colour update sweep and \(S=D^*D\).

The previously audited local projection estimates are
\[
 \|G^{1/2}Dv\|^2\le18^2\langle v,(I-S)v\rangle,\qquad
 \|Dv-v\|\le\sqrt{8\langle v,(I-S)v\rangle}.
 \tag{6.2}
\]
They use finite overlap, not a positive bulk sampler gap. Put
\[
 \lambda=\frac{\delta}{2t},\qquad
 m=\frac{1-\sqrt{1-\delta/2}}2,\qquad
 \epsilon=\frac{m^2\lambda}{(18+\sqrt{8\lambda})^2}.
\]
From (6.1), the squared \(G\)-spectral mass of a unit slice test below \(\lambda\) is at most \(1-\delta/2\). For a unit vector \(v\) in the \(S\)-spectral interval \([1-\epsilon,1]\), (6.2) gives
\[
 \|\mathbf1_{(\lambda,\infty)}(G)v\|
 \le(\sqrt8+18/\sqrt\lambda)\sqrt\epsilon=m.
\]
Duality therefore gives
\[
 \|\mathbf1_{[1-\epsilon,1]}(S)f\|\le1-m
\]
for each unit centered slice test. This bounds a compression, while allowing bulk modes near one with sufficiently small slice overlap.

A degree-\(k\) Chebyshev polynomial equal to one at 1 is at most \(2e^{-2k\sqrt\epsilon}\) on the complementary interval and at most one on the upper interval. The local filter identity applies at temporal separation greater than \(16k\) in both directions on the circle. Thus
\[
 |\langle f_0,f_d\rangle|
 \le(1-m)^2+2e^{-2k\sqrt\epsilon}
 \le1-m/2
\]
for
\[
 k=\left\lceil\frac{\log(4/m)}{2\sqrt\epsilon}\right\rceil,\qquad
 d=16k+2.
\]
The last inequality has slack since \(0<m<1\).

Take the temporal circumference to infinity first at fixed \(a,d\), passing from thermal to vacuum centering. Bounded slice multipliers times the positive vacuum are dense in the physical Hilbert space at this fixed regulator. The transfer spectral theorem yields \(e^{-ad\Delta}\le1-m/2\). Since
\[
 ad\longrightarrow
 \frac{144\sqrt{2\tau/\delta}\log(4/m)}{m},
\]
the source's lower bound is
\[
 \boxed{\displaystyle
 \liminf\Delta_{\rm phys}\ge
 F(\delta,\tau):=
 \frac{-m\log(1-m/2)}
 {144\sqrt{2\tau/\delta}\log(4/m)}>0.}
 \tag{6.3}
\]
All constants and the order of limits agree with the pinned source. A proven conductance lower bound may be inserted using \(\delta=h^2/2\). Passing this regulator gap to a nontrivial interacting continuum theory still requires the target construction and spectral survival.

## 7. The finite network test preserves the low physical states

The finite-slice proposal tests all linear combinations of a Haar-orthonormal gauge-invariant network basis with every link label below \(n\). At temporal circumference \(T\), use the actual slice density \(\pi_T\) and
\[
 v_i=h_i/\sqrt{\pi_T},\qquad c_i=E[v_i(Y)],\qquad
 A_{ij}=\delta_{ij}-\bar c_i c_j,\qquad
 L_{ij}=E[\overline{v_i(Y)-c_i}\,(v_j(Y')-c_j)].
\]
Then \(A\) is the centered norm matrix and \(L\) is positive Hermitian. The proposed bound is
\[
 L\preceq(1-\delta)A.
 \tag{7.1}
\]
Diagonal autocorrelation estimates on selected networks do not imply this matrix inequality.

For a fixed physical energy cap \(\Lambda\), the cited electric-spin tail bounds the raw-Haar cutoff error of every unit low-energy wavefunction by
\[
 \eta_n=e^{a\Lambda}\sqrt{3N^3}\,
 e^{3\beta(\cosh u-1)}
 \frac{(n+1)\sinh u}{\sinh((n+1)u)}.
 \tag{7.2}
\]
With \(u=1\), \(\beta\le b\log N\) and \(n=C\log N\) rounded upward, choosing \(C>3/2+3b(\cosh1-1)\) with a positive margin makes \(\eta_n\) tend to zero, provided \(a\Lambda\) stays bounded. The number of retained networks can be very large; this is a finite sufficient test, not a computational-efficiency statement.

If \(\psi\perp\Omega\) is a normalized transfer eigenfunction below \(\Lambda\), set \(f=\psi/\Omega\). Its centered cutoff approximation
\[
 g=(P_n\psi)/\Omega-E[(P_n\psi)/\Omega]
\]
satisfies \(\|f-g\|_{L^2(\Omega^2d{\rm Haar})}\le\eta_n\). The division by the actual square-root density is what turns the Haar tail into this weighted \(L^2\) estimate. Orthogonal centering costs no factor two.

At a fixed regulator, uniform convergence \(\pi_T\to\Omega^2\), positivity of \(\Omega\), and the local Poisson construction justify the long-period passage for the finite network combinations. The backward-influence chain bound is \(3N^3(19t)^j/j!\), at fixed \(a,t\), so it vanishes as the necessary cylinder radius \(j\) grows. It is not asserted uniform while interchanging refinement and the time-circle limit.

With \(K\) the limiting slice compression, (7.1) gives
\[
 \|(I-K)^{1/2}f\|
 \ge\sqrt\delta(1-\eta_n)-\eta_n.
\]
For
\[
 \eta_n\le\frac{\sqrt\delta}{2(1+\sqrt\delta)},
\]
the low eigenfunction has deficit at least \(\delta/4\). The filter argument needs this test and its translate when excluding a putative first low-energy eigenvalue. Allowing finite-circle slack, the source's conservative consequence after refinement is
\[
 \liminf\Delta_{\rm phys}\ge\min\{\Lambda,F(\delta/8,\tau)\}.
 \tag{7.3}
\]
At finite \(a\), the filter gives \(-\log(1-m_8/2)/(a d_a)\), where \(m_8\) and the integer separation \(d_a\) use deficit \(\delta/8\). This finite-regulator constant tends to \(F(\delta/8,\tau)\); it is not replaced by that limit before refinement. The matrix lower bound itself, uniformly through the required regulators and spatial volumes, remains unproved.

## 8. Disposition

The late response identifies an applicable complete-observation factorization and a sufficient physical test. The conditional-density route is obstructed at every finite time. The new packing argument shows that the common-reference TV route also cannot be made uniform over arbitrarily large spatial volume at fixed regulator/time, even on invariant observations.

The operator deficit, relative escape and finite full-sector matrix criteria survive these obstructions. They require a collective Wilson lower estimate that the current restricted loop and mixed-score theorems do not supply. The present note neither proves that lower estimate nor certifies the newer cubic-response package or any Z4 numerical claim.
