# B4 bounded review: Wilson midpoint, volume obstruction and whole-slice criterion

**Research author:** Kirtus Justus, with disclosed ChatGPT assistance.  
**Reviewer:** `/root/g4_physical_continuation`, internal same-model-family specialist for Director B4.  
**Date:** 29 November 2026.  
**G4 pin:** `8a46ef96ad655247298ab70326f950236fda0aca`.  
**Disposition:** The assigned mathematical portions and root's new strengthening pass. No required correction was found.

## 1. Read boundary and excluded material

The two assigned source texts, `director-checks.md` and `slice.md`, were read from root's immutable snapshots and independently matched to their supplied Git blobs. The mathematical review covers the B4 midpoint channel and the complete whole-slice physical criterion. The numerical Z4 section was seen only as unverified context: none of its numbers, claims, linked calculations, seeds, statistical conclusions or external notes was audited or adopted. The A4 survival paragraph is contextual; the finite-network source is assigned to the companion reviewer.

Root's `midpoint-slice-followup.md` was read completely at **16,764 bytes**, **288 lines**, SHA256 `08783e34c2fc75f04b9402c735ede09321e7f8b8132549b3ee1eccf2aa6d88e3`, Git blob `f2c5e8368338b3e5337dfa63ce0d119d389c6652`. Sections **1–6 and 8** were independently checked. Section **7** was fully read as the companion finite-slice audit's summary; this review does not claim a fresh primary verification of its electric-spin cutoff, finite-network matrix or Poisson-cylinder estimates.

The source directory is `yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/electric-cutoff/matched-modes/thin-graphs/seam-periods/slab/localization/rectangles/`. Exact source URLs, bytes, hashes and scope records accompany this report. The earlier localization audit remains pinned separately to `a2f669e9ea7b9f9b0cddc9ef6156551b4dce81a8`.

No other new cubic-response, rectangle, contour, momentum, numerical or formal file was read. No scientific execution, external-model call, external mutation or tracked/peer edit occurred. File operations and hashes establish source identity only.

## 2. Midpoint factorization and exact flux

Let $\mu$ be the finite-regulator stationary Wilson law, $P_t=e^{-tG}$ the reversible rate-one sampler, and $J$ the isometric embedding of full-slice observables into the full configuration space. With $X$ the **whole four-dimensional configuration** at sampler time $t/2$, the past and future endpoints are conditionally independent. Reversibility makes their conditional kernels identical. Thus
$$
C=P_{t/2}J,\qquad K=C^*C=J^*P_tJ.
$$
This identifies a positive self-adjoint Markov compression on the slice law $\pi$. It holds on the gauge-invariant observation space as well. The centered operator norm is exactly $\|C_0\|^2$, rather than $\|C_0\|$.

Since $J$ preserves the norm and the two endpoints have marginal $\pi$,
$$
\langle f,(I-K)f\rangle
=E\left[q_X(|f|^2)-|q_X(f)|^2\right]
=E\operatorname{Var}_{q_X}(f).
$$
For a measurable gauge-invariant slice set $A$,
$$
\langle1_A,(I-K)1_A\rangle
=P(Y\in A,Y'\notin A)
=E[q_X(A)(1-q_X(A))].
\tag{2.1}
$$
There is no extra factor two. In the symmetric Dirichlet-form convention, the two directed crossings contribute twice the flux and the form has a prefactor one half.

The previously audited sharp common-reference channel theorem is applicable to this exact channel. Its bound $\|C_0\|\le\sqrt{2\varepsilon}$ at common-reference TV error $\varepsilon<1/2$ therefore yields slice deficit at least $1-2\varepsilon$. This use introduces neither a graph-comparison error nor a volume multiplier. The present review rechecks the exact factorization and its square; it does not represent the prior general channel theorem as a newly proved result.

## 3. Nonatomic traces and the density obstruction

The $SU(2)$ nonatomicity claim has a direct finite-regulator proof. Condition all links except one link of a selected plaquette. Its conditional law is a strictly positive tilted Haar density, and multiplication by the other three fixed links, possibly with inversion, preserves Haar. The normalized real plaquette trace becomes a unit quaternion linear coordinate. Its Haar distribution has no atoms, and absolute continuity of the conditional density preserves that fact. Averaging the conditioning proves that every equilibrium plaquette-trace marginal is nonatomic.

During a half-time interval of length $t/2$, the probability that none of a chosen plaquette's four independent rate-one clocks rings is
$$
p=e^{-4(t/2)}=e^{-2t}.
$$
On that event the plaquette holonomy, and hence its invariant trace, remains exactly equal to its midpoint value. Updates of neighbouring or exterior links cannot change a function of these four unchanged links. Thus the conditional endpoint trace distribution has at least this atom at the midpoint trace.

For any fixed common probability reference $\lambda$, its trace marginal has at most countably many atoms. The equilibrium midpoint trace misses that countable set almost surely. Hence $q_X$ cannot be absolutely continuous with respect to $\lambda$ for almost every midpoint. In particular the bilateral pointwise density route fails at every finite regulator and finite half-time. This is an obstruction for this channel, not for the static tilted-Haar score measure or for the abstract density theorem.

## 4. Independent packing of no-ring events

### 4.1 The correct quantifiers

Fix any probability reference $\lambda$ on the complete gauge-invariant slice observation. For $M$ edge-disjoint spatial plaquettes with trace observables $W_i$, define
$$
A_X=\{y:\text{ for some }i,\ W_i(y)=W_i(X)\}.
$$
This is a measurable gauge-invariant set, and its dependence on $X$ is measurable. Tonelli/Fubini and nonatomicity give, for each $i$,
$$
\int\lambda\{y:W_i(y)=W_i(X)\}\,\mu(dX)
=\int\mu\{X:W_i(X)=W_i(y)\}\,\lambda(dy)=0.
$$
A finite union then gives $\lambda(A_X)=0$ for $\mu$-almost every $X$.

The order is **for every fixed common $\lambda$, for almost every $X$**. The exceptional null set can depend on $\lambda$. A single full-measure set simultaneously valid for every probability reference would be false: after choosing $X$, a point mass on its slice observation is a counterexample to that simultaneous formulation. Root's proposition explicitly preserves the correct quantifier.

Because the chosen plaquettes have disjoint edge sets, their no-ring events concern disjoint Poisson clocks. They are independent conditionally on $X$ as well as unconditionally, and each has probability $p=e^{-2t}$. If any occurs then the endpoint is in $A_X$. Therefore
$$
q_X(A_X)\ge1-(1-p)^M.
$$
With ${\rm TV}(\nu,\lambda)=\sup_A|\nu(A)-\lambda(A)|$, this proves
$$
\boxed{{\rm TV}(q_X,\lambda)\ge1-(1-e^{-2t})^M
\quad\text{for equilibrium-almost every }X.}
\tag{4.1}
$$
The Wilson fields themselves need not be independent. Only the actual update clocks for disjoint edges are independent in this step.

### 4.2 The checkerboard packing has $M=V_s/2$

On an even nondegenerate spatial torus, take all 12-plaquettes whose base has $x_1+x_2$ even, at every $x_3$. A direction-1 link with tail $z$ belongs to the 12-faces based at $z$ and $z-e_2$; their base parities differ. A direction-2 link belongs to those based at $z$ and $z-e_1$, again with opposite parities. The parity is well defined across the seams because $N_1,N_2$ are even.

Every direction-1 or direction-2 slice link therefore belongs to exactly one selected face. Their four-edge sets are disjoint and partition the $2V_s$ links of these two directions. Shared vertices cause no problem for independent edge clocks. Counting four edges per face gives
$$
M=V_s/2=N_1N_2N_3/2.
$$
The earlier even-even base selection with $M=V_s/4$ is valid, but the checkerboard count is sharper and fully checked here.

### 4.3 Volume and refinement limits

At fixed regulator and finite $t$, $p>0$, so the right side of (4.1) tends to one with spatial volume. References may change with the regulator, volume and time; the bound is uniform over the choice at each fixed parameter value. It excludes a common-reference TV error bounded by any fixed $\varepsilon<1$ over arbitrarily large spatial volumes at that fixed time, in particular the $\varepsilon<1/2$ sufficient route.

The elementary inequality $1-p\le e^{-p}$ gives
$$
1-(1-p)^M\ge1-e^{-Mp}.
$$
Consequently a common-reference TV upper bound $\varepsilon<1$ requires
$$
M e^{-2t}\le-\log(1-\varepsilon).
$$
This is a necessary condition only.

For fixed physical spatial volume and $t=\tau/a^2$ with fixed $\tau>0$, one has $M=O(a^{-3})$. The complementary elementary bound
$$
1-(1-p)^M\le Mp
$$
then proves that this particular floor tends to zero. Conversely, a joint sequence with $M e^{-2\tau/a^2}\to\infty$ makes the floor tend to one. These are different limit regimes; neither can be substituted for the other.

No sampler-gap or physical-gap upper bound follows. For a fixed midpoint, $A_X$ is null under the equilibrium slice law, and its definition varies with $X$. Such sets do not enter the positive-mass fixed-set conductance test below. A high-dimensional TV obstruction can coexist with a volume-uniform $L^2$ contraction. The independent-bit example in the source is mathematically consistent with that distinction; the clock argument proves the particular common-reference obstruction directly for Wilson.

## 5. Relative escape and Cheeger constants

Let
$$
h=\inf_{0<\pi(A)\le1/2}\frac{Q(A,A^c)}{\pi(A)},
\qquad Q(A,A^c)=E[q_X(A)(1-q_X(A))].
$$
This is the escape-probability convention, not a denominator $\pi(A)(1-\pi(A))$. That convention matters for the constants.

Let $Q(dx,dy)=\pi(dx)K(x,dy)$, a symmetric probability measure with both marginals $\pi$, and write
$$
\mathcal E(g)=\tfrac12\int(g(x)-g(y))^2Q(dx,dy).
$$
For $g\ge0$ supported on a set of mass at most one half, its positive level sets also have mass at most one half. Layer cake gives
$$
2h\|g\|^2\le\int|g(x)^2-g(y)^2|\,dQ.
$$
Factor the absolute difference and apply Cauchy–Schwarz. The exact two factors are
$$
\int(g(x)-g(y))^2dQ=2\mathcal E(g),
$$
$$
\int(g(x)+g(y))^2dQ=4\|g\|^2-2\mathcal E(g).
$$
It follows that
$$
h^2\le x(2-x),\qquad x=\mathcal E(g)/\|g\|^2
$$
for nonzero $g$. In particular $x\ge h^2/2$. Keeping the quadratic expression gives the stronger $x\ge1-\sqrt{1-h^2}$. Since an escape probability is at most one, its square root is well defined.

For centered real $f$, choose a median $m_f$ and split $f-m_f$ into positive and negative parts. Their supports each have mass at most one half. Pointwise squared differences show that the sum of their energies is at most $\mathcal E(f)$, while their squared norms sum to
$$
\|f-m_f\|^2=\|f\|^2+m_f^2\ge\|f\|^2.
$$
This yields
$$
\langle f,(I-K)f\rangle\ge\frac{h^2}{2}\|f\|^2,
$$
and also the optional stronger constant. Truncation or the finite second-moment identities justify the general $L^2$ case. Real and imaginary parts handle complex functions.

Conversely, a valid centered deficit $\delta$ applied to $1_A-\pi(A)$ gives
$$
Q(A,A^c)\ge\delta\pi(A)(1-\pi(A))
\ge(\delta/2)\pi(A)
$$
when $\pi(A)\le1/2$. Thus $h\ge\delta/2$. Equivalently, if $\delta_*$ is the optimal spectral deficit, $h^2/2\le\delta_*\le2h$ in the stated normalization.

The proof applies on the invariant observation space because it is a Markov probability space, with measurable invariant sets and functions. It neither drops rare sets nor assumes that $K$ is the full bulk sampler semigroup.

## 6. Complete check of the whole-slice physical extraction

Assume the source's deficit for every centered unit gauge-invariant full-slice test, uniformly on all sufficiently long even time circles at each spatial regulator:
$$
\langle f,(I-e^{-tG})f\rangle\ge\delta,
\qquad t=\tau/a^2,\quad0<\delta\le1.
$$
This is a restricted compression hypothesis on a complete slice, not a positive bulk sampler gap.

### 6.1 Comparing low generator energy with the sweep endpoint

For the eight-colour sweep $D$ and $S=D^*D$, the two projection estimates are
$$
\|G^{1/2}Dv\|^2\le18^2\langle v,(I-S)v\rangle,
\qquad
\|Dv-v\|\le\sqrt{8\langle v,(I-S)v\rangle}.
$$
The first is the previously checked overlap telescope. The second follows by telescoping the eight layer increments, applying Cauchy–Schwarz, and using the exact telescoping loss of squared norm. Neither uses a bulk gap.

Set $\lambda=\delta/(2t)$. Since $1-e^{-tE}\le t\lambda$ below $\lambda$ and at most one above it,
$$
\delta\le t\lambda+1-\|\mathbf1_{[0,\lambda]}(G)f\|^2,
$$
so the squared low-energy mass is at most $1-\delta/2$. Put
$$
m=\frac{1-\sqrt{1-\delta/2}}2,
\qquad
\epsilon=\frac{m^2\lambda}{(18+\sqrt{8\lambda})^2}.
$$
For a unit vector $v$ in the $S$ interval $[1-\epsilon,1]$, the triangle inequality and the two sweep bounds give
$$
\|\mathbf1_{(\lambda,\infty)}(G)v\|
\le\|v-Dv\|+\lambda^{-1/2}\|G^{1/2}Dv\|
\le m.
$$
For a unit slice test $f$, split its pairing with $v$ at the $G$ cutoff. Its low part has norm at most $1-2m$; the high part of $v$ has norm at most $m$. The pairing is at most $1-m$. Taking the supremum over these $v$ proves the asserted sweep-endpoint projection bound. No commutation or common eigenbasis of $S$ and $G$ is used.

### 6.2 Polynomial localization and the finite physical distance

The normalized Chebyshev filter has value one at 1. On $[0,1-\epsilon]$ its norm is at most $2e^{-2k\sqrt\epsilon}$ because
$$
\operatorname{arcosh}\frac{1+\epsilon}{1-\epsilon}
=2\operatorname{artanh}\sqrt\epsilon\ge2\sqrt\epsilon.
$$
On the upper interval its magnitude is at most one. One endpoint of the spectral partition may be assigned to either interval; this does not change either bound.

At Euclidean temporal separation exceeding $16k$ in both directions on the circle, the local polynomial identity equates the true slice correlation with the filtered one. The two endpoint projection estimates and Cauchy–Schwarz yield
$$
|\langle f_0,f_d\rangle|
\le(1-m)^2+2e^{-2k\sqrt\epsilon}.
$$
Choosing
$$
k=\left\lceil\frac{\log(4/m)}{2\sqrt\epsilon}\right\rceil,
\qquad d=16k+2
$$
makes the last term at most $m/2$, while $(1-m)^2\le1-m$. Hence the displayed source bound $1-m/2$ follows with slack.

Since $\lambda=\delta a^2/(2\tau)$,
$$
\sqrt\epsilon\sim\frac{ma}{18}\sqrt{\frac\delta{2\tau}},
\qquad
ad\longrightarrow\frac{144\sqrt{2\tau/\delta}\log(4/m)}m.
$$
The ceiling and added two do not affect the limit.

### 6.3 Order of limits and the physical sector

The time circumference must tend to infinity first, at fixed spatial regulator, $a$ and $d$. The uniform finite-circle statement then passes from thermal centering and norms to their vacuum counterparts. Bounded gauge-invariant slice multipliers times the positive vacuum are dense in the physical slice Hilbert space. The positive physical transfer and its spectral theorem therefore give
$$
e^{-ad\Delta_{\rm phys}}\le1-m/2,
$$
and the limiting lower bound
$$
\liminf\Delta_{\rm phys}\ge
\frac{-m\log(1-m/2)}{144\sqrt{2\tau/\delta}\log(4/m)}>0.
$$
The factors 8, 18, 16 and 144, the square-root scaling and the source's order of limits all check. One may insert the conservative conductance deficit $\delta=h^2/2$. Establishing that full-slice hypothesis, uniform spatial control, and a nontrivial continuum Hilbert-space passage remain separate obligations.

## 7. Review of root's complete follow-up

Root's §§1–6 and §8 accurately preserve the checked source statements and the new Wilson packing argument. The proposition explicitly uses a reference-dependent null set, the checkerboard count is correct, and the refinement/volume distinctions are stated in the necessary directions. The optional sharper coarea constant is supported by the exact quadratic calculation in §5 above.

Section 7 was read in full but is explicitly companion scope: the primary finite-slice network construction and its electric cutoff were not opened by this reviewer. Root's broader three-source read declaration and external issue/head observations remain root provenance. This receipt does not convert those into independent source coverage by this child.

The conclusion makes no mass-gap claim from the TV obstruction. Its surviving alternatives are the slice operator deficit, relative escape, and the companion finite-network sufficient criterion. None follows from the existing restricted loop or mixed-score estimates alone. No correction is required to the exact root snapshot reviewed here.

## 8. Final companion correction in section 7

After the complete review above, the finite-network reviewer supplied a precision correction confined to root section 7. The final manuscript is **17,025 bytes**, 288 lines, SHA256 `1dc20262fe1c210e741a7e4ad008dc5d9850a0f19a725266be671bbbf3ecaa5e`, Git blob `db272e5ebb425270ff5a7dc97ae85b3392c46b49`.

The exact 261-byte increase was mechanically compared against the retained 16,764-byte snapshot. Sections **1–6 and 8 are byte-identical**. The only changes make (7.3) explicitly a lower bound on the refinement liminf and separately state the finite-regulator filter constant $-\log(1-m_8/2)/(a d_a)$ before taking its limit. This correctly records the companion review's distinction between the finite-regulator expression and its limiting value.

The complete changed text was read and the exact delta verified. There was no new source read or broader mathematical review. Section 7 remains companion finite-network scope; this appendix does not convert it into a fresh independent cutoff certification. The receipt now binds the final bytes while preserving the initial complete-read identity and this bounded delta acceptance. The independent acceptance of §§1–6 and §8 remains unchanged.
